# Data display

Values and records: stat cards, key/value lists, lists, cards, timelines, steps, trees and table parts.

## Stat card

`id: stat-card` · level: simple components · source: Tangerine

One measured value with its label, icon, change and comparison.

Built from: `stat-label`, `delta`, `icon`, `stat-value`

Composition: One measured value with its label, icon, change and comparison. Stat card is a simple component composed of 4 primitives: Stat label, Delta (up, down, flat), Icon and Stat value. Delta (up, down, flat) is optional (0..1); Icon comes one or more times (1..*); every other part is there exactly once (1). It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Stat card"] {
    <<simple component>>
  }
  class n1["Stat label"] {
    <<primitive>>
  }
  class n2["Delta (up, down, flat)"] {
    <<primitive>>
  }
  class n3["Icon"] {
    <<primitive>>
  }
  class n4["Stat value"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "0..1" n2
  n0 *-- "1..*" n3
  n0 *-- "1" n4
```

### General description

A small panel that shows one key number with a label and often a comparison, such as the change since last week. It lets people check a metric at a glance.

#### Use cases

- Showing headline figures at the top of a dashboard.
- Summarising totals, rates or durations on an overview page.
- Linking a key number to the detailed report behind it.

#### When not to use it

- Comparing many values across categories; use a table or chart instead.
- Long explanations; put them in text beside the number.

#### Best practices

- Make the number the largest thing on the card.
- Put the label and the comparison period right next to the number.
- Show units and the direction of change in words or symbols, not colour alone.
- Limit a row to a handful of cards so each one stands out.

### When to use

- Dashboards and summary rows: counts, rates, durations.

### When not to use

- More than about six cards in a row: group them or keep the important ones.

### How to use

- `<div class="orca-stat-card">` with `.orca-stat-card__head` (`<span class="orca-stat-card__icon" aria-hidden="true">{% icon "user" %}</span>` then `orca-stat-label`: the icon sits left of the label, muted, with no background), `orca-stat-value`, then `.orca-stat-card__foot` with a delta and the comparison period. A trend line under the value is a sparkline, a complex component of its own (it needs orca.js).
- The icon shows what is measured (people, time, videos, accuracy), never trend or status; it is decorative because the label says it. Use one icon per card, different on each card of a grid. In templates, pass `icon` with each stat.
- Make the whole card a link (`<a class="orca-stat-card">`) when it leads to the detail.

#### Example: Stat cards

```django
<div class="orca-card-grid" style="grid-template-columns: repeat(auto-fill, minmax(13rem, 1fr))">
  <div class="orca-stat-card">
    <div class="orca-stat-card__head">
      <span class="orca-stat-card__icon" aria-hidden="true">
        {% icon "user" %}
      </span>
      <p class="orca-stat-label">Visitors today</p>
    </div>
    <p class="orca-stat-value">12,480</p>
    <div class="orca-stat-card__foot">
      <span class="orca-delta orca-delta--up">
        {% icon "arrow-up" size="xs" %}
        +8%
      </span>
      vs last Friday
    </div>
  </div>
  <a class="orca-stat-card" href="#">
    <div class="orca-stat-card__head">
      <span class="orca-stat-card__icon" aria-hidden="true">
        {% icon "home" %}
      </span>
      <p class="orca-stat-label">Inside now</p>
    </div>
    <p class="orca-stat-value">1,204</p>
    <div class="orca-stat-card__foot">of 1,500 capacity</div>
  </a>
  <div class="orca-stat-card">
    <div class="orca-stat-card__head">
      <span class="orca-stat-card__icon" aria-hidden="true">
        {% icon "clock" %}
      </span>
      <p class="orca-stat-label">Average visit</p>
    </div>
    <p class="orca-stat-value">23 min</p>
    <div class="orca-stat-card__foot">
      <span class="orca-delta orca-delta--flat">
        {% icon "minus" size="xs" %}
        0%
      </span>
      vs last week
    </div>
  </div>
</div>
```

### Server code

What your views, forms, URLs or settings provide for this element.

#### View

```python
# videos/views.py (get_context_data of the page)
from django.db.models import Count
from django.db.models.functions import ExtractHour
from django.utils import timezone

today = timezone.localdate()
views = Visit.objects.filter(at__date=today)
per_hour = dict(views.annotate(h=ExtractHour("at")).values_list("h").annotate(n=Count("id")))
ctx["views_today"] = views.count()
# Template: {% orca_sparkline hourly "Views per hour today" %}
ctx["hourly"] = [per_hour.get(h, 0) for h in range(8, 20)]
```

**Classes:** `.orca-stat-card`, `.orca-stat-card__head`, `.orca-stat-card__icon`, `.orca-stat-card__foot`

**Tokens:** `--orca-space-4`, `--orca-space-16`, `--orca-bg-stat`, `--orca-type-label`, `--orca-type-figure`, `--orca-space-8`, `--orca-shadow-card`, `--orca-text-muted`, `--orca-icon-s`, `--orca-type-detail`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Von Restorff effect: the one thing that differs is noticed; use emphasis sparingly; Miller's law: chunk information so working memory is not overloaded; Practical UI W11: Make numbers scannable

**ORCA guide items covered:** Stat card

---

## Key/value list

`id: key-value-list` · level: simple components · source: ORCA

Properties of a record as label and value pairs.

Built from: `muted-text`, `code-text`

Composition: Properties of a record as label and value pairs. Key/value list is a simple component composed of 2 primitives: Muted text and Code text. Muted text and Code text are optional (0..1). It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Key/value list"] {
    <<simple component>>
  }
  class n1["Muted text"] {
    <<primitive>>
  }
  class n2["Code text"] {
    <<primitive>>
  }
  n0 *-- "0..1" n1
  n0 *-- "0..1" n2
```

### General description

A list of labelled facts about one item, with each name paired with its value. It makes the properties of a record quick to scan.

#### Use cases

- Showing the details of a record on a detail page.
- Summarising an order, account or device in a side panel.
- Reviewing entered information before confirming.

#### When not to use it

- Comparing the same fields across many records; use a table.
- Long descriptive text; use normal paragraphs.

#### Best practices

- Keep labels short and consistent in wording.
- Align labels and values so the eye follows one edge.
- Show a clear 'Not set' instead of leaving a value blank.
- Stack labels above values on narrow screens.

### When to use

- Detail pages and side panels: a video's address, model, location.

### How to use

- `<dl class="orca-kv">` with `<div><dt>Label</dt><dd>Value</dd></div>` pairs; `--stacked` puts labels above values (narrow panels). Below 620px it stacks automatically.
- Empty values: write 'Not set' in muted text; never leave a blank.

#### Example: Video properties

```django
<dl class="orca-kv" style="max-width: 30rem">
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
    <dt>Site</dt>
    <dd>North building</dd>
  </div>
  <div>
    <dt>Notes</dt>
    <dd class="orca-muted">Not set</dd>
  </div>
</dl>
```

#### Example: All values set

```django
<dl class="orca-kv orca-kv--stacked" style="max-width: 16rem">
  <div>
    <dt>Owner</dt>
    <dd>Ada Lovelace</dd>
  </div>
  <div>
    <dt>Created</dt>
    <dd>6 November 2026</dd>
  </div>
</dl>
```

**Classes:** `.orca-kv`, `.orca-kv--stacked`

**Tokens:** `--orca-space-8`, `--orca-hairline`, `--orca-border-weak`, `--orca-space-24`, `--orca-text-muted`, `--orca-type-detail`, `--orca-space-2`

**Principles applied:** Practical UI L12: Give text a stable alignment anchor; Miller's law: chunk information so working memory is not overloaded; Practical UI L15: Design for long and unusual content

**ORCA guide items covered:** Key/value list

---

## List

`id: list` · level: simple components · source: Tangerine

A divided list of items with optional visual, text and end detail.

Built from: `list-item`

Composition: A divided list of items with optional visual, text and end detail. List is a simple component composed of 1 simple component: List item. List item comes one or more times (1..*). List item is itself composed of Avatar, Thumbnail image and Icon. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 3 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["List"] {
    <<simple component>>
  }
  class n1["List item"] {
    <<simple component>>
  }
  class n2["Avatar"] {
    <<primitive>>
  }
  class n3["Thumbnail image"] {
    <<primitive>>
  }
  class n4["Icon"] {
    <<primitive>>
  }
  n0 *-- "1..*" n1
  n1 *-- "0..1" n2
  n1 *-- "0..1" n3
  n1 *-- "0..*" n4
```

### General description

A vertical set of related items shown as rows, each with a title and sometimes an image or extra detail. It is the simplest way to show a short collection.

#### Use cases

- Recent activity, files or members in a side panel.
- Search results or notifications.
- Menus of options that need a description for each choice.

#### When not to use it

- Comparing several attributes of many items; use a table.
- Very long collections without paging or search; add paging, search or filters.

#### Best practices

- Give every row the same structure so it reads the same way.
- Make the whole row clickable when it opens something.
- Separate rows with thin lines or spacing, not heavy boxes.
- Keep the most important text first in each row.

### When to use

- Short collections in panels: recent events, members, files.

### When not to use

- Comparing several attributes: use a table.

### How to use

- `<ul class="orca-list">` of `<li>` each containing one list item.
- Make the item itself the link or button (`a.orca-list-item`) so the whole row is the target.

#### Example: Members

```django
<ul class="orca-list" style="max-width: 26rem">
  <li>
    <a class="orca-list-item" href="#">
      <span class="orca-avatar orca-avatar--s" aria-hidden="true">AL</span>
      <span class="orca-list-item__text">
        <span class="orca-list-item__title">Ada Lovelace</span>
        <span class="orca-list-item__desc">Administrator</span>
      </span>
      <span class="orca-list-item__end">Active today</span>
    </a>
  </li>
  <li>
    <a class="orca-list-item" href="#">
      <span class="orca-avatar orca-avatar--s" aria-hidden="true">GH</span>
      <span class="orca-list-item__text">
        <span class="orca-list-item__title">Grace Hopper</span>
        <span class="orca-list-item__desc">Operator</span>
      </span>
      <span class="orca-list-item__end">3 days ago</span>
    </a>
  </li>
</ul>
```

**Classes:** `.orca-list`

**Tokens:** `--orca-hairline`, `--orca-border-weak`

**Principles applied:** Miller's law: chunk information so working memory is not overloaded; Practical UI L01: Group related information; Fitts's law: big, close, well-spaced targets are faster and safer

**ORCA guide items covered:** List

---

## List item

`id: list-item` · level: simple components · source: Tangerine

One row of a list: leading visual, title and description, trailing detail; static, link, button or selected.

Built from: `avatar`, `thumbnail`, `icon`

Composition: One row of a list: leading visual, title and description, trailing detail; static, link, button or selected. List item is a simple component composed of 3 primitives: Avatar, Thumbnail image and Icon. Avatar and Thumbnail image are optional (0..1); Icon can appear any number of times, or not at all (0..*). It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["List item"] {
    <<simple component>>
  }
  class n1["Avatar"] {
    <<primitive>>
  }
  class n2["Thumbnail image"] {
    <<primitive>>
  }
  class n3["Icon"] {
    <<primitive>>
  }
  n0 *-- "0..1" n1
  n0 *-- "0..1" n2
  n0 *-- "0..*" n3
```

### General description

A single row in a list, usually with a small visual, a title, a short description and a detail on the right. It can be plain, clickable or selected.

#### Use cases

- Rows in a list of people, files or messages.
- Options in a menu that need a short description.
- Highlighting the current choice in a list of places or items.

#### When not to use it

- Dense data with many columns; use a table row.
- A group of unrelated actions; use buttons or a menu.

#### Best practices

- Keep rows to about one or two lines of text.
- Make the click target the full width of the row.
- Show the selected item with more than colour, such as a check mark.
- Place the same kind of information in the same spot on every row.

### When to use

- Inside a list or a menu of rich options.

### How to use

- `.orca-list-item` (a `span`, `a` or `button`) with an optional avatar, thumbnail or icon, `.orca-list-item__text` (`__title`, `__desc`) and `.orca-list-item__end`.
- Selected: `aria-current="true"` (navigation) or `aria-selected="true"` (selection lists).

#### Example: Variants

```django
<ul class="orca-list" style="max-width: 26rem">
  <li>
    <span class="orca-list-item">
      <span class="orca-avatar orca-avatar--s" aria-hidden="true">AL</span>
      <span class="orca-list-item__text">
        <span class="orca-list-item__title">Ada Lovelace</span>
        <span class="orca-list-item__desc">Administrator</span>
      </span>
      <span class="orca-list-item__end">Active today</span>
    </span>
  </li>
  <li>
    <span class="orca-list-item">
      <img class="orca-thumb" src="{% static "orca/img/sample-street.svg" %}" alt="">
      <span class="orca-list-item__text">
        <span class="orca-list-item__title">Harbour at dusk</span>
        <span class="orca-list-item__desc">Video · 4 min</span>
      </span>
    </span>
  </li>
  <li>
    <span class="orca-list-item">
      {% icon "file" size="m" %}
      <span class="orca-list-item__text">
        <span class="orca-list-item__title">weekly-report.csv</span>
        <span class="orca-list-item__desc">48 KB</span>
      </span>
    </span>
  </li>
  <li>
    <button class="orca-list-item" type="button" aria-current="true">
      {% icon "snapshot" size="m" %}
      <span class="orca-list-item__text">
        <span class="orca-list-item__title">Entrance A</span>
        <span class="orca-list-item__desc">Selected</span>
      </span>
      {% icon "check" %}
    </button>
  </li>
</ul>
```

**Classes:** `.orca-list-item`, `.orca-list-item__text`, `.orca-list-item__title`, `.orca-list-item__desc`, `.orca-list-item__end`, `.orca-list-item--selected`

**Tokens:** `--orca-space-16`, `--orca-space-8`, `--orca-text`, `--orca-type-body`, `--orca-bg-hover`, `--orca-bg-active`, `--orca-type-detail`, `--orca-text-muted`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Practical UI F09: Keep visual and functional behaviour consistent; Fitts's law: big, close, well-spaced targets are faster and safer

**ORCA guide items covered:** List item

---

## Timeline item

`id: timeline-item` · level: simple components · source: Tangerine

One event in a vertical timeline: status dot, title, time and description.

Built from: `status-dot`, `time-label`

Composition: One event in a vertical timeline: status dot, title, time and description. Timeline item is a simple component composed of 2 primitives: Status dot and Time label. It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Timeline item"] {
    <<simple component>>
  }
  class n1["Status dot"] {
    <<primitive>>
  }
  class n2["Time label"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
```

### General description

One event on a vertical timeline, shown with a marker, a title, a time and a short description. Stacked together, the items tell a story in order.

#### Use cases

- Showing the history of an order, case or record.
- Listing the steps and results of a process run.
- Displaying an incident or activity log.

#### When not to use it

- Comparing durations or overlaps between tasks; use a Gantt chart.
- A handful of unordered facts; use a plain list.

#### Best practices

- Always show a time or date for each event.
- Order entries consistently: newest first for logs, oldest first for processes.
- Use marker colour to signal event type, with words too.
- Keep descriptions to a line or two.

### When to use

- History of a record, a run's steps, an incident log.

### How to use

- `<ol class="orca-timeline">` of `<li class="orca-timeline__item">` with a dot, then a body containing `.orca-timeline__head` (`__title` + `__time`) and `.orca-timeline__desc`.
- Newest first for logs; oldest first for processes. Always give a time.

#### Example: Run history

```django
<ol class="orca-timeline" style="max-width: 28rem">
  <li class="orca-timeline__item">
    <span class="orca-dot orca-dot--positive"></span>
    <div>
      <div class="orca-timeline__head">
        <span class="orca-timeline__title">Run finished</span>
        <time class="orca-timeline__time orca-time" datetime="2026-11-06T09:12">09:12</time>
      </div>
      <p class="orca-timeline__desc">118 of 120 shots taken.</p>
    </div>
  </li>
  <li class="orca-timeline__item">
    <span class="orca-dot orca-dot--caution"></span>
    <div>
      <div class="orca-timeline__head">
        <span class="orca-timeline__title">2 shots failed</span>
        <time class="orca-timeline__time orca-time" datetime="2026-11-06T08:40">08:40</time>
      </div>
      <p class="orca-timeline__desc">Loading dock did not answer.</p>
    </div>
  </li>
  <li class="orca-timeline__item">
    <span class="orca-dot"></span>
    <div>
      <div class="orca-timeline__head">
        <span class="orca-timeline__title">Run started</span>
        <time class="orca-timeline__time orca-time" datetime="2026-11-06T08:00">08:00</time>
      </div>
    </div>
  </li>
</ol>
```

**Classes:** `.orca-timeline`, `.orca-timeline__item`, `.orca-timeline__head`, `.orca-timeline__title`, `.orca-timeline__time`, `.orca-timeline__desc`

**Tokens:** `--orca-space-16`, `--orca-space-24`, `--orca-border-width`, `--orca-border`, `--orca-space-4`, `--orca-type-body-strong`, `--orca-type-detail`, `--orca-text-muted`

**Principles applied:** Practical UI L01: Group related information; Practical UI C03: Communicate meaning beyond colour

**ORCA guide items covered:** Timeline item

---

## Sortable column header

`id: sortable-header` · level: simple components · source: Tangerine

A table header that sorts its column and shows the direction with an arrow and aria-sort.

Built from: `icon`

Composition: A table header that sorts its column and shows the direction with an arrow and aria-sort. Sortable column header is a simple component composed of 1 primitive: Icon. It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Sortable column header"] {
    <<simple component>>
  }
  class n1["Icon"] {
    <<primitive>>
  }
  n0 *-- "1" n1
```

### General description

A table column heading that people can select to sort the rows by that column. An arrow shows which column is sorted and in which direction.

#### Use cases

- Ordering a table by name, date, count or status.
- Finding the highest or lowest values in a column.
- Letting people reorder search or report results.

#### When not to use it

- Short tables of a few rows; sorting adds clutter.
- Columns with no natural order, such as free-form notes.

#### Best practices

- Show the current sort direction with an arrow and a text-based state for assistive technology.
- Sort numbers and dates from highest to latest first by default.
- Make only the useful columns sortable.
- Keep filters and page position when the sort changes.

### When to use

- Columns people compare: names, counts, dates, status.

### How to use

- `<th scope="col" aria-sort="descending"><a class="orca-sort" href="?sort=-count">Count{% icon "arrow-up" %}</a></th>`; columns not sorted have no aria-sort.
- Server-side: keep the other query parameters in the link. First click sorts descending for numbers and dates.

#### Example: Header row

```django
<table class="orca-table" style="max-width: 32rem">
  <thead>
    <tr>
      <th scope="col" aria-sort="ascending">
        <a class="orca-sort" href="#">
          Video
          {% icon "arrow-up" %}
        </a>
      </th>
      <th scope="col" class="is-num" aria-sort="none">
        <a class="orca-sort" href="#">
          Count
          {% icon "arrow-up" %}
        </a>
      </th>
      <th scope="col">
        <a class="orca-sort" href="#">
          Last seen
          {% icon "arrow-up" %}
        </a>
      </th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Entrance A</td>
      <td class="is-num">1,204</td>
      <td>2 min ago</td>
    </tr>
    <tr>
      <td>Entrance B</td>
      <td class="is-num">980</td>
      <td>5 min ago</td>
    </tr>
  </tbody>
</table>
```

**Classes:** `.orca-sort`

**Tokens:** `--orca-space-4`, `--orca-accent`, `--orca-icon-xs`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Tesler's law: move unavoidable complexity from the user to the system; Practical UI C03: Communicate meaning beyond colour

**ORCA guide items covered:** Sortable column header

---

## Legend item

`id: legend-item` · level: simple components · source: ORCA

A swatch, series name and optional value that key a chart.

Built from: `swatch`, `chart-dot`

Composition: A swatch, series name and optional value that key a chart. Legend item is a simple component composed of 2 primitives: Swatch and Dot (chart marker). Swatch and Dot (chart marker) are optional (0..1). It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Legend item"] {
    <<simple component>>
  }
  class n1["Swatch"] {
    <<primitive>>
  }
  class n2["Dot (chart marker)"] {
    <<primitive>>
  }
  n0 *-- "0..1" n1
  n0 *-- "0..1" n2
