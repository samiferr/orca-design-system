"""The anatomy of an element as its example shows it: which ORCA elements its rendered markup contains, and how many.

The composition diagrams (``orca.composition``) draw ``Element.uses``. This module reads the other side, the markup:
it renders an element's examples, finds every instance of the element in them, and names the ORCA elements inside
each instance by their classes. That gives

- the multiplicity of every composition (``1``, ``0..1``, ``1..*`` or ``0..*``), counted over the instances, and
- the check that a diagram and its example agree: every part in the diagram appears in the example, and the example
  holds no ORCA element that the diagram leaves out.

A class belongs to the element that defines it: when several elements list a class, an element that contains another
one of them only reuses it. A page template's example is its live preview (the layout with its blocks filled), rendered
in its preview state and once more for each other state the page has, such as a flash message or a delete that is
blocked. An email is styled inline and carries no class, so its diagram is the one this module cannot check.

Rendering needs Django: outside a project (``python -m orca build``) a minimal configuration is set up on first use.
"""

from __future__ import annotations

import re
from functools import lru_cache
from html.parser import HTMLParser

from .catalogue import registry

UTILITIES = {"orca-row", "orca-row--16", "orca-stack"}  # spacing utilities: layout, not elements
# The frame an email preview is drawn in. An email is styled inline (mail clients drop style sheets), so its parts
# carry no class: its anatomy cannot be read from markup, and its diagram is not checked against it.
INLINE_STYLED = {"orca-email-preview"}
_VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}
_SELECTOR = re.compile(r"\.(orca-[a-z0-9_-]+)(?:\[([a-z-]+)(?:=([a-z-]+))?\])?$")


class Node:
    __slots__ = ("tag", "attrs", "parent", "kids", "classes")

    def __init__(self, tag: str, attrs: list, parent: "Node | None"):
        self.tag, self.attrs, self.parent, self.kids = tag, dict(attrs), parent, []
        self.classes = set((self.attrs.get("class") or "").split())

    def walk(self):
        yield self
        for kid in self.kids:
            yield from kid.walk()


class _Parser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.root = self.cur = Node("#document", [], None)

    def handle_starttag(self, tag, attrs):
        node = Node(tag, attrs, self.cur)
        self.cur.kids.append(node)
        if tag not in _VOID:
            self.cur = node

    def handle_startendtag(self, tag, attrs):
        self.cur.kids.append(Node(tag, attrs, self.cur))

    def handle_endtag(self, tag):
        node = self.cur
        while node.parent is not None and node.tag != tag:
            node = node.parent
        if node.parent is not None:
            self.cur = node.parent


def parse(html: str) -> Node:
    parser = _Parser()
    parser.feed(html)
    parser.close()
    return parser.root


# ---------------------------------------------------------------- classes and their elements

def selectors(el: registry.Element) -> list[tuple[str, str | None, str | None]]:
    """An element's classes as (class, attribute, value): `.orca-input[type=date]` needs the attribute too."""
    out = []
    for c in el.classes:
        m = _SELECTOR.match(c.strip())
        if m and m.group(1) not in UTILITIES:
            out.append(m.groups())
    return out


def matches(node: Node, sel: tuple[str, str | None, str | None]) -> bool:
    cls, attr, value = sel
    if cls not in node.classes:
        return False
    if attr is None:
        return True
    return attr in node.attrs and (value is None or node.attrs[attr] == value)


@lru_cache(maxsize=None)
def closure(element_id: str) -> frozenset[str]:
    """Every element below this one, however deep."""
    seen: set[str] = set()
    stack = list(registry.get(element_id).uses)
    while stack:
        eid = stack.pop()
        if eid not in seen and registry.get(eid):
            seen.add(eid)
            stack.extend(registry.get(eid).uses)
    return frozenset(seen)


@lru_cache(maxsize=None)
def _owners() -> dict[str, list[tuple[str, tuple]]]:
    by_class: dict[str, list[tuple[str, tuple]]] = {}
    for el in registry.all_elements():
        for sel in selectors(el):
            by_class.setdefault(sel[0], []).append((el.id, sel))
    return by_class


def shows_by_class(node: Node) -> list[tuple[str, set[str]]]:
    """The elements a node shows, per class: the elements that define the class (any of them will do)."""
    groups = []
    for cls in sorted(node.classes):
        owners = {eid for eid, sel in _owners().get(cls, []) if matches(node, sel)}
        defining = {a for a in owners if not any(b in closure(a) for b in owners if b != a)}
        if defining:
            groups.append((cls, defining))
    return groups


def _block(cls: str) -> str:
    return re.split("__|--", cls)[0]


