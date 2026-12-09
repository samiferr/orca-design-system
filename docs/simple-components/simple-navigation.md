# Navigation

Links that move between pages and views: primary and utility navigation, breadcrumbs, pagination, back links and view switches.

## Primary navigation

`id: primary-navigation` · level: simple components · source: ORCA

Top-bar links to the product's main sections.

Built from: `text-link`

Composition: Top-bar links to the product's main sections. Primary navigation is a simple component composed of 1 primitive: Text link. It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Primary navigation"] {
    <<simple component>>
  }
  class n1["Text link"] {
    <<primitive>>
  }
  n0 *-- "1" n1
```

### General description

A row of links, usually across the top of a site or app, that leads to its main sections. It is always visible so people know where they are.

#### Use cases

- Switching between the main areas of a website or application.
- Showing the current section on every page.
- Giving first-time visitors a quick overview of what the product offers.

#### When not to use it

- Many top-level sections that do not fit in one row: use a sidebar or a grouped menu.
- Steps of a single task: use a stepper or back and next buttons.

#### Best practices

- Keep to a handful of clear, short labels.
- Mark the current section visibly, not by colour alone.
- Use the same links in the same order on every page.
- Collapse to a menu on small screens.

### When to use

- Products with 2 to about 6 top-level sections.

### When not to use

- More sections: use the sidebar.

### How to use

- `<nav aria-label="Main"><ul class="orca-topnav">` with links; the current link gets `aria-current="page"` (or `"true"` for a section).
- Use nouns people know ('Videos', 'Reports'). Icons are optional, never alone.
- Below 1036px, move the links into the sidebar drawer (pattern level).

#### Example: Top-bar links

```django
<nav aria-label="Main">
  <ul class="orca-topnav" style="min-height: var(--orca-nav-height)">
    <li>
      <a href="#" aria-current="page">Dashboard</a>
    </li>
    <li>
      <a href="#">Videos</a>
    </li>
    <li>
      <a href="#">Reports</a>
    </li>
    <li>
      <a href="#">Alerts</a>
    </li>
  </ul>
</nav>
```

**Classes:** `.orca-topnav`

**Principles applied:** Jakob's law: work the way products people already know work; Practical UI C03: Communicate meaning beyond colour; Hick's law: fewer, clearer choices mean faster decisions

**ORCA guide items covered:** Primary navigation

---

## Utility navigation

`id: utility-navigation` · level: simple components · source: ORCA

Help, notifications and the user chip at the end of the top bar.

Built from: `icon-button`, `count-badge`, `avatar`

Composition: Help, notifications and the user chip at the end of the top bar. Utility navigation is a simple component composed of 3 primitives: Icon button, Count badge and Avatar. It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Utility navigation"] {
    <<simple component>>
  }
  class n1["Icon button"] {
    <<primitive>>
  }
  class n2["Count badge"] {
    <<primitive>>
  }
  class n3["Avatar"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
  n0 *-- "1" n3
```

### General description

A small group of links and buttons, usually at the far end of the header, for account, help, notifications and other tools that are not main sections.

#### Use cases

- Opening the user account menu or signing out.
- Showing notifications and a help link.
- Offering search, language or settings shortcuts in the header.

#### When not to use it

- Main sections of the product: put them in the primary navigation.
- Long lists of options: use a menu or a settings page.

#### Best practices

- Keep it to a few well-known items.
- Place it in the same corner on every page.
- Give icon-only items a text label for screen readers.
- Show a count only when something needs attention.

### When to use

- End of the top bar on every signed-in page.

### How to use

- `<ul class="orca-utility-nav">` with icon buttons (each with `aria-label`; the notifications one with a count) and the user chip.
- Use dense icon buttons on desktop; they grow to 44px on touch.

#### Example: Utility links

```django
<ul class="orca-utility-nav">
  <li>
    <a class="orca-icon-button" href="#" aria-label="Help">
      {% icon "help" %}
    </a>
  </li>
  <li>
    <a class="orca-icon-button orca-has-count" href="#" aria-label="Notifications, 3 unread">
      {% icon "notifications" %}
      <span class="orca-count" aria-hidden="true">3</span>
    </a>
  </li>
  <li>
    <button class="orca-user-chip" type="button" aria-haspopup="menu" aria-expanded="false">
      <span class="orca-avatar orca-avatar--s" aria-hidden="true">AL</span>
      <span class="orca-user-chip__text">
        <span class="orca-user-chip__name">Ada Lovelace</span>
        <span class="orca-user-chip__role">Administrator</span>
      </span>
    </button>
  </li>
</ul>
```

