"""Composition diagrams: how an element is built, down to primitives, drawn as a UML 2 class diagram.

Every element lists the elements it is built from (``Element.uses``). This module follows those lists to the
primitives and draws the result in UML 2 notation:

- the diagram sits in a frame whose label reads ``class Composition of <element>``;
- every element is a class, with its level as a stereotype («primitive», «simple component», «complex component»,
  «page template») above its name;
- "built from" is a composition: a solid line with a filled diamond on the whole, and the part's multiplicity at the part
  end: ``1`` (always there once), ``0..1`` (optional), ``1..*`` (one or more) or ``0..*`` (any number). Multiplicities
  are read from the element's examples (see ``anatomy.multiplicity``), so the diagram says what the example shows.

A class is drawn once. A part used by several wholes has one composition line from each of them; an instance still belongs
to one whole, which is what composition means. Lines are orthogonal and routed around the classes in between.
Page templates show their components only; each component's own diagram goes the rest of the way.
The same data is available as a Mermaid class diagram for the Markdown docs, and as a paragraph in words.
"""

from __future__ import annotations

from django.urls import reverse
from django.utils.html import escape
from django.utils.safestring import mark_safe

from . import anatomy
from .catalogue import levels, registry

NODE_H = 40  # a class: two lines of text, a stereotype and a name
SLOT = 16  # vertical room for one composition line on the side of a class
DIAMOND_W, DIAMOND_H = 14, 9
GAP_Y = 12
MIN_GAP = 64
STEP = 6  # distance between two parallel connector channels
LABEL_ROOM = 38  # room left of a part for its multiplicity: no connector channel runs there
CHAR = 7.2  # approximate width of one character of the text, in px
PAD = 12
DIRECT_LIMIT = 12  # parts named one by one in the paragraph; more are counted
FRAME_TOP = 34

STEREOTYPE = {"primitive": "primitive", "simple": "simple component", "complex": "complex component", "template": "page template"}
FILL = {"primitive": "var(--orca-bg-panel)", "simple": "var(--orca-bg-stat)", "complex": "var(--orca-bg-alt)", "template": "var(--orca-bg-alt)"}


# ---------------------------------------------------------------- the data

def _graph(element_id: str) -> tuple[list[str], list[tuple[str, str]]]:
    """The elements of a composition in the order they are met, and its compositions (whole, part).

    A page template stops at its components: their own diagrams go the rest of the way.
    """
    limit = 1 if registry.get(element_id).level == "template" else 99
    order: list[str] = []
    edges: list[tuple[str, str]] = []
    seen: set[str] = set()

    def visit(eid: str, depth: int) -> None:
        if eid in seen:
            return
        seen.add(eid)
        order.append(eid)
        if depth >= limit:
            return
        for part in registry.get(eid).uses:
            if registry.get(part) and (eid, part) not in edges:
                edges.append((eid, part))
                visit(part, depth + 1)

    visit(element_id, 0)
    return order, edges


def _depths(order: list[str], edges: list[tuple[str, str]]) -> dict[str, int]:
    """Column of every element: the longest chain of compositions from the root, so every line runs left to right."""
    wholes: dict[str, list[str]] = {}
    for whole, part in edges:
        wholes.setdefault(part, []).append(whole)
    memo: dict[str, int] = {order[0]: 0}

    def depth(eid: str) -> int:
        if eid not in memo:
            memo[eid] = 1 + max(depth(w) for w in wholes[eid])
        return memo[eid]

    return {eid: depth(eid) for eid in order}


def parts(element_id: str) -> list[registry.Element]:
    """Every distinct element below this one, however deep, in the order they are met."""
    seen: dict[str, registry.Element] = {}

    def visit(eid: str) -> None:
        for part in registry.get(eid).uses:
            if registry.get(part) and part not in seen:
                seen[part] = registry.get(part)
                visit(part)

    visit(element_id)
    return list(seen.values())


def primitives(element_id: str) -> list[registry.Element]:
    """The distinct primitives an element is made of, however deep they sit."""
    return [e for e in parts(element_id) if e.level == "primitive"]


# ---------------------------------------------------------------- the paragraph

