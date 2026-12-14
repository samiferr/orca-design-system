"""Where every element sits: its level and its category.

ORCA has four levels:

- **Primitives**: basic elements (button, input, badge, icon, text style, token).
- **Simple components**: built from primitives with HTML and CSS only (layouts, forms, lists, cards, navigation).
- **Complex components**: need ``orca.js``, Python data drawn by an ORCA template tag, or server code to do their job
  (menus, dialogs, tabs, editors, charts, calendars, schedulers).
- **Page templates**: ready-to-use Django templates for whole pages (list view, detail view, user profile, dashboard).

The element modules describe each element under a topic category (``components/``, ``patterns/``, ``templates/``).
This module places them: ``COMPLEX`` names the complex components, and ``PLACE`` moves each topic category, and
each element listed in ``MOVE``, into a category of its level. The tests check the result: a simple component is never
built from a complex one, and an element that needs a script behaviour of its own is complex.
"""

from __future__ import annotations

from .registry import ApiReference, Category

# Complex components. An element is complex when its job needs orca.js, Python data drawn by an ORCA template tag, or a
# dedicated endpoint; or when it is built from a complex component. Everything else above the primitives is simple.
COMPLEX = frozenset({
    # Forms, pickers and editors
    "multi-picker", "language-switcher", "filter-button", "dropdown-select", "combobox", "otp-input",
    "date-range-picker", "time-range-input", "timezone-selector", "mini-calendar", "recurrence-selector",
    "reminder-selector", "property-row", "schedule-editor", "zone-editor", "properties-editor",
    "rich-text-editor",
    # Page frame, navigation, overlays and menus
    "sidebar", "drawer", "settings-panel", "filter-drawer", "top-actions-header", "tab-bar",
    "settings-toggle", "user-chip", "top-bar", "utility-navigation", "theme-toggle", "email-fallback", "collapse-toggle",
    "dialog", "confirm-dialog",
    "toast", "dropdown-menu", "copy-button", "record-actions", "row-actions",
    # Data and records
    "data-table", "tabbed-panel-set", "detail-panel",
    # Charts, calendars, scheduling and planning (drawn from Python data)
    "sparkline", "donut-chart", "bar-chart", "line-chart", "pie-chart", "doughnut-chart", "scatter-chart",
    "bubble-chart", "radar-chart", "polar-area-chart", "month-calendar", "week-view", "day-view", "agenda-view",
    "year-view", "multi-day-view", "mini-calendar-sidebar", "schedule-row", "add-row-button", "remove-row-button",
    "weekly-availability-editor", "working-hours-editor", "recurrence-editor",
    "time-off-editor", "resource-scheduler", "event-editor", "kanban-board", "gantt-chart",
    "date-range-filter-bar",
    # Media, documentation site and email
    "carousel", "recording-player", "image-gallery", "live-example", "code-block", "token-panel",
    "code-samples", "docs-sidebar", "email-frame",
})

# Complex components drawn whole by a script, with no ORCA element inside: the sparkline is one canvas. They are the
# only components without parts, and their composition diagram is not drawn.
ATOMIC = frozenset({"sparkline"})