**Classes:** `.orca-utility-nav`

**Principles applied:** Jakob's law: work the way products people already know work; Miller's law: chunk information so working memory is not overloaded

**Related:** `user-chip`

**ORCA guide items covered:** Utility navigation

---

## Sidebar link

`id: sidebar-link` · level: simple components · source: Tangerine

One sidebar destination: icon, label and optional count.

Built from: `icon`, `count-badge`

Composition: One sidebar destination: icon, label and optional count. Sidebar link is a simple component composed of 2 primitives: Icon and Count badge. It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Sidebar link"] {
    <<simple component>>
  }
  class n1["Icon"] {
    <<primitive>>
  }
  class n2["Count badge"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
```

### General description

One link in a vertical navigation list at the side of a page, usually with an icon, a label and sometimes a count of items.

#### Use cases

- Moving between sections of an app with many areas.
- Showing how many items wait in a section, such as unread alerts.
- Grouping related pages under a nested link.

#### When not to use it

- A short list of 2 to 5 sections: top navigation is simpler.
- Actions that change data: use a button, not a link.

#### Best practices

- Write short labels that fit on one line.
- Highlight the current page with more than colour.
- Make the whole row clickable, not just the text.
- Keep icons consistent and always paired with a label.

### When to use

- Every sidebar item.

### How to use

- `<a class="orca-side-link" href=…>{% icon … %}<span class="orca-side-link__label">Videos</span><span class="orca-count orca-count--neutral">12</span></a>` inside `<ul class="orca-side-nav">`.
- `aria-current="page"` on the current link; `--l2` for a nested link.
- Labels never wrap; long ones are cut with an ellipsis and get a `title`.

#### Example: Side links

```django
<nav aria-label="Sections" style="max-width: 15rem; background: var(--orca-bg-alt)">
  <ul class="orca-side-nav">
    <li>
      <a class="orca-side-link" href="#">
        {% icon "home" %}
        <span class="orca-side-link__label">Dashboard</span>
      </a>
    </li>
    <li>
      <a class="orca-side-link" href="#" aria-current="page">
        {% icon "snapshot" %}
        <span class="orca-side-link__label">Videos</span>
        <span class="orca-count orca-count--neutral">12</span>
      </a>
    </li>
    <li>
      <a class="orca-side-link orca-side-link--l2" href="#">
        <span class="orca-side-link__label">Media servers</span>
      </a>
    </li>
    <li>
      <a class="orca-side-link" href="#">
        {% icon "notifications" %}
        <span class="orca-side-link__label">Alerts</span>
        <span class="orca-count">3</span>
      </a>
    </li>
  </ul>
</nav>
```

**Classes:** `.orca-side-nav`, `.orca-side-link`, `.orca-side-link__label`, `.orca-side-link--l2`

**Principles applied:** Fitts's law: big, close, well-spaced targets are faster and safer; Practical UI C03: Communicate meaning beyond colour; Jakob's law: work the way products people already know work

**ORCA guide items covered:** Sidebar link

---

## Breadcrumbs

`id: breadcrumbs` · level: simple components · source: ORCA

The path from the top level down to the current page.

Built from: `text-link`, `chevron-separator`

Composition: The path from the top level down to the current page. Breadcrumbs is a simple component composed of 2 primitives: Text link and Chevron separator. It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Breadcrumbs"] {
    <<simple component>>
  }
  class n1["Text link"] {
    <<primitive>>
  }
  class n2["Chevron separator"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
```

### General description

A trail of links showing where the current page sits in the site, from the top level down. Each step links back to a higher level.

#### Use cases

- Helping people find their way in sites with deep levels.
- Jumping back up to a parent section in one click.
- Showing context on product, document or category pages.

#### When not to use it

- Sites with only one or two levels: a simple back link is enough.
- Showing the steps someone took or a process: use a stepper.

#### Best practices

- Show the real hierarchy, not the browsing history.
- Make the last item the current page and do not link it.
- Keep labels short and match page titles.
- Place the trail near the top of the page.

### When to use

- Pages two or more levels deep (Site › Building › Video).

### When not to use

- Flat products, or instead of a back link in a linear flow.

### How to use

- `<nav class="orca-breadcrumbs" aria-label="Breadcrumb"><ol>` with links, the last item a `<span aria-current="page">`.
- Separators come from CSS and mirror in right-to-left languages.
- On phones, show only the parent as a back link when space is short.

#### Example: Breadcrumbs

```django
<nav class="orca-breadcrumbs" aria-label="Breadcrumb">
  <ol>
    <li>
      <a href="#">Sites</a>
    </li>
    <li>
      <a href="#">North building</a>
    </li>
    <li>
      <span aria-current="page">Entrance A</span>
    </li>
  </ol>
</nav>
```

**Classes:** `.orca-breadcrumbs`

**Principles applied:** Jakob's law: work the way products people already know work; Postel's law: accept varied input, output reliable and accessible UI

**ORCA guide items covered:** Breadcrumbs

---

## Pagination

`id: pagination` · level: simple components · source: ORCA

Previous, page numbers with gaps, next, and a summary of what is shown.

Built from: `pagination-gap`, `icon`

Composition: Previous, page numbers with gaps, next, and a summary of what is shown. Pagination is a simple component composed of 2 primitives: Pagination gap (ellipsis) and Icon. It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Pagination"] {
    <<simple component>>
  }
  class n1["Pagination gap (ellipsis)"] {
    <<primitive>>
  }
  class n2["Icon"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
```

### General description

Controls that split a long list or set of results into numbered pages, with links to move to the previous, next or a specific page.

#### Use cases

- Browsing search results or long product lists.
- Moving through large tables of data.
- Letting people return to a known page of results.

#### When not to use it

- Short lists that fit on one screen: show everything.
- Endless feeds read in one pass: use infinite scroll or a load more button.

#### Best practices

- Show the current page clearly and mark it for screen readers.
- Make links big enough to tap.
- Keep the page in the web address so it can be shared.
- Use previous and next links as well as numbers.

### When to use

- Lists and tables with more than one page.

### When not to use

- Feeds people read continuously: use 'Load more'.

### How to use

- Django: `{% orca_pagination page_obj noun="videos" %}` keeps the other query parameters (filters, sort).
- Markup: `<nav class="orca-pagination" aria-label="Pages"><ul>` of `.orca-page-link` links; current with `aria-current="page"`; disabled ends with `aria-disabled="true"`; gaps are `.orca-page-gap`.
- Number links carry `aria-label="Page 7"`.

#### Example: Pagination

```django
<nav class="orca-pagination" aria-label="Pages">
  <ul>
    <li>
      <a class="orca-page-link" href="#" rel="prev">
        {% icon "chevron-left" %}
        <span>Previous</span>
      </a>
    </li>
    <li>
      <a class="orca-page-link" href="#" aria-label="Page 1">1</a>
    </li>
    <li>
      <span class="orca-page-gap" aria-hidden="true">…</span>
    </li>
    <li>
      <a class="orca-page-link" href="#" aria-label="Page 6">6</a>
    </li>
    <li>
      <a class="orca-page-link" href="#" aria-current="page" aria-label="Page 7, current">7</a>
    </li>
    <li>
      <a class="orca-page-link" href="#" aria-label="Page 8">8</a>
    </li>
    <li>
      <span class="orca-page-gap" aria-hidden="true">…</span>
    </li>
    <li>
      <a class="orca-page-link" href="#" aria-label="Page 16">16</a>
    </li>
    <li>
      <a class="orca-page-link" href="#" rel="next">
        <span>Next</span>
        {% icon "chevron-right" %}
      </a>
    </li>
  </ul>
</nav>
```

### Server code

What your views, forms, URLs or settings provide for this element.

#### View

```python
# videos/views.py
from django.views.generic import ListView

from .models import Video


class VideoList(ListView):
    model = Video
    paginate_by = 25          # gives the template page_obj
    # Template: {% orca_pagination page_obj noun="videos" %} — the links keep the other query
    # parameters (filters, sort) and the summary says "Showing 26–50 of 312 videos".
```

**Classes:** `.orca-pagination`, `.orca-page-link`

**Principles applied:** Miller's law: chunk information so working memory is not overloaded; Hick's law: fewer, clearer choices mean faster decisions; Fitts's law: big, close, well-spaced targets are faster and safer

**Related:** `pagination-summary`, `table-pager`

**ORCA guide items covered:** Pagination; Pagination link

---

## Pagination summary

`id: pagination-summary` · level: simple components · source: ORCA

'Showing 121–140 of 312 videos': which part of the list is on screen.

Built from: `tabular-number`

Composition: 'Showing 121–140 of 312 videos': which part of the list is on screen. Pagination summary is a simple component composed of 1 primitive: Tabular number. It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Pagination summary"] {
    <<simple component>>
  }
  class n1["Tabular number"] {
    <<primitive>>
  }
  n0 *-- "1" n1
```

### General description

A line of text that tells people which part of a list they are viewing and how many items there are in total, such as 'Showing 21 to 40 of 312'.

#### Use cases

- Confirming how many results a search or filter returned.
- Orienting people within a long paginated list.
- Showing a total next to page controls.

#### When not to use it

- Lists whose total is unknown or constantly changing: say 'many results' or use load more.
- Short lists on one page: a simple count is enough.

#### Best practices

- Use real numbers and group digits in long numbers.
- Update the text as soon as filters change.
- Say what the items are, such as videos or orders.
- Handle zero results with a clear message.

### When to use

- Above or below any paginated list; alone when there is one page.

### How to use

- `<p class="orca-pagination-summary">Showing 121–140 of 312 videos</p>`, with an en dash and grouping separators.
- No results: say 'No videos match these filters' and show an empty state below.

#### Example: Summary

```django
<p class="orca-pagination-summary">Showing 121–140 of 312 videos</p>
```

**Classes:** `.orca-pagination-summary`

**Principles applied:** Miller's law: chunk information so working memory is not overloaded; Practical UI W11: Make numbers scannable

**ORCA guide items covered:** Pagination summary

---

## Table pager

`id: table-pager` · level: simple components · source: ORCA

A compact pager under a table: rows per page, range shown, previous and next.

Built from: `select`, `icon-button`, `pagination-summary`

Composition: A compact pager under a table: rows per page, range shown, previous and next. Table pager is a simple component composed of 3 parts: Select (native), Icon button and Pagination summary. Pagination summary is itself composed of Tabular number. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 3 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Table pager"] {
    <<simple component>>
  }
  class n1["Select (native)"] {
    <<primitive>>
  }
  class n2["Icon button"] {
    <<primitive>>
  }
  class n3["Pagination summary"] {
    <<simple component>>
  }
  class n4["Tabular number"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
  n0 *-- "1" n3
  n3 *-- "1" n4
```

### General description

A compact set of controls beneath a data table that lets people choose how many rows to show per page and move between pages.

#### Use cases

- Browsing large data tables in admin screens.
- Letting people pick 20, 50 or 100 rows per page.
- Showing the range of rows currently displayed.

#### When not to use it

- Small tables that fit on one screen: show all rows.
- Card grids or content lists: use regular pagination or load more.

#### Best practices

- Put it directly below the table, close to the rows.
- Disable previous on the first page and next on the last.
- Offer a few sensible page sizes.
- Remember the chosen page size between visits.

### When to use

- Footers of data tables and table cards.

### How to use

- `<div class="orca-table-pager">`: a label with a dense select of sizes (20, 50, 100), the range summary, and `.orca-table-pager__nav` with two icon buttons.
- Disable previous on the first page and next on the last. Keep page sizes small so pages load fast.

#### Example: Pager

```django
<div class="orca-table-pager" style="border: var(--orca-border-width) solid var(--orca-border)">
  <label>Rows per page <select class="orca-select orca-select--dense"><option>20</option><option selected>50</option><option>100</option></select></label>
  <span class="orca-num">51–100 of 312</span>
  <span class="orca-table-pager__nav">
    <a class="orca-icon-button orca-icon-button--dense" href="#" aria-label="Previous page">
      {% icon "chevron-left" %}
    </a>
    <a class="orca-icon-button orca-icon-button--dense" href="#" aria-label="Next page">
      {% icon "chevron-right" %}
    </a>
  </span>
</div>
```

**Classes:** `.orca-table-pager`, `.orca-table-pager__nav`

**Principles applied:** Practical UI L14: Reduce travel between related actions; Tesler's law: move unavoidable complexity from the user to the system; Doherty threshold: respond within 400 ms; show progress for anything slower

**ORCA guide items covered:** Table pager

---

## Child tabs (with counts)

`id: child-tabs` · level: simple components · source: ORCA

Page tabs on a parent record, one per kind of child, each with a count.

Built from: `count-badge`

Composition: Page tabs on a parent record, one per kind of child, each with a count. Child tabs (with counts) is a simple component composed of 1 primitive: Count badge. It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Child tabs (with counts)"] {
    <<simple component>>
  }
  class n1["Count badge"] {
    <<primitive>>
  }
  n0 *-- "1" n1
```

### General description

Tabs on the page of a parent record, each leading to one kind of related item and showing how many it holds, such as Users (12).

#### Use cases

- Showing the lists that belong to an account, site or project.
- Letting people see at a glance which sections have content.
- Navigating between related lists without leaving the parent.

#### When not to use it

- Views that are not related items of one record: use plain tabs or navigation.
- Steps of a process: use a stepper.

#### Best practices

- Show a count so empty sections are clear before clicking.
- Keep the parent summary visible above the tabs.
- Order tabs by how often people use them.
- Mark the current tab with more than colour.

### When to use

- A parent record's page with lists of children (a site's videos, zones, users).

