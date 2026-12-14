from .registry import ApiReference, Element, add, category

C = category(
    "structure", "Structure marks",
    "Marks that organise and connect (rules, separators, focus, markers, backdrops), plus the accessibility helpers every page needs.",
)

add(Element(
    "divider", "Divider", C,
    "A horizontal or vertical rule: default, muted, medium and large spacing, labelled, highlight and brand.",
    why="A rule separates groups when space alone is not enough (Practical UI L01); used sparingly it chunks content (Miller's law).",
    when=["Between menu groups, panel sections and (vertical) toolbar groups.",
          "Labelled: 'or' between alternative sign-in methods."],
    avoid=["Between every item: use spacing or row separators.", "As a fake heading: use a section title."],
    how=["`<hr class=\"orca-divider\">` (16px above and below). `--md` 24px, `--lg` 48px, `--flush` 0, `--muted` lighter line.",
         "Vertical: `<span class=\"orca-divider orca-divider--vertical\" role=\"separator\" aria-orientation=\"vertical\"></span>` inside a flex row.",
         "Labelled: `<div class=\"orca-divider orca-divider--labeled\" role=\"separator\">or</div>`.",
         "Emphasis: `--highlight` (3px text colour) or `--brand` (3px brand)."],
    classes=[".orca-divider", ".orca-divider--muted", ".orca-divider--md", ".orca-divider--lg", ".orca-divider--flush", ".orca-divider--vertical",
             ".orca-divider--labeled", ".orca-divider--highlight", ".orca-divider--brand"],
    tokens=["border", "border-weak", "hairline", "bar"],
    laws=["L01", "miller"],
    examples=[("Dividers", """<div style="max-width: 24rem">
  <p class="orca-p">Above</p><hr class="orca-divider"><p class="orca-p">Below</p>
  <div class="orca-divider orca-divider--labeled" role="separator">or</div>
  <div class="orca-row"><span>Left</span><span class="orca-divider orca-divider--vertical" role="separator" aria-orientation="vertical"></span><span>Right</span></div>
  <hr class="orca-divider orca-divider--highlight orca-divider--md">
</div>""")],
    guide=["Divider", "Divider (medium, large, vertical, labeled)"],
))

add(Element(
    "table", "Table", C,
    "Rows and columns of records: a header row of labels, hairline row separators and right-aligned numbers.",
    why="A table lets people compare records along one column and read one record along its row (Miller's law: one comparison at a time); "
        "aligned numbers are compared at a glance (Practical UI L12).",
    when=["Records people compare on several attributes: lists, schedules, data behind a chart."],
    avoid=["One or two attributes: use a list.", "Layout: tables are for data only."],
    how=["`<div class=\"orca-table-wrap\">` > `<table class=\"orca-table\">` with `<thead>` labels (`<th scope=\"col\">`) and `<tbody>` rows; "
         "the wrapper scrolls sideways on narrow screens.",
         "Right-align numbers with `.orca-num` or `.is-num` on the cell; `--compact` tightens the rows for dense data.",
         "Give the table a caption or a heading it is labelled by."],
    classes=[".orca-table-wrap", ".orca-table", ".orca-table--compact"],
    tokens=["border", "border-weak", "hairline", "bg-panel", "bg-hover", "type-label"],
    laws=["miller", "L12"],
    examples=[("Table", """<div class="orca-table-wrap">
  <table class="orca-table">
    <caption class="orca-sr-only">Visitors per entrance</caption>
    <thead><tr><th scope="col">Entrance</th><th scope="col" class="is-num">Visitors</th></tr></thead>
    <tbody><tr><td>Entrance A</td><td class="is-num">1,204</td></tr><tr><td>Entrance B</td><td class="is-num">980</td></tr></tbody>
  </table>
</div>""")],
    guide=[],
))

add(Element(
    "chevron-separator", "Chevron separator", C,
    "A small muted chevron between breadcrumb items or path segments.",
    why="The chevron reads as 'inside' by convention (Jakob's law) and is mirrored in right-to-left languages (Postel's law).",
    when=["Breadcrumbs, path displays (Library › Album › Image)."],
    how=["`<span class=\"orca-sep\" aria-hidden=\"true\">{% icon \"chevron-right\" %}</span>` between items.",
         "In breadcrumbs the list structure carries the meaning; the separator is hidden from screen readers."],
    classes=[".orca-sep"], tokens=["text-muted"],
    laws=["jakob", "postel"],
    examples=[("Path", """<nav aria-label="Breadcrumb" class="orca-small"><a class="orca-link orca-link--plain" href="#">Library</a><span class="orca-sep" aria-hidden="true">{% icon "chevron-right" %}</span><a class="orca-link orca-link--plain" href="#">Summer 2026</a><span class="orca-sep" aria-hidden="true">{% icon "chevron-right" %}</span><span aria-current="page">Harbour at dusk</span></nav>""")],
    guide=["Chevron separator"],
))