# The categories of the three upper levels, in reading order: (key, level, title, intro).
CATEGORIES = (
    ("simple-layouts", "simple", "Layouts",
     "Containers that place other elements: stacks, grids, columns and split views. Plain CSS: put any element inside."),
    ("simple-page-frame", "simple", "Page frame",
     "The fixed parts of a page: site header, top bar, page head with its actions, footer, messages and error messages."),
    ("simple-navigation", "simple", "Navigation",
     "Links that move between pages and views: primary and utility navigation, breadcrumbs, pagination, back links and view switches."),
    ("simple-forms", "simple", "Forms",
     "Fields with their labels, help and errors, groups of choices, form sections, the sign-in card and form actions. "
     "They post as plain HTML forms; {% orca_field %} writes them from a Django form."),
    ("simple-dates", "simple", "Date and time inputs",
     "Native date, time and duration inputs, and the period, granularity and calendar-view selectors around them."),
    ("simple-actions", "simple", "Actions and controls",
     "Groups of buttons, menu items, panel headers, the logo link and the pin control."),
    ("simple-feedback", "simple", "Feedback",
     "Messages that stay on the page: alerts, callouts, empty and no-data states, status lights, progress with counts and tooltips."),
    ("simple-data", "simple", "Data display",
     "Values and records: stat cards, key/value lists, lists, cards, timelines, steps, trees and table parts."),
    ("simple-collections", "simple", "Collections and filtering",
     "Panels, grids of cards, filter bars, list headers, summary tiles, no-results states and record summaries."),
    ("simple-content", "simple", "Content and media",
     "Headings, heroes, people, posts, products, captioned media, video players and editorial blocks."),
    ("simple-sites", "simple", "Marketing and documentation",
     "Sections of marketing and documentation pages: hero, feature grid, docs page header, table of contents and nav tree."),
    ("simple-calendar", "simple", "Calendar parts",
     "The cells, rows, headers, event chips and legends calendars are made of. To draw a whole calendar from events, use a calendar in Complex components."),
    ("simple-scheduling", "simple", "Scheduling and events",
     "Booking slots, availability legends, conflict warnings, time-off entries, shift and appointment pickers and event summaries."),
    ("simple-planning", "simple", "Planning",
     "Tasks, milestones, deadlines, status and priority chips, plan cards, roadmaps, task lists and planning summaries."),

    ("complex-frame", "complex", "Page frame and navigation",
     "A sidebar that collapses and opens on phones, drawers, tab bars, the account menu and the theme settings."),
    ("complex-overlays", "complex", "Dialogs and notifications",
     "Modal dialogs, confirmations before a destructive action, and toasts. orca.js opens them, moves focus and closes them."),
    ("complex-actions", "complex", "Menus and actions",
     "Dropdown menus, record and row action menus, and copy buttons."),
    ("complex-forms", "complex", "Form controls and editors",
     "Controls that need orca.js: dropdown selects, comboboxes, pickers for long lists, one-time codes, repeating rows, "
     "rich text and zone editors."),
    ("complex-dates", "complex", "Date, time and planning inputs",
     "Date and time ranges that keep their order, the timezone selector, the mini calendar, and recurrence, reminder and period selectors."),
    ("complex-data", "complex", "Tables and records",
     "Data tables with sorting and bulk actions, card lists, tabbed panels, record detail views and their action menus."),
    ("complex-charts", "complex", "Charts",
     "Charts drawn from plain Python data by one template tag: Chart.js plots, sparklines and donuts in token colours, "
     "each with a summary and a data table."),
    ("complex-calendars", "complex", "Calendars",
     "Month, week, day, agenda and year views rendered on the server from a list of events."),
    ("complex-scheduling", "complex", "Scheduling and events",
     "Editors for availability, working hours, recurrence, exceptions and time off, the resource scheduler and the event editor."),
    ("complex-planning", "complex", "Planning boards",
     "The kanban board with drag and drop, the Gantt chart, and planning filters by period."),
    ("complex-media", "complex", "Media",
     "Players with chapters, live streams, image galleries and carousels."),
    ("complex-docs", "complex", "Documentation site",
     "Live examples, code blocks and samples with copy buttons, the token panel and the docs sidebar."),
    ("complex-email", "complex", "Email",
     "The email frame: table layout with inline brand colours, rendered and sent from Django."),

    ("page-ready", "template", "Ready pages for your views",
     "Complete pages for Django's class-based views: list, detail, form, confirm, parent and child records, and the "
     "user profile. Point your view at the template, pass your data, and the page renders."),
    ("page-types", "template", "Pages by type",
     "Pages built around one complex component: dashboard, calendar, scheduler, planning board, timeline, booking flow, "
     "event editor and simple data page."),
    ("page-layouts", "template", "Page layouts",
     "Layouts you extend for every page: base, app shell, sign-in, errors, emails, home, feed, marketing, blog and docs."),
    ("page-blocks", "template", "Template blocks",
     "The named blocks page templates offer, and what goes in each."),
)