### How to use

- `<nav class="orca-tabs__list" aria-label=…>` of `<a class="orca-tab">Videos <span class="orca-count orca-count--neutral">12</span></a>`; current tab `aria-current="page"`.
- Keep the parent summary above the tabs so context stays visible.

#### Example: Child tabs

```django
<nav class="orca-tabs__list" aria-label="North building">
  <a class="orca-tab" href="#">Overview</a>
  <a class="orca-tab" href="#" aria-current="page">Videos <span class="orca-count orca-count--neutral">12</span></a>
  <a class="orca-tab" href="#">Zones <span class="orca-count orca-count--neutral">5</span></a>
  <a class="orca-tab" href="#">Users <span class="orca-count orca-count--neutral">0</span></a>
</nav>
```

**Classes:** `.orca-tabs__list`, `.orca-tab`

**Principles applied:** Practical UI S06: Make essential content visible or discoverable; Miller's law: chunk information so working memory is not overloaded

**Related:** `tab-bar`

**ORCA guide items covered:** Child tabs (with counts)

---

## Bottom navigation bar

`id: bottom-navigation` · level: simple components · source: ORCA

3 to 5 main sections as icon-and-label buttons fixed to the bottom of phone screens.

Built from: `icon`, `count-badge`

Composition: 3 to 5 main sections as icon-and-label buttons fixed to the bottom of phone screens. Bottom navigation bar is a simple component composed of 2 primitives: Icon and Count badge. It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Bottom navigation bar"] {
    <<simple component>>
  }
  class n1["Icon"] {
    <<primitive>>
  }
  class n2["Count badge"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
```

### General description

A bar fixed to the bottom of a phone screen with three to five main destinations, each shown as an icon with a short label.

#### Use cases

- Switching between the main areas of a mobile app or site.
- Making key destinations easy to reach with a thumb.
- Showing a badge for new items on a destination.

#### When not to use it

- Desktop screens: use a top bar or sidebar.
- More than five destinations: use a menu or a navigation drawer.

#### Best practices

- Pair every icon with a short label.
- Mark the current destination clearly.
- Keep the same items on every screen.
- Leave space for the bar so it does not cover content.

### When to use

- Phone layouts with 3 to 5 often-used main sections.

### When not to use

- Desktop, or more than 5 sections.

### How to use

- `<nav class="orca-bottom-nav" aria-label="Main">` with links containing an icon and a short label; current link `aria-current="page"`.
- Add bottom padding so content is not hidden behind it (it includes the safe area).
- Show it below 620px only; on wider screens use the sidebar or top bar.

#### Example: Bottom bar (shown in place)

```django
<nav class="orca-bottom-nav orca-bottom-nav--static" aria-label="Main" style="max-width: 24rem">
  <a href="#" aria-current="page">
    {% icon "home" %}
    Home
  </a>
  <a href="#">
    {% icon "snapshot" %}
    Videos
  </a>
  <a href="#">
    {% icon "notifications" %}
    Alerts
    <span class="orca-count" aria-label="3 new">3</span>
  </a>
  <a href="#">
    {% icon "user" %}
    Profile
  </a>
</nav>
```

**Classes:** `.orca-bottom-nav`, `.orca-bottom-nav--static`

**Principles applied:** Fitts's law: big, close, well-spaced targets are faster and safer; Jakob's law: work the way products people already know work; Hick's law: fewer, clearer choices mean faster decisions

**ORCA guide items covered:** Bottom navigation bar

---

## Nav tree

`id: nav-tree` · level: simple components · source: ORCA

Collapsible groups of navigation links for large hierarchies.

Built from: `chevron`, `count-badge`

Composition: Collapsible groups of navigation links for large hierarchies. Nav tree is a simple component composed of 2 primitives: Accordion chevron and Count badge. It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Nav tree"] {
    <<simple component>>
  }
  class n1["Accordion chevron"] {
    <<primitive>>
  }
  class n2["Count badge"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
```

### General description

A navigation list with collapsible groups, where each group opens to show its links. It organises many destinations into a readable hierarchy.

#### Use cases

- Navigating large documentation sites or settings areas.
- Grouping many pages under named sections.
- Showing the user's place inside a deep structure.

#### When not to use it

- Short lists of links: show them flat.
- Deeply nested content with more than three levels: simplify the structure or add search.

#### Best practices

- Open the group that holds the current page.
- Show open and closed state with an icon and text, not colour alone.
- Limit nesting to two levels.
- Make groups work with the keyboard.

### When to use

- Sidebars and documentation with more than about 12 grouped destinations.

### How to use

- `<nav aria-label=…><ul class="orca-nav-tree">` with `<details>` sections: `<summary>` (icon on first-level parents, name, optional count, small chevron at the end) and a `<ul>` of leaf links.
- Open the section that contains the current page; leaves use `aria-current="page"`.
- First-level parents start with an icon (`{% icon "name" %}`). The chevron (`size="xs"`) points right when closed and down when open.
- Nest a second level of details without icons for sub-sections; avoid a third.

#### Example: Tree

```django
<nav aria-label="Settings" style="max-width: 16rem">
  <ul class="orca-nav-tree">
    <li>
      <details open>
        <summary>
          {% icon "settings" %}
          Organisation
          <span class="orca-count orca-count--neutral">3</span>
          <span class="orca-chevron">
            {% icon "chevron-down" size="xs" %}
          </span>
        </summary>
        <ul>
          <li>
            <a href="#">Profile</a>
          </li>
          <li>
            <a href="#" aria-current="page">Users</a>
          </li>
          <li>
            <a href="#">Billing</a>
          </li>
        </ul>
      </details>
    </li>
    <li>
      <details>
        <summary>
          {% icon "snapshot" %}
          Devices
          <span class="orca-count orca-count--neutral">2</span>
          <span class="orca-chevron">
            {% icon "chevron-down" size="xs" %}
          </span>
        </summary>
        <ul>
          <li>
            <a href="#">Videos</a>
          </li>
          <li>
            <a href="#">Media servers</a>
          </li>
        </ul>
      </details>
    </li>
  </ul>
</nav>
```

**Classes:** `.orca-nav-tree`

**Principles applied:** Miller's law: chunk information so working memory is not overloaded; Practical UI S04: Reveal secondary information when needed

**ORCA guide items covered:** Nav tree (collapsible sections); Tree leaf

---

## Back link

`id: back-link` · level: simple components · source: ORCA

A link to the previous level, above the page title.

Built from: `text-link`, `icon`

Composition: A link to the previous level, above the page title. Back link is a simple component composed of 2 primitives: Text link and Icon. It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Back link"] {
    <<simple component>>
  }
  class n1["Text link"] {
    <<primitive>>
  }
  class n2["Icon"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
```

### General description

A link that takes people to the previous level or page, usually placed above the page heading, labelled with where it goes.

#### Use cases

- Returning from a detail page to its list.
- Leaving a step in a multi-page form.
- Giving phone users a short way back when breadcrumbs do not fit.

#### When not to use it

- Replacing the browser's back button behaviour: link to a real page instead.
- Deep hierarchies where people need many levels: use breadcrumbs.

#### Best practices

- Name the destination, such as 'Back to orders'.
- Place it consistently above the title.
- Link to the actual parent page so it works from shared links.
- Include a visible arrow as a hint.

### When to use

- Detail and form pages reached from a list; steps of a flow.

### How to use

- `<a class="orca-back-link" href=…>{% icon "chevron-left" %}Back to videos</a>` above the title.
- Name the destination ('Back to videos'), not just 'Back'. Link to the real parent, not `history.back()`, so it works from a shared link.

#### Example: Back link

```django
<a class="orca-back-link" href="#">
  {% icon "chevron-left" size="xs" %}
  Back to videos
</a>
```

**Classes:** `.orca-back-link`

**Principles applied:** Jakob's law: work the way products people already know work; Practical UI B09: Position multi-step navigation carefully; Practical UI W14: Give links meaningful destination names

**ORCA guide items covered:** Back link

---

## View toggle (cards, table)

`id: view-toggle` · level: simple components · source: ORCA

A segmented control that switches a collection between cards and a table.

Built from: `button`, `icon`

Composition: A segmented control that switches a collection between cards and a table. View toggle (cards, table) is a simple component composed of 2 primitives: Button and Icon. It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["View toggle (cards, table)"] {
    <<simple component>>
  }
  class n1["Button"] {
    <<primitive>>
  }
  class n2["Icon"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
```

### General description

A small control that lets people switch how the same collection is shown, for example as cards or as a table, without changing the content.

#### Use cases

- Switching a list between a visual grid and a dense table.
- Letting people choose between map and list views.
- Matching the view to the task, browsing or comparing.

#### When not to use it

- Switching between different content: use tabs.
- Turning a setting on or off: use a switch or checkbox.

#### Best practices

- Show all options at once with an icon and a label.
- Mark the active view clearly.
- Remember the choice for next time.
- Keep filters and sorting when the view changes.

### When to use

- Collections where both browsing and comparing are common.

### How to use

- Links (server-rendered): `<nav class="orca-segmented" aria-label="View">` of `<a class="orca-segmented__item" aria-current="page">` with icon + label.
- In place: radios inside `<fieldset class="orca-segmented">` labels.
- Remember the choice per user; default to cards on phones.

#### Example: View toggle

```django
<nav class="orca-segmented orca-segmented--dense" aria-label="View">
  <a class="orca-segmented__item" href="#" aria-current="page">
    {% icon "grid" %}
    Cards
  </a>
  <a class="orca-segmented__item" href="#">
    {% icon "list" %}
    Table
  </a>
</nav>
```

**Classes:** `.orca-segmented`, `.orca-segmented__item`, `.orca-segmented--dense`

**Principles applied:** Tesler's law: move unavoidable complexity from the user to the system; Practical UI R11: Visible choices for small sets

**ORCA guide items covered:** View toggle (cards, table)

---

## Create button (floating on phones)

`id: create-button` · level: simple components · source: ORCA

The page's create action: a primary button in the page head that floats on phones.

Built from: `button`, `fab`

Composition: The page's create action: a primary button in the page head that floats on phones. Create button (floating on phones) is a simple component composed of 2 primitives: Button and Floating action button (FAB). It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Create button (floating on phones)"] {
    <<simple component>>
  }
  class n1["Button"] {
    <<primitive>>
  }
  class n2["Floating action button (FAB)"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
```

### General description

The main button for adding a new item, such as a new record or document. It sits near the page title and is the page's primary action.

#### Use cases

- Adding a new item from a list page.
- Starting a new document, report or project.
- Keeping the main create action easy to find on every list.

#### When not to use it

- Pages with several equally important actions: group them in a menu or toolbar.
- Actions that change existing items: use a regular button next to the item.

#### Best practices

- Start the label with a verb and name the item, such as 'Add video'.
- Show only one primary create action per page.
- Make it easy to reach on phones.
- Use an icon only to support the text.

### When to use

- List pages with one create action (Add video, New report).

### How to use

- `<a class="orca-button orca-button--primary orca-create" href=…>{% icon "plus" %}Add video</a>` in the page head.
- Below 620px it floats at the bottom right (respecting safe areas). Add 5rem of bottom padding so it never covers the last row.

#### Example: Create button

```django
<a class="orca-button orca-button--primary orca-create orca-create--static" href="#">
  {% icon "plus" %}
  Add video
</a>
```

**Classes:** `.orca-create`

**Principles applied:** Fitts's law: big, close, well-spaced targets are faster and safer; Von Restorff effect: the one thing that differs is noticed; use emphasis sparingly; Practical UI B03: One primary action

**ORCA guide items covered:** Create button (floating on phones)

---

## Skip navigation

`id: skip-navigation` · level: simple components · source: ORCA

A skip link and the focusable main area it jumps to.

Built from: `skip-link`

Composition: A skip link and the focusable main area it jumps to. Skip navigation is a simple component composed of 1 primitive: Skip link. It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Skip navigation"] {
    <<simple component>>
  }
  class n1["Skip link"] {
    <<primitive>>
  }
  n0 *-- "1" n1
```

### General description

A link at the very top of a page that jumps straight to the main content. Keyboard and screen reader users use it to avoid tabbing through the menu on every page.

#### Use cases

- Pages with a long header or menu before the content.
- Any site that people navigate by keyboard.
- Sites that must meet accessibility standards.

#### When not to use it

- Replacing good page structure; headings and landmarks are still needed.
- Hiding it permanently; it must appear when it receives focus.

#### Best practices

- Make it the first thing keyboard focus reaches.
- Show it clearly when focused.
- Point it to a target that can take focus.
- Use words like 'Skip to main content'.
- Use one main area per page.

### When to use

- Every page; the base layout adds it.

### How to use

- First in `<body>`: `<a class="orca-skip-link" href="#main">Skip to main content</a>`; the target is `<main id="main" tabindex="-1">`.
- Keep one main landmark per page.

### Accessibility

- It is the first focusable element and appears on focus.

#### Example: Skip navigation (press Tab inside this example)

```django
<div style="position: relative; height: 3rem; overflow: hidden">
  <a class="orca-skip-link" href="#sn-main">Skip to main content</a>
  <div id="sn-main" tabindex="-1" class="orca-small orca-muted" style="padding: var(--orca-space-8)">Main content starts here.</div>
</div>
```

**Classes:** `.orca-skip-link`

**Principles applied:** Fitts's law: big, close, well-spaced targets are faster and safer; Practical UI F01: Design for a diverse audience

**Related:** `base-layout`

---

## Link column

`id: link-column` · level: simple components · source: ORCA

A titled list of links, as in a footer or a site map.

Built from: `text-link`

Composition: A titled list of links, as in a footer or a site map. Link column is a simple component composed of 1 primitive: Text link. It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Link column"] {
    <<simple component>>
  }
  class n1["Text link"] {
    <<primitive>>
  }
  n0 *-- "1" n1