```

### General description

A small colour swatch beside a name that explains what a colour or line in a chart or map stands for. Together the items form a legend.

#### Use cases

- Naming each series in a multi-series chart.
- Explaining colours on a map or diagram.
- Showing values next to each category in a chart summary.

#### When not to use it

- Single-series charts; a clear title is enough.
- Charts with just a few points; label the points directly.

#### Best practices

- Use the same colour and shape in the legend as in the chart.
- Place the legend close to the chart.
- Do not rely on colour alone; add shapes, patterns or direct labels.
- Keep names short and in the same order as the chart.

### When to use

- Below or beside every multi-series chart and map.

### How to use

- `<ul class="orca-legend">` of `<li class="orca-legend__item">` with a swatch (or line swatch, or chart dot shape), the name and `.orca-legend__value`.
- `--column` for a vertical legend with values aligned right.

#### Example: Legend

```django
<ul class="orca-legend orca-legend--column" style="max-width: 16rem">
  <li class="orca-legend__item"><span class="orca-swatch" style="--orca-swatch: var(--orca-chart-1)"></span>Entrance A<span class="orca-legend__value">1,204</span></li>
  <li class="orca-legend__item"><span class="orca-swatch" style="--orca-swatch: var(--orca-chart-2)"></span>Entrance B<span class="orca-legend__value">980</span></li>
  <li class="orca-legend__item"><span class="orca-swatch orca-swatch--line" style="--orca-swatch: var(--orca-chart-3)"></span>Target<span class="orca-legend__value">1,000</span></li>
  <li class="orca-legend__item"><span class="orca-mark-dot orca-mark-dot--diamond" style="--orca-swatch: var(--orca-chart-4)"></span>Exit count<span class="orca-legend__value">312</span></li>