def _join(names: list[str], limit: int = 6) -> str:
    if len(names) > limit:
        names = names[: limit - 1] + [f"{len(names) - limit + 1} more"]
    return names[0] if len(names) == 1 else ", ".join(names[:-1]) + " and " + names[-1]


def _sentence(text: str) -> str:
    text = text.strip()
    return text if text.endswith((".", "!", "?")) else text + "."


def explain(element_id: str) -> str:
    """The composition in words: what it is made of, what is shared and why it sits at its level."""
    el = registry.get(element_id)
    order, edges = _graph(element_id)
    direct = [registry.get(u) for u in el.uses if registry.get(u)]
    if not direct:
        return ""
    kind = {"simple": "a simple component", "complex": "a complex component", "template": "a page template"}.get(el.level, "an element")
    levels_of_parts = {p.level for p in direct}
    noun = {"primitive": "primitive", "simple": "simple component", "complex": "complex component"}.get(next(iter(levels_of_parts))) if len(levels_of_parts) == 1 else "part"
    noun = "component" if el.level == "template" else noun
    plural = noun + ("s" if len(direct) != 1 else "")
    out = [_sentence(el.summary),
           f"{el.name} is {kind} composed of {len(direct)} {plural}: {_join([p.name for p in direct], DIRECT_LIMIT)}."]

    counted = {"0..1": [], "1..*": [], "0..*": []}
    for p in direct:
        counted.get(anatomy.multiplicity(element_id, p.id), []).append(p.name)
    said = []
    if counted["0..1"]:
        said.append(f"{_join(counted['0..1'], 4)} {'is' if len(counted['0..1']) == 1 else 'are'} optional (0..1)")
    if counted["1..*"]:
        said.append(f"{_join(counted['1..*'], 4)} {'comes' if len(counted['1..*']) == 1 else 'come'} one or more times (1..*)")
    if counted["0..*"]:
        said.append(f"{_join(counted['0..*'], 4)} can appear any number of times, or not at all (0..*)")
    if said:
        text = "; ".join(said)
        if sum(map(len, counted.values())) < len(direct):
            text += "; every other part is there exactly once (1)"
        out.append(text[0].upper() + text[1:] + ".")

    nested = [p for p in direct if p.uses and el.level != "template"]
    for p in nested[:3]:
        inner = [registry.get(u).name for u in p.uses if registry.get(u)]
        out.append(f"{p.name} is itself composed of {_join(inner)}.")
    if len(nested) > 3:
        out.append(f"{_join([p.name for p in nested[3:]])} {'adds its' if len(nested) == 4 else 'add their'} own parts, shown in the diagram.")

    incoming: dict[str, int] = {}
    for _, part in edges:
        incoming[part] = incoming.get(part, 0) + 1
    shared = [registry.get(e).name for e in order if incoming.get(e, 0) > 1]
    if shared:
        out.append(f"{_join(shared, 4)} {'is' if len(shared) == 1 else 'are'} used by more than one part, so "
                   f"{'it is' if len(shared) == 1 else 'each is'} drawn once, with a composition from each part that owns {'it' if len(shared) == 1 else 'one'}.")

    if el.level == "simple":
        out.append("It is simple because HTML and CSS are enough to do its job.")
    elif el.level == "complex":
        need = levels.needs(el)
        reasons = []
        if need["js"]:
            reasons.append("orca.js (" + _join([h for h in need["js"]], 2) + ")")
        if need["tags"]:
            reasons.append("the " + _join(need["tags"], 2) + (" template tag" if len(need["tags"]) == 1 else " template tags") + " to draw it from your data")
        if need["server"]:
            reasons.append("server code")
        inner_complex = [p.name for p in parts(element_id) if p.level == "complex"]
        if inner_complex:
            reasons.append("the complex " + ("component " if len(inner_complex) == 1 else "components ") + _join(inner_complex, 3))
        if reasons:
            out.append(f"It is complex rather than simple because it needs {_join(reasons, 4)}.")
    if el.level == "template":
        out.append("Select a component to open its own composition.")
    else:
        count = len(primitives(element_id))
        if any(p.level != "primitive" for p in direct):
            out.append(f"Altogether it comes down to {count} distinct primitive{'s' if count != 1 else ''}.")
    return " ".join(out)