```

### General description

A short heading with a list of related links beneath it. Several columns side by side organise many links by topic.

#### Use cases

- Website footers with product, company and help links.
- Site maps.
- Related links at the end of an article or help page.

#### When not to use it

- Main navigation people use all the time; use a navigation bar or menu.
- Long lists of links in one column; split by topic or search instead.

#### Best practices

- Give each column a clear topic title.
- Keep columns to about eight links or fewer.
- Write link text that names the destination.
- Order links by how often people need them.

### When to use

- Footer columns, site maps, 'Related' lists at the end of documentation pages.

### When not to use

- More than about eight links: split the column by topic.

### How to use

- `<ul class="orca-footer__col"><li class="orca-footer__col-title">Product</li><li><a href=…>Features</a></li>…</ul>`.
- Link text names the destination (W14).

#### Example: Link column

```django
<ul class="orca-footer__col">
  <li class="orca-footer__col-title">Help</li>
  <li>
    <a href="#">Documentation</a>
  </li>
  <li>
    <a href="#">Contact support</a>
  </li>
</ul>
```

**Classes:** `.orca-footer__col`, `.orca-footer__col-title`

**Principles applied:** Miller's law: chunk information so working memory is not overloaded; Practical UI L01: Group related information; Practical UI W14: Give links meaningful destination names

**Related:** `footer`

---
