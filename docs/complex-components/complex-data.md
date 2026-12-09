# Tables and records

Data tables with sorting and bulk actions, card lists, tabbed panels, record detail views and their action menus.

## Zone row

`id: zone-row` · level: complex components · source: ORCA

A counting zone in a list: its swatch, name, type, count and actions.

Built from: `zone-swatch`, `badge`, `row-actions`

```mermaid
graph LR
  n0[["Zone row<br/>complex component"]]
  n1("Zone swatch<br/>primitive")
  n2("Badge<br/>primitive")
  n3[["Row actions<br/>complex component"]]
  n4("Icon button<br/>primitive")
  n5[["Dropdown menu<br/>complex component"]]
  n6("Button<br/>primitive")
  n7["Dropdown item<br/>simple component"]
  n8("Icon<br/>primitive")
  n9("Keyboard key<br/>primitive")
  n0 --> n1
  n0 --> n2
  n0 --> n3
  n3 --> n4
  n3 --> n5
  n5 --> n6
  n5 --> n7
  n7 --> n8
  n7 --> n9
```

### General description

A row in a list of areas drawn on a video or image, showing the area's colour, name, type, count and actions. It ties the list to the shapes on screen.

#### Use cases

- Listing the counting areas of a camera view.
- Managing regions drawn on a map or floor plan.
- Showing a count for each named area.

#### When not to use it

- Generic lists of records; use a standard list item.
- Comparing many numbers per area; use a table.

#### Best practices

- Match the row's colour to the area shown on the image.
- State the area type in words, not just by colour or pattern.
- Align counts to the right with consistent number formatting.
- Give each action a clear accessible name that includes the area.

### When to use

- Zone lists beside the zone editor and on video pages.

### How to use

- `<div class="orca-zone-row">` with a zone swatch, `.orca-zone-row__name` (name + type badge), `.orca-zone-row__count` and row actions.

#### Example: Zones

```django
<div style="max-width: 30rem">
  <div class="orca-zone-row">
    <span class="orca-zone-swatch" style="--orca-zone: var(--orca-teal-500)"></span>
    <span class="orca-zone-row__name">Door line <span class="orca-badge orca-badge--grey">Count</span></span>
    <span class="orca-zone-row__count orca-num">1,204</span>
    <button class="orca-icon-button orca-icon-button--sm" type="button" aria-label="Edit Door line">
      {% icon "edit" %}
    </button>
  </div>
  <div class="orca-zone-row">
    <span class="orca-zone-swatch orca-zone-swatch--exclude" style="--orca-zone: var(--orca-orange-500)"></span>
    <span class="orca-zone-row__name">Staff area <span class="orca-badge orca-badge--grey">Excluded</span></span>
    <span class="orca-zone-row__count orca-muted">–</span>
    <button class="orca-icon-button orca-icon-button--sm" type="button" aria-label="Edit Staff area">
      {% icon "edit" %}
    </button>
  </div>
</div>
```

**Classes:** `.orca-zone-row`, `.orca-zone-row__name`, `.orca-zone-row__count`

**Principles applied:** Miller's law: chunk information so working memory is not overloaded; Practical UI C03: Communicate meaning beyond colour

**ORCA guide items covered:** Zone row

---

## Data table

`id: data-table` · level: complex components · source: Tangerine

A table of records with a toolbar, selectable rows, sortable headers, row actions and a pager; rows become cards on phones.

Built from: `table-toolbar`, `sortable-header`, `row-actions`, `table-pager`, `row-select`, `status-light`