</ul>
```

**Classes:** `.orca-legend`, `.orca-legend__item`, `.orca-legend__value`, `.orca-legend--column`

**Tokens:** `--orca-space-8`, `--orca-space-24`, `--orca-type-detail`, `--orca-space-16`, `--orca-text-muted`, `--orca-space-4`

**Principles applied:** Practical UI C03: Communicate meaning beyond colour; Miller's law: chunk information so working memory is not overloaded

**ORCA guide items covered:** Legend item

---

## Zone row

`id: zone-row` · level: simple components · source: ORCA

A counting zone in a list: its swatch, name, type, count and actions.

Built from: `zone-swatch`, `badge`, `muted-text`, `tabular-number`, `icon`, `icon-button`

Composition: A counting zone in a list: its swatch, name, type, count and actions. Zone row is a simple component composed of 6 primitives: Zone swatch, Badge, Muted text, Tabular number, Icon and Icon button. Badge, Muted text and Tabular number are optional (0..1); every other part is there exactly once (1). It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Zone row"] {
    <<simple component>>
  }
  class n1["Zone swatch"] {
    <<primitive>>
  }
  class n2["Badge"] {
    <<primitive>>
  }
  class n3["Muted text"] {
    <<primitive>>
  }
  class n4["Tabular number"] {
    <<primitive>>
  }
  class n5["Icon"] {
    <<primitive>>
  }
  class n6["Icon button"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "0..1" n2
  n0 *-- "0..1" n3
  n0 *-- "0..1" n4
  n0 *-- "1" n5
  n0 *-- "1" n6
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
  <div class="orca-zone-row">
    <span class="orca-zone-swatch" style="--orca-zone: var(--orca-chart-3)"></span>
    <span class="orca-zone-row__name">Queue</span>
    <span class="orca-zone-row__count orca-num">38</span>
    <button class="orca-icon-button orca-icon-button--sm" type="button" aria-label="Edit Queue">
      {% icon "edit" %}
    </button>
  </div>
</div>
```

**Classes:** `.orca-zone-row`, `.orca-zone-row__name`, `.orca-zone-row__count`

**Tokens:** `--orca-space-8`, `--orca-space-16`, `--orca-hairline`, `--orca-border-weak`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Miller's law: chunk information so working memory is not overloaded; Practical UI C03: Communicate meaning beyond colour

**ORCA guide items covered:** Zone row

---

## Line-count item

`id: line-count-item` · level: simple components · source: ORCA

A counting line with people in and out, each with a direction arrow.

Built from: `swatch`, `icon`, `tabular-number`, `sr-only`

Composition: A counting line with people in and out, each with a direction arrow. Line-count item is a simple component composed of 4 primitives: Swatch, Icon, Tabular number and Screen-reader-only text. Icon, Tabular number and Screen-reader-only text come one or more times (1..*); every other part is there exactly once (1). It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Line-count item"] {
    <<simple component>>
  }
  class n1["Swatch"] {
    <<primitive>>
  }
  class n2["Icon"] {
    <<primitive>>
  }
  class n3["Tabular number"] {
    <<primitive>>
  }
  class n4["Screen-reader-only text"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1..*" n2
  n0 *-- "1..*" n3
  n0 *-- "1..*" n4
```

### General description

A row that shows how many people or objects crossed a line in each direction, with arrows for the two directions. It reports counts for each line.

#### Use cases

- Counting people entering and leaving a door.
- Reporting vehicles crossing a road line.
- Comparing in and out totals for each entrance.

#### When not to use it

- Counts for areas rather than lines; use an area or zone summary.
- Trends over time; use a chart.

#### Best practices

- Show direction with arrows and words, not colour alone.
- Use aligned digits so numbers line up in a list.
- Label each line with a meaningful name.
- Keep the same order of in and out on every row.

### When to use

- Line-crossing counts on video and run pages.

### How to use

- `<div class="orca-line-count">` with a swatch, `.orca-line-count__name`, and two `.orca-line-count__dir` spans ('↓ 612 in', '↑ 598 out') using arrow icons and hidden words.

#### Example: Lines

```django
<div style="max-width: 30rem">
  <div class="orca-line-count">
    <span class="orca-swatch" style="--orca-swatch: var(--orca-chart-1)"></span>
    <span class="orca-line-count__name">Main door</span>
    <span class="orca-line-count__dir">
      {% icon "arrow-down" %}
      <span class="orca-num">612</span>
      <span class="orca-sr-only"> in</span>
    </span>
    <span class="orca-line-count__dir">
      {% icon "arrow-up" %}
      <span class="orca-num">598</span>
      <span class="orca-sr-only"> out</span>
    </span>
  </div>
  <div class="orca-line-count">
    <span class="orca-swatch" style="--orca-swatch: var(--orca-chart-2)"></span>
    <span class="orca-line-count__name">Side door</span>
    <span class="orca-line-count__dir">
      {% icon "arrow-down" %}
      <span class="orca-num">88</span>
      <span class="orca-sr-only"> in</span>
    </span>
    <span class="orca-line-count__dir">
      {% icon "arrow-up" %}
      <span class="orca-num">91</span>
      <span class="orca-sr-only"> out</span>
    </span>
  </div>
</div>
```

**Classes:** `.orca-line-count`, `.orca-line-count__name`, `.orca-line-count__dir`

**Tokens:** `--orca-space-8`, `--orca-space-16`, `--orca-hairline`, `--orca-border-weak`, `--orca-space-4`, `--orca-icon-xs`, `--orca-text-muted`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Practical UI C03: Communicate meaning beyond colour; Practical UI W11: Make numbers scannable

**ORCA guide items covered:** Line-count item

---

## Media object

`id: media-object` · level: simple components · source: ORCA

An image or avatar beside a block of text.

Built from: `thumbnail`, `avatar`

Composition: An image or avatar beside a block of text. Media object is a simple component composed of 2 primitives: Thumbnail image and Avatar. Thumbnail image and Avatar are optional (0..1). It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Media object"] {
    <<simple component>>
  }
  class n1["Thumbnail image"] {
    <<primitive>>
  }
  class n2["Avatar"] {
    <<primitive>>
  }
  n0 *-- "0..1" n1
  n0 *-- "0..1" n2
```

### General description

An image, avatar or icon placed beside a block of text. The picture helps people recognise the item before they read.

#### Use cases

- Comments and messages with the author's avatar.
- Search results or product summaries with a thumbnail.
- Notifications with an icon and short text.

#### When not to use it

- Large hero images; use a card with a full-width image.
- Text-only content; use a plain list.

#### Best practices

- Keep the image size the same across items.
- Give the image empty alt text when the text already names the thing.
- Align the picture to the top or centre consistently.
- Keep the text short enough to avoid wrapping around the picture.

### When to use

- Comments, notifications, search results, people and product summaries.

### How to use

- `<div class="orca-media">` with the media (thumbnail, avatar, icon) and `.orca-media__body`; `--center` aligns them vertically.
- The media is decorative (`alt=""`) when the body names the thing.

#### Example: Media object

```django
<div class="orca-media" style="max-width: 28rem">
  <img class="orca-thumb" src="{% static "orca/img/sample-street.svg" %}" alt="" width="48" height="48">
  <div class="orca-media__body">
    <span class="orca-card-title">Entrance A</span>
    <span class="orca-small orca-muted">2 people at the door · 08:14</span>
  </div>
</div>
<div class="orca-media orca-media--center" style="max-width: 28rem; margin-top: var(--orca-space-16)">
  <span class="orca-avatar" aria-hidden="true">AL</span>
  <div class="orca-media__body">
    <span class="orca-card-title">Ada Lovelace</span>
    <span class="orca-small orca-muted">Edited Entrance A · 08:20</span>
  </div>
</div>
```

**Classes:** `.orca-media`, `.orca-media__body`, `.orca-media--center`

**Tokens:** `--orca-space-16`, `--orca-space-4`

**Principles applied:** Practical UI L01: Group related information; Miller's law: chunk information so working memory is not overloaded

**ORCA guide items covered:** Media object

---

## Card

`id: card` · level: simple components · source: Tangerine

A container for one object: optional media, body and footer. Outlined (default), elevated or filled.

Built from: `card-kicker`, `card-title`, `card-meta`

Composition: A container for one object: optional media, body and footer. Outlined (default), elevated or filled. Card is a simple component composed of 3 primitives: Card kicker, Card title and Card meta. Card kicker and Card meta are optional (0..1); every other part is there exactly once (1). It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Card"] {
    <<simple component>>
  }
  class n1["Card kicker"] {
    <<primitive>>
  }
  class n2["Card title"] {
    <<primitive>>
  }
  class n3["Card meta"] {
    <<primitive>>
  }
  n0 *-- "0..1" n1
  n0 *-- "1" n2
  n0 *-- "0..1" n3