add(Element(
    "sr-only", "Screen-reader-only text", C,
    "Text that assistive technology reads but the screen does not show.",
    why="Some meaning is visual only (an arrow, a position in a grid); hidden text gives screen-reader users the same "
        "information (Postel's law, Practical UI F01).",
    when=["Completing a visual cue: '(opens in a new tab)', 'compared with last week', or the name of an icon-only control."],
    avoid=["Hiding text sighted keyboard users also need.", "Repeating text that is already read."],
    how=["`<span class=\"orca-sr-only\">compared with last week</span>`.",
         "`.orca-sr-only-focusable` shows the element when it gets focus."],
    classes=[".orca-sr-only", ".orca-sr-only-focusable"],
    laws=["postel", "F01"],
    examples=[("Hidden context", """<span class="orca-delta orca-delta--up">{% icon "arrow-up" size="xs" %}+8%<span class="orca-sr-only"> compared with last week</span></span>""")],
    guide=["Screen-reader-only text"],
))

add(Element(
    "skip-link", "Skip link", C,
    "The first focusable link on a page; it jumps past the navigation to the main content.",
    why="Keyboard and screen-reader users would otherwise tab through the whole navigation on every page (Fitts's law for "
        "the keyboard: shortest path; WCAG 2.4.1).",
    when=["Every page with navigation before the content."],
    how=["First element in `<body>`: `<a class=\"orca-skip-link\" href=\"#main\">Skip to main content</a>` and `<main id=\"main\" tabindex=\"-1\">`.",
         "Hidden until focused, then shown top-left above everything."],
    classes=[".orca-skip-link"], tokens=["layer-skip", "bg-elevated"],
    laws=["fitts", "F01"],
    examples=[("Skip link (press Tab inside this example)", """<div style="position: relative; height: 3rem; overflow: hidden">
  <a class="orca-skip-link" href="#main">Skip to main content</a>
  <p class="orca-small orca-muted" style="padding: var(--orca-space-8)">Tab into this box to reveal the link.</p>
</div>""")],
    guide=["Skip link"],
))

add(Element(
    "focus-ring", "Focus ring", C,
    "The 3px keyboard focus outline, drawn inside controls (outside for ticks and switches).",
    why="Keyboard users must always see where they are (Von Restorff accessibility, Practical UI F10). ORCA darkens Vanilla's "
        "light-theme focus blue so the ring holds 3:1 on every ground.",
    when=["Automatic on `:focus-visible` for every interactive element. Add `.orca-focus-ring` only to custom widgets that manage their own focus."],
    avoid=["`outline: none` without a replacement; never remove the ring."],
    how=["Token: `--orca-focus`, width `--orca-focus-width` (3px), offset inside (−3px).",
         "Filled buttons switch to `--orca-focus-on-fill` or a double ring so it stays visible.",
         "Custom widget: add `.orca-focus-ring` (inside) or `.orca-focus-ring--outside` while it has focus."],
    a11y=["Shown for keyboard focus only (`:focus-visible`); text fields still show it on mouse focus."],
    classes=[".orca-focus-ring", ".orca-focus-ring--outside"], tokens=["focus", "focus-width", "focus-on-fill"],
    laws=["restorff", "F10", "C01"],
    examples=[("Ring shown", """<div class="orca-row orca-row--16">
  <button class="orca-button orca-focus-ring" type="button">Focused button</button>
  <span class="orca-focus-ring--outside orca-focus-ring" style="display: inline-block; width: 1rem; height: 1rem; border: var(--orca-border-width) solid var(--orca-border-strong)"></span>
</div>""")],
    guide=["Focus ring"],
))