```mermaid
graph LR
  n0[["Data table<br/>complex component"]]
  n1["Table toolbar<br/>simple component"]
  n2("Search input<br/>primitive")
  n3("Button<br/>primitive")
  n4("Count badge<br/>primitive")
  n5["Sortable column header<br/>simple component"]
  n6("Icon<br/>primitive")
  n7[["Row actions<br/>complex component"]]
  n8("Icon button<br/>primitive")
  n9[["Dropdown menu<br/>complex component"]]
  n10["Dropdown item<br/>simple component"]
  n11("Keyboard key<br/>primitive")
  n12["Table pager<br/>simple component"]
  n13("Select (native)<br/>primitive")
  n14["Pagination summary<br/>simple component"]
  n15("Tabular number<br/>primitive")
  n16["Row selection<br/>simple component"]
  n17("Checkbox<br/>primitive")
  n18["Status light<br/>simple component"]
  n19("Status dot<br/>primitive")
  n20("Time label<br/>primitive")
  n0 --> n1
  n1 --> n2
  n1 --> n3
  n1 --> n4
  n0 --> n5
  n5 --> n6
  n0 --> n7
  n7 --> n8
  n7 --> n9
  n9 --> n3
  n9 --> n10
  n10 --> n6
  n10 --> n11
  n0 --> n12
  n12 --> n13
  n12 --> n8
  n12 --> n14
  n14 --> n15
  n0 --> n16
  n16 --> n17
  n0 --> n18
  n18 --> n19
  n18 --> n20
```

### General description

A grid of rows and columns for comparing records across several attributes. It usually supports sorting, selecting rows, searching and paging.

#### Use cases

- Lists of users, orders, devices or documents.
- Comparing records on several fields at once.
- Acting on many rows together.

#### When not to use it

- Browsing items mostly by image: use a card grid.
- Layout of a page: use layout elements, not a table.
- Two or three simple facts per item: use a list.

#### Best practices

- Give every column a clear header and a table caption.
- Align numbers to the right and text to the left.
- Show a helpful empty state when there are no rows.
- Keep search, bulk actions and paging close to the table.

### When to use

- Lists of records people compare, sort or act on in bulk.

### When not to use

- Browsing items mostly by image: use a card grid.

### How to use

- `<div class="orca-data-table">`: a table toolbar, then `.orca-table-wrap` > `table.orca-table.orca-table--cards` with a caption, sortable headers, an optional `.orca-table__select` column and row actions; then a table pager.
- Each `td` has `data-label` so phones show 'Label: value' cards; the name cell is `.orca-table__name`.
- Selected rows get `aria-selected="true"` and the toolbar becomes the selection bar. Right-align numbers (`.is-num`). When empty, show a no-data state in one full-width cell.
- Long tables: set `--orca-table-max: 32rem` on the wrapper for a scrolling body with a sticky header.

#### Example: Videos

```django
<div class="orca-data-table">
  <div class="orca-toolbar__selection" role="region" aria-label="Selection">
    <strong>1 selected</strong>
    <button class="orca-button orca-button--dense" type="button">Disable</button>
    <button class="orca-button orca-button--link" type="button">Clear selection</button>
  </div>
  <div class="orca-table-wrap">
    <table class="orca-table orca-table--cards">
      <caption class="orca-sr-only">Videos, sorted by name</caption>
      <thead>
        <tr>
          <th scope="col" class="orca-table__select">
            <label class="orca-check">
              <input type="checkbox" aria-label="Select all videos">
              <span class="orca-check__box"></span>
            </label>
          </th>
          <th scope="col" aria-sort="ascending">
            <a class="orca-sort" href="#">
              Video
              {% icon "arrow-up" %}
            </a>
          </th>
          <th scope="col">Site</th>
          <th scope="col">Status</th>
          <th scope="col" class="is-num">
            <a class="orca-sort" href="#">
              Today
              {% icon "arrow-up" %}
            </a>
          </th>
          <th scope="col">Last seen</th>
          <th scope="col">
            <span class="orca-sr-only">Actions</span>
          </th>
        </tr>
      </thead>
      <tbody>
        {% for c in sample.videos %}
          <tr{% if forloop.first %} aria-selected="true"{% endif %}>
            <td class="orca-table__select">
              <label class="orca-check">
                <input type="checkbox" aria-label="Select {{ c.name }}"{% if forloop.first %} checked{% endif %}>
                <span class="orca-check__box"></span>
              </label>
            </td>
            <td class="orca-table__name" data-label="Video">
              <a href="#">{{ c.name }}</a>
            </td>
            <td data-label="Site">{{ c.site }}</td>
            <td data-label="Status">
              <span class="orca-status"><span class="orca-dot orca-dot--{{ c.status }}"></span>{{ c.status_text }}</span>
            </td>
            <td class="is-num" data-label="Today">{{ c.today }}</td>
            <td data-label="Last seen" class="is-muted">{{ c.last }}</td>
            <td data-label="">
              <div class="orca-row-actions">
                <button class="orca-icon-button orca-icon-button--sm" type="button" aria-label="More actions for {{ c.name }}">
                  {% icon "more" %}
                </button>
              </div>
            </td>
          </tr>
        {% endfor %}
      </tbody>
    </table>
  </div>
  <div class="orca-table-pager">
    <span class="orca-num">1–5 of 12</span>
    <span class="orca-table-pager__nav">
      <button class="orca-icon-button orca-icon-button--dense" type="button" aria-label="Previous page" disabled>
        {% icon "chevron-left" %}
      </button>
      <button class="orca-icon-button orca-icon-button--dense" type="button" aria-label="Next page">
        {% icon "chevron-right" %}
      </button>
    </span>
  </div>
</div>
```