```

### General description

A bordered container that groups the information and actions about one item, such as an image, a title, details and a footer. Cards sit well in grids.

#### Use cases

- Browsing collections such as products, projects or reports.
- Summarising an item with a picture and key facts.
- Presenting a set of options side by side.

#### When not to use it

- Wrapping every section of a page; use spacing and headings.
- Comparing many attributes across items; use a table.

#### Best practices

- Make each card about one thing.
- Keep the same content order on every card in a set.
- Give the title the most visual weight.
- Keep cards in a grid the same height and width for easy scanning.

### When to use

- Collections of objects people browse: videos, sites, reports.
- Outlined in content; elevated over maps or media; filled inside panels.

### When not to use

- Wrapping every section of a page in a card: use spacing and section titles.

### How to use

- `<article class="orca-card">` with `.orca-card__media` (image in a reserved 16:9 box), `.orca-card__body` (kicker, title, meta, text) and `.orca-card__footer`.
- Variants: `--elevated`, `--filled`. Lay cards out in `.orca-card-grid`.

#### Example: Variants, with and without kicker and meta

```django
<ul class="orca-card-grid">
  <li>
    <article class="orca-card">
      <div class="orca-card__body">
        <p class="orca-card-kicker">Outlined</p>
        <h3 class="orca-card-title">North building</h3>
        <p class="orca-card-meta">12 videos · 5 zones</p>
      </div>
    </article>
  </li>
  <li>
    <article class="orca-card orca-card--elevated">
      <div class="orca-card__body">
        <p class="orca-card-kicker">Elevated</p>
        <h3 class="orca-card-title">Warehouse</h3>
        <p class="orca-card-meta">4 videos · 2 zones</p>
      </div>
    </article>
  </li>
  <li>
    <article class="orca-card orca-card--filled">
      <div class="orca-card__body">
        <p class="orca-card-kicker">Filled</p>
        <h3 class="orca-card-title">Car park</h3>
        <p class="orca-card-meta">2 videos</p>
      </div>
    </article>
  </li>
  <li>
    <article class="orca-card">
      <div class="orca-card__body">
        <h3 class="orca-card-title">Loading dock</h3>
      </div>
    </article>
  </li>
</ul>
```

**Classes:** `.orca-card`, `.orca-card--elevated`, `.orca-card--filled`, `.orca-card__media`, `.orca-card__body`, `.orca-card__footer`, `.orca-card-grid`

**Tokens:** `--orca-bg-panel`, `--orca-text`, `--orca-bg-elevated`, `--orca-shadow-elevated`, `--orca-bg-alt`, `--orca-space-4`, `--orca-space-16`, `--orca-space-8`, `--orca-space-12`, `--orca-hairline`, `--orca-border-weak`

**Principles applied:** Practical UI L01: Group related information; Practical UI C12: Use elevation consistently

**Related:** `card-footer`, `linked-card`

**ORCA guide items covered:** Card; Card (outlined, elevated, filled)

---

## Card footer

`id: card-footer` · level: simple components · source: ORCA

The bottom strip of a card for status and actions.

Built from: `status-dot`, `icon-button`, `icon`, `pin-button`, `small-text`

Composition: The bottom strip of a card for status and actions. Card footer is a simple component composed of 5 primitives: Status dot, Icon button, Icon, Pin button and Small text. Icon button and Icon come one or more times (1..*); every other part is there exactly once (1). It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Card footer"] {
    <<simple component>>
  }
  class n1["Status dot"] {
    <<primitive>>
  }
  class n2["Icon button"] {
    <<primitive>>
  }
  class n3["Icon"] {
    <<primitive>>
  }
  class n4["Pin button"] {
    <<primitive>>
  }
  class n5["Small text"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1..*" n2
  n0 *-- "1..*" n3
  n0 *-- "1" n4
  n0 *-- "1" n5
```

### General description

The bottom strip of a card that holds its status and its actions. Keeping them in one place makes every card behave the same way.

#### Use cases

- Showing an item's status, such as online or draft.
- Adding one or two quick actions to a card.
- Holding a small menu of more actions.

#### When not to use it

- Many actions on a card; move them to the item's own page.
- Essential content; keep that in the card body.

#### Best practices

- Put the status on the left and actions on the right.
- Limit actions to one or two so the footer stays clear.
- Use clear labels or accessible names for icon buttons.
- Keep the footer in the same position on all cards.

### When to use

- Cards with a status or one or two actions.

### How to use

- `<div class="orca-card__footer">` with a status on the left and `.orca-card__footer-end` holding icon buttons or a small button.
- Footer controls stay clickable inside a linked card (they sit above the stretched link).

#### Example: Footer

```django
<article class="orca-card" style="max-width: 18rem">
  <div class="orca-card__body">
    <h3 class="orca-card-title">Entrance A</h3>
    <p class="orca-card-meta">North building</p>
  </div>
  <div class="orca-card__footer">
    <span class="orca-status orca-small"><span class="orca-dot orca-dot--positive"></span>Online</span>
    <span class="orca-card__footer-end">
      <button class="orca-icon-button orca-icon-button--sm orca-pin" type="button" aria-pressed="false" aria-label="Pin Entrance A" data-orca-toggle>
        {% icon "pin" %}
      </button>
      <button class="orca-icon-button orca-icon-button--sm" type="button" aria-label="More actions for Entrance A">
        {% icon "more" %}
      </button>
    </span>
  </div>
</article>
```

**Classes:** `.orca-card__footer`, `.orca-card__footer-end`

**Tokens:** `--orca-space-8`, `--orca-space-12`, `--orca-space-16`, `--orca-hairline`, `--orca-border-weak`, `--orca-space-4`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Practical UI F09: Keep visual and functional behaviour consistent; Practical UI L14: Reduce travel between related actions

**ORCA guide items covered:** Card footer

---

## Linked card

`id: linked-card` · level: simple components · source: ORCA

A card whose whole area opens the object, built with one real link on the title.

Built from: `card`