# Topic category → (category for its simple elements, category for its complex ones).
PLACE = {
    "forms": ("simple-forms", "complex-forms"),
    "navigation": ("simple-navigation", "complex-frame"),
    "feedback": ("simple-feedback", "complex-overlays"),
    "component-actions": ("simple-actions", "complex-actions"),
    "data-display": ("simple-data", "complex-data"),
    "content-blocks": ("simple-content", "complex-media"),
    "identity-controls": ("simple-actions", "complex-frame"),
    "pickers": ("simple-dates", "complex-dates"),
    "planning-selectors": ("simple-dates", "complex-dates"),
    "calendar-parts": ("simple-calendar", "complex-calendars"),
    "schedule-parts": ("simple-scheduling", "complex-scheduling"),
    "plan-items": ("simple-planning", "complex-planning"),
    "docs-site": ("simple-sites", "complex-docs"),
    "page-frame": ("simple-page-frame", "complex-frame"),
    "grids": ("simple-collections", "complex-data"),
    "data-filtering": ("simple-collections", "complex-data"),
    "pattern-forms": ("simple-forms", "complex-forms"),
    "media": ("simple-content", "complex-media"),
    "records": ("simple-collections", "complex-data"),
    "pattern-charts": ("simple-data", "complex-charts"),
    "marketing-docs": ("simple-sites", "complex-docs"),
    "process": ("simple-feedback", "complex-data"),
    "editorial": ("simple-content", "simple-content"),
    "email": ("simple-content", "complex-email"),
    "calendar-views": ("simple-calendar", "complex-calendars"),
    "scheduler": ("simple-scheduling", "complex-scheduling"),
    "event-editing": ("simple-scheduling", "complex-scheduling"),
    "planning-boards": ("simple-planning", "complex-planning"),
    "structural-layouts": ("simple-layouts", "simple-layouts"),
    "template-layouts": ("page-layouts", "page-layouts"),
    "page-types": ("page-types", "page-types"),
    "template-slots": ("page-blocks", "page-blocks"),
}

# Elements that leave their topic's category.
MOVE = {
    "property-row": "complex-forms", "carousel": "complex-media", "sparkline": "complex-charts",
    "donut-chart": "complex-charts",
    **{eid: "page-ready" for eid in (
        "generic-list", "generic-detail", "generic-form", "generic-confirm-delete", "generic-confirm-action",
        "parent-base", "parent-detail", "parent-child-list", "parent-child-detail", "parent-child-form",
        "parent-child-confirm", "profile-page")},
}


def apply(categories: list[Category], elements: dict, category_level: dict) -> None:
    """Re-file the loaded catalogue under the four levels. Primitive categories stay as they are."""
    levels = {key: level for key, level, _, _ in CATEGORIES}
    for el in elements.values():
        if el.level == "primitive":
            continue
        topic = el.category
        if el.id in MOVE:
            target = MOVE[el.id]
        else:
            simple, complex_ = PLACE[topic]
            target = complex_ if el.id in COMPLEX else simple
        el.category, el.level = target, levels[target]
    used = {el.category for el in elements.values()}
    kept = [c for c in categories if c.level == "primitive"]
    added = [Category(key, title, intro, level) for key, level, title, intro in CATEGORIES if key in used]
    categories[:] = kept + added
    category_level.clear()
    category_level.update({c.key: c.level for c in categories})


def attach_component_apis(elements: dict) -> None:
    """Attach template-tag APIs after component examples and server snippets are available."""
    _attach_component_tag_apis(elements)


_TAG_API_ELEMENTS = {
    "icon": ("icon", "{% icon %}"),
    "status_icon": ("status-icon", "{% status_icon %}"),
    "orca_illustration": ("illustration", "{% orca_illustration %}"),
    "orca_logo": ("logo", "{% orca_logo %}"),
    "orca_field": ("text-input", "{% orca_field %}"),
}
_TAG_API_REFERENCES = {
    "orca_form_errors": ApiReference(
        "{% orca_form_errors %}",
        "Renders non-field errors and, when needed, a linked summary of invalid form fields.",
        "form-errors",
    ),
    "orca_messages": ApiReference(
        "{% orca_messages %}",
        "Renders Django messages as dismissible ORCA alerts, with errors announced assertively.",
        "messages",
    ),
    "orca_pagination": ApiReference(
        "{% orca_pagination %}",
        "Renders page links and a range summary while preserving the other query parameters.",
        "pagination",
    ),
}