### Server code

What your views, forms, URLs or settings provide for this element.

#### Sorting and bulk actions

```python
# videos/views.py
from django.contrib import messages
from django.shortcuts import redirect
from django.views.decorators.http import require_POST
from django.views.generic import ListView

from .models import Video

SORTABLE = {"title", "-title", "recorded_on", "-recorded_on", "views_today", "-views_today"}


class VideoList(ListView):
    model = Video
    paginate_by = 25

    def get_ordering(self):
        sort = self.request.GET.get("sort", "title")     # sortable headers link to ?sort=-recorded_on
        return sort if sort in SORTABLE else "title"

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["sort"] = self.get_ordering()                 # the header marks aria-sort from it
        return ctx


@require_POST
def bulk_archive(request):
    """The table is a form; each row checkbox is name="selected" value="{{ video.pk }}"."""
    ids = request.POST.getlist("selected")
    count = Video.objects.filter(pk__in=ids, owner=request.user).update(archived=True)
    messages.success(request, f"{count} videos archived.")
    return redirect("video-list")
```

**Classes:** `.orca-data-table`, `.orca-table--cards`, `.orca-table__select`, `.orca-table__name`, `.orca-table__empty`

**Principles applied:** Miller's law: chunk information so working memory is not overloaded; Practical UI L14: Reduce travel between related actions; Practical UI W11: Make numbers scannable; Postel's law: accept varied input, output reliable and accessible UI

**ORCA guide items covered:** Data table

---

## Tabbed panel set

`id: tabbed-panel-set` · level: complex components · source: Tangerine

One panel whose body switches between related views with tabs.

Built from: `panel`, `tab-bar`

```mermaid
graph LR
  n0[["Tabbed panel set<br/>complex component"]]
  n1["Panel<br/>simple component"]
  n2["Panel header<br/>simple component"]
  n3("Panel title<br/>primitive")
  n4("Button<br/>primitive")
  n5[["Tab bar<br/>complex component"]]
  n6("Focus ring<br/>primitive")
  n7("Count badge<br/>primitive")
  n8("Text link<br/>primitive")
  n0 --> n1
  n1 --> n2
  n2 --> n3
  n2 --> n4
  n0 --> n5
  n5 --> n6
  n5 --> n7
  n5 --> n8
```

### General description

A single box with tabs along the top that switch between related views of the same thing. Only one view shows at a time.

#### Use cases

- Switching a metric between day, week and month.
- Showing the same data as a chart or a table.
- Splitting a detail view into a few related parts.

#### When not to use it

- Steps that must happen in order: use a stepper.
- Views people need to compare side by side: show them together.

#### Best practices

- Keep tab labels short and clear.
- Keep the content height steady so the page does not jump.
- Remember the last selected tab where that helps.
- Limit tabs to a handful.

### When to use

- Today / This week / This month of the same metric; Chart / Table of the same data.

### How to use

- `.orca-panel` containing a panel header and an `.orca-tabs` with in-page tabs; each tab panel holds one view.
- Keep the same height across tabs to avoid jumps; remember the last tab per person when useful.

#### Example: Chart or table