Composition: A card whose whole area opens the object, built with one real link on the title. Linked card is a simple component composed of 1 simple component: Card. Card is itself composed of Card kicker, Card title and Card meta. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 3 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Linked card"] {
    <<simple component>>
  }
  class n1["Card"] {
    <<simple component>>
  }
  class n2["Card kicker"] {
    <<primitive>>
  }
  class n3["Card title"] {
    <<primitive>>
  }
  class n4["Card meta"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n1 *-- "0..1" n2
  n1 *-- "1" n3
  n1 *-- "0..1" n4
```

### General description

A card where the whole area can be clicked to open the item it describes. It gives people a large target while exposing just one link to assistive technology.

#### Use cases

- Cards that open a detail page, such as articles or projects.
- Grids of places, products or reports.
- Mobile-friendly lists where a big tap target helps.

#### When not to use it

- Cards with several equal actions; use a normal card with buttons.
- Cards that contain other links; nesting links causes errors.

#### Best practices

- Put one clear link on the card's title.
- Never place a link inside another link.
- Keep secondary controls reachable and above the main link area.
- Show a clear hover and focus state across the whole card.

### When to use

- Cards whose main action is opening the object.

### How to use

- Add `--link` to the card and put `<a class="orca-card__link" href=…>` around the title text; its `::after` covers the card.
- Other controls inside go in the footer, which sits above the link. Never nest links.

#### Example: Linked cards

```django
<ul class="orca-card-grid">
  <li>
    <article class="orca-card orca-card--link">
      <div class="orca-card__media">
        <img src="{% static "orca/img/sample-street.svg" %}" alt="">
      </div>
      <div class="orca-card__body">
        <p class="orca-card-kicker">Video</p>
        <h3 class="orca-card-title">
          <a class="orca-card__link" href="#">Entrance A</a>
        </h3>
        <p class="orca-card-meta">North building · online</p>
      </div>
    </article>
  </li>
  <li>
    <article class="orca-card orca-card--link">
      <div class="orca-card__media">
        <img src="{% static "orca/img/sample-floor.svg" %}" alt="">
      </div>
      <div class="orca-card__body">
        <h3 class="orca-card-title">
          <a class="orca-card__link" href="#">North building plan</a>
        </h3>
        <p class="orca-card-meta">Updated 3 March</p>
      </div>
    </article>
  </li>
</ul>
```

**Classes:** `.orca-card--link`, `.orca-card__link`

**Tokens:** `--orca-focus-width`, `--orca-focus`

**Principles applied:** Fitts's law: big, close, well-spaced targets are faster and safer; Practical UI W14: Give links meaningful destination names

**ORCA guide items covered:** Linked card

---

## Accordion

`id: accordion` · level: simple components · source: Tangerine

A stack of sections that open and close, built on details and summary.

Built from: `icon`, `paragraph`

Composition: A stack of sections that open and close, built on details and summary. Accordion is a simple component composed of 2 primitives: Icon and Paragraph. Icon and Paragraph come one or more times (1..*). It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Accordion"] {
    <<simple component>>
  }
  class n1["Icon"] {
    <<primitive>>
  }
  class n2["Paragraph"] {
    <<primitive>>
  }
  n0 *-- "1..*" n1
  n0 *-- "1..*" n2
```

### General description

A stack of headings that each open and close a section of content. People see all topics first and open only what they need.

#### Use cases

- Frequently asked questions.
- Advanced settings or optional details.
- Long pages with grouped information, especially on small screens.

#### When not to use it

- Content most people need; show it directly.
- Sequential steps in a process; use a step indicator.
- Navigation between pages; use a menu.

#### Best practices

- Write headings as the topic or question people look for.
- Use a clear marker, such as an arrow, to show it can open.
- Allow several sections to be open at once.
- Keep panel content short and focused.

### When to use

- FAQs, advanced settings, long lists of grouped details.

### When not to use

- Content most people need: show it.
- Steps of a process: use steps.

### How to use

- `<div class="orca-accordion">` of `<details>` with `<summary>` (a plus and minus `.orca-accordion__marker` + heading text) and `.orca-accordion__panel`; open sections show minus, closed sections show plus.
- Write summaries as the question or topic people look for. Several sections may be open at once.

#### Example: Accordion

```django
<div class="orca-accordion" style="max-width: 32rem">
  <details open>
    <summary>
      <span class="orca-accordion__marker orca-accordion__marker--plus">
        {% icon "plus" size="xs" %}
      </span>
      <span class="orca-accordion__marker orca-accordion__marker--minus">
        {% icon "minus" size="xs" %}
      </span>
      How often are counts updated?
    </summary>
    <div class="orca-accordion__panel">
      <p class="orca-p">Every minute. Reports group older data by hour.</p>
    </div>
  </details>
  <details>
    <summary>
      <span class="orca-accordion__marker orca-accordion__marker--plus">
        {% icon "plus" size="xs" %}
      </span>
      <span class="orca-accordion__marker orca-accordion__marker--minus">
        {% icon "minus" size="xs" %}
      </span>
      Can I export the data?
    </summary>
    <div class="orca-accordion__panel">
      <p class="orca-p">Yes, as CSV from any report.</p>
    </div>
  </details>
</div>
```

**Classes:** `.orca-accordion`, `.orca-accordion__marker`, `.orca-accordion__marker--plus`, `.orca-accordion__marker--minus`, `.orca-accordion__panel`

**Tokens:** `--orca-hairline`, `--orca-border`, `--orca-space-16`, `--orca-control-lg`, `--orca-space-8`, `--orca-type-body`, `--orca-duration-brisk`, `--orca-ease-out`, `--orca-bg-hover`, `--orca-space-48`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Practical UI S04: Reveal secondary information when needed; Miller's law: chunk information so working memory is not overloaded; Jakob's law: work the way products people already know work

**ORCA guide items covered:** Accordion

---

## Steps

`id: steps` · level: simple components · source: Tangerine

The steps of a process with done, current and upcoming markers.

Built from: `step-marker`, `sr-only`

Composition: The steps of a process with done, current and upcoming markers. Steps is a simple component composed of 2 primitives: Step marker and Screen-reader-only text. Step marker comes one or more times (1..*); every other part is there exactly once (1). It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Steps"] {
    <<simple component>>
  }
  class n1["Step marker"] {
    <<primitive>>
  }
  class n2["Screen-reader-only text"] {
    <<primitive>>
  }
  n0 *-- "1..*" n1
  n0 *-- "1" n2
```

### General description

A row or column of numbered stages that shows how far someone has got in a multi-step task. Done, current and upcoming steps look different.

#### Use cases

- Setup or onboarding flows.
- Multi-page forms such as checkout.
- Showing progress in a process with a fixed order.

#### When not to use it

- Tasks with one or two steps; just do the task.
- Free-order sections; use tabs or an accordion.

#### Best practices

- Keep to about three to six steps.
- Name each step with a short verb or noun phrase.
- Show done, current and upcoming states with text or icons, not colour alone.
- Let people go back to completed steps.

### When to use

- Setup flows and multi-step forms of 3 to 6 steps.

### How to use

- `<ol class="orca-steps">` of `.orca-steps__item` (`--done` or `aria-current="step"`) each with a step marker and `.orca-steps__title` (+ `__desc`).
- Done steps may link back for review. `--vertical` for side panels; descriptions hide on phones.

#### Example: Setup steps

```django
<ol class="orca-steps">
  <li class="orca-steps__item orca-steps__item--done">
    <span class="orca-step-marker orca-step-marker--done" aria-hidden="true"></span>
    <span class="orca-steps__title">
      <a href="#">Connect media server</a>
      <span class="orca-sr-only">, done</span>
    </span>
  </li>
  <li class="orca-steps__item" aria-current="step">
    <span class="orca-step-marker orca-step-marker--current" aria-hidden="true"></span>
    <span class="orca-steps__title">Choose videos</span>
    <span class="orca-steps__desc">Pick the doors to count</span>
  </li>
  <li class="orca-steps__item">
    <span class="orca-step-marker" aria-hidden="true"></span>
    <span class="orca-steps__title">Draw zones</span>
  </li>
</ol>
```

**Classes:** `.orca-steps`, `.orca-steps__item`, `.orca-steps__item--done`, `.orca-steps__title`, `.orca-steps__desc`, `.orca-steps--vertical`

**Tokens:** `--orca-type-detail`, `--orca-space-8`, `--orca-space-16`, `--orca-border-width`, `--orca-border`, `--orca-text`, `--orca-weight-strong`, `--orca-accent`, `--orca-type-body`, `--orca-text-muted`, `--orca-space-24`

**Principles applied:** Peak–end rule: people judge an experience by its peak and its end; Hick's law: fewer, clearer choices mean faster decisions; Practical UI R16: Break long forms into sensible steps

**ORCA guide items covered:** Steps

---

## Tree

`id: tree` · level: simple components · source: Tangerine

A hierarchy of items that expand and collapse: sites, buildings, videos.

Built from: `chevron`, `icon`

Composition: A hierarchy of items that expand and collapse: sites, buildings, videos. Tree is a simple component composed of 2 primitives: Accordion chevron and Icon. Accordion chevron and Icon come one or more times (1..*). It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Tree"] {
    <<simple component>>
  }
  class n1["Accordion chevron"] {
    <<primitive>>
  }
  class n2["Icon"] {
    <<primitive>>
  }
  n0 *-- "1..*" n1
  n0 *-- "1..*" n2
```

### General description

A hierarchy of items that people can expand and collapse, like folders within folders. It shows structure and hides depth until needed.

#### Use cases

- Browsing folders, locations or categories.
- Showing an organisation or site structure.
- Choosing an item from nested groups.

#### When not to use it

- Flat lists; use a plain list.
- Main site navigation with only a few levels; use a menu.

#### Best practices

- Indent child items clearly.
- Support keyboard use with arrow keys and Enter.
- Show counts or hints on branches so people know what is inside.
- Mark the current item and keep it visible.

### When to use

- Browsing a hierarchy of objects, such as locations or folders.

### When not to use

- Navigation between pages: use the nav tree.

### How to use

- `<ul class="orca-tree">` with `<li><details><summary>` for branches and `.orca-tree__leaf` for leaves; `.orca-tree__meta` for counts.
- Built on details, so it works with keyboard and screen readers without script; mark the current leaf `aria-current="true"`.

#### Example: Sites

