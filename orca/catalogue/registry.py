"""The element registry: one record per ORCA element with its when, how, accessibility notes and examples.

Every record is written for an AI coding agent: specific, imperative, and tied to tokens and classes
that exist. The registry is pure Python (no Django needed) so ``python -m orca show button`` works
anywhere.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from pathlib import Path
import re

from .format import format_example



@dataclass(frozen=True)
class Level:
    key: str
    title: str
    built_from: str  # the level it groups ("" for primitives)
    definition: str
    examples: str


# The four ORCA levels, from a basic element to a whole page. Each level is built from the levels before it:
# a simple component from primitives, a complex component from simple components and primitives, a page template
# from any of them. This is the one definition; docs read it from here. orca/catalogue/levels.py places every element.
LEVEL_DEFS = (
    Level("primitive", "Primitives", "",
          "Basic elements: the smallest working pieces and the base styles. A primitive contains no other ORCA element.",
          "button, input, badge, icon, text style, token."),
    Level("simple", "Simple components", "primitive",
          "Built from primitives with HTML and CSS: layouts, forms, lists, cards and navigation. They work without script or server code of their own.",
          "stack and grid layouts, form field, key/value list, breadcrumbs, alert, stat card."),
    Level("complex", "Complex components", "simple",
          "Need orca.js, Python data drawn by an ORCA template tag, or server code to do their job: menus, dialogs, tabs, "
          "editors, data tables, charts, calendars and schedulers.",
          "dropdown menu, dialog, combobox, data table, bar chart, month calendar, kanban board."),
    Level("template", "Page templates", "complex",
          "Ready-to-use Django templates for whole pages. Extend one, fill its blocks and pass your data.",
          "list view, detail view, user profile, dashboard, sign-in page, calendar page."),
)
LEVELS = tuple(level.key for level in LEVEL_DEFS)

# Short keys used in Element.laws → full names (Laws of UX, Yablonski 2024; Practical UI, Dannaway 2024).
LAWS = {
    "jakob": "Jakob's law: work the way products people already know work",
    "fitts": "Fitts's law: big, close, well-spaced targets are faster and safer",
    "miller": "Miller's law: chunk information so working memory is not overloaded",
    "hick": "Hick's law: fewer, clearer choices mean faster decisions",
    "postel": "Postel's law: accept varied input, output reliable and accessible UI",
    "peak-end": "Peak–end rule: people judge an experience by its peak and its end",
    "aesthetic": "Aesthetic–usability effect: consistent, careful visuals earn trust",
    "restorff": "Von Restorff effect: the one thing that differs is noticed; use emphasis sparingly",
    "tesler": "Tesler's law: move unavoidable complexity from the user to the system",
    "doherty": "Doherty threshold: respond within 400 ms; show progress for anything slower",
}
PRACTICAL_UI = {
    "F01": "Design for a diverse audience", "F03": "Reduce the total effort of a task",
    "F05": "Build a design system with tokens and usage guidance", "F06": "Prefer established patterns",
    "F09": "Keep visual and functional behaviour consistent", "F10": "Specify every interaction state",
    "S03": "Use link styling with context", "S04": "Reveal secondary information when needed",
    "S05": "Preserve clarity when reducing elements", "C01": "Check contrast for meaningful content",
    "C03": "Communicate meaning beyond colour", "C04": "Reserve status colours for their meanings",
    "C07": "Prefer one purposeful action colour", "C09": "Give each palette token a role",
    "C12": "Use elevation consistently", "C18": "Name raw colours separately from their uses",
    "L01": "Group related information", "L03": "Establish an order of importance",
    "L08": "Define a limited spacing scale", "L09": "Set spacing by relationship",
    "L11": "Align the layout with a responsive grid", "L15": "Design for long and unusual content",
    "T01": "One legible sans serif family", "T04": "Limit the working set of weights",
    "T05": "Build sizes from a type scale", "T07": "Comfortable line spacing", "T09": "Limit reading measure",
    "T13": "Keep quieter text legible", "W02": "Use sentence case", "W07": "Reserve uppercase for short labels",
    "W11": "Make numbers scannable", "W14": "Give links meaningful destination names",
    "W15": "Help people recover from errors", "B01": "Three distinguishable action weights",
    "B03": "One primary action", "B05": "Keep low-priority actions quieter",
    "B06": "Prefer informative alternatives to disabled buttons", "B07": "Explain necessary disabled states",
    "B10": "Name the action clearly", "B11": "Make targets large and separated",
    "B12": "Balance icons and labels", "B13": "Scale friction to the consequence",
    "R03": "Label optional information", "R05": "Make requirement status clear",
    "R06": "Match input width to the expected answer", "R07": "Keep recognisable control features",
    "R08": "Put essential help before the input", "R09": "Persistent labels, not placeholders",
    "R10": "Keep labels close to their inputs", "R11": "Visible choices for small sets",
    "R12": "Autocomplete for long lists", "R13": "Steppers for small numeric changes",
    "R14": "Checkbox or switch according to timing", "R15": "Phrase binary labels positively",
    "R18": "Keep control boundaries visible", "R20": "Submit-time validation with an error summary",
    "R21": "Validate after leaving a field when context matters",
    "C08": "Choose and adapt the brand colour deliberately", "C11": "Build dark palettes independently",
    "L05": "Use depth to support navigation and priority", "R01": "Keep the main form flow in one column",
    "R17": "Group fields under headings", "S02": "Remove styles that compete without communicating",
    "S06": "Make essential content visible or discoverable", "T06": "Make long-form reading text large enough",
    "T12": "Make text over photos readable", "W01": "Make every word useful", "W04": "Lead with the information people seek",
    "W05": "Order explanations as an inverted pyramid", "W08": "Structure information for scanning",
    "W09": "Avoid unnecessary pronouns in labels", "W12": "Keep punctuation restrained", "R22": "Live feedback only when it helps",
    "B08": "Keep action order predictable", "B09": "Position multi-step navigation carefully",
    "L12": "Give text a stable alignment anchor", "L14": "Reduce travel between related actions",
    "R02": "Ask only for useful, necessary information", "R16": "Break long forms into sensible steps",
    "S08": "Simplify decisions: remove, group, stage, recommend", "W10": "Use one term for one concept",
}


@dataclass(frozen=True)
class Category:
    key: str
    title: str
    intro: str
    level: str = "primitive"


@dataclass(frozen=True)
class ApiReference:
    name: str
    description: str
    source: str = ""


@dataclass
class Element:
    id: str
    name: str
    category: str
    summary: str
    why: str
    when: list[str]
    how: list[str]
    avoid: list[str] = field(default_factory=list)
    a11y: list[str] = field(default_factory=list)
    tokens: list[str] = field(default_factory=list)
    classes: list[str] = field(default_factory=list)
    laws: list[str] = field(default_factory=list)
    examples: list[tuple[str, str]] = field(default_factory=list)
    guide: list[str] = field(default_factory=list)  # ORCA guide items this element covers
    related: list[str] = field(default_factory=list)
    server: list[tuple[str, str]] = field(default_factory=list)  # Python the element needs: (title, code)
    source: str = "Tangerine"  # Tangerine (from wise_people_analyzer) or ORCA (new in this system)
    level: str = "primitive"
    uses: list[str] = field(default_factory=list)  # lower-level elements this one is built from
    # Templates level: the Django template a project extends, the child template shown as its live preview
    # (orca/templates/orca/previews/<preview>.html), the blocks it offers and the context variables it reads.
    template: str = ""
    preview: str = ""
    blocks: list[str] = field(default_factory=list)
    context: list[str] = field(default_factory=list)
    # General guidance about this kind of UI element, shown before ORCA's own description. Loaded from
    # orca/data/about/*.json: {"what": str, "uses": [...], "avoid": [...], "practices": [...]}.
    about: dict = field(default_factory=dict)
    apis: list[ApiReference] = field(default_factory=list)

    def preview_template(self) -> str:
        return f"orca/previews/{self.preview}.html" if self.preview else ""

    def example_list(self) -> list[tuple[str, str]]:
        """Examples to show and export. A template's example is the child template of its preview."""
        if self.examples or not self.preview:
            return [(title, format_example(html)) for title, html in self.examples]
        from pathlib import Path

        path = Path(__file__).resolve().parent.parent / "templates" / self.preview_template()
        return [("Child template", format_example(path.read_text(encoding="utf-8")))]

    def law_names(self) -> list[str]:
        out = []
        for key in self.laws:
            if key in LAWS:
                out.append(LAWS[key])
            elif key in PRACTICAL_UI:
                out.append(f"Practical UI {key}: {PRACTICAL_UI[key]}")
            else:
                out.append(key)
        return out