```django
<section class="orca-panel" aria-labelledby="tps-t">
  <div class="orca-panel-header">
    <div class="orca-panel-header__text">
      <h2 class="orca-panel-title" id="tps-t">Visitors this week</h2>
    </div>
  </div>
  <div class="orca-tabs">
    <div class="orca-tabs__list" role="tablist" aria-label="View" data-orca-tabs>
      <button class="orca-tab" role="tab" type="button" id="tps-a" aria-controls="tps-pa" aria-selected="true">Chart</button>
      <button class="orca-tab" role="tab" type="button" id="tps-b" aria-controls="tps-pb" aria-selected="false">Summary</button>
    </div>
    <div class="orca-tabs__panel" role="tabpanel" id="tps-pa" aria-labelledby="tps-a">
      {% orca_chart "bar" sample.visitors_week %}
    </div>
    <div class="orca-tabs__panel" role="tabpanel" id="tps-pb" aria-labelledby="tps-b" hidden>
      <dl class="orca-kv">
        <div>
          <dt>Busiest day</dt>
          <dd>Saturday, 9,530</dd>
        </div>
        <div>
          <dt>Total</dt>
          <dd>49,920</dd>
        </div>
      </dl>
    </div>
  </div>
</section>
```

### Server code

What your views, forms, URLs or settings provide for this element.

#### View: the chart data

```python
# videos/views.py
import datetime as dt

from django.db.models import Count
from django.db.models.functions import ExtractHour, TruncDate
from django.utils import timezone
from django.views.generic import TemplateView

from .models import Visit


class ReportView(TemplateView):
    template_name = "videos/report.html"

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        today = timezone.localdate()
        start = today - dt.timedelta(days=6)
        # Each tab's chart: labels and one series per line.
        ctx["by_day"] = {"labels": ["Mon", "Tue", "Wed"], "series": [{"name": "Views", "values": [120, 180, 150]}]}
        return ctx
```

**Classes:** `.orca-panel`, `.orca-tabs`

**Principles applied:** Miller's law: chunk information so working memory is not overloaded; Practical UI S06: Make essential content visible or discoverable; Doherty threshold: respond within 400 ms; show progress for anything slower

**ORCA guide items covered:** Tabbed panel set

---

## Card list

`id: card-list` · level: complex components · source: Tangerine

Records as a vertical list of cards with name, key facts and actions; a phone-friendly alternative to a table.

Built from: `status-light`, `linked-card`, `record-actions`

```mermaid
graph LR
  n0[["Card list<br/>complex component"]]
  n1["Status light<br/>simple component"]
  n2("Status dot<br/>primitive")
  n3("Time label<br/>primitive")
  n4["Linked card<br/>simple component"]
  n5["Card<br/>simple component"]
  n6("Card kicker<br/>primitive")
  n7("Card title<br/>primitive")
  n8("Card meta<br/>primitive")
  n9[["Record actions<br/>complex component"]]
  n10("Icon button<br/>primitive")
  n11[["Dropdown menu<br/>complex component"]]
  n12("Button<br/>primitive")
  n13["Dropdown item<br/>simple component"]
  n14("Icon<br/>primitive")
  n15("Keyboard key<br/>primitive")
  n0 --> n1
  n1 --> n2
  n1 --> n3
  n0 --> n4
  n4 --> n5
  n5 --> n6
  n5 --> n7
  n5 --> n8
  n0 --> n9
  n9 --> n10
  n9 --> n11
  n11 --> n12
  n11 --> n13
  n13 --> n14
  n13 --> n15
```

### General description

A vertical list where each record is a card showing its name, a few key facts and actions. It reads well on narrow screens.

#### Use cases

- Showing records on phones.
- Browsing items with long names.
- Lists where people read more than they compare.

#### When not to use it

- Comparing many attributes across rows: use a table.
- Image-led browsing: use a card grid.

#### Best practices

- Make the whole card easy to tap.
- Put the most important fact first.
- Keep every card in the same layout.
- Keep actions few and clearly labelled.

### When to use

- Phones; lists people browse more than compare; records with long names.

### How to use

