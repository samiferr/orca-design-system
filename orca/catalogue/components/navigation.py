from ..registry import add, category
from . import Component

C = category(
    "navigation", "Navigation",
    "How people move between pages. The current location is marked with aria-current and a shape, not colour alone.",
    level="component",
)

add(Component(
    "utility-navigation", "Utility navigation", C,
    "Help, notifications and the user chip at the end of the top bar.",
    why="Account and help live in the top-right corner of almost every product (Jakob's law); grouping them separates personal tools from sections (Miller's law).",
    when=["End of the top bar on every signed-in page."],
    how=["`<ul class=\"orca-utility-nav\">` with icon buttons (each with `aria-label`; the notifications one with a count) and the user chip.",
         "Use dense icon buttons on desktop; they grow to 44px on touch."],
    classes=[".orca-utility-nav"],
    laws=["jakob", "miller"],
    uses=["icon-button", "count-badge", "user-chip"],
    related=["user-chip"],
    examples=[("Utility links", """<ul class="orca-utility-nav">
  <li><a class="orca-icon-button" href="#" aria-label="Help">{% icon "help" %}</a></li>
  <li><a class="orca-icon-button orca-has-count" href="#" aria-label="Notifications, 3 unread">{% icon "notifications" %}<span class="orca-count" aria-hidden="true">3</span></a></li>
  <li><div class="orca-anchor">
    <button class="orca-user-chip" type="button" aria-haspopup="menu" aria-expanded="false" aria-controls="un-menu" data-orca-menu><span class="orca-avatar orca-avatar--s" aria-hidden="true">AL</span><span class="orca-user-chip__text"><span class="orca-user-chip__name">Ada Lovelace</span><span class="orca-user-chip__role">Administrator</span></span>{% icon "chevron-down" size="xs" %}</button>
    <ul class="orca-popover orca-popover--end" role="menu" id="un-menu" hidden>
      <li role="none"><a class="orca-menu__item" role="menuitem" href="#">{% icon "user" %}Profile</a></li>
      <li role="separator" class="orca-menu__separator"></li>
      <li role="none"><a class="orca-menu__item" role="menuitem" href="#">{% icon "log-out" %}Sign out</a></li>
    </ul>
  </div></li>
</ul>""")],
    guide=["Utility navigation"],
))

add(Component(
    "sidebar-link", "Sidebar link", C,
    "One sidebar destination: icon, label and optional count.",
    why="A consistent row (icon, label, count) is scanned quickly and its full width is the target (Fitts's law); the current page gets a fill and a 3px bar.",
    when=["Every sidebar item."],
    how=["`<a class=\"orca-side-link\" href=…>{% templatetag openblock %} icon … {% templatetag closeblock %}<span class=\"orca-side-link__label\">Videos</span><span class=\"orca-count orca-count--neutral\">12</span></a>` inside `<ul class=\"orca-side-nav\">`.",
         "`aria-current=\"page\"` on the current link; `--l2` for a nested link.",
         "Labels never wrap; long ones are cut with an ellipsis and get a `title`."],
    classes=[".orca-side-nav", ".orca-side-link", ".orca-side-link__label", ".orca-side-link--l2"],
    laws=["fitts", "C03", "jakob"],
    uses=["icon", "count-badge"],
    examples=[("Side links", """<nav aria-label="Sections" style="max-width: 15rem; background: var(--orca-bg-alt)"><ul class="orca-side-nav">
  <li><a class="orca-side-link" href="#">{% icon "home" %}<span class="orca-side-link__label">Dashboard</span></a></li>
  <li><a class="orca-side-link" href="#" aria-current="page">{% icon "snapshot" %}<span class="orca-side-link__label">Videos</span><span class="orca-count orca-count--neutral">12</span></a></li>
  <li><a class="orca-side-link orca-side-link--l2" href="#"><span class="orca-side-link__label">Media servers</span></a></li>
  <li><a class="orca-side-link" href="#">{% icon "notifications" %}<span class="orca-side-link__label">Alerts</span><span class="orca-count">3</span></a></li>
</ul></nav>""")],
    guide=["Sidebar link"], source="Tangerine",
))