_CSS_API_REFERENCES = {
    "at": ApiReference("--orca-at", "Positions a timeline marker across the track as a fraction from 0 to 1.", "fraction"),
    "cols": ApiReference("--orca-cols", "Sets the number of columns in the component's grid; the CSS default applies when unset.", "positive-integer"),
    "days": ApiReference("--orca-days", "Sets the number of day columns in the all-day lane; the default is 7.", "positive-integer"),
    "done": ApiReference("--orca-done", "Sets the count of completed items shown alongside the planned total.", "positive-integer"),
    "event": ApiReference("--orca-event", "Sets an event's raw chart color; it defaults to the ORCA accent color.", "chart-values"),
    "planned": ApiReference("--orca-planned", "Sets the total planned item count shown alongside completed items.", "positive-integer"),
    "progress": ApiReference("--orca-progress", "Sets the completed portion of the track as a percentage.", "percentage"),
    "ratio": ApiReference("--orca-ratio", "Sets the plot's aspect ratio as width / height; the CSS default applies when unset.", "ratio"),
    "span": ApiReference("--orca-span", "Sets the portion of the timeline track occupied by an item, as a percentage.", "percentage"),
    "start": ApiReference("--orca-start", "Sets an item's offset from the start of the timeline track, as a percentage.", "percentage"),
    "table-max": ApiReference("--orca-table-max", "Sets the scrollable data table's maximum height to a CSS length; unset means no maximum.", "css-length"),
    "value": ApiReference("--orca-value", "Sets a progress or fill amount from 0 to 100 percent.", "percentage"),
    "zone": ApiReference("--orca-zone", "Sets a zone's raw CSS color; the zone editor defaults to --orca-teal-400.", "palette-values"),
}