- `<ul class="orca-card-list">` of `<li class="orca-record-card">`: a leading visual, `.orca-record-card__title` with the link (it covers the card), `.orca-record-card__meta` and `.orca-record-card__end` actions.
- Offer it as the 'Cards' side of the view toggle, or use `orca-table--cards` to switch automatically.

#### Example: Record cards

```django
<ul class="orca-card-list" style="max-width: 32rem">
  {% for c in sample.videos|slice:":3" %}
    <li class="orca-record-card">
      <span class="orca-dot orca-dot--{{ c.status }}" aria-hidden="true"></span>
      <h3 class="orca-record-card__title">
        <a href="#">{{ c.name }}</a>
      </h3>
      <div class="orca-record-card__end">
        <button class="orca-icon-button orca-icon-button--sm" type="button" aria-label="More actions for {{ c.name }}">
          {% icon "more" %}
        </button>
      </div>
      <p class="orca-record-card__meta">
        <span>{{ c.status_text }}</span>
        <span>{{ c.site }}</span>
        <span class="orca-num">{{ c.today }} today</span>
      </p>
    </li>
  {% endfor %}
</ul>
```

**Classes:** `.orca-card-list`, `.orca-record-card`, `.orca-record-card__title`, `.orca-record-card__meta`, `.orca-record-card__end`

**Principles applied:** Fitts's law: big, close, well-spaced targets are faster and safer; Postel's law: accept varied input, output reliable and accessible UI; Miller's law: chunk information so working memory is not overloaded

**ORCA guide items covered:** Card list (record cards)

---

## Detail panel

`id: detail-panel` · level: complex components · source: Tangerine

A record's title, status, actions and a table of its properties.

Built from: `record-actions`, `key-value-list`, `status-light`

```mermaid
graph LR
  n0[["Detail panel<br/>complex component"]]
  n1[["Record actions<br/>complex component"]]
  n2("Icon button<br/>primitive")
  n3[["Dropdown menu<br/>complex component"]]
  n4("Button<br/>primitive")
  n5["Dropdown item<br/>simple component"]
  n6("Icon<br/>primitive")
  n7("Keyboard key<br/>primitive")
  n8["Key/value list<br/>simple component"]
  n9("Muted text<br/>primitive")
  n10["Status light<br/>simple component"]
  n11("Status dot<br/>primitive")
  n12("Time label<br/>primitive")
  n0 --> n1
  n1 --> n2
  n1 --> n3
  n3 --> n4
  n3 --> n5
  n5 --> n6
  n5 --> n7
  n0 --> n8
  n8 --> n9
  n0 --> n10
  n10 --> n11
  n10 --> n12
```

### General description

A block that shows everything about a single record: its name, status, actions and properties. It answers what this is and what can be done with it.

#### Use cases

- Main area of a record's page.
- Side panel for a selected table row.
- Quick view of a customer, device or order.

#### When not to use it

- Comparing many records; use a table.
- Editing many fields at once; use a form.

#### Best practices

- Put the name and status first, then actions.
- Show properties as aligned label and value pairs.
- Keep the main action prominent and others in a menu.
- Show only the most useful facts and link to the rest.

### When to use

- The main panel of a detail page; a side panel for the selected row.

### How to use

- `<section class="orca-detail-panel">` with `.orca-detail-panel__head` (`__title`: name + status light; record actions) and a key/value list or table card below.

#### Example: Video

```django
<section class="orca-detail-panel" aria-labelledby="dp-t" style="max-width: 36rem">
  <div class="orca-detail-panel__head">
    <div class="orca-detail-panel__title">
      <h2 id="dp-t">Entrance A</h2>
      <span class="orca-status orca-small"><span class="orca-dot orca-dot--positive"></span>Online <span class="orca-status__meta">for 12 days</span></span>
    </div>
    <div class="orca-record-actions">
      <a class="orca-button orca-button--dense" href="#">
        {% icon "edit" %}
        Edit video
      </a>
      <button class="orca-icon-button orca-icon-button--dense orca-icon-button--outlined" type="button" aria-label="More actions for Entrance A">
        {% icon "more" %}
      </button>
    </div>
  </div>
  <dl class="orca-kv">
    <div>
      <dt>Site</dt>
      <dd>North building</dd>
    </div>
    <div>
      <dt>Format</dt>
      <dd>MP4, 1080p</dd>
    </div>
    <div>
      <dt>Address</dt>
      <dd>
        <code class="orca-code">media.example.com/v/4821</code>
      </dd>
    </div>
    <div>
      <dt>Views today</dt>
      <dd class="orca-num">4,812</dd>
    </div>
  </dl>
</section>
```