add(Component(
    "breadcrumbs", "Breadcrumbs", C,
    "The path from the top level down to the current page.",
    why="Breadcrumbs show where a page sits and offer one-click routes upward (Jakob's law); the list structure is announced as 'list, 3 items'.",
    when=["Pages two or more levels deep (Site › Building › Video)."],
    avoid=["Flat products, or instead of a back link in a linear flow."],
    how=["`<nav class=\"orca-breadcrumbs\" aria-label=\"Breadcrumb\"><ol>` with links, the last item a `<span aria-current=\"page\">`.",
         "Separators come from CSS and mirror in right-to-left languages.",
         "On phones, show only the parent as a back link when space is short."],
    classes=[".orca-breadcrumbs"],
    laws=["jakob", "postel"],
    uses=["text-link"],
    examples=[("Breadcrumbs", """<nav class="orca-breadcrumbs" aria-label="Breadcrumb"><ol>
  <li><a class="orca-link" href="#">Sites</a></li><li><a class="orca-link" href="#">North building</a></li><li><span aria-current="page">Entrance A</span></li>
</ol></nav>""")],
    guide=["Breadcrumbs"],
))

add(Component(
    "pagination", "Pagination", C,
    "Previous, page numbers with gaps, next, and a summary of what is shown.",
    why="Numbered pages tell people how much there is and let them jump (Miller's law); gaps keep the control short (Hick's law); big targets avoid mis-taps (Fitts's law).",
    when=["Lists and tables with more than one page."],
    avoid=["Feeds people read continuously: use 'Load more'."],
    how=["Django: `{% orca_pagination page_obj noun=\"videos\" %}` keeps the other query parameters (filters, sort).",
         "Markup: `<nav class=\"orca-pagination\" aria-label=\"Pages\"><ul>` of `.orca-page-link` links; current with `aria-current=\"page\"`; disabled ends with `aria-disabled=\"true\"`; gaps are `.orca-page-gap`.",
         "Number links carry `aria-label=\"Page 7\"`."],
    classes=[".orca-pagination", ".orca-page-link"],
    laws=["miller", "hick", "fitts"],
    uses=["pagination-gap", "icon"],
    examples=[("Pagination", """<nav class="orca-pagination" aria-label="Pages"><ul>
  <li><a class="orca-page-link" href="#" rel="prev">{% icon "chevron-left" %}<span>Previous</span></a></li>
  <li><a class="orca-page-link" href="#" aria-label="Page 1">1</a></li><li><span class="orca-page-gap" aria-hidden="true">…</span></li>
  <li><a class="orca-page-link" href="#" aria-label="Page 6">6</a></li><li><a class="orca-page-link" href="#" aria-current="page" aria-label="Page 7, current">7</a></li><li><a class="orca-page-link" href="#" aria-label="Page 8">8</a></li>
  <li><span class="orca-page-gap" aria-hidden="true">…</span></li><li><a class="orca-page-link" href="#" aria-label="Page 16">16</a></li>
  <li><a class="orca-page-link" href="#" rel="next"><span>Next</span>{% icon "chevron-right" %}</a></li>
</ul></nav>""")],
    guide=["Pagination", "Pagination link"],
    related=["pagination-summary", "table-pager"],
))

add(Component(
    "pagination-summary", "Pagination summary", C,
    "'Showing 121–140 of 312 videos': which part of the list is on screen.",
    why="A count anchors people in a long list and confirms filters worked (Miller's law, Peak–end rule).",
    when=["Above or below any paginated list; alone when there is one page."],
    how=["`<p class=\"orca-pagination-summary\">Showing 121–140 of 312 videos</p>`, with an en dash and grouping separators.",
         "No results: say 'No videos match these filters' and show an empty state below."],
    classes=[".orca-pagination-summary"],
    laws=["miller", "W11"],
    uses=["tabular-number"],
    examples=[("Summary", """<p class="orca-pagination-summary">Showing <span class="orca-num">121–140</span> of <span class="orca-num">312</span> videos</p>""")],
    guide=["Pagination summary"],
))