_CATEGORIES: list[Category] = []
_ELEMENTS: dict[str, Element] = {}


_CATEGORY_LEVEL: dict[str, str] = {}


def category(key: str, title: str, intro: str, level: str = "primitive") -> str:
    if key in _CATEGORY_LEVEL:
        raise ValueError(f"Duplicate ORCA category key {key!r}")
    _CATEGORIES.append(Category(key, title, intro, level))
    _CATEGORY_LEVEL[key] = level
    return key


_TEMPLATETAG = {"{% templatetag openblock %}": "{%", "{% templatetag closeblock %}": "%}",
                "{% templatetag openvariable %}": "{{", "{% templatetag closevariable %}": "}}"}


def _plain(text: str) -> str:
    """Catalogue prose may spell template syntax with templatetag (needed inside examples); prose shows it plainly."""
    for tag, out in _TEMPLATETAG.items():
        text = text.replace(tag, out)
    return text


def add(el: Element) -> Element:
    el.summary, el.why = _plain(el.summary), _plain(el.why)
    for name in ("when", "how", "avoid", "a11y", "context"):
        setattr(el, name, [_plain(t) for t in getattr(el, name)])
    if el.id in _ELEMENTS:
        raise ValueError(f"Duplicate ORCA element id {el.id!r}")
    el.level = _CATEGORY_LEVEL.get(el.category, el.level)
    _ELEMENTS[el.id] = el
    return el


def _load() -> None:
    if _CATEGORIES:
        return
    from . import (  # noqa: F401  (registration side effects, in catalogue order)
        foundations, text, form_text, actions, inputs, icons, status, identity, imagery,
        structure, progress, charts, planning,
    )
    from .components import (  # noqa: F401
        forms, navigation, feedback, actions as component_actions, data_display, content, identity_controls,
        pickers, planning_selectors, calendar_parts, schedule_parts, plan_items, docs_site, building_blocks,
    )
    from .patterns import (  # noqa: F401
        page_frame, grids, data_filtering, forms as pattern_forms, media, records, charts as pattern_charts,
        marketing, process, editorial, email, calendar_views, scheduler, event_editing, planning_boards, composites,
    )
    from .templates import layouts, generic, page_types, structure as template_structure, slots  # noqa: F401
    from . import levels, server_code

    levels.apply(_CATEGORIES, _ELEMENTS, _CATEGORY_LEVEL)
    server_code.attach()
    levels.attach_component_apis(_ELEMENTS)
    _attach_about()
    _attach_css_tokens()