**Classes:** `.orca-detail-panel`, `.orca-detail-panel__head`, `.orca-detail-panel__title`

**Principles applied:** Practical UI L03: Establish an order of importance; Miller's law: chunk information so working memory is not overloaded; Practical UI B03: One primary action

**ORCA guide items covered:** Detail panel (header + actions + table)

---

## Child list tab

`id: child-list-tab` · level: complex components · source: ORCA

One child tab's content: a list header for the parent, the children's table and an empty state.

Built from: `list-header`, `data-table`, `empty-state`

```mermaid
graph LR
  n0[["Child list tab<br/>complex component"]]
  n1["List header<br/>simple component"]
  n2["Search field<br/>simple component"]
  n3("Search input<br/>primitive")
  n4["View toggle (cards, table)<br/>simple component"]
  n5("Button<br/>primitive")
  n6("Icon<br/>primitive")
  n7["Create button (floating on phones)<br/>simple component"]
  n8("Floating action button (FAB)<br/>primitive")
  n9[["Data table<br/>complex component"]]
  n10["Table toolbar<br/>simple component"]
  n11("Count badge<br/>primitive")
  n12["Sortable column header<br/>simple component"]
  n13[["Row actions<br/>complex component"]]
  n14("Icon button<br/>primitive")
  n15[["Dropdown menu<br/>complex component"]]
  n16["Dropdown item<br/>simple component"]
  n17("Keyboard key<br/>primitive")
  n18["Table pager<br/>simple component"]
  n19("Select (native)<br/>primitive")
  n20["Pagination summary<br/>simple component"]
  n21("Tabular number<br/>primitive")
  n22["Row selection<br/>simple component"]
  n23("Checkbox<br/>primitive")
  n24["Status light<br/>simple component"]
  n25("Status dot<br/>primitive")
  n26("Time label<br/>primitive")
  n27["Empty state<br/>simple component"]
  n28("Illustration (empty, search, error)<br/>primitive")
  n29("Empty-state title<br/>primitive")
  n30("Empty-state text<br/>primitive")
  n0 --> n1
  n1 --> n2
  n2 --> n3
  n1 --> n4
  n4 --> n5
  n4 --> n6
  n1 --> n7
  n7 --> n5
  n7 --> n8
  n0 --> n9
  n9 --> n10
  n10 --> n3
  n10 --> n5
  n10 --> n11
  n9 --> n12
  n12 --> n6
  n9 --> n13
  n13 --> n14
  n13 --> n15
  n15 --> n5
  n15 --> n16
  n16 --> n6
  n16 --> n17
  n9 --> n18
  n18 --> n19
  n18 --> n14
  n18 --> n20
  n20 --> n21
  n9 --> n22
  n22 --> n23
  n9 --> n24
  n24 --> n25
  n24 --> n26
  n0 --> n27
  n27 --> n28
  n27 --> n29
  n27 --> n30
  n27 --> n5
```

### General description

The content of a tab that lists records belonging to a parent. It looks and works like a normal list but is limited to that parent.

#### Use cases

- Showing a customer's orders.
- Listing the people in a team.
- Showing items in a folder or project.

#### When not to use it

- Lists of unrelated records; use a regular list page.
- Records that rarely have children; show a short list on the main page.

#### Best practices

- Use the same tools as other lists, such as search and sorting.
- Make Add pre-fill the parent.
- Show an empty state with a way to add the first item.
- Show the count in the header.

### When to use

- Inside parent-with-child-tabs pages.

### How to use

- A list header ('Videos 12', search, 'Add video' linking to the form with `?site=…`), then a data table or card list; when empty, an empty state with the same create action.

#### Example: Empty child list