```django
<ul class="orca-tree" style="max-width: 20rem">
  <li>
    <details open>
      <summary>
        <span class="orca-chevron">
          {% icon "chevron-down" %}
        </span>
        North building
        <span class="orca-tree__meta">3</span>
      </summary>
      <ul>
        <li>
          <a class="orca-tree__leaf" href="#" aria-current="true">Entrance A</a>
        </li>
        <li>
          <a class="orca-tree__leaf" href="#">Entrance B</a>
        </li>
        <li>
          <details>
            <summary>
              <span class="orca-chevron">
                {% icon "chevron-down" %}
              </span>
              Basement
              <span class="orca-tree__meta">1</span>
            </summary>
            <ul>
              <li>
                <a class="orca-tree__leaf" href="#">Loading dock</a>
              </li>
            </ul>
          </details>
        </li>
      </ul>
    </details>
  </li>
  <li>
    <details>
      <summary>
        <span class="orca-chevron">
          {% icon "chevron-down" %}
        </span>
        Warehouse
        <span class="orca-tree__meta">4</span>
      </summary>
      <ul>
        <li>
          <a class="orca-tree__leaf" href="#">Gate 1</a>
        </li>
      </ul>
    </details>
  </li>
</ul>
```

**Classes:** `.orca-tree`, `.orca-tree__leaf`, `.orca-tree__meta`

**Tokens:** `--orca-space-24`, `--orca-hairline`, `--orca-border-weak`, `--orca-space-8`, `--orca-space-2`, `--orca-bg-hover`, `--orca-control-lg`, `--orca-text`, `--orca-bg-active`, `--orca-weight-strong`, `--orca-type-detail`, `--orca-text-muted`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Practical UI S04: Reveal secondary information when needed; Miller's law: chunk information so working memory is not overloaded

**ORCA guide items covered:** Tree

---

## Avatar group

`id: avatar-group` · level: simple components · source: Tangerine

Overlapping avatars of the people involved, with '+N' for the rest.

Built from: `avatar`

Composition: Overlapping avatars of the people involved, with '+N' for the rest. Avatar group is a simple component composed of 1 primitive: Avatar. Avatar comes one or more times (1..*). It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Avatar group"] {
    <<simple component>>
  }
  class n1["Avatar"] {
    <<primitive>>
  }
  n0 *-- "1..*" n1
```

### General description

A cluster of overlapping profile pictures showing the people involved with something, with a count for the rest. It shows who is involved without listing everyone.

#### Use cases

- Showing assignees or participants on a task card.
- Displaying members of a team or project.
- Showing who is attending an event.

#### When not to use it

- When people need to see every name; use a full list.
- Showing a single person; use one avatar with the name.

#### Best practices

- Show only a few avatars and a '+N' count for the rest.
- Give each person a text name for assistive technology.
- Link the group to the full list of people.
- Keep avatar sizes the same and overlap small enough to see each face.

### When to use

- Assignees, attendees, members on cards and headers.

### How to use

- `<ul class="orca-avatar-group" aria-label="5 members">` of `<li>` avatars (each with the person's name as `title`/`aria-label`), ending with `.orca-avatar-group__more` '+2'.
- Show at most 3 to 5; link the group to the full list.

#### Example: Members

```django
<ul class="orca-avatar-group" aria-label="5 members: Ada Lovelace, Grace Hopper, Alan Turing and 2 more">
  <li>
    <span class="orca-avatar orca-avatar--s" title="Ada Lovelace">AL</span>
  </li>
  <li>
    <span class="orca-avatar orca-avatar--s" title="Grace Hopper">GH</span>
  </li>
  <li>
    <span class="orca-avatar orca-avatar--s" title="Alan Turing">AT</span>
  </li>
  <li>
    <span class="orca-avatar orca-avatar--s orca-avatar-group__more">+2</span>
  </li>
</ul>
```

**Classes:** `.orca-avatar-group`, `.orca-avatar-group__more`

**Tokens:** `--orca-bg`, `--orca-space-8`, `--orca-neutral-bg-active`

**Principles applied:** Miller's law: chunk information so working memory is not overloaded

**ORCA guide items covered:** Avatar group

---

## Table card

`id: table-card` · level: simple components · source: ORCA

A panel holding a titled table and its pager.

Built from: `table`, `panel-header`, `table-pager`

Composition: A panel holding a titled table and its pager. Table card is a simple component composed of 3 parts: Table, Panel header and Table pager. Panel header is itself composed of Panel title, Button and Icon. Table pager is itself composed of Select (native), Icon button, Pagination summary and Icon. Icon is used by more than one part, so it is drawn once, with a composition from each part that owns it. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 7 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Table card"] {
    <<simple component>>
  }
  class n1["Table"] {
    <<primitive>>
  }
  class n2["Panel header"] {
    <<simple component>>
  }
  class n3["Panel title"] {
    <<primitive>>
  }
  class n4["Button"] {
    <<primitive>>
  }
  class n5["Icon"] {
    <<primitive>>
  }
  class n6["Table pager"] {
    <<simple component>>
  }
  class n7["Select (native)"] {
    <<primitive>>
  }
  class n8["Icon button"] {
    <<primitive>>
  }
  class n9["Pagination summary"] {
    <<simple component>>
  }
  class n10["Tabular number"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
  n2 *-- "1" n3
  n2 *-- "0..*" n4
  n2 *-- "0..1" n5
  n0 *-- "1" n6
  n6 *-- "0..1" n7
  n6 *-- "1..*" n8
  n6 *-- "1" n9
  n9 *-- "1..*" n10
  n6 *-- "1..*" n5
```

### General description

A framed panel that holds a titled table together with its actions and page controls. The frame tells people what the rows are before they read them.

#### Use cases

- Showing a top-ten or recent-items table on a dashboard.
- Listing related records on a detail page.
- Giving a table its own title, description and links.

#### When not to use it

- A table with no title or context; a plain table may be enough.
- A table you can't use on a phone; use a list or cards.

#### Best practices

- Give the table a clear title and a short description.
- Right-align numbers and keep units in the column heading.
- Put page controls and actions close to the table.
- Show a helpful message when there is no data.

### When to use

- Tables on dashboards and detail pages.

### How to use

- `<section class="orca-table-card">` with a panel header (title, description, actions), `.orca-table-wrap` > `table.orca-table`, then a table pager.
- Right-align numbers with `.is-num`; use a `--compact` table for dense data. When empty, show a no-data state in one full-width cell.

#### Example: Table card

```django
<section class="orca-table-card" aria-labelledby="tc-t">
  <div class="orca-panel-header">
    <div class="orca-panel-header__text">
      <h2 class="orca-panel-title" id="tc-t">Busiest entrances</h2>
      <p class="orca-panel-header__desc">Today, all sites</p>
    </div>
    <div class="orca-panel-header__actions">
      <a class="orca-button orca-button--ghost orca-button--dense" href="#">View report</a>
    </div>
  </div>
  <div class="orca-table-wrap">
    <table class="orca-table">
      <thead>
        <tr>
          <th scope="col">Entrance</th>
          <th scope="col">Site</th>
          <th scope="col" class="is-num">Visitors</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td>Entrance A</td>
          <td>North building</td>
          <td class="is-num">4,812</td>
        </tr>
        <tr>
          <td>Gate 1</td>
          <td>Warehouse</td>
          <td class="is-num">2,140</td>
        </tr>
        <tr>
          <td>Entrance B</td>
          <td>North building</td>
          <td class="is-num">1,980</td>
        </tr>
      </tbody>
    </table>
  </div>
  <div class="orca-table-pager">
    <span class="orca-pagination-summary"><span class="orca-num">1–3</span> of <span class="orca-num">14</span></span>
    <span class="orca-table-pager__nav">
      <button class="orca-icon-button orca-icon-button--dense" type="button" aria-label="Previous page" disabled>
        {% icon "chevron-left" %}
      </button>
      <button class="orca-icon-button orca-icon-button--dense" type="button" aria-label="Next page">
        {% icon "chevron-right" %}
      </button>
    </span>
  </div>
</section>
```

**Classes:** `.orca-table-card`

**Tokens:** `--orca-bg-panel`, `--orca-space-16`, `--orca-space-8`, `--orca-hairline`, `--orca-border`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Practical UI L01: Group related information; Practical UI L14: Reduce travel between related actions; Practical UI W11: Make numbers scannable

**ORCA guide items covered:** Table card

---

## Activity entry

`id: activity-entry` · level: simple components · source: ORCA

One audit-log change: what happened, who did it, when, and the before and after values.

Built from: `avatar`, `badge`, `time-label`