def defines(el: registry.Element) -> list[tuple]:
    """The selectors this element defines rather than reuses from one of its parts."""
    own = []
    for sel in selectors(el):
        owners = {eid for eid, _ in _owners().get(sel[0], [])}
        if not (owners & closure(el.id)):
            own.append(sel)
    return own


def root(el: registry.Element) -> list[tuple]:
    """The selectors that mark the root of an instance of the element.

    In order: the class named after the element (`.orca-input-group`, `.orca-card__footer` for a card footer), even
    when a part lists it too; its own element class named after it (`.orca-legend__item` for a legend item); its own
    block class; its own modifiers when it is
    only a variant (a status chip is `.orca-chip--done`); the block of its own element classes (a dialog's
    `.orca-dialog__header` makes `.orca-dialog` its root); and last the first class it lists.
    """
    listed, own = selectors(el), defines(el)
    name, last = f"orca-{el.id}", el.id.split("-")[-1]
    exact = [s for s in listed if s[0] == name or s[0].replace("__", "-") == name]
    if exact:
        return exact
    named = [s for s in own if "__" in s[0] and s[0].split("__")[1].split("--")[0] == last]
    if named:
        return named
    blocks = [s for s in own if "__" not in s[0] and "--" not in s[0]]
    if blocks:
        return [s for s in blocks if s[0] == blocks[0][0]]
    if own and all("--" in s[0] and "__" not in s[0] for s in own):
        return own
    names = {s[0] for s in listed}
    derived = [b for b in dict.fromkeys((_block(s[0]), None, None) for s in own) if b[0] in names]
    if derived:
        return derived
    return [s for s in listed if s[0] == listed[0][0]] if listed else []


@lru_cache(maxsize=None)
def _signature(element_id: str):
    """What marks a node as this element: any class it lists. When its root is a part's root (a priority chip is a
    chip) or another element's root (a toggle field and a form field), only a node that also holds one of its own
    classes or the parts that tell it apart."""
    el = registry.get(element_id)
    listed = selectors(el)
    roots = {s[0] for s in root(el)}
    lenders = {p for p in el.uses if registry.get(p) and roots & {s[0] for s in root(registry.get(p))}}
    # Rivals: unrelated elements with the same root (a toggle field and a form field are both an `.orca-field`).
    mine_defined = roots & {s[0] for s in defines(el)} if el.uses else set()
    rivals = {eid for r in mine_defined for eid, _ in _owners().get(r, [])
              if eid != element_id and eid not in closure(element_id) and element_id not in closure(eid)
              and registry.get(eid).uses
              and r in {s[0] for s in root(registry.get(eid))} and r in {s[0] for s in defines(registry.get(eid))}}
    if not lenders and not rivals:
        # Its own classes and its root: a class it borrows from a part marks the part, not this element.
        mine = list(dict.fromkeys(defines(el) + root(el)))
        return tuple(mine or listed), None
    shared = {s[0] for r in rivals for s in selectors(registry.get(r))}
    rival_parts = {p for r in rivals for p in registry.get(r).uses}
    own = tuple(s for s in defines(el) if s[0] not in shared)
    marks = tuple(p for p in el.uses if registry.get(p) and p not in lenders and selectors(registry.get(p)))
    distinct = tuple(p for p in marks if p not in rival_parts) or marks
    return tuple(listed), (own, distinct, _beside(element_id, listed, distinct))


def _beside(element_id: str, listed, marks) -> frozenset[str]:
    """The parts that the element's own examples put beside its root rather than inside it (a section heading is a
    section title and the paragraph after it; a filter drawer's button sits in the page actions)."""
    out = set()
    insts = instances(element_id)
    for p in marks:
        if any(any(shows(p, n) for n in inst.walk()) for inst in insts):
            continue  # inside at least one instance
        if any(shows(p, n) for doc in documents(element_id) for n in doc.walk()):
            out.add(p)
    return frozenset(out)


def shows(element_id: str, node: Node) -> bool:
    """Whether the node is (part of) an instance of the element."""
    sels, variant = _signature(element_id)
    if not any(matches(node, s) for s in sels):
        return False
    if variant is None:
        return True
    own, marks, beside = variant
    if not (own or marks):
        return True  # another name for the part: nothing tells them apart
    wrap = node  # widened, as an instance is, to an enclosing direct part (a video in its aspect-ratio frame)
    roots_of_parts = [r for p in registry.get(element_id).uses if registry.get(p) for r in root(registry.get(p))]
    while wrap.parent is not None and any(matches(wrap.parent, r) for r in roots_of_parts):
        wrap = wrap.parent
    inside = list(wrap.walk())
    if any(matches(n, s) for n in inside for s in own):
        return True
    top = node
    while top.parent is not None:
        top = top.parent
    page = list(top.walk()) if beside else []

    def found(p: str) -> bool:
        return any(shows(p, n) for n in (page if p in beside else inside))

    # Otherwise the parts every instance has (a date picker is a field with a date input), or any one of them.
    needed = [p for p in marks if not multiplicity(element_id, p).startswith("0")]
    if needed:
        return all(found(p) for p in needed)
    return any(found(p) for p in marks)