```django
<div>
  <div class="orca-list-header">
    <h2 class="orca-list-header__title">Users <span class="orca-list-header__count">0</span></h2>
    <div class="orca-list-header__tools">
      <a class="orca-button orca-button--primary orca-button--dense" href="#">
        {% icon "plus" %}
        Add user to North building
      </a>
    </div>
  </div>
  <div class="orca-empty">
    {% orca_illustration "empty" %}
    <h3 class="orca-empty-title">No users for this site</h3>
    <p class="orca-empty-text">Add the people who should see North building's counts.</p>
  </div>
</div>
```

**Classes:** `.orca-list-header`, `.orca-data-table`

**Principles applied:** Jakob's law: work the way products people already know work; Tesler's law: move unavoidable complexity from the user to the system

**ORCA guide items covered:** Child list tab

---

## Confirm action panel

`id: confirm-action-panel` · level: complex components · source: Tangerine

A full-page confirmation for serious actions: what will happen, what is kept and a button naming the action.

Built from: `confirm-dialog`, `form-actions`

```mermaid
graph LR
  n0[["Confirm action panel<br/>complex component"]]
  n1[["Confirm dialog<br/>complex component"]]
  n2("Dialog title<br/>primitive")
  n3("Button<br/>primitive")
  n4("Checkbox<br/>primitive")
  n5["Form actions<br/>simple component"]
  n0 --> n1
  n1 --> n2
  n1 --> n3
  n1 --> n4
  n0 --> n5
  n5 --> n3
```

### General description

A full page that asks people to confirm a serious action. It has room to explain what will happen, what is kept and to name the action on the button.

#### Use cases

- Deleting an account, site or project.
- Revoking access for a user.
- Stopping a process that affects many people.

#### When not to use it

- Small, easily undone actions; use undo or a quick dialog.
- Routine actions; skip the confirmation to avoid habit clicking.

#### Best practices

- Say what will be lost and what will be kept.
- Name the action on the button, such as Delete site.
- Add a Cancel link that goes back.
- Ask for an extra check for irreversible actions.
- Make the danger button look different.

### When to use

- Deleting a site, revoking a user, stopping all runs; also the fallback for a confirm dialog.

### How to use

- `<form class="orca-confirm-panel" method="post">` with a `.orca-confirm-panel__title` question, a list of what is removed and what is kept, an acknowledgement checkbox for irreversible cases, and form actions (danger button naming the action, Cancel link back).
- `--neutral` for non-destructive confirmations.

#### Example: Delete site

```django
<form class="orca-confirm-panel" method="post" onsubmit="return false">
  <h1 class="orca-confirm-panel__title">Delete North building?</h1>
  <div>
    <p class="orca-p">
      <strong>Deleted:</strong>
    </p>
    <ul>
      <li>12 videos and their zones</li>
      <li>5 alert rules</li>
    </ul>
  </div>
  <div>
    <p class="orca-p"><strong>Kept:</strong> counts in past reports.</p>
  </div>
  <label class="orca-check"><input type="checkbox" required><span class="orca-check__box"></span>I understand this cannot be undone</label>
  <div class="orca-form-actions">
    <button class="orca-button orca-button--danger" type="submit">Delete site</button>
    <a class="orca-button" href="#">Cancel</a>
  </div>
</form>
```

**Classes:** `.orca-confirm-panel`, `.orca-confirm-panel__title`, `.orca-confirm-panel--neutral`

**Principles applied:** Practical UI B13: Scale friction to the consequence; Doherty threshold: respond within 400 ms; show progress for anything slower; Peak–end rule: people judge an experience by its peak and its end

**ORCA guide items covered:** Confirm action panel

---

## Video export progress

`id: capture-run-progress` · level: complex components · source: Tangerine

A running job's progress: overall bar with counts and time left, the steps, and each video's state.

Built from: `progress-with-counts`, `steps`, `status-light`, `confirm-dialog`