add(Component(
    "table-pager", "Table pager", C,
    "A compact pager under a table: rows per page, range shown, previous and next.",
    why="Dense data screens need paging in a small space near the rows (Practical UI L14) and a choice of page size for different tasks (Tesler's law).",
    when=["Footers of data tables and table cards."],
    how=["`<div class=\"orca-table-pager\">`: a label with a dense select of sizes (20, 50, 100), the range summary, and `.orca-table-pager__nav` with two icon buttons.",
         "Disable previous on the first page and next on the last. Keep page sizes small so pages load fast."],
    classes=[".orca-table-pager", ".orca-table-pager__nav"],
    laws=["L14", "tesler", "doherty"],
    uses=["select", "icon-button", "pagination-summary", "icon"],
    examples=[("Pager", """<div class="orca-table-pager" style="border: var(--orca-border-width) solid var(--orca-border)">
  <label>Rows per page <select class="orca-select orca-select--dense"><option>20</option><option selected>50</option><option>100</option></select></label>
  <span class="orca-pagination-summary"><span class="orca-num">51–100</span> of <span class="orca-num">312</span></span>
  <span class="orca-table-pager__nav"><a class="orca-icon-button orca-icon-button--dense" href="#" aria-label="Previous page">{% icon "chevron-left" %}</a><a class="orca-icon-button orca-icon-button--dense" href="#" aria-label="Next page">{% icon "chevron-right" %}</a></span>
</div>"""),
              ("Without page sizes", """<div class="orca-table-pager" style="border: var(--orca-border-width) solid var(--orca-border)">
  <span class="orca-pagination-summary"><span class="orca-num">51–100</span> of <span class="orca-num">312</span></span>
  <span class="orca-table-pager__nav"><a class="orca-icon-button orca-icon-button--dense" href="#" aria-label="Previous page">{% icon "chevron-left" %}</a><a class="orca-icon-button orca-icon-button--dense" href="#" aria-label="Next page">{% icon "chevron-right" %}</a></span>
</div>""")],
    guide=["Table pager"],
))

add(Component(
    "tab-bar", "Tab bar", C,
    "Tabs that switch between views of one object, in place or by page.",
    why="Tabs split related content into chunks people can switch between without losing context (Miller's law); the convention is universal (Jakob's law).",
    when=["2 to about 7 views of one thing: Overview, Zones, Recordings."],
    avoid=["Steps of a process: use steps.", "Unrelated destinations: use navigation."],
    how=["In-page: `<div class=\"orca-tabs\"><div class=\"orca-tabs__list\" role=\"tablist\" data-orca-tabs aria-label=…>` of `<button class=\"orca-tab\" role=\"tab\" aria-selected aria-controls>`; panels `role=\"tabpanel\"` with `hidden`.",
         "By page (server-rendered): `<nav class=\"orca-tabs__list\">` of `<a class=\"orca-tab\" aria-current=\"page\">` links.",
         "orca.js adds arrow keys, Home and End. On narrow screens the list scrolls sideways."],
    classes=[".orca-tabs", ".orca-tabs__list", ".orca-tab", ".orca-tabs__panel", ".orca-tabs--brand"],
    laws=["miller", "jakob"],
    uses=["count-badge"],
    examples=[("In-page tabs", """<div class="orca-tabs">
  <div class="orca-tabs__list" role="tablist" aria-label="Video" data-orca-tabs>
    <button class="orca-tab" role="tab" type="button" id="tb-1" aria-controls="tp-1" aria-selected="true">Overview</button>
    <button class="orca-tab" role="tab" type="button" id="tb-2" aria-controls="tp-2" aria-selected="false">Zones<span class="orca-count orca-count--neutral">2</span></button>
    <button class="orca-tab" role="tab" type="button" id="tb-3" aria-controls="tp-3" aria-selected="false">Recordings</button>
  </div>
  <div class="orca-tabs__panel" role="tabpanel" id="tp-1" aria-labelledby="tb-1" tabindex="0"><p class="orca-p">Counting since 3 March. 12,480 people this week.</p></div>
  <div class="orca-tabs__panel" role="tabpanel" id="tp-2" aria-labelledby="tb-2" tabindex="0" hidden><p class="orca-p">2 zones: Door line, Staff area.</p></div>
  <div class="orca-tabs__panel" role="tabpanel" id="tp-3" aria-labelledby="tb-3" tabindex="0" hidden><p class="orca-p">No recordings in the last 24 hours.</p></div>
</div>"""),
              ("Tabs by page", """<nav class="orca-tabs__list" aria-label="North building"><a class="orca-tab" href="#" aria-current="page">Overview</a><a class="orca-tab" href="#">Videos</a><a class="orca-tab" href="#">Zones</a></nav>""")],
    guide=["Tab bar"], source="Tangerine",
    related=["child-tabs"],
))