def present(el: registry.Element, nodes) -> bool:
    return any(shows(el.id, n) for n in nodes)


# ---------------------------------------------------------------- examples

def _render_template(el: registry.Element) -> list[str]:
    """The template's live preview (its layout with the blocks filled), in its preview state and each other state it has."""
    from django.template.loader import render_to_string
    from django.test import RequestFactory

    from .previews import context, variants

    try:
        contexts = [context(el.id), *variants(el.id)]
    except KeyError:
        contexts = [{}]
    name = el.preview_template() or el.template
    return [render_to_string(name, ctx, request=RequestFactory().get("/")) for ctx in contexts]


def _django() -> None:
    """Configure Django with ORCA's templates when no project has (the command line has none)."""
    from django.conf import settings

    if settings.configured:
        return
    import django

    settings.configure(
        INSTALLED_APPS=["django.contrib.staticfiles", "django.contrib.humanize", "orca"],
        TEMPLATES=[{"BACKEND": "django.template.backends.django.DjangoTemplates", "APP_DIRS": True,
                    "OPTIONS": {"context_processors": ["django.template.context_processors.request"]}}],
        ROOT_URLCONF="orca.urls", STATIC_URL="/static/", USE_TZ=True, TIME_ZONE="Europe/Paris",
        ALLOWED_HOSTS=["*"], ORCA={"DOCS_ENABLED": True},
    )
    django.setup()


@lru_cache(maxsize=None)
def documents(element_id: str) -> tuple[Node, ...]:
    """The element's rendered examples, parsed: one per example, or its layout file for a page template."""
    _django()
    el = registry.get(element_id)
    if el.level == "template":
        return tuple(parse(html) for html in _render_template(el)) if el.template else ()
    from .views import render_snippet

    return tuple(parse(render_snippet(html)) for _, html in el.examples)


@lru_cache(maxsize=None)
def instances(element_id: str) -> tuple[Node, ...]:
    """Every instance of the element in its examples: the outermost nodes with its root class (see ``root``), widened
    to a wrapper with another class it lists when that wrapper holds this one instance. An element with no class at all
    (it only arranges its parts) is the whole example, and so is a page template's layout.
    """
    el = registry.get(element_id)
    docs = documents(element_id)
    primary = root(el) if el.level != "template" else []
    # Wrappers: any other class it lists, and the root of a direct part that wraps it (a user chip and its menu sit in
    # the popover's `.orca-anchor`).
    others = [s for s in selectors(el) if s not in primary]
    others += [s for part in el.uses if registry.get(part) for s in selectors(registry.get(part)) if s not in primary]
    part_roots = [s for part in el.uses if registry.get(part) for s in root(registry.get(part)) if s not in primary]
    own = defines(el) if el.level != "template" else []
    found: list[Node] = []
    for doc in docs:
        tops: list[Node] = []
        if primary:
            for node in doc.walk():
                if any(matches(node, s) for s in primary) and not _inside(node, primary):
                    node = _wrapper(node, primary, others, part_roots)
                    if node not in tops:
                        tops.append(node)
        tops = [t for t in tops if not any(_within(t, o) for o in tops if o is not t)]
        # No root: the example is one instance if it shows a class of the element's own (a selection bar alone), and
        # none if it is only a usage snippet.
        bare = not primary or any(matches(n, s) for n in doc.walk() for s in own)
        found.extend(tops or ([doc] if bare else []))
    return tuple(found)


def _wrapper(node: Node, primary, others, part_roots) -> Node:
    """How far an instance reaches: up through wrappers with another class it lists (or a part lists) that hold this
    one instance, and always up to an enclosing direct part (a part lies inside its whole: an accuracy table's cells
    sit in the table)."""
    best, up = node, node.parent
    while up is not None:
        if any(matches(up, s) for s in part_roots):
            best = up
        elif any(matches(up, s) for s in others):
            if sum(1 for n in up.walk() if any(matches(n, s) for s in primary) and not _inside_within(n, primary, up)) == 1:
                best = up
            else:
                break
        up = up.parent
    return best


def _inside(node: Node, sels) -> bool:
    node = node.parent
    while node is not None:
        if any(matches(node, s) for s in sels):
            return True
        node = node.parent
    return False


def _within(node: Node, other: Node) -> bool:
    node = node.parent
    while node is not None:
        if node is other:
            return True
        node = node.parent
    return False