add(Element(
    "chevron", "Accordion chevron", C,
    "A chevron that points down when its section is open and sideways when closed.",
    why="The rotating chevron is the familiar cue for 'this expands' (Jakob's law, Practical UI F06), and its motion confirms the change.",
    when=["Disclosure and accordion triggers, collapsible sidebar groups, tree nodes."],
    how=["Inside a `<summary>` or a button with `aria-expanded`: `<span class=\"orca-chevron\">{% icon \"chevron-down\" %}</span>`. It rotates automatically when closed.",
         "Accordions and trees: at the start of every row. Navigation trees: small, at the row end (see the nav tree)."],
    a11y=["`<details>`/`<summary>` or `aria-expanded` announces the state; the chevron is decorative."],
    classes=[".orca-chevron"], tokens=["duration-fast"],
    laws=["jakob", "F06"],
    examples=[("Disclosure", """<details class="orca-stack" open>
  <summary class="orca-with-icon" style="cursor: pointer; list-style: none"><span class="orca-chevron">{% icon "chevron-down" %}</span>Advanced settings</summary>
  <p class="orca-p" style="margin-inline-start: var(--orca-space-24)">Frame rate, codec and bitrate.</p>
</details>""")],
    guide=["Accordion chevron"],
))

add(Element(
    "step-marker", "Step marker", C,
    "A round marker for one step of a process: to do, current, done or error.",
    why="Showing where people are in a sequence motivates completion (goal-gradient effect, Peak–end rule) and splits long tasks (Hick's law).",
    when=["Steps of a multi-step form or setup, timelines of a process."],
    how=["`<span class=\"orca-step-marker orca-step-marker--done\"></span>` · `--current` · default (to do) · `--error`.",
         "Always beside the step's name; the current step's item has `aria-current=\"step\"`."],
    a11y=["The state must also be in text for screen readers: 'Step 2 of 4, current'."],
    classes=[".orca-step-marker", ".orca-step-marker--current", ".orca-step-marker--done", ".orca-step-marker--error"],
    tokens=["accent", "border-strong", "negative"],
    laws=["hick", "peak-end"],
    examples=[("Markers", """<ol class="orca-stack" style="list-style: none; padding: 0; margin: 0">
  <li class="orca-with-icon"><span class="orca-step-marker orca-step-marker--done"></span>Upload video<span class="orca-sr-only">, done</span></li>
  <li class="orca-with-icon" aria-current="step"><span class="orca-step-marker orca-step-marker--current"></span><strong>Choose a thumbnail</strong><span class="orca-sr-only">, current step</span></li>
  <li class="orca-with-icon"><span class="orca-step-marker orca-step-marker--error"></span>Add captions<span class="orca-sr-only">, has errors</span></li>
  <li class="orca-with-icon"><span class="orca-step-marker"></span>Publish</li>
</ol>""")],
    guide=["Step marker"],
))

add(Element(
    "carousel-dot", "Carousel dot", C,
    "A position marker and button for one slide of a carousel or gallery.",
    why="Dots show how many items there are and which is shown (Practical UI S06: show that more exists). The current dot "
        "changes shape, not only colour (C03), and the target is a full 29px/44px button (Fitts's law).",
    when=["Carousels and image galleries with fewer than about 8 items."],
    avoid=["Many items: show a count ('3 of 24') and thumbnails instead."],
    how=["`<button class=\"orca-carousel-dot\" type=\"button\" aria-label=\"Show image 2 of 5\" aria-current=\"true\"></button>`; one per slide, grouped with an `aria-label`."],
    classes=[".orca-carousel-dot"], tokens=["text", "border-strong"],
    laws=["S06", "C03", "fitts"],
    examples=[("Dots", """<div class="orca-row" role="group" aria-label="Choose image" style="gap: 0">
  <button class="orca-carousel-dot" type="button" aria-label="Show image 1 of 4"></button>
  <button class="orca-carousel-dot" type="button" aria-label="Show image 2 of 4" aria-current="true"></button>
  <button class="orca-carousel-dot" type="button" aria-label="Show image 3 of 4"></button>
  <button class="orca-carousel-dot" type="button" aria-label="Show image 4 of 4"></button>
</div>""")],
    guide=["Carousel dot"], source="ORCA",
))

add(Element(
    "pagination-gap", "Pagination gap (ellipsis)", C,
    "The ellipsis between page numbers that are not shown.",
    why="It tells people pages exist between the shown numbers without listing them all (Hick's law; S06).",
    when=["Pagination with more than 7 pages."],
    how=["`<span class=\"orca-page-gap\" aria-hidden=\"true\">…</span>` between page links. Not focusable."],
    classes=[".orca-page-gap"], tokens=["text-muted", "control-md"],
    laws=["hick", "S06"],
    examples=[("Gap", """<div class="orca-row"><a class="orca-button" href="#">1</a><span class="orca-page-gap" aria-hidden="true">…</span><a class="orca-button" href="#" aria-current="page" style="background: var(--orca-bg-active)">7</a><span class="orca-page-gap" aria-hidden="true">…</span><a class="orca-button" href="#">24</a></div>""")],
    guide=["Pagination gap (ellipsis)"],
))