add(Component(
    "child-tabs", "Child tabs (with counts)", C,
    "Page tabs on a parent record, one per kind of child, each with a count.",
    why="Counts tell people where the content is before they click (Practical UI S06) and turn empty tabs into information instead of a surprise.",
    when=["A parent record's page with lists of children (a site's videos, zones, users)."],
    how=["`<nav class=\"orca-tabs__list\" aria-label=…>` of `<a class=\"orca-tab\">Videos <span class=\"orca-count orca-count--neutral\">12</span></a>`; current tab `aria-current=\"page\"`.",
         "Keep the parent summary above the tabs so context stays visible."],
    classes=[".orca-tabs__list", ".orca-tab"],
    laws=["S06", "miller"],
    uses=["count-badge"],
    related=["tab-bar"],
    examples=[("Child tabs", """<nav class="orca-tabs__list" aria-label="North building">
  <a class="orca-tab" href="#">Overview</a>
  <a class="orca-tab" href="#" aria-current="page">Videos <span class="orca-count orca-count--neutral">12</span></a>
  <a class="orca-tab" href="#">Zones <span class="orca-count orca-count--neutral">5</span></a>
  <a class="orca-tab" href="#">Users <span class="orca-count orca-count--neutral">0</span></a>
</nav>""")],
    guide=["Child tabs (with counts)"],
))

add(Component(
    "bottom-navigation", "Bottom navigation bar", C,
    "3 to 5 main sections as icon-and-label buttons fixed to the bottom of phone screens.",
    why="The bottom of a phone is in thumb reach (Fitts's law) and the pattern is familiar from mobile platforms (Jakob's law); labels keep icons unambiguous (Hick's law).",
    when=["Phone layouts with 3 to 5 often-used main sections."],
    avoid=["Desktop, or more than 5 sections."],
    how=["`<nav class=\"orca-bottom-nav\" aria-label=\"Main\">` with links containing an icon and a short label; current link `aria-current=\"page\"`.",
         "Add bottom padding so content is not hidden behind it (it includes the safe area).",
         "Show it below 620px only; on wider screens use the sidebar or top bar."],
    classes=[".orca-bottom-nav", ".orca-bottom-nav--static"],
    laws=["fitts", "jakob", "hick"],
    uses=["icon", "count-badge"],
    examples=[("Bottom bar (shown in place)", """<nav class="orca-bottom-nav orca-bottom-nav--static" aria-label="Main" style="max-width: 24rem">
  <a href="#" aria-current="page">{% icon "home" %}Home</a><a href="#">{% icon "snapshot" %}Videos</a><a href="#">{% icon "notifications" %}Alerts<span class="orca-count" aria-label="3 new">3</span></a><a href="#">{% icon "user" %}Profile</a>
</nav>""")],
    guide=["Bottom navigation bar"],
))

add(Component(
    "nav-tree", "Nav tree", C,
    "Collapsible groups of navigation links for large hierarchies.",
    why="Grouping many destinations into named sections keeps a long navigation scannable (Miller's law) and shows only what is relevant (Practical UI S04).",
    when=["Sidebars and documentation with more than about 12 grouped destinations."],
    how=["`<nav aria-label=…><ul class=\"orca-nav-tree\">` with `<details>` sections: `<summary>` (icon on first-level parents, name, optional count, small chevron at the end) and a `<ul>` of leaf links.",
         "Open the section that contains the current page; leaves use `aria-current=\"page\"`.",
         "First-level parents start with an icon (`{% templatetag openblock %} icon \"name\" {% templatetag closeblock %}`). The chevron (`size=\"xs\"`) points right when closed and down when open.",
         "Nest a second level of details without icons for sub-sections; avoid a third."],
    classes=[".orca-nav-tree"],
    laws=["miller", "S04"],
    uses=["chevron", "count-badge", "icon"],
    examples=[("Tree", """<nav aria-label="Settings" style="max-width: 16rem"><ul class="orca-nav-tree">
  <li><details open><summary>{% icon "settings" %}Organisation<span class="orca-count orca-count--neutral">3</span><span class="orca-chevron">{% icon "chevron-down" size="xs" %}</span></summary>
    <ul><li><a href="#">Profile</a></li><li><a href="#" aria-current="page">Users</a></li><li><a href="#">Billing</a></li></ul></details></li>
  <li><details><summary>{% icon "snapshot" %}Devices<span class="orca-count orca-count--neutral">2</span><span class="orca-chevron">{% icon "chevron-down" size="xs" %}</span></summary>
    <ul><li><a href="#">Videos</a></li><li><a href="#">Media servers</a></li></ul></details></li>
</ul></nav>""")],
    guide=["Nav tree (collapsible sections)", "Tree leaf"],
))