```mermaid
graph LR
  n0[["Video export progress<br/>complex component"]]
  n1["Progress bar with counts<br/>simple component"]
  n2("Progress bar<br/>primitive")
  n3("Tabular number<br/>primitive")
  n4["Steps<br/>simple component"]
  n5("Step marker<br/>primitive")
  n6["Status light<br/>simple component"]
  n7("Status dot<br/>primitive")
  n8("Time label<br/>primitive")
  n9[["Confirm dialog<br/>complex component"]]
  n10("Dialog title<br/>primitive")
  n11("Button<br/>primitive")
  n12("Checkbox<br/>primitive")
  n0 --> n1
  n1 --> n2
  n1 --> n3
  n0 --> n4
  n4 --> n5
  n0 --> n6
  n6 --> n7
  n6 --> n8
  n0 --> n9
  n9 --> n10
  n9 --> n11
  n9 --> n12
```

### General description

A view of a long-running job, such as an export, that shows overall progress, the current step, time left and the result for each item.

#### Use cases

- Following exports, imports and bulk updates.
- Showing which items finished or failed.
- Letting people cancel or retry a job.

#### When not to use it

- Quick actions under about 10 seconds: a simple spinner is enough.
- Jobs that run in the background for hours: send a notification when done.

#### Best practices

- Show progress, the current step and an estimate.
- Tell screen readers about updates politely.
- Update at a calm pace, not every frame.
- End with a clear summary and a way to retry failures.

### When to use

- Video exports, imports, bulk updates: anything running longer than ~10 seconds.

### How to use

- `<section class="orca-run-progress" aria-live="polite">` with progress-with-counts, steps (done, current), and `<ul class="orca-run-progress__cams">` with each item's status light.
- Offer 'Cancel run' (confirmed) while it runs and 'Retry failed' at the end; refresh with htmx polling every few seconds, not every frame.
- End with an alert stating what was done and what failed.

#### Example: Run

```django
<section class="orca-run-progress" aria-live="polite" aria-labelledby="crp-t" style="max-width: 40rem">
  <div class="orca-panel-header">
    <div class="orca-panel-header__text">
      <h2 class="orca-panel-title" id="crp-t">Morning video export</h2>
      <p class="orca-panel-header__desc">Started 08:00 by Ada Lovelace</p>
    </div>
    <div class="orca-panel-header__actions">
      <button class="orca-button orca-button--outline-danger orca-button--dense" type="button">Cancel run</button>
    </div>
  </div>
  <div class="orca-progress-counts" style="max-width: none">
    <div class="orca-progress-counts__head">
      <span>Taking snapshots</span>
      <span class="orca-progress-counts__value">64%</span>
    </div>
    <progress class="orca-progress orca-progress--lg" value="77" max="120" aria-label="77 of 120 shots"></progress>
    <div class="orca-progress-counts__meta">
      <span>77 of 120 shots</span>
      <span>About 4 minutes left</span>
    </div>
  </div>
  <ol class="orca-steps">
    <li class="orca-steps__item orca-steps__item--done">
      <span class="orca-step-marker orca-step-marker--done" aria-hidden="true"></span>
      <span class="orca-steps__title">Connect</span>
    </li>
    <li class="orca-steps__item" aria-current="step">
      <span class="orca-step-marker orca-step-marker--current" aria-hidden="true"></span>
      <span class="orca-steps__title">Capture</span>
    </li>
    <li class="orca-steps__item">
      <span class="orca-step-marker" aria-hidden="true"></span>
      <span class="orca-steps__title">Count</span>
    </li>
  </ol>
  <ul class="orca-run-progress__cams">
    <li>Entrance A <span class="orca-status"><span class="orca-dot orca-dot--positive"></span>Done</span></li>
    <li>Gate 1 <span class="orca-status"><span class="orca-spinner orca-spinner--sm" aria-hidden="true"></span>Capturing</span></li>
    <li>Loading dock <span class="orca-status"><span class="orca-dot orca-dot--negative"></span>Failed</span></li>
  </ul>
</section>
```

**Classes:** `.orca-run-progress`, `.orca-run-progress__cams`

**Principles applied:** Doherty threshold: respond within 400 ms; show progress for anything slower; Peak–end rule: people judge an experience by its peak and its end; Miller's law: chunk information so working memory is not overloaded

**ORCA guide items covered:** Video export progress

---