add(Element(
    "dialog-backdrop", "Dialog backdrop", C,
    "The dimmed layer behind a modal dialog, plus the dialog surface itself.",
    why="Dimming the page focuses attention on the decision (Von Restorff) and signals that the page is paused; the deliberate "
        "pause is useful friction before an irreversible action (Doherty: friction).",
    when=["Modal confirmations and short focused tasks that must finish before going back."],
    avoid=["Information people need to compare with the page behind: use a drawer or inline panel."],
    how=["Use the native element: `<dialog class=\"orca-dialog\" aria-labelledby=…>` opened with `showModal()`; `::backdrop` is styled.",
         "Non-native overlays: `<div class=\"orca-backdrop\"></div>` (`--contained` to stay in a parent).",
         "Body padding 24px; actions at the bottom; Escape and a Cancel button close it."],
    a11y=["`showModal()` traps focus and restores it on close; return focus to the opener."],
    classes=[".orca-dialog", ".orca-backdrop", ".orca-backdrop--contained"], tokens=["bg-overlay", "bg-elevated", "shadow-dragged", "layer-dialog"],
    laws=["restorff", "doherty", "B13"],
    examples=[("Dialog", """<button class="orca-button" type="button" onclick="this.nextElementSibling.showModal()">Open dialog</button>
<dialog class="orca-dialog" aria-labelledby="dlg-demo-title">
  <form method="dialog" style="padding: var(--orca-space-24)" class="orca-stack">
    <h2 class="orca-dialog-title" id="dlg-demo-title">Delete Harbour at dusk?</h2>
    <p class="orca-p">It is removed from every album and its share links stop working.</p>
    <div class="orca-row"><button class="orca-button orca-button--danger" type="submit" value="delete">Delete image</button><button class="orca-button" type="submit" value="cancel" autofocus>Cancel</button></div>
  </form>
</dialog>""")],
    guide=["Dialog backdrop"],
))

add(Element(
    "drawer-backdrop", "Drawer backdrop", C,
    "The scrim behind a side drawer; pressing it closes the drawer.",
    why="The scrim shows the drawer sits above the page and offers a large, familiar target to dismiss it (Fitts's law, Jakob's law).",
    when=["Behind the filter drawer (page filters always open in a right drawer) and phone navigation drawers."],
    how=["With the `drawer` pattern (`<dialog class=\"orca-drawer\" data-orca-light-dismiss>`), the native `::backdrop` is this scrim: nothing more to write.",
         "Non-native overlays: `<div class=\"orca-scrim\" data-close></div>` before the drawer; `--contained` keeps it inside a positioned parent.",
         "Clicking the scrim must do what the drawer's Close button does, and so must Escape."],
    classes=[".orca-scrim", ".orca-scrim--contained"], tokens=["bg-overlay", "layer-drawer"],
    laws=["fitts", "jakob"],
    examples=[("Contained scrim", """<div style="position: relative; height: 8rem; overflow: hidden; border: var(--orca-border-width) solid var(--orca-border)">
  <p class="orca-p" style="padding: var(--orca-space-16)">Page content</p>
  <div class="orca-scrim orca-scrim--contained"></div>
  <aside class="orca-elevation-2" style="position: absolute; top: 0; bottom: 0; right: 0; width: 60%; padding: var(--orca-space-16); z-index: calc(var(--orca-layer-drawer) + 1)"><p class="orca-dialog-title">Filters</p></aside>
</div>""")],
    guide=["Drawer backdrop"],
))

add(Element(
    "popover", "Popover surface", C,
    "A raised surface anchored below a control, holding a menu, options or a short form.",
    why="A surface that opens next to its control keeps the choice where the eye already is (Fitts's law) and lifts above the page with the dropdown layer and elevation (Practical UI C12).",
    when=["Menus, option lists and pickers that open from a button or field."],
    avoid=["Long forms or content that needs scrolling twice: use a dialog or drawer."],
    how=["Wrap the control and the surface in `<div class=\"orca-anchor\">`; the surface is `<div class=\"orca-popover\">` (or a `<ul>` of options), hidden with `hidden` until opened.",
         "`--end` aligns it to the end of the control; `--up` opens it above when there is no room below."],
    classes=[".orca-anchor", ".orca-anchor--block", ".orca-popover", ".orca-popover--end", ".orca-popover--up"],
    tokens=["bg-elevated", "shadow-elevated", "layer-dropdown"],
    laws=["fitts", "C12"],
    examples=[("Popover", """<div class="orca-anchor" style="min-height: 7rem">
  <button class="orca-button" type="button" aria-expanded="true" aria-controls="pop-demo">Open</button>
  <div class="orca-popover" id="pop-demo"><p class="orca-p" style="padding: var(--orca-space-8) var(--orca-space-12)">A short note or a list of options.</p></div>
</div>""")],
    guide=[],
))


