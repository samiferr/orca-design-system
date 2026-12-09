"""Composition diagrams: how an element is built, down to primitives.

Every element lists the elements it is built from (``Element.uses``). This module follows those lists to the
primitives and draws the result as a tree, one column per level of nesting, in ORCA tokens so it follows the theme.
An element that appears more than once is expanded where it first appears and marked "shown above" afterwards.
The same data is available as a Mermaid graph for the Markdown docs.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from django.urls import reverse
from django.utils.html import escape
from django.utils.safestring import mark_safe

from .catalogue import registry

ROW = 46  # height of one leaf row
NODE_H = 38
PAD = 8
GAP = 44  # horizontal space between columns, where the connectors run
CHAR = 7.2  # approximate width of one character of the node text, in px
MAX_CHARS = 30


@dataclass
class Node:
    id: str
    name: str
    level: str
    depth: int
    shown_above: bool = False
    children: list["Node"] = field(default_factory=list)
    y: float = 0.0


def tree(element_id: str, max_depth: int | None = None) -> Node:
    """The composition of an element as a tree. Elements met again are not expanded a second time.

    A page template shows only the components it is made of (``max_depth=1``): their own diagrams go the rest of the way.
    """
    seen: set[str] = set()
    if max_depth is None and registry.get(element_id).level == "template":
        max_depth = 1

    def build(eid: str, depth: int) -> Node:
        el = registry.get(eid)
        node = Node(el.id, el.name, el.level, depth)
        if eid in seen and el.uses:
            node.shown_above = True
            return node
        seen.add(eid)
        if max_depth is not None and depth >= max_depth:
            return node
        node.children = [build(u, depth + 1) for u in el.uses if registry.get(u)]
        return node

    return build(element_id, 0)


def _walk(node: Node):
    yield node
    for child in node.children:
        yield from _walk(child)


def parts(element_id: str) -> list[registry.Element]:
    """Every distinct element in the composition (the element itself excluded), nearest level first."""
    seen: dict[str, registry.Element] = {}
    for node in _walk(tree(element_id, max_depth=99)):
        if node.id != element_id and node.id not in seen:
            seen[node.id] = registry.get(node.id)
    return list(seen.values())


def primitives(element_id: str) -> list[registry.Element]:
    """The distinct primitives an element is made of, however deep they sit."""
    return [e for e in parts(element_id) if e.level == "primitive"]


def _layout(root: Node) -> int:
    """Give every node a vertical centre; returns the number of leaf rows."""
    row = 0

    def place(node: Node) -> None:
        nonlocal row
        if not node.children:
            node.y = row * ROW + ROW / 2
            row += 1
            return
        for child in node.children:
            place(child)
        node.y = (node.children[0].y + node.children[-1].y) / 2

    place(root)
    return row


def _label(name: str) -> str:
    return name if len(name) <= MAX_CHARS else name[: MAX_CHARS - 1].rstrip() + "…"


def _sentence(root: Node) -> str:
    out = []
    for node in _walk(root):
        if node.children:
            out.append(f"{node.name} is built from " + ", ".join(c.name for c in node.children) + ".")
    return " ".join(out)


def svg(element_id: str):
    """The composition diagram of an element as an inline SVG, or "" when it has no parts."""
    root = tree(element_id)
    if not root.children:
        return ""
    rows = _layout(root)
    depth = max(n.depth for n in _walk(root))
    width_of = {}
    for col in range(depth + 1):
        longest = max(len(_label(n.name)) for n in _walk(root) if n.depth == col)
        longest = max(longest, max((len(_level_line(n)) for n in _walk(root) if n.depth == col), default=0) * 0.9)
        width_of[col] = int(max(longest * CHAR + 32, 128))
    x_of, x = {}, PAD
    for col in range(depth + 1):
        x_of[col] = x
        x += width_of[col] + GAP
    width = x - GAP + PAD
    height = rows * ROW + 2 * PAD - (ROW - NODE_H)

    def top(node: Node) -> float:
        return PAD + node.y - NODE_H / 2

    lines, boxes = [], []
    for node in _walk(root):
        w = width_of[node.depth]
        for child in node.children:
            x1, y1 = x_of[node.depth] + w, PAD + node.y
            x2, y2 = x_of[child.depth], PAD + child.y
            mid = x1 + GAP / 2
            lines.append(f'<path d="M{x1} {y1:.1f} H{mid:.1f} V{y2:.1f} H{x2}"/>')
        el = registry.get(node.id)
        is_root = node is root
        fill = {"primitive": "var(--orca-bg-panel)", "simple": "var(--orca-bg-stat)", "complex": "var(--orca-bg-alt)",
                "template": "var(--orca-bg-alt)"}[node.level]
        stroke = "var(--orca-border-strong)" if node.level != "primitive" else "var(--orca-border-weak)"
        stroke_w = 3 if is_root else 1.5
        label = escape(_label(node.name))
        level_line = escape(_level_line(node))
        box = (f'<rect x="{x_of[node.depth]}" y="{top(node):.1f}" width="{w}" height="{NODE_H}" '
               f'style="fill: {fill}; stroke: {stroke}; stroke-width: {stroke_w}"/>'
               f'<text x="{x_of[node.depth] + 12}" y="{top(node) + 16:.1f}" style="font: var(--orca-type-body-strong); fill: var(--orca-text)">{label}</text>'
               f'<text x="{x_of[node.depth] + 12}" y="{top(node) + 31:.1f}" style="font: var(--orca-type-detail); fill: var(--orca-text-muted)">{level_line}</text>')
        if is_root:
            boxes.append(f"<g>{box}</g>")
        else:
            boxes.append(f'<a href="{reverse("orca:element", args=[node.id])}" aria-label="{escape(node.name)}, {registry.LEVEL_TITLES[node.level].lower()}"><title>{escape(el.summary)}</title>{box}</a>')
    primitive_count = len(primitives(element_id))
    desc = _sentence(root)
    return mark_safe(
        f'<svg viewBox="0 0 {width} {height:.0f}" width="{width}" height="{height:.0f}" role="img" '
        f'aria-labelledby="comp-title comp-desc" style="max-width: none; height: auto">'
        f'<title id="comp-title">How {escape(root.name)} is built from {primitive_count} primitive{"s" if primitive_count != 1 else ""}</title>'
        f'<desc id="comp-desc">{escape(desc)}</desc>'
        f'<g style="fill: none; stroke: var(--orca-text-muted); stroke-width: 1.5">{"".join(lines)}</g>'
        f'{"".join(boxes)}</svg>'
    )


def _level_line(node: Node) -> str:
    line = registry.LEVEL_TITLES[node.level].lower()
    if line.endswith("s"):
        line = line[:-1]
    return line + (" · shown above" if node.shown_above else "")


def mermaid(element_id: str) -> str:
    """The composition as a Mermaid graph (left to right), for the Markdown docs. Shared parts are drawn once."""
    el = registry.get(element_id)
    if not el.uses:
        return ""
    ids: dict[str, str] = {}
    lines = ["graph LR"]
    edges: list[tuple[str, str]] = []
    seen: set[str] = set()

    def ident(eid: str) -> str:
        return ids.setdefault(eid, f"n{len(ids)}")

    limit = 1 if el.level == "template" else 99  # a page template lists its components; theirs go further

    def visit(eid: str, depth: int) -> None:
        if eid in seen or depth >= limit:
            return
        seen.add(eid)
        for u in registry.get(eid).uses:
            if registry.get(u):
                edges.append((eid, u))
                visit(u, depth + 1)

    visit(element_id, 0)
    for a, b in edges:
        ident(a), ident(b)
    # Shape tells the level apart, with no colour: primitive (rounded), simple (box), complex (double box), page template (hexagon).
    shapes = {"primitive": ("(", ")"), "simple": ("[", "]"), "complex": ("[[", "]]"), "template": ("{{", "}}")}
    for eid, node in ids.items():
        e = registry.get(eid)
        left, right = shapes[e.level]
        lines.append(f'  {node}{left}"{e.name.replace(chr(34), "")}<br/>{_short(e.level)}"{right}')
    for a, b in edges:
        lines.append(f"  {ids[a]} --> {ids[b]}")
    return "\n".join(lines)


def _short(level: str) -> str:
    return registry.LEVEL_TITLES[level].lower().rstrip("s")