def _count(part: registry.Element, instance: Node) -> int:
    """Instances of a part in one instance of its whole (outermost ones: a part nested in itself counts once)."""
    hits = [n for n in instance.walk() if shows(part.id, n)]
    return sum(1 for n in hits if not any(h is not n and _within(n, h) for h in hits))


def _inside_within(node: Node, sels, top: Node) -> bool:
    while node is not top:
        node = node.parent
        if any(matches(node, s) for s in sels) and node is not top:
            return True
    return False


# ---------------------------------------------------------------- what the diagrams use

@lru_cache(maxsize=None)
def multiplicity(whole_id: str, part_id: str) -> str:
    """UML multiplicity of a part in its whole, from the whole's examples: 1, 0..1, 1..* or 0..*.

    A part with no class of its own cannot be counted in markup: it is 1. A page template holds a part once, in every
    state of the page (1) or only in some (0..1).
    """
    whole, part = registry.get(whole_id), registry.get(part_id)
    if not selectors(part):
        return "1"
    if whole.level == "template":  # each state of the page shows the part, or only some do
        shown = [any(shows(part_id, n) for n in doc.walk()) for doc in documents(whole_id)]
        return "1" if all(shown) or not any(shown) else "0..1"
    counts = [_count(part, inst) for inst in instances(whole_id)]
    if not counts:
        return "1"
    if max(counts) == 0:  # the examples put the part beside the root, not in it (a section title and its paragraph)
        counts = [_count(part, doc) for doc in documents(whole_id)
                  if any(inst is doc or _within(inst, doc) for inst in instances(whole_id))]
    low, high = min(counts), max(counts)
    if high <= 1:
        return "0..1" if low == 0 else "1"
    return "0..*" if low == 0 else "1..*"


def required(element_id: str) -> list[str]:
    """Elements every instance of this one contains: reached from it through compositions that are never optional."""
    out: list[str] = []
    stack = [element_id]
    while stack:
        whole = stack.pop()
        for part in registry.get(whole).uses:
            if part not in out and registry.get(part) and not multiplicity(whole, part).startswith("0"):
                out.append(part)
                stack.append(part)
    return out


def disagreements(element_id: str) -> dict[str, list[str]]:
    """Where an element's example and its composition diagram differ.

    - ``missing``: parts in the diagram that the example does not show (direct parts, and for components every
      element their mandatory compositions reach);
    - ``extra``: ORCA elements inside the example's instances that the diagram does not show.
    """
    el = registry.get(element_id)
    insts = instances(element_id)
    if not el.uses or not insts:
        return {"missing": [], "extra": []}
    nodes = [n for doc in documents(element_id) for n in doc.walk()]  # shown anywhere in the example
    if not any(c.startswith("orca-") for n in nodes for c in n.classes - INLINE_STYLED):
        return {"missing": [], "extra": []}  # an email: inline styles, no classes to read its parts by
    wanted = list(el.uses) if el.level == "template" else list(dict.fromkeys(list(el.uses) + required(element_id)))
    missing = [p for p in wanted if registry.get(p) and selectors(registry.get(p)) and not present(registry.get(p), nodes)]
    allowed = closure(element_id) | {element_id}
    own_blocks = {_block(sel[0]) for sel in selectors(el)}
    # An element or modifier class of a block that the diagram already has is that block's own anatomy.
    part_blocks = {_block(sel[0]) for eid in allowed for sel in selectors(registry.get(eid))}
    extra: dict[str, None] = {}
    for inst in insts:
        for node in _structure(el, inst, own_blocks):
            for cls, group in shows_by_class(node):
                if group & allowed or _block(cls) in own_blocks or (_block(cls) != cls and _block(cls) in part_blocks):
                    continue
                extra["/".join(sorted(group))] = None
    return {"missing": missing, "extra": list(extra)}


CONTENT = ("__body", "__main")  # regions whose children are the user's content, not the element's structure
CONTENT_CLASSES = {"orca-tabs__panel"}  # a tab panel holds whatever the tab shows


def _structure(el: registry.Element, inst: Node, own_blocks: set[str]):
    """The nodes of an instance that are the element's own structure: its content regions (a panel's body, a dialog's
    body, everything inside a layout) hold the user's content, which is no part of the element."""
    if el.level != "template" and el.category.endswith("layouts"):
        yield inst
        return
    stack = [inst]
    while stack:
        node = stack.pop()
        yield node
        if node is not inst and any(c.split("--")[0] in {b + suffix for b in own_blocks for suffix in CONTENT}
                                    or (c in CONTENT_CLASSES and _block(c) in own_blocks) for c in node.classes):
            continue
        stack.extend(node.kids)