def _attach_component_tag_apis(elements: dict) -> None:
    import inspect
    import re

    from ..templatetags.orca import register

    for el in elements.values():
        if el.level not in {"simple", "complex"}:
            continue
        source = " ".join([html for _, html in el.examples] + el.how)
        used = set(re.findall(r"{%\s*([a-zA-Z_][a-zA-Z0-9_]*)", source)) | set(needs(el)["tags"])
        for tag in sorted(used):
            api = _TAG_API_REFERENCES.get(tag)
            if api is None and tag in _TAG_API_ELEMENTS:
                element_id, api_name = _TAG_API_ELEMENTS[tag]
                api = next((item for item in elements[element_id].apis if item.name == api_name), None)
            if api is None and el.level == "complex" and tag in register.tags:
                function = register.tags[tag]
                parameters = []
                for parameter in inspect.signature(function).parameters.values():
                    name = parameter.name
                    if parameter.kind == inspect.Parameter.VAR_POSITIONAL:
                        name = f"*{name}"
                    elif parameter.kind == inspect.Parameter.VAR_KEYWORD:
                        name = f"**{name}"
                    if parameter.default is not inspect.Parameter.empty:
                        name = f"{name}={parameter.default!r}"
                    parameters.append(name)
                signature = " ".join(parameters)
                name = f"{{% {tag}{f' {signature}' if signature else ''} %}}"
                description = inspect.getdoc(function) or (
                    f"No implementation description is registered for the {tag} template tag; document its behavior."
                )
                api = ApiReference(name, description, f"template-tag:{tag}")
            if api and not any(existing.name == api.name for existing in el.apis):
                el.apis.append(api)


# Tags every page loads anyway, or that only draw a static picture: they do not make an element complex.
_PLAIN_TAGS = frozenset({"orca_head", "orca_scripts", "orca_logo", "orca_illustration", "orca_messages"})


def needs(el, *, rendered_markup: str = "") -> dict:
    """What an element's examples rely on beyond HTML and CSS: orca.js hooks, ORCA template tags, server code."""
    import re

    from ..javascript import API, API_HOOKS, EVENTS, EVENT_HOOKS, attributes

    from ..templatetags.orca import register

    html = " ".join(h for _, h in el.example_list())
    server = " ".join(code for _, code in el.server) if el.level == "complex" else ""
    source = " ".join([html, *el.how, server, rendered_markup])
    known_hooks = attributes()
    mentioned_hooks = set(re.findall(r"\b(data-orca-[a-z0-9-]+)", source))
    hooks = sorted(mentioned_hooks & known_hooks)
    # Tags in the examples, or named in the how-to (complex elements often show the markup a tag writes).
    named = set(re.findall(r"\b(orca_[a-z_]+)", source))
    known_tags = set(register.tags)
    tags = sorted((named & known_tags) - _PLAIN_TAGS)
    known_functions = {signature.partition("(")[0] for signature, _ in API}
    mentioned_functions = {f"ORCA.{name}" for name in re.findall(r"\bORCA\.([A-Za-z_$][\w$]*)", source)}
    functions = [
        {"name": name, "description": description}
        for signature, description in API
        for name in [signature.partition("(")[0]]
        if re.search(rf"\b{re.escape(name)}\b", source)
        or any(hook in hooks for hook in API_HOOKS.get(name, ()))
    ]
    events = [
        {"name": name, "target": target, "detail": detail}
        for name, target, detail in EVENTS
        if (name != "change" and name in source)
        or any(hook in hooks for hook in EVENT_HOOKS.get(name, ()))
    ]
    known_events = {name for name, _, _ in EVENTS}
    mentioned_events = set(re.findall(r"\borca:[a-zA-Z0-9:_-]+", source))
    unresolved = {
        "tags": sorted((named - known_tags) - _PLAIN_TAGS),
        "hooks": sorted(mentioned_hooks - known_hooks),
        "functions": sorted(mentioned_functions - known_functions),
        "events": sorted(mentioned_events - known_events),
    }
    return {
        "js": hooks,
        "tags": tags,
        "server": bool(el.server),
        "functions": functions,
        "events": events,
        "unresolved": unresolved,
    }