def _attach_css_tokens() -> None:
    """Add token and custom-property references declared by each element's CSS classes."""
    package = Path(__file__).resolve().parent.parent
    css_dir = package / "static" / "orca" / "css"
    token_names = set(re.findall(r"--orca-([a-z0-9-]+)\s*:", (css_dir / "tokens.css").read_text(encoding="utf-8")))
    css = "\n".join(
        (css_dir / name).read_text(encoding="utf-8")
        for name in ("orca.css", "components.css", "patterns.css", "templates.css")
    )
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    by_class: dict[str, list[str]] = {}
    custom_by_class: dict[str, list[str]] = {}
    for selector_group, declarations in re.findall(r"([^{}]+)\{([^{}]*)\}", css):
        references = list(dict.fromkeys(re.findall(r"var\(--orca-([a-z0-9-]+)", declarations)))
        used = [name for name in references if name in token_names]
        custom = [name for name in references if name not in token_names]
        for selector in selector_group.split(","):
            classes = re.findall(r"\.([a-z0-9_-]+)", selector)
            if not classes:
                continue
            names = by_class.setdefault(classes[0], [])
            names.extend(name for name in used if name not in names)
            custom_names = custom_by_class.setdefault(classes[0], [])
            custom_names.extend(name for name in custom if name not in custom_names)

    for el in _ELEMENTS.values():
        if el.level not in {"primitive", "simple", "complex"} or (el.level == "primitive" and el.category == "foundations"):
            continue
        for class_name in el.classes:
            match = re.match(r"\.([a-z0-9_-]+)", class_name)
            if not match:
                continue
            for token in by_class.get(match.group(1), []):
                if token not in el.tokens:
                    el.tokens.append(token)
        if el.level in {"simple", "complex"}:
            for class_name in el.classes:
                match = re.match(r"\.([a-z0-9_-]+)", class_name)
                if not match:
                    continue
                for name in custom_by_class.get(match.group(1), []):
                    api = _CSS_API_REFERENCES.get(name)
                    if api is None and el.level == "simple":
                        continue
                    api = api or ApiReference(
                        f"--orca-{name}",
                        "Unresolved CSS custom property used by this class; confirm its supported value and add a description.",
                        "unresolved-css",
                    )
                    if not any(existing.name == api.name for existing in el.apis):
                        el.apis.append(api)


def _attach_about() -> None:
    """Attach the general description of each element, kept as data in orca/data/about/*.json."""
    import json
    from pathlib import Path

    for path in sorted((Path(__file__).resolve().parent.parent / "data" / "about").glob("*.json")):
        for element_id, about in json.loads(path.read_text(encoding="utf-8")).items():
            if element_id not in _ELEMENTS:
                raise KeyError(f"{path.name}: general description for unknown ORCA element {element_id!r}")
            _ELEMENTS[element_id].about = about


LEVEL_TITLES = {level.key: level.title for level in LEVEL_DEFS}
RELEASED_LEVELS = LEVELS


def set_server(element_id: str, items: list[tuple[str, str]]) -> None:
    """Attach the server code (views, forms, URLs) an element needs. Called while the catalogue loads."""
    if element_id not in _ELEMENTS:
        raise KeyError(f"Server code for unknown ORCA element {element_id!r}")
    _ELEMENTS[element_id].server = list(items)


def categories(level: str | None = None) -> list[Category]:
    _load()
    return [c for c in _CATEGORIES if level is None or c.level == level]


def all_elements(level: str | None = None) -> list[Element]:
    _load()
    return [e for e in _ELEMENTS.values() if level is None or e.level == level]


def get(element_id: str) -> Element | None:
    _load()
    return _ELEMENTS.get(element_id)


def by_category(key: str) -> list[Element]:
    return [e for e in all_elements() if e.category == key]


def search(term: str) -> list[Element]:
    term = term.lower().strip()
    hits = []
    for el in all_elements():
        hay = " ".join([el.id, el.name, el.summary, " ".join(el.guide), " ".join(el.classes)]).lower()
        if term in hay:
            hits.append(el)
    return hits


def as_json() -> dict:
    from ..tokens import BRAND_TOKENS

    return {
        "system": "ORCA",
        "appearance": "orca",
        "themes": ["light", "dark"],
        "levels": [asdict(level) for level in LEVEL_DEFS],
        "released_levels": list(RELEASED_LEVELS),
        "brand_tokens": [{"key": t.key, "css": t.css, "default": t.default, "usage": t.usage} for t in BRAND_TOKENS],
        "categories": [asdict(c) for c in categories()],
        "elements": [
            dict({k: v for k, v in asdict(el).items() if k != "why" and not (k == "apis" and not v)}, examples=[{"title": t, "html": h} for t, h in el.example_list()],
                 server=[{"title": t, "python": c} for t, c in el.server], law_names=el.law_names())
            for el in all_elements()
        ],
    }