add(Component(
    "back-link", "Back link", C,
    "A link to the previous level, above the page title.",
    why="A visible way back near the top keeps people oriented, especially on phones where breadcrumbs do not fit (Jakob's law, Practical UI B09).",
    when=["Detail and form pages reached from a list; steps of a flow."],
    how=["`<a class=\"orca-back-link\" href=…>{% templatetag openblock %} icon \"chevron-left\" {% templatetag closeblock %}Back to videos</a>` above the title.",
         "Name the destination ('Back to videos'), not just 'Back'. Link to the real parent, not `history.back()`, so it works from a shared link."],
    classes=[".orca-back-link"],
    laws=["jakob", "B09", "W14"],
    uses=["icon"],
    examples=[("Back link", """<a class="orca-back-link" href="#">{% icon "chevron-left" size="xs" %}Back to videos</a>""")],
    guide=["Back link"],
))

add(Component(
    "view-toggle", "View toggle (cards, table)", C,
    "A segmented control that switches a collection between cards and a table.",
    why="Cards suit browsing with images; tables suit comparing values. Letting people choose moves the decision to them (Tesler's law), and the segmented shape shows both options at once (Practical UI R11).",
    when=["Collections where both browsing and comparing are common."],
    how=["Links (server-rendered): `<nav class=\"orca-segmented\" aria-label=\"View\">` of `<a class=\"orca-segmented__item\" aria-current=\"page\">` with icon + label.",
         "In place: radios inside `<fieldset class=\"orca-segmented\">` labels.",
         "Remember the choice per user; default to cards on phones."],
    classes=[".orca-segmented", ".orca-segmented__item", ".orca-segmented--dense"],
    laws=["tesler", "R11"],
    uses=["segmented-control", "icon"],
    examples=[("View toggle", """<nav class="orca-segmented orca-segmented--dense" aria-label="View">
  <a class="orca-segmented__item" href="#" aria-current="page">{% icon "grid" %}Cards</a>
  <a class="orca-segmented__item" href="#">{% icon "list" %}Table</a>
</nav>""")],
    guide=["View toggle (cards, table)"],
))

add(Component(
    "settings-toggle", "Settings toggle", C,
    "An icon button that opens the display settings panel (theme, density).",
    why="Display preferences are needed rarely, so they sit behind one familiar icon (Hick's law, S04) that states its state with aria-expanded.",
    when=["Top bar or page head of products with display settings."],
    how=["`<button class=\"orca-icon-button\" type=\"button\" aria-label=\"Display settings\" aria-expanded=\"false\" aria-controls=\"panel-id\" data-orca-disclose>{% templatetag openblock %} icon \"sliders\" {% templatetag closeblock %}</button>`.",
         "The panel is a separate pattern (settings panel) and can hold the theme toggle."],
    classes=[".orca-icon-button"],
    laws=["hick", "S04"],
    uses=["icon-button", "icon"],
    related=["theme-toggle"],
    examples=[("Settings toggle", """<button class="orca-icon-button orca-icon-button--outlined" type="button" aria-label="Display settings" aria-expanded="false" aria-controls="st-panel" data-orca-disclose>{% icon "sliders" %}</button>
<div id="st-panel" hidden style="margin-top: var(--orca-space-8); padding: var(--orca-space-16); max-width: 22rem" class="orca-elevation-2">
  <fieldset class="orca-segmented" data-orca-theme-choice><legend class="orca-label">Theme</legend>
    <label class="orca-segmented__item"><input type="radio" name="st-theme" value="auto" checked>Auto</label><label class="orca-segmented__item"><input type="radio" name="st-theme" value="light">Light</label><label class="orca-segmented__item"><input type="radio" name="st-theme" value="dark">Dark</label>
  </fieldset>
</div>""")],
    guide=["Settings toggle"],
))

add(Component(
    "create-button", "Create button (floating on phones)", C,
    "The page's create action: a primary button in the page head that floats on phones.",
    why="On desktop the create action belongs beside the title; on phones it must stay in thumb reach while scrolling (Fitts's law). One element serves both so the action is never duplicated.",
    when=["List pages with one create action (Add video, New report)."],
    how=["`<a class=\"orca-button orca-button--primary orca-create\" href=…>{% templatetag openblock %} icon \"plus\" {% templatetag closeblock %}Add video</a>` in the page head.",
         "Below 620px it floats at the bottom right (respecting safe areas); `.orca-create--static` keeps examples in normal flow. Add 5rem of bottom padding so it never covers the last row."],
    classes=[".orca-create", ".orca-create--static"],
    laws=["fitts", "restorff", "B03"],
    uses=["button", "icon"],
    examples=[("Create button", """<a class="orca-button orca-button--primary orca-create orca-create--static" href="#">{% icon "plus" %}Add video</a>""")],
    guide=["Create button (floating on phones)"],
))