Composition: One audit-log change: what happened, who did it, when, and the before and after values. Activity entry is a simple component composed of 3 primitives: Avatar, Badge and Time label. It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Activity entry"] {
    <<simple component>>
  }
  class n1["Avatar"] {
    <<primitive>>
  }
  class n2["Badge"] {
    <<primitive>>
  }
  class n3["Time label"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
  n0 *-- "1" n3
```

### General description

One line in a change history that states what happened, who did it, when, and how a value changed. It builds trust by showing who changed what.

#### Use cases

- Audit logs for shared records.
- History tabs on a record or setting.
- Activity feeds of recent changes by a team.

#### When not to use it

- Real-time chat or comments; use a conversation layout.
- Long-term reporting; use a report with filters.

#### Best practices

- Show who made the change and when.
- Show old and new values side by side.
- Use exact times in logs and relative times in feeds.
- Keep entries short and consistent in structure.

### When to use

- Activity feeds and history tabs of records.

### How to use

- `<div class="orca-activity">` with the actor's avatar, `.orca-activity__head` (action badge, actor, `.orca-activity__time`), and a `<dl class="orca-activity__change">` of field, `<del>` old and `<ins>` new values.
- Times are absolute in logs ('6 Nov, 08:14'), relative in feeds.

#### Example: Change

```django
<div class="orca-activity" style="max-width: 34rem">
  <span class="orca-avatar orca-avatar--s" aria-hidden="true">AL</span>
  <div class="orca-activity__head"><span class="orca-badge orca-badge--subtle orca-badge--info">Updated</span><strong>Ada Lovelace</strong> changed Entrance A<time class="orca-activity__time orca-time" datetime="2026-11-06T08:14">6 Nov, 08:14</time></div>
  <dl class="orca-activity__change">
    <dt>Name</dt>
    <dd><del>Front door</del> → <ins>Entrance A</ins></dd>
    <dt>Interval</dt>
    <dd><del>15 min</del> → <ins>5 min</ins></dd>
  </dl>
</div>
```

**Classes:** `.orca-activity`, `.orca-activity__head`, `.orca-activity__time`, `.orca-activity__change`

**Tokens:** `--orca-space-4`, `--orca-space-12`, `--orca-hairline`, `--orca-border-weak`, `--orca-space-8`, `--orca-type-detail`, `--orca-text-muted`, `--orca-space-2`, `--orca-weight-strong`

**Principles applied:** Peak–end rule: people judge an experience by its peak and its end; Practical UI C03: Communicate meaning beyond colour

**ORCA guide items covered:** Activity entry (badge, actor, time, before and after)

---

## Scroller

`id: scroller` · level: simple components · source: ORCA

A horizontal row that scrolls and snaps, showing part of the next item.

Built from: `card`

Composition: A horizontal row that scrolls and snaps, showing part of the next item. Scroller is a simple component composed of 1 simple component: Card. Card comes one or more times (1..*). Card is itself composed of Card kicker, Card title and Card meta. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 3 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Scroller"] {
    <<simple component>>
  }
  class n1["Card"] {
    <<simple component>>
  }
  class n2["Card kicker"] {
    <<primitive>>
  }
  class n3["Card title"] {
    <<primitive>>
  }
  class n4["Card meta"] {
    <<primitive>>
  }
  n0 *-- "1..*" n1
  n1 *-- "0..1" n2
  n1 *-- "1" n3
  n1 *-- "0..1" n4
```

### General description

A horizontal row of items that scrolls sideways and snaps into place, with part of the next item showing. The partly visible item hints that there is more.

#### Use cases

- Rows of cards on phones.
- Quick filters or tags in a single line.
- Recently viewed items.

#### When not to use it

- Content people must see in full; use a wrapped grid.
- Long lists to scan or compare; use a vertical list.

#### Best practices

- Let the next item peek into view to signal more.
- Make the row reachable and scrollable by keyboard.
- Snap to items so none stops half way.
- Do not hide essential actions off-screen.

### When to use

- Rows of cards on phones; quick filters; recent items.

### How to use

- `<ul class="orca-scroller" tabindex="0" aria-label=…>` of items (each 80% wide up to 16rem).
- It is focusable so keyboard users can scroll with arrow keys.

#### Example: Scroller

```django
<ul class="orca-scroller" tabindex="0" aria-label="Sites" style="max-width: 30rem; padding-inline: 0">
  <li class="orca-card">
    <div class="orca-card__body">
      <h3 class="orca-card-title">North building</h3>
      <p class="orca-card-meta">12 videos</p>
    </div>
  </li>
  <li class="orca-card">
    <div class="orca-card__body">
      <h3 class="orca-card-title">Warehouse</h3>
      <p class="orca-card-meta">4 videos</p>
    </div>
  </li>
  <li class="orca-card">
    <div class="orca-card__body">
      <h3 class="orca-card-title">Car park</h3>
      <p class="orca-card-meta">2 videos</p>
    </div>
  </li>
</ul>
```

**Classes:** `.orca-scroller`

**Tokens:** `--orca-space-16`, `--orca-space-8`, `--orca-border-strong`, `--orca-focus-width`, `--orca-focus`

**Principles applied:** Practical UI S06: Make essential content visible or discoverable; Fitts's law: big, close, well-spaced targets are faster and safer

**ORCA guide items covered:** Scroller (scroll-snap region)

---

## Chart frame

`id: chart-frame` · level: simple components · source: ORCA

The frame around every chart: title, subtitle, legend, reserved plot area, source line and a data table.

Built from: `legend-item`, `no-data-state`, `panel-title`, `button`, `button-size`, `small-text`, `table`

Composition: The frame around every chart: title, subtitle, legend, reserved plot area, source line and a data table. Chart frame is a simple component composed of 7 parts: Legend item, No-data state, Panel title, Button, Button sizes, Small text and Table. Legend item, No-data state, Button and Button sizes are optional (0..1); every other part is there exactly once (1). Legend item is itself composed of Swatch and Dot (chart marker). No-data state is itself composed of Muted text. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 8 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Chart frame"] {
    <<simple component>>
  }
  class n1["Legend item"] {
    <<simple component>>
  }
  class n2["Swatch"] {
    <<primitive>>
  }
  class n3["Dot (chart marker)"] {
    <<primitive>>
  }
  class n4["No-data state"] {
    <<simple component>>
  }
  class n5["Muted text"] {
    <<primitive>>
  }
  class n6["Panel title"] {
    <<primitive>>
  }
  class n7["Button"] {
    <<primitive>>
  }
  class n8["Button sizes"] {
    <<primitive>>
  }
  class n9["Small text"] {
    <<primitive>>
  }
  class n10["Table"] {
    <<primitive>>
  }
  n0 *-- "0..1" n1
  n1 *-- "0..1" n2
  n1 *-- "0..1" n3
  n0 *-- "0..1" n4
  n4 *-- "1" n5
  n0 *-- "1" n6
  n0 *-- "0..1" n7
  n0 *-- "0..1" n8
  n0 *-- "1" n9
  n0 *-- "1" n10
```

### General description

A consistent wrapper around a chart that gives it a title, subtitle, legend, source note and a text version of its data. It helps people read and trust the chart.

#### Use cases

- Wrapping any chart on a dashboard or report.
- Adding units, source and time zone to a chart.
- Offering the chart's data as a table for exact values.

#### When not to use it

- Decorative images with no data; use a plain figure.
- A single number; use a stat card.

#### Best practices

- State what is measured, the unit and the period in the title or subtitle.
- Reserve the chart's space so the page does not jump while it loads.
- Name the source and update time.
- Offer the data as a table for those who cannot read the chart.

### When to use

- Every chart, whatever draws it (SVG, canvas, a charting library).

### How to use

- `<figure class="orca-chart-frame">` with `.orca-chart-frame__head` (title + subtitle with the unit; actions), the legend, `.orca-chart-frame__plot` (set `--orca-ratio`), `<figcaption class="orca-chart-frame__caption">` for source and time zone, and `<details><summary>Show data</summary>` with a table.
- Colours from `--orca-chart-*` tokens; text inside charts uses text tokens so both themes work.

#### Example: Frame with a placeholder plot

```django
<figure class="orca-chart-frame" style="max-width: 36rem">
  <div class="orca-chart-frame__head">
    <div>
      <h3 class="orca-panel-title">Visitors per hour</h3>
      <p class="orca-small orca-muted">Today, people per hour, all entrances</p>
    </div>
    <button class="orca-button orca-button--ghost orca-button--dense" type="button">Export</button>
  </div>
  <ul class="orca-legend">
    <li class="orca-legend__item"><span class="orca-swatch" style="--orca-swatch: var(--orca-chart-1)"></span>Entrance A</li>
    <li class="orca-legend__item"><span class="orca-swatch" style="--orca-swatch: var(--orca-chart-2)"></span>Entrance B</li>
  </ul>
  <div class="orca-chart-frame__plot" style="--orca-ratio: 3 / 1">
    <div class="orca-no-data" style="height: 100%"><strong>Chart area</strong>Draw the chart here.</div>
  </div>
  <figcaption class="orca-chart-frame__caption">Source: line counts · Europe/Paris · updated 09:14</figcaption>
  <details>
    <summary>Show data</summary>
    <table class="orca-table orca-table--compact">
      <thead>
        <tr>
          <th scope="col">Hour</th>
          <th scope="col" class="is-num">Entrance A</th>
          <th scope="col" class="is-num">Entrance B</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td>08:00</td>
          <td class="is-num">412</td>
          <td class="is-num">380</td>
        </tr>
      </tbody>
    </table>
  </details>
</figure>
```

#### Example: Frame around a drawn chart, no actions

```django
<figure class="orca-chart-frame" style="max-width: 36rem">
  <div class="orca-chart-frame__head">
    <div>
      <h3 class="orca-panel-title">Visitors per hour</h3>
      <p class="orca-small orca-muted">Today, people per hour, Entrance A</p>
    </div>
  </div>
  <div class="orca-chart-frame__plot" style="--orca-ratio: 3 / 1">
    <svg viewBox="0 0 90 30" preserveAspectRatio="none" role="img" aria-label="Visitors per hour, Entrance A: 412 at 08:00, 236 at 09:00, 318 at 10:00" style="display: block; width: 100%; height: 100%">
      <rect x="5" y="2" width="20" height="28" fill="var(--orca-chart-1)"/>
      <rect x="35" y="14" width="20" height="16" fill="var(--orca-chart-1)"/>
      <rect x="65" y="8" width="20" height="22" fill="var(--orca-chart-1)"/>
    </svg>
  </div>
  <figcaption class="orca-chart-frame__caption">Source: line counts · Europe/Paris</figcaption>
  <details>
    <summary>Show data</summary>
    <table class="orca-table orca-table--compact">
      <thead>
        <tr>
          <th scope="col">Hour</th>
          <th scope="col" class="is-num">Entrance A</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td>08:00</td>
          <td class="is-num">412</td>
        </tr>
        <tr>
          <td>09:00</td>
          <td class="is-num">236</td>
        </tr>
        <tr>
          <td>10:00</td>
          <td class="is-num">318</td>
        </tr>
      </tbody>
    </table>
  </details>