# ---------------------------------------------------------------- the diagram

def _label(name: str, limit: int = 30) -> str:
    return name if len(name) <= limit else name[: limit - 1].rstrip() + "…"


def svg(element_id: str):
    """The composition of an element as an inline SVG class diagram, or "" when it has no parts."""
    order, edges = _graph(element_id)
    if not edges:
        return ""
    depth = _depths(order, edges)
    last_col = max(depth.values())

    # Nodes: the classes, plus an invisible stop in every column a long composition passes through.
    nodes: dict[str, dict] = {eid: {"key": eid, "dummy": False, "col": depth[eid], "order": i, "out": [], "inn": []}
                              for i, eid in enumerate(order)}
    steps: list[tuple[str, str]] = []
    chains: list[list[str]] = []
    for whole, part in edges:
        chain = [whole]
        for col in range(depth[whole] + 1, depth[part]):
            key = f"~{whole}>{part}@{col}"
            nodes[key] = {"key": key, "dummy": True, "col": col, "order": nodes[part]["order"], "out": [], "inn": []}
            chain.append(key)
        chain.append(part)
        chains.append(chain)
        for a, b in zip(chain, chain[1:]):
            nodes[a]["out"].append(b)
            nodes[b]["inn"].append(a)
            steps.append((a, b))

    for n in nodes.values():
        if n["dummy"]:
            n["h"], n["w"] = 10, 0
        else:
            el = registry.get(n["key"])
            n["h"] = max(NODE_H, max(len(n["out"]), len(n["inn"])) * SLOT + 12)
            n["w"] = max(len(_label(el.name)), len(f"«{STEREOTYPE[el.level]}»") * 0.9) * CHAR + 32

    cols: dict[int, list[dict]] = {c: [] for c in range(last_col + 1)}
    for n in nodes.values():
        cols[n["col"]].append(n)
    col_w = {c: max([n["w"] for n in ns] + [48]) for c, ns in cols.items()}

    # Vertical placement: each column keeps its order and its classes sit as near as possible to the classes they are
    # joined to (least squares, solved by pooling adjacent violators), first from the wholes, then from the parts.
    for n in nodes.values():
        n["y"] = 0.0
    wholes_of = {k: n["inn"] for k, n in nodes.items()}
    parts_of = {k: n["out"] for k, n in nodes.items()}

    def place(column: list[dict], neighbours: dict[str, list[str]]) -> None:
        wants = [sum(nodes[k]["y"] for k in neighbours[n["key"]]) / len(neighbours[n["key"]]) if neighbours[n["key"]] else n["y"] for n in column]
        cum = [0.0]
        for prev, n in zip(column, column[1:]):
            cum.append(cum[-1] + (prev["h"] + n["h"]) / 2 + GAP_Y)
        blocks: list[list[float]] = []  # [sum, count] of runs that must share one offset
        for want, offset in zip(wants, cum):
            blocks.append([want - offset, 1])
            while len(blocks) > 1 and blocks[-2][0] / blocks[-2][1] > blocks[-1][0] / blocks[-1][1]:
                total, count = blocks.pop()
                blocks[-1][0] += total
                blocks[-1][1] += count
        i = 0
        for total, count in blocks:
            for _ in range(count):
                column[i]["y"] = total / count + cum[i]
                i += 1

    for c in range(1, last_col + 1):
        cols[c].sort(key=lambda n: n["order"])
        place(cols[c], wholes_of)
    for _ in range(3):
        for c in range(last_col - 1, -1, -1):
            place(cols[c], parts_of)
        for c in range(1, last_col + 1):
            place(cols[c], wholes_of)
    top = min(n["y"] - n["h"] / 2 for n in nodes.values())
    for n in nodes.values():
        n["y"] += FRAME_TOP + PAD - top

    # Horizontal layout: a gap after each column wide enough for its connector channels.
    gap = {}
    for c in range(last_col):
        crossing = sum(1 for a, _ in steps if nodes[a]["col"] == c)
        gap[c] = max(MIN_GAP, LABEL_ROOM + DIAMOND_W + 16 + STEP * crossing)
    left, x = {}, PAD
    for c in range(last_col + 1):
        left[c] = x
        x += col_w[c] + gap.get(c, 0)
    width = x - gap.get(last_col, 0) + PAD

    def right(c: int) -> float:
        return left[c] + col_w[c]

    # Where each composition leaves its whole and enters its part: spread along the side of the class.
    leave: dict[tuple[str, str], float] = {}
    enter: dict[tuple[str, str], float] = {}
    for key, n in nodes.items():
        outs = sorted(n["out"], key=lambda t: nodes[t]["y"])
        for i, t in enumerate(outs):
            leave[(key, t)] = n["y"] if n["dummy"] else n["y"] + (i - (len(outs) - 1) / 2) * SLOT
        ins = sorted(n["inn"], key=lambda s: nodes[s]["y"])
        for i, s in enumerate(ins):
            enter[(s, key)] = n["y"] if n["dummy"] else n["y"] + (i - (len(ins) - 1) / 2) * SLOT

    # Connector channels: no two lines share a vertical run, and lines of one class do not cross.
    channel: dict[tuple[str, str], float] = {}
    for c in range(last_col):
        in_gap = [s for s in steps if nodes[s[0]]["col"] == c]
        x_max = right(c) + gap[c] - LABEL_ROOM
        x_min = right(c) + DIAMOND_W + 8
        total = 0
        groups: dict[str, list[tuple[str, str]]] = {}
        for s in sorted(in_gap, key=lambda s: (nodes[s[0]]["y"], nodes[s[1]]["y"])):
            groups.setdefault(s[0], []).append(s)
        for g in groups.values():
            total += max(sum(1 for s in g if enter[s] >= leave[s]), sum(1 for s in g if enter[s] < leave[s]))
        step = min(STEP, (x_max - x_min) / max(total, 1))
        used = 0
        for whole, g in groups.items():
            down = [s for s in g if enter[s] >= leave[s]]
            up = [s for s in g if enter[s] < leave[s]]
            for k, s in enumerate(down):  # the topmost line turns farthest from the class
                channel[s] = x_max - (used + k) * step
            for k, s in enumerate(reversed(up)):  # the bottommost line turns farthest
                channel[s] = x_max - (used + k) * step
            used += max(len(down), len(up))

    # Draw.
    parts_svg: list[str] = []
    lines, diamonds, mult = [], [], []
    for chain in chains:
        pts = []
        for a, b in zip(chain, chain[1:]):
            na, nb = nodes[a], nodes[b]
            ya, yb = leave[(a, b)], enter[(a, b)]
            start = right(na["col"]) + (DIAMOND_W if not na["dummy"] else 0)
            if not pts:
                pts.append((start, ya))
            elif nodes[a]["dummy"]:
                pts.append((right(na["col"]), ya))
            cx = channel[(a, b)]
            pts += [(cx, ya), (cx, yb), (left[nb["col"]], yb)]
            if not nb["dummy"]:
                mult.append((left[nb["col"]] - 5, yb - 4, anatomy.multiplicity(chain[0], chain[-1])))
        whole = nodes[chain[0]]
        diamonds.append((right(whole["col"]), leave[(chain[0], chain[1])]))
        path = [pts[0]]
        for p in pts[1:]:
            if p != path[-1]:
                path.append(p)
        lines.append('<polyline points="' + " ".join(f"{px:.1f},{py:.1f}" for px, py in path) + '"/>')

    for n in nodes.values():
        if n["dummy"]:
            continue
        el = registry.get(n["key"])
        x0, w, h = left[n["col"]], col_w[n["col"]], n["h"]
        y0 = n["y"] - h / 2
        is_root = n["key"] == element_id
        box = (f'<rect x="{x0:.1f}" y="{y0:.1f}" width="{w:.1f}" height="{h:.1f}" '
               f'style="fill: {FILL[el.level]}; stroke: var(--orca-border-strong); stroke-width: {3 if is_root else 1.5}"/>'
               f'<text x="{x0 + w / 2:.1f}" y="{n["y"] - 3:.1f}" text-anchor="middle" style="font: var(--orca-type-detail); fill: var(--orca-text-muted)">«{STEREOTYPE[el.level]}»</text>'
               f'<text x="{x0 + w / 2:.1f}" y="{n["y"] + 13:.1f}" text-anchor="middle" style="font: var(--orca-type-body-strong); fill: var(--orca-text)">{escape(_label(el.name))}</text>')
        if is_root:
            parts_svg.append(f"<g>{box}</g>")
        else:
            parts_svg.append(f'<a href="{reverse("orca:element", args=[el.id])}" aria-label="{escape(el.name)}, {STEREOTYPE[el.level]}"><title>{escape(el.summary)}</title>{box}</a>')

    height = max(n["y"] + n["h"] / 2 for n in nodes.values()) + PAD + 4
    root_el = registry.get(element_id)
    frame_label = f"class Composition of {_label(root_el.name, 40)}"
    label_w = len(frame_label) * CHAR + 28
    diamond_svg = "".join(
        f'<polygon points="{dx:.1f},{dy:.1f} {dx + DIAMOND_W / 2:.1f},{dy - DIAMOND_H / 2:.1f} {dx + DIAMOND_W:.1f},{dy:.1f} {dx + DIAMOND_W / 2:.1f},{dy + DIAMOND_H / 2:.1f}"/>'
        for dx, dy in diamonds)
    mult_svg = "".join(f'<text x="{mx:.1f}" y="{my:.1f}" text-anchor="end">{m}</text>' for mx, my, m in mult)
    primitive_count = len(primitives(element_id))
    return mark_safe(
        f'<svg viewBox="0 0 {max(width, label_w + 8):.0f} {height:.0f}" width="{max(width, label_w + 8):.0f}" height="{height:.0f}" role="img" '
        f'aria-labelledby="comp-title comp-desc" style="max-width: none; height: auto">'
        f'<title id="comp-title">UML class diagram: composition of {escape(root_el.name)}</title>'
        f'<desc id="comp-desc">{escape(explain(element_id))}</desc>'
        f'<rect x="0.75" y="0.75" width="{max(width, label_w + 8) - 1.5:.1f}" height="{height - 1.5:.1f}" style="fill: none; stroke: var(--orca-text-muted); stroke-width: 1.5"/>'
        f'<polygon points="0.75,0.75 {label_w:.1f},0.75 {label_w:.1f},14 {label_w - 12:.1f},26 0.75,26" style="fill: var(--orca-bg-panel); stroke: var(--orca-text-muted); stroke-width: 1.5"/>'
        f'<text x="12" y="19" style="font: var(--orca-type-body-strong); fill: var(--orca-text)">{escape(frame_label)}</text>'
        f'<g style="fill: none; stroke: var(--orca-text); stroke-width: 1.5">{"".join(lines)}</g>'
        f'<g style="fill: var(--orca-text); stroke: var(--orca-text); stroke-width: 1.5">{diamond_svg}</g>'
        f'<g style="font: var(--orca-type-detail); fill: var(--orca-text); stroke: none">{mult_svg}</g>'
        f'{"".join(parts_svg)}</svg>'
    )


# ---------------------------------------------------------------- the Markdown docs

def mermaid(element_id: str) -> str:
    """The composition as a Mermaid class diagram, for the Markdown docs. Compositions are ``*--`` with the part's multiplicity."""
    order, edges = _graph(element_id)
    if not edges:
        return ""
    ids = {eid: f"n{i}" for i, eid in enumerate(order)}
    lines = ["classDiagram", "  direction LR"]
    for eid, node in ids.items():
        e = registry.get(eid)
        lines.append(f'  class {node}["{e.name.replace(chr(34), "")}"] {{')
        lines.append(f"    <<{STEREOTYPE[e.level]}>>")
        lines.append("  }")
    for whole, part in edges:
        lines.append(f'  {ids[whole]} *-- "{anatomy.multiplicity(whole, part)}" {ids[part]}')
    return "\n".join(lines)