add(Element(
    "primary-navigation", "Primary navigation", C,
    "Top-bar links to the product's main sections.",
    why="A short, always-visible set of sections in the familiar top position lets people know where they are and where they can go (Jakob's law); the 3px bar marks the current section without colour alone (C03).",
    when=["Products with 2 to about 6 top-level sections."],
    avoid=["More sections: use the sidebar."],
    how=["`<nav aria-label=\"Main\"><ul class=\"orca-topnav\">` with links; the current link gets `aria-current=\"page\"` (or `\"true\"` for a section).",
         "Use nouns people know ('Videos', 'Reports'). Icons are optional, never alone.",
         "Below 1036px, move the links into the sidebar drawer (pattern level)."],
    classes=[".orca-topnav"],
    laws=["jakob", "C03", "hick"],
    examples=[("Top-bar links", """<nav aria-label="Main"><ul class="orca-topnav" style="min-height: var(--orca-nav-height)">
  <li><a href="#" aria-current="page">Dashboard</a></li><li><a href="#">Videos</a></li><li><a href="#">Reports</a></li><li><a href="#">Alerts</a></li>
</ul></nav>""")],
    guide=["Primary navigation"],
    source="ORCA",
))


add(Element(
    "roadmap", "Roadmap", C,
    "Lanes of themes or teams across quarters or months, with each item in its planned period.",
    why="A roadmap communicates intent, not dates: coarse periods (Now, Next, Later or quarters) set honest expectations (Peak–end rule), and lanes group work by theme (Practical UI L01, grouping).",
    when=["Product and rollout plans shared with stakeholders."],
    avoid=["Day-level scheduling: use a Gantt chart."],
    how=["`<div class=\"orca-roadmap\" style=\"--orca-cols: 4\">`: a corner then `.orca-roadmap__head` per period (current one `is-now`), then per lane `.orca-roadmap__lane` and one `.orca-roadmap__cell` per period holding `.orca-roadmap__item` links (`--orca-event` for the theme colour)."],
    classes=[".orca-roadmap", ".orca-roadmap__head", ".orca-roadmap__lane", ".orca-roadmap__cell", ".orca-roadmap__item"],
    apis=[ApiReference("--orca-cols", "Sets the number of roadmap periods; the default is 4.", "positive-integer"),
          ApiReference("--orca-event", "Sets an item's raw chart color for its theme lane.", "chart-values"),
          ApiReference("--orca-span", "Sets how many roadmap periods a spanning item covers; the default is 1.", "positive-integer")],
    laws=["L01", "peak-end"],
    examples=[("2026–27", """<div class="orca-table-wrap"><div class="orca-roadmap" style="--orca-cols: 4"><span></span><span class="orca-roadmap__head">Q3 2026</span><span class="orca-roadmap__head is-now">Q4 2026</span><span class="orca-roadmap__head">Q1 2027</span><span class="orca-roadmap__head">Q2 2027</span>
  <span class="orca-roadmap__lane">Counting</span><div class="orca-roadmap__cell"><a class="orca-roadmap__item" href="#" style="--orca-event: var(--orca-chart-1)">Zone counts</a></div><div class="orca-roadmap__cell"><a class="orca-roadmap__item" href="#" style="--orca-event: var(--orca-chart-1)">Dwell time</a></div><div class="orca-roadmap__cell"><a class="orca-roadmap__item" href="#" style="--orca-event: var(--orca-chart-1)">Queue length</a></div><div class="orca-roadmap__cell"></div>
  <span class="orca-roadmap__lane">Sites</span><div class="orca-roadmap__cell"></div><div class="orca-roadmap__cell"><a class="orca-roadmap__item" href="#" style="--orca-event: var(--orca-chart-3)">Warehouse live</a><a class="orca-roadmap__item" href="#" style="--orca-event: var(--orca-chart-3)">Car park live</a></div><div class="orca-roadmap__cell"><a class="orca-roadmap__item" href="#" style="--orca-event: var(--orca-chart-3)">Second city</a></div><div class="orca-roadmap__cell"></div></div></div>""")],
    guide=["Roadmap"],
    source="ORCA",
))