</figure>
```

**Classes:** `.orca-chart-frame`, `.orca-chart-frame__head`, `.orca-chart-frame__plot`, `.orca-chart-frame__caption`

**Tokens:** `--orca-space-12`, `--orca-space-16`, `--orca-bg-panel`, `--orca-type-detail`, `--orca-accent`, `--orca-space-8`, `--orca-font-sans`, `--orca-text-muted`

**APIs:** `--orca-ratio` — Sets the plot's aspect ratio as width / height; the CSS default applies when unset.

**Principles applied:** Practical UI W04: Lead with the information people seek; Doherty threshold: respond within 400 ms; show progress for anything slower; Postel's law: accept varied input, output reliable and accessible UI; Practical UI C03: Communicate meaning beyond colour

**ORCA guide items covered:** Chart frame

---

## Big number

`id: big-number` · level: simple components · source: ORCA

One large figure with its statement and source.

Built from: `tabular-number`

Composition: One large figure with its statement and source. Big number is a simple component composed of 1 primitive: Tabular number. It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Big number"] {
    <<simple component>>
  }
  class n1["Tabular number"] {
    <<primitive>>
  }
  n0 *-- "1" n1
```

### General description

One large figure with a short sentence and its source. It makes a single fact stand out.

#### Use cases

- Highlighting a key statistic in an article.
- Showing a live count next to a video or chart.
- Summarising a headline result in a report.

#### When not to use it

- Comparing several numbers; use a row of stat cards or a table.
- Numbers without context; add what they measure.

#### Best practices

- Say what the number measures right beside it.
- Name the source and date.
- Write the sign, thousands separators and unit.
- Use it for only one or two key facts per page.

### When to use

- Editorial factoids, live counts beside a video, report highlights.

### When not to use

- Several big numbers side by side: use stat cards in a KPI grid.

### How to use

- `<figure class="orca-factoid"><span class="orca-factoid__number">−34%</span><figcaption><p class="orca-factoid__text">…</p><p class="orca-factoid__source">…</p></figcaption></figure>`.
- Write digits with separators and the sign (W11).

#### Example: Big number

```django
<figure class="orca-factoid" style="margin: 0">
  <span class="orca-factoid__number orca-num">2,480</span>
  <figcaption>
    <p class="orca-factoid__text">videos published this year</p>
    <p class="orca-factoid__source">Library, November 2026</p>
  </figcaption>
</figure>
```

**Classes:** `.orca-factoid`, `.orca-factoid__number`, `.orca-factoid__text`, `.orca-factoid__source`

**Tokens:** `--orca-space-4`, `--orca-space-16`, `--orca-bar`, `--orca-brand`, `--orca-font-sans`, `--orca-type-title`, `--orca-type-detail`, `--orca-text-muted`

**Principles applied:** Von Restorff effect: the one thing that differs is noticed; use emphasis sparingly; Peak–end rule: people judge an experience by its peak and its end; Practical UI W11: Make numbers scannable

**Related:** `factoid`

---

## Summary tile

`id: summary-tile` · level: simple components · source: ORCA

A count and status word, as a link that filters the list to that status.

Built from: `tabular-number`, `status-dot`

Composition: A count and status word, as a link that filters the list to that status. Summary tile is a simple component composed of 2 primitives: Tabular number and Status dot. It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Summary tile"] {
    <<simple component>>
  }
  class n1["Tabular number"] {
    <<primitive>>
  }
  class n2["Status dot"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
```

### General description

A small tile showing a count and a status, such as '3 offline'. Clicking it filters the list below to those items.

#### Use cases

- Overview of how many records have each status.
- Quick filters above a table or list.
- Dashboards that show what needs attention.

#### When not to use it

- Showing trends over time; use a chart.
- Counts that do nothing when clicked, if there are many; use plain stat cards.

#### Best practices

- Pair status colour with a word.
- Show which filter is active.
- Keep counts up to date after changes.
- Make tiles large enough to click or tap easily.

### When to use

- Above lists and tables whose records have a status.

### How to use

- `<a class="orca-summary-tile" href="?status=offline"><span class="orca-summary-tile__value">1</span><span class="orca-summary-tile__label"><span class="orca-dot orca-dot--negative"></span>Offline</span></a>`.
- The tile for the current filter has `aria-current="true"`.

#### Example: Summary tile

```django
<a class="orca-summary-tile" href="#" style="max-width: 10rem">
  <span class="orca-summary-tile__value orca-num">10</span>
  <span class="orca-summary-tile__label"><span class="orca-dot orca-dot--positive"></span>Published</span>
</a>
```

**Classes:** `.orca-summary-tile`, `.orca-summary-tile__value`, `.orca-summary-tile__label`

**Tokens:** `--orca-space-2`, `--orca-space-12`, `--orca-space-16`, `--orca-bg-panel`, `--orca-text`, `--orca-type-detail`, `--orca-border-strong`, `--orca-bg-hover`, `--orca-bar`, `--orca-type-stat`, `--orca-space-4`, `--orca-text-muted`

**Principles applied:** Miller's law: chunk information so working memory is not overloaded; Fitts's law: big, close, well-spaced targets are faster and safer; Practical UI C03: Communicate meaning beyond colour

**Related:** `summary-tiles`

---

## Heat-map row

`id: heat-row` · level: simple components · source: ORCA

One labelled row of heat-map cells, each with its value printed.

Built from: `heat-cell`

Composition: One labelled row of heat-map cells, each with its value printed. Heat-map row is a simple component composed of 1 primitive: Heat-map cell. Heat-map cell comes one or more times (1..*). It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Heat-map row"] {
    <<simple component>>
  }
  class n1["Heat-map cell"] {
    <<primitive>>
  }
  n0 *-- "1..*" n1
```

### General description

One row of a heat map, with a label and coloured cells where shade shows size. It lets people compare values along a line.

#### Use cases

- Busy hours by weekday.
- Availability or capacity grids.
- Activity over time per resource.

#### When not to use it

- Reading exact values only; use a table.
- Showing trends in a single series; use a line chart.

#### Best practices

- Print the value in each cell as well as the shade.
- Label every row and column.
- Use a single colour scale from light to dark.
- Keep the shade steps easy to tell apart.

### When to use

- Capacity and occupancy heat maps, availability grids.

### How to use

- `<tr><th scope="row">Mon</th><td class="orca-heat orca-heat--3">142</td>…</tr>` inside `table.orca-heatmap`.

### Accessibility

- The row header names the row; the column headers name the hours.

#### Example: Row

```django
<table class="orca-heatmap">
  <tbody>
    <tr>
      <th scope="row">Mon</th>
      <td class="orca-heat orca-heat--1">12</td>
      <td class="orca-heat orca-heat--3">142</td>
      <td class="orca-heat orca-heat--5">310</td>
    </tr>
  </tbody>
</table>
```

**Classes:** `.orca-heatmap`, `.orca-heat`

**Tokens:** `--orca-type-detail`, `--orca-space-4`, `--orca-space-8`, `--orca-type-label`, `--orca-text-muted`, `--orca-bg-panel`, `--orca-space-2`, `--orca-heat-0`, `--orca-text`

**Principles applied:** Miller's law: chunk information so working memory is not overloaded; Practical UI C03: Communicate meaning beyond colour

**Related:** `capacity-heat-map`

---

## Column header

`id: column-header` · level: simple components · source: ORCA

A board column's title with its card count and, when set, its limit.

Built from: `badge`

Composition: A board column's title with its card count and, when set, its limit. Column header is a simple component composed of 1 primitive: Badge. It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Column header"] {
    <<simple component>>
  }
  class n1["Badge"] {
    <<primitive>>
  }
  n0 *-- "1" n1
```

### General description

The title of a column in a board of cards, with a count of items and sometimes a limit. It shows where work is piling up.

#### Use cases

- Kanban boards with stages like To do and Done.
- Grouped lists with a count per group.
- Boards that limit work in progress.

#### When not to use it

- Plain tables; use column headings with sorting instead.
- Very many columns; filter or group differently.

#### Best practices

- Show the number of cards in each column.
- Show the limit and flag clearly when it is exceeded.
- Keep titles short.
- Do not rely on colour alone to show the limit is exceeded.

### When to use

- Kanban columns, grouped lists.

### How to use

- `<h3 class="orca-board__head">In progress <span class="orca-badge orca-badge--grey">3</span><span class="orca-board__limit">limit 4</span></h3>`; over the limit, the column gets `.is-over`.

#### Example: Column header

```django
<h3 class="orca-board__head">In progress <span class="orca-badge orca-badge--grey">3</span><span class="orca-board__limit">limit 4</span></h3>
```

**Classes:** `.orca-board__head`, `.orca-board__limit`

**Tokens:** `--orca-space-8`, `--orca-space-4`, `--orca-type-body-strong`, `--orca-type-detail`, `--orca-text-muted`

**Principles applied:** Miller's law: chunk information so working memory is not overloaded; Von Restorff effect: the one thing that differs is noticed; use emphasis sparingly

**Related:** `kanban-board`

---
