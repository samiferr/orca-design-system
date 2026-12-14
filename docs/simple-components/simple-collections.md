# Collections and filtering

Panels, grids of cards, filter bars, list headers, summary tiles, no-results states and record summaries.

## Product grid

`id: product-grid` · level: simple components · source: ORCA

Product items in a responsive grid whose column count adapts to the screen.

Built from: `product-item`

Composition: Product items in a responsive grid whose column count adapts to the screen. Product grid is a simple component composed of 1 simple component: Product item. Product item comes one or more times (1..*). Product item is itself composed of Image, Button and Screen-reader-only text. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 3 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Product grid"] {
    <<simple component>>
  }
  class n1["Product item"] {
    <<simple component>>
  }
  class n2["Image"] {
    <<primitive>>
  }
  class n3["Button"] {
    <<primitive>>
  }
  class n4["Screen-reader-only text"] {
    <<primitive>>
  }
  n0 *-- "1..*" n1
  n1 *-- "1" n2
  n1 *-- "0..1" n3
  n1 *-- "0..1" n4
```

### General description

A grid of product tiles, each with a picture, name and price. The number of columns adapts to the screen.

#### Use cases

- Online shop and catalogue listings.
- Category and search results pages.
- Browsing items by picture.

#### When not to use it

- Comparing many specifications: use a table.
- A single product: use a product page.

#### Best practices

- Keep tiles the same size and shape.
- Show price and name consistently.
- Use pagination or load more below the grid.
- Put sorting and filtering above the grid.
- Give every image a useful text alternative or an empty one if decorative.

### When to use

- Catalogues and shop listings.

### How to use

- `<ul class="orca-product-grid">` of `<li>` product items; tiles are at least 12rem wide.
- Above the grid: the list header with count, sort and filters; below it: pagination.

#### Example: Grid

```django
<ul class="orca-product-grid">
  {% for n in "1234" %}
    <li>
      <article class="orca-product">
        <div class="orca-product__image">
          <img class="orca-img" src="{% static "orca/img/sample-street.svg" %}" alt="">
        </div>
        <h3 class="orca-product__name">
          <a href="#">Dome video {{ n }}, 4 MP</a>
        </h3>
        <p class="orca-product__price" style="margin: 0">€1{{ n }}9</p>
      </article>
    </li>
  {% endfor %}
</ul>
```

**Classes:** `.orca-product-grid`

**Tokens:** `--orca-space-24`, `--orca-space-16`

**Principles applied:** Miller's law: chunk information so working memory is not overloaded; Postel's law: accept varied input, output reliable and accessible UI

**ORCA guide items covered:** Product grid

---

## Video grid

`id: video-grid` · level: simple components · source: Tangerine

Video cards in a grid, pinned videos first, offline videos clearly marked.

Built from: `video-card`

Composition: Video cards in a grid, pinned videos first, offline videos clearly marked. Video grid is a simple component composed of 1 simple component: Video card. Video card comes one or more times (1..*). Video card is itself composed of Linked card, Snapshot image, Status dot, Pin button, Icon and 6 more. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 13 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Video grid"] {
    <<simple component>>
  }
  class n1["Video card"] {
    <<simple component>>
  }
  class n2["Linked card"] {
    <<simple component>>
  }
  class n3["Card"] {
    <<simple component>>
  }
  class n4["Card kicker"] {
    <<primitive>>
  }
  class n5["Card title"] {
    <<primitive>>
  }
  class n6["Card meta"] {
    <<primitive>>
  }
  class n7["Snapshot image"] {
    <<primitive>>
  }
  class n8["Status dot"] {
    <<primitive>>
  }
  class n9["Pin button"] {
    <<primitive>>
  }
  class n10["Icon"] {
    <<primitive>>
  }
  class n11["Aspect-ratio utilities"] {
    <<primitive>>
  }
  class n12["Badge"] {
    <<primitive>>
  }
  class n13["Icon button"] {
    <<primitive>>
  }
  class n14["Muted text"] {
    <<primitive>>
  }
  class n15["Small text"] {
    <<primitive>>
  }
  class n16["Tabular number"] {
    <<primitive>>
  }
  n0 *-- "1..*" n1
  n1 *-- "1" n2
  n2 *-- "1" n3
  n3 *-- "0..1" n4
  n3 *-- "1" n5
  n3 *-- "0..1" n6
  n1 *-- "0..1" n7
  n1 *-- "1" n8
  n1 *-- "0..1" n9
  n1 *-- "0..1" n10
  n1 *-- "1" n11
  n1 *-- "0..1" n12
  n1 *-- "0..1" n13
  n1 *-- "0..1" n14
  n1 *-- "1..*" n15
  n1 *-- "0..1" n16
```

### General description

A grid of video cards showing a preview image, name and status for each video or camera.

#### Use cases

- Dashboards of cameras or video streams.
- Video libraries in card view.
- Showing which videos are live or offline.

#### When not to use it

- Comparing many details: use a table.
- Watching one stream closely: use a full player.

#### Best practices

- Show important items such as pinned videos first.
- Mark offline items with text and a badge, not colour alone.
- Reserve the image space so the page does not jump.
- Show a placeholder while previews load.

### When to use

- Dashboards and video lists in card view.

### How to use

- `<ul class="orca-video-grid">` of video cards; order pinned first, then by name. Each image sits in a reserved 16:9 frame so the grid never jumps.
- Pair with the view toggle (cards or table) and a skeleton while snapshots load.

#### Example: Grid

```django
<ul class="orca-video-grid">
  {% for c in sample.videos|slice:":3" %}
    <li>
      <article class="orca-card orca-card--link orca-video-card">
        {% if c.status == "negative" %}
          <div class="orca-ratio orca-ratio--16x9 orca-frame--removed">No image since {{ c.last }}</div>
          <span class="orca-badge orca-badge--negative orca-video-card__flag">Offline</span>
        {% else %}
          <div class="orca-ratio orca-ratio--16x9">
            <img src="{% static "orca/img/sample-street.svg" %}" alt="">
          </div>
        {% endif %}
        <div class="orca-card__body">
          <h3 class="orca-card-title">
            <a class="orca-card__link" href="#">{{ c.name }}</a>
          </h3>
          <span class="orca-status orca-small"><span class="orca-dot orca-dot--{{ c.status }}"></span>{{ c.status_text }} · {{ c.site }}</span>
        </div>
      </article>
    </li>
  {% endfor %}
</ul>
```

**Classes:** `.orca-video-grid`

**Tokens:** `--orca-space-16`

**Principles applied:** Miller's law: chunk information so working memory is not overloaded; Fitts's law: big, close, well-spaced targets are faster and safer; Von Restorff effect: the one thing that differs is noticed; use emphasis sparingly

**ORCA guide items covered:** Video grid

---

## KPI grid

`id: kpi-grid` · level: simple components · source: Tangerine

A row of stat cards that summarise current state, each linking to its detail.

Built from: `stat-card`, `status-icon`

Composition: A row of stat cards that summarise current state, each linking to its detail. KPI grid is a simple component composed of 2 parts: Stat card and Status icon. Stat card comes one or more times (1..*); every other part is there exactly once (1). Stat card is itself composed of Stat label, Delta (up, down, flat), Icon and Stat value. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 5 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["KPI grid"] {
    <<simple component>>
  }
  class n1["Stat card"] {
    <<simple component>>
  }
  class n2["Stat label"] {
    <<primitive>>
  }
  class n3["Delta (up, down, flat)"] {
    <<primitive>>
  }
  class n4["Icon"] {
    <<primitive>>
  }
  class n5["Stat value"] {
    <<primitive>>
  }
  class n6["Status icon"] {
    <<primitive>>
  }
  n0 *-- "1..*" n1
  n1 *-- "1" n2
  n1 *-- "0..1" n3
  n1 *-- "1..*" n4
  n1 *-- "1" n5
  n0 *-- "1" n6
```

### General description

A row of cards showing the most important numbers, each often with a change over time and a link to details.

#### Use cases

- The top of a dashboard or report.
- A quick health check of a system or business.
- Linking key numbers to deeper pages.

#### When not to use it

- Detailed analysis: use charts and tables.
- More than about six metrics: pick the ones people act on.

#### Best practices

- Show only a few numbers that matter.
- Add a comparison, such as change since last week.
- Label every number with a clear name and unit.
- Link each card to its source.

### When to use

- The top of dashboards and report pages.

### When not to use

- More than about six cards: choose the ones people act on.

### How to use

- `<div class="orca-kpi-grid">` of stat cards (as links when they lead somewhere), each with its comparison and, where useful, a sparkline.

#### Example: KPIs

```django
<div class="orca-kpi-grid">
  <a class="orca-stat-card" href="#">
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
  </a>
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
  <a class="orca-stat-card" href="#">
    <div class="orca-stat-card__head">
      <span class="orca-stat-card__icon" aria-hidden="true">
        {% icon "play" %}
      </span>
      <p class="orca-stat-label">Videos online</p>
    </div>
    <p class="orca-stat-value">11 of 12</p>
    <div class="orca-stat-card__foot">
      <span class="orca-with-icon">
        {% status_icon "negative" size="xs" %}
        Loading dock offline
      </span>
    </div>
  </a>
  <a class="orca-stat-card" href="#">
    <div class="orca-stat-card__head">
      <span class="orca-stat-card__icon" aria-hidden="true">
        {% icon "statistics" %}
      </span>
      <p class="orca-stat-label">Count accuracy</p>
    </div>
    <p class="orca-stat-value">96.4%</p>
    <div class="orca-stat-card__foot">last 7 days</div>
  </a>
</div>
```

**Classes:** `.orca-kpi-grid`

**Tokens:** `--orca-space-16`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.; `{% status_icon %}` — Maps positive, caution, negative, info, and neutral tones to the corresponding status glyph.

**Principles applied:** Miller's law: chunk information so working memory is not overloaded; Von Restorff effect: the one thing that differs is noticed; use emphasis sparingly

**ORCA guide items covered:** KPI grid

---

## Capacity heat map

`id: capacity-heat-map` · level: simple components · source: Tangerine

Occupancy by weekday and hour as shaded cells with printed values and a scale legend.

Built from: `heat-row`

Composition: Occupancy by weekday and hour as shaded cells with printed values and a scale legend. Capacity heat map is a simple component composed of 1 simple component: Heat-map row. Heat-map row is itself composed of Heat-map cell. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 1 distinct primitive.

```mermaid
classDiagram
  direction LR
  class n0["Capacity heat map"] {
    <<simple component>>
  }
  class n1["Heat-map row"] {
    <<simple component>>
  }
  class n2["Heat-map cell"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n1 *-- "1..*" n2
```

### General description

A table of shaded cells showing how busy something is across days and hours. Darker cells mean higher values.

#### Use cases

- Spotting the busiest hours of a venue.
- Planning staff and opening hours.
- Finding patterns in activity over a week.

#### When not to use it

- Exact comparisons of a few values: use a table or bar chart.
- Trends over time: use a line chart.

#### Best practices

- Print the value in each cell so it does not depend on colour.
- Show a legend explaining the scale.
- Use one colour in graded steps.
- Mark missing data differently from low values.

### When to use

- Capacity reports, staffing and opening-hours decisions.

### How to use

- `<table class="orca-heatmap">` with a caption, hour headers (`th scope="col"`), weekday headers (`th scope="row"`) and `td.orca-heat.orca-heat--0…5` cells; `--empty` for no data.
- Put the scale under it in `.orca-heatmap-legend` with the range each level covers; wrap in `.orca-table-wrap` for phones.

#### Example: Heat map

```django
<div class="orca-table-wrap">
  <table class="orca-heatmap">
    <caption class="orca-panel-title" style="text-align: start; padding-bottom: var(--orca-space-8)">People inside, average by hour</caption>
    <thead>
      <tr>
        <td></td>
        <th scope="col">09</th>
        <th scope="col">11</th>
        <th scope="col">13</th>
        <th scope="col">15</th>
        <th scope="col">17</th>
        <th scope="col">19</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <th scope="row">Mon</th>
        <td class="orca-heat orca-heat--1">120</td>
        <td class="orca-heat orca-heat--2">340</td>
        <td class="orca-heat orca-heat--3">610</td>
        <td class="orca-heat orca-heat--2">420</td>
        <td class="orca-heat orca-heat--3">580</td>
        <td class="orca-heat orca-heat--1">190</td>
      </tr>
      <tr>
        <th scope="row">Fri</th>
        <td class="orca-heat orca-heat--1">160</td>
        <td class="orca-heat orca-heat--3">620</td>
        <td class="orca-heat orca-heat--5">1,010</td>
        <td class="orca-heat orca-heat--4">760</td>
        <td class="orca-heat orca-heat--4">910</td>
        <td class="orca-heat orca-heat--2">310</td>
      </tr>
      <tr>
        <th scope="row">Sun</th>
        <td class="orca-heat orca-heat--empty">–</td>
        <td class="orca-heat orca-heat--0">40</td>
        <td class="orca-heat orca-heat--1">150</td>
        <td class="orca-heat orca-heat--1">180</td>
        <td class="orca-heat orca-heat--0">70</td>
        <td class="orca-heat orca-heat--empty">–</td>
      </tr>
    </tbody>
  </table>
</div>
<p class="orca-heatmap-legend">Fewer <span class="orca-heat orca-heat--0"></span><span class="orca-heat orca-heat--1"></span><span class="orca-heat orca-heat--2"></span><span class="orca-heat orca-heat--3"></span><span class="orca-heat orca-heat--4"></span><span class="orca-heat orca-heat--5"></span> More · – closed</p>
```

**Classes:** `.orca-heatmap`, `.orca-heatmap-legend`

**Tokens:** `--orca-type-detail`, `--orca-space-4`, `--orca-space-8`, `--orca-type-label`, `--orca-text-muted`, `--orca-bg-panel`

**Principles applied:** Practical UI C03: Communicate meaning beyond colour; Practical UI W11: Make numbers scannable; Miller's law: chunk information so working memory is not overloaded

**ORCA guide items covered:** Capacity heat map

---

## Event timeline

`id: event-timeline` · level: simple components · source: Tangerine

Alerts and events grouped by day, newest first, each with its status, time and snapshot.

Built from: `timeline-item`, `text-link`

Composition: Alerts and events grouped by day, newest first, each with its status, time and snapshot. Event timeline is a simple component composed of 2 parts: Timeline item and Text link. Timeline item and Text link come one or more times (1..*). Timeline item is itself composed of Status dot and Time label. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 3 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Event timeline"] {
    <<simple component>>
  }
  class n1["Timeline item"] {
    <<simple component>>
  }
  class n2["Status dot"] {
    <<primitive>>
  }
  class n3["Time label"] {
    <<primitive>>
  }
  class n4["Text link"] {
    <<primitive>>
  }
  n0 *-- "1..*" n1
  n1 *-- "1" n2
  n1 *-- "1" n3
  n0 *-- "1..*" n4
```

### General description

A list of events in time order, grouped by day, with markers showing the sequence and type of each event.

#### Use cases

- Alert and activity histories.
- Audit logs and incident reviews.
- The history of a single item.

#### When not to use it

- Comparing many events by detail: use a table.
- Future plans: use a calendar or agenda.

#### Best practices

- Group by day with clear day headings.
- Show the newest first unless the story reads better in order.
- Use text as well as colour for status.
- Show the time for each event.
- Link each entry to its details.

### When to use

- Alert lists, audit and incident views, a video's history.

### How to use

- `<div class="orca-event-timeline">` of day groups: `<h3 class="orca-event-timeline__day">Today</h3>` then a timeline of items.
- Each item: status dot, title, time, description and an optional thumbnail; link to the event detail.

#### Example: Timeline

```django
<div class="orca-event-timeline" style="max-width: 32rem">
  <section>
    <h3 class="orca-event-timeline__day">Today</h3>
    <ol class="orca-timeline">
      <li class="orca-timeline__item">
        <span class="orca-dot orca-dot--negative"></span>
        <div>
          <div class="orca-timeline__head">
            <a class="orca-timeline__title orca-link orca-link--plain" href="#">Loading dock offline</a>
            <time class="orca-timeline__time orca-time" datetime="2026-11-06T08:14">08:14</time>
          </div>
          <p class="orca-timeline__desc">No stream for 5 minutes. Email sent to 2 people.</p>
        </div>
      </li>
      <li class="orca-timeline__item">
        <span class="orca-dot orca-dot--caution"></span>
        <div>
          <div class="orca-timeline__head">
            <a class="orca-timeline__title orca-link orca-link--plain" href="#">Over capacity, Entrance A</a>
            <time class="orca-timeline__time orca-time" datetime="2026-11-06T07:55">07:55</time>
          </div>
          <p class="orca-timeline__desc">1,560 inside, limit 1,500.</p>
        </div>
      </li>
    </ol>
  </section>
  <section>
    <h3 class="orca-event-timeline__day">Yesterday</h3>
    <ol class="orca-timeline">
      <li class="orca-timeline__item">
        <span class="orca-dot orca-dot--positive"></span>
        <div>
          <div class="orca-timeline__head">
            <span class="orca-timeline__title">Gate 1 back online</span>
            <time class="orca-timeline__time orca-time" datetime="2026-11-05T16:02">16:02</time>
          </div>
        </div>
      </li>
    </ol>
  </section>
</div>
```

**Classes:** `.orca-event-timeline`, `.orca-event-timeline__day`

**Tokens:** `--orca-space-24`, `--orca-space-8`, `--orca-type-label`, `--orca-text-muted`

**Principles applied:** Miller's law: chunk information so working memory is not overloaded; Practical UI C03: Communicate meaning beyond colour

**ORCA guide items covered:** Event timeline

---

## Accuracy table

`id: accuracy-table` · level: simple components · source: Tangerine

Counted and reference values per video, with the difference and an accuracy bar coloured by threshold.

Built from: `table`, `muted-text`, `small-text`

Composition: Counted and reference values per video, with the difference and an accuracy bar coloured by threshold. Accuracy table is a simple component composed of 3 primitives: Table, Muted text and Small text. It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Accuracy table"] {
    <<simple component>>
  }
  class n1["Table"] {
    <<primitive>>
  }
  class n2["Muted text"] {
    <<primitive>>
  }
  class n3["Small text"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
  n0 *-- "1" n3
```

### General description

A table comparing a measured value with a reference value, showing the difference and how close it is. Colour and words flag results that are too far off.

#### Use cases

- Checking automatic counts against manual counts.
- Comparing model or test runs with expected results.
- Reviewing measurement quality across sites.

#### When not to use it

- Showing a single score: use a progress bar or stat.
- Trends over time: use a chart.

#### Best practices

- Show the difference as a signed number so direction is clear.
- Say what the thresholds are in a caption.
- Flag poor results with a word, not only colour.
- Right-align the numbers so they compare easily.

### When to use

- Validating counts against manual tallies; comparing models or runs.

### How to use

- A table with Counted, Reference, Difference (signed, `.orca-diff--up/down`) and Accuracy (`.orca-accuracy` with a bar `--orca-value`; `--caution` below 95%, `--negative` below 90%, with the word).
- Explain the thresholds in the caption or help text.

#### Example: Accuracy

```django
<div class="orca-table-wrap">
  <table class="orca-table">
    <caption class="orca-small orca-muted" style="text-align: start; padding-bottom: var(--orca-space-8)">Good from 95%, check below 95%, poor below 90%.</caption>
    <thead>
      <tr>
        <th scope="col">Video</th>
        <th scope="col" class="is-num">Counted</th>
        <th scope="col" class="is-num">Reference</th>
        <th scope="col" class="is-num">Difference</th>
        <th scope="col">Accuracy</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td>Entrance A</td>
        <td class="is-num">4,812</td>
        <td class="is-num">4,920</td>
        <td class="is-num orca-diff--down">−108</td>
        <td>
          <span class="orca-accuracy"><span class="orca-accuracy__bar" style="--orca-value: 97.8%"><span></span></span>97.8%</span>
        </td>
      </tr>
      <tr>
        <td>Gate 1</td>
        <td class="is-num">2,140</td>
        <td class="is-num">2,342</td>
        <td class="is-num orca-diff--down">−202</td>
        <td>
          <span class="orca-accuracy orca-accuracy--negative"><span class="orca-accuracy__bar" style="--orca-value: 91.4%"><span></span></span>91.4% · check</span>
        </td>
      </tr>
      <tr>
        <td>Car park</td>
        <td class="is-num">640</td>
        <td class="is-num">612</td>
        <td class="is-num orca-diff--up">+28</td>
        <td>
          <span class="orca-accuracy orca-accuracy--caution"><span class="orca-accuracy__bar" style="--orca-value: 95.4%"><span></span></span>95.4%</span>
        </td>
      </tr>
    </tbody>
  </table>
</div>
```

**Classes:** `.orca-accuracy`, `.orca-accuracy__bar`, `.orca-accuracy--caution`, `.orca-accuracy--negative`, `.orca-diff--up`, `.orca-diff--down`

**Tokens:** `--orca-space-8`, `--orca-border`, `--orca-positive`, `--orca-caution`, `--orca-negative`

**APIs:** `--orca-value` — Sets a progress or fill amount from 0 to 100 percent.

**Principles applied:** Tesler's law: move unavoidable complexity from the user to the system; Practical UI C03: Communicate meaning beyond colour; Practical UI W11: Make numbers scannable

**ORCA guide items covered:** Accuracy table

---

## Filter bar

`id: filter-bar` · level: simple components · source: Tangerine

The row above results showing applied filters as removable tags, the result count and Clear all.

Built from: `applied-filters`

Composition: The row above results showing applied filters as removable tags, the result count and Clear all. Filter bar is a simple component composed of 1 simple component: Applied filters. Applied filters is optional (0..1). Applied filters is itself composed of Tag, Link (tertiary action), Icon, Button, Muted text and Small text. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 6 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Filter bar"] {
    <<simple component>>
  }
  class n1["Applied filters"] {
    <<simple component>>
  }
  class n2["Tag"] {
    <<primitive>>
  }
  class n3["Link (tertiary action)"] {
    <<primitive>>
  }
  class n4["Icon"] {
    <<primitive>>
  }
  class n5["Button"] {
    <<primitive>>
  }
  class n6["Muted text"] {
    <<primitive>>
  }
  class n7["Small text"] {
    <<primitive>>
  }
  n0 *-- "0..1" n1
  n1 *-- "1" n2
  n1 *-- "1" n3
  n1 *-- "1" n4
  n1 *-- "1" n5
  n1 *-- "1..*" n6
  n1 *-- "1..*" n7
```

### General description

A row above a list or table that shows which filters are active, usually as removable tags, with the result count and a way to clear them all.

#### Use cases

- Showing which filters narrow a list.
- Letting people remove one filter at a time.
- Confirming how many results match.

#### When not to use it

- The filter controls themselves: use a filter panel or drawer.
- Choosing one view among a few: use tabs.

#### Best practices

- Show only filters that are applied.
- Make each tag removable with one click.
- Offer a single 'Clear all' action.
- Announce the new result count to screen readers.

### When to use

- Any list, table, gallery or report with at least one filter applied.

### When not to use

- Filter fields in a row above the results: use the filter drawer, opened from the page actions.

### How to use

- `<div class="orca-filter-bar"><div class="orca-filter-bar__applied">` with 'Filtered by', one removable tag per applied filter and a 'Clear all' link button.
- Each tag's remove button is a link (or submits the GET form) without that filter; announce the new count politely.
- The controls are in the `filter-drawer`, opened by the Filters button in the page actions.

#### Example: Applied filters

```django
<div class="orca-filter-bar">
  <div class="orca-filter-bar__applied">
    <span class="orca-small orca-muted">Filtered by</span>
    <span class="orca-tag">
      <span class="orca-tag__text">Album: Summer 2026</span>
      <button class="orca-tag__remove" type="button" aria-label="Remove filter Album: Summer 2026">
        {% icon "close" %}
      </button>
    </span>
    <span class="orca-tag">
      <span class="orca-tag__text">Type: Video</span>
      <button class="orca-tag__remove" type="button" aria-label="Remove filter Type: Video">
        {% icon "close" %}
      </button>
    </span>
    <button class="orca-button orca-button--link" type="button">Clear all</button>
    <span class="orca-small orca-muted" role="status">14 videos</span>
  </div>
</div>
```

#### Example: Nothing applied yet

```django
<div class="orca-filter-bar">
  <p class="orca-small orca-muted" style="margin: 0">No filters applied. Use Filters to narrow the list.</p>
</div>
```

### Server code

What your views, forms, URLs or settings provide for this element.

#### Filter form and list view

```python
# videos/forms.py
from django import forms

from .models import Album, Video


class VideoFilterForm(forms.Form):
    q = forms.CharField(label="Title contains", required=False)
    album = forms.ModelChoiceField(Album.objects.all(), required=False, empty_label="Any album")
    status = forms.MultipleChoiceField(choices=Video.Status.choices, required=False,
                                       widget=forms.CheckboxSelectMultiple)


# videos/views.py
from django.views.generic import ListView

from orca.mixins import OrcaPageMixin

from .forms import VideoFilterForm
from .models import Video


class VideoList(OrcaPageMixin, ListView):
    model = Video
    paginate_by = 25
    template_name = "orca/generic/list.html"   # or "orca/layouts/simple_data.html"
    list_columns = ["title", "album", "status", ("Views today", "views_today")]
    detail_url_name, create_url_name = "video-detail", "video-create"

    def get_queryset(self):
        qs = super().get_queryset()
        self.filter_form = VideoFilterForm(self.request.GET or None)
        if self.filter_form.is_valid():
            data = self.filter_form.cleaned_data
            if data["q"]:
                qs = qs.filter(title__icontains=data["q"])
            if data["album"]:
                qs = qs.filter(album=data["album"])
            if data["status"]:
                qs = qs.filter(status__in=data["status"])
        return qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        # The template puts the Filters button in the page actions and the form in the right drawer.
        ctx["filter_form"] = self.filter_form
        data = self.filter_form.cleaned_data if self.filter_form.is_valid() else {}
        ctx["active_filters"] = sum(1 for value in data.values() if value)
        return ctx
```

**Classes:** `.orca-filter-bar`, `.orca-filter-bar__applied`

**Tokens:** `--orca-space-8`, `--orca-space-16`, `--orca-space-12`, `--orca-bg-alt`, `--orca-type-detail`, `--orca-space-4`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Practical UI S06: Make essential content visible or discoverable; Hick's law: fewer, clearer choices mean faster decisions; Postel's law: accept varied input, output reliable and accessible UI

**ORCA guide items covered:** Filter bar

---

## Panel

`id: panel` · level: simple components · source: Tangerine

A bordered page section with a header, a body and optional footer actions.

Built from: `panel-header`

Composition: A bordered page section with a header, a body and optional footer actions. Panel is a simple component composed of 1 simple component: Panel header. Panel header is itself composed of Panel title, Button and Icon. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 3 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Panel"] {
    <<simple component>>
  }
  class n1["Panel header"] {
    <<simple component>>
  }
  class n2["Panel title"] {
    <<primitive>>
  }
  class n3["Button"] {
    <<primitive>>
  }
  class n4["Icon"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n1 *-- "1" n2
  n1 *-- "0..*" n3
  n1 *-- "0..1" n4
```

### General description

A bordered section of a page with a header and a body, grouping related content into one clearly labelled block. It may have actions in a footer.

#### Use cases

- Dashboard blocks such as charts or summaries.
- Sections of a settings or detail page.
- Grouping a form's related fields.

#### When not to use it

- Wrapping every small item: too many boxes create clutter.
- Content that needs to stay hidden until asked for: use an accordion.

#### Best practices

- Give every panel a clear title that says what it answers.
- Put actions that affect the panel in its header or footer.
- Keep panels in a grid that reflows on small screens.
- Avoid nesting panels inside panels.

### When to use

- Dashboards, detail pages and settings: any self-contained block of content.

### How to use

- `<section class="orca-panel" aria-labelledby=…>` with a panel header, `.orca-panel__body` (`--flush` for tables and lists), and `.orca-panel__foot` for actions.
- Lay several panels out in `.orca-panels` (a responsive grid).

#### Example: Two panels

```django
<div class="orca-panels">
  <section class="orca-panel" aria-labelledby="pn-1">
    <div class="orca-panel-header">
      <div class="orca-panel-header__text">
        <h2 class="orca-panel-title" id="pn-1">People inside</h2>
        <p class="orca-panel-header__desc">All entrances</p>
      </div>
    </div>
    <div class="orca-panel__body">
      <p class="orca-stat-value orca-stat-value--lg">1,204</p>
      <progress class="orca-progress" value="1204" max="1500" aria-label="1,204 of 1,500 capacity"></progress>
    </div>
  </section>
  <section class="orca-panel" aria-labelledby="pn-2">
    <div class="orca-panel-header">
      <div class="orca-panel-header__text">
        <h2 class="orca-panel-title" id="pn-2">Notes</h2>
      </div>
    </div>
    <div class="orca-panel__body">
      <p class="orca-p">Gate 1 is closed after 18:00.</p>
    </div>
    <div class="orca-panel__foot">
      <button class="orca-button orca-button--dense" type="button">Edit notes</button>
    </div>
  </section>
</div>
```

**Classes:** `.orca-panel`, `.orca-panel__body`, `.orca-panel__body--flush`, `.orca-panel__foot`, `.orca-panels`

**Tokens:** `--orca-bg-panel`, `--orca-space-8`, `--orca-space-2`, `--orca-space-16`, `--orca-space-12`, `--orca-hairline`, `--orca-border`

**Principles applied:** Practical UI L01: Group related information; Practical UI L14: Reduce travel between related actions; Miller's law: chunk information so working memory is not overloaded

**ORCA guide items covered:** Panel

---

## Card list

`id: card-list` · level: simple components · source: Tangerine

Records as a vertical list of cards with name, key facts and actions; a phone-friendly alternative to a table.

Built from: `status-dot`, `tabular-number`, `icon`, `icon-button`

Composition: Records as a vertical list of cards with name, key facts and actions; a phone-friendly alternative to a table. Card list is a simple component composed of 4 primitives: Status dot, Tabular number, Icon and Icon button. Status dot, Tabular number, Icon and Icon button come one or more times (1..*). It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Card list"] {
    <<simple component>>
  }
  class n1["Status dot"] {
    <<primitive>>
  }
  class n2["Tabular number"] {
    <<primitive>>
  }
  class n3["Icon"] {
    <<primitive>>
  }
  class n4["Icon button"] {
    <<primitive>>
  }
  n0 *-- "1..*" n1
  n0 *-- "1..*" n2
  n0 *-- "1..*" n3
  n0 *-- "1..*" n4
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

**Tokens:** `--orca-space-8`, `--orca-space-4`, `--orca-space-16`, `--orca-space-12`, `--orca-bg-panel`, `--orca-border-strong`, `--orca-focus-width`, `--orca-focus`, `--orca-type-body-strong`, `--orca-type-detail`, `--orca-text-muted`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Fitts's law: big, close, well-spaced targets are faster and safer; Postel's law: accept varied input, output reliable and accessible UI; Miller's law: chunk information so working memory is not overloaded

**ORCA guide items covered:** Card list (record cards)

---

## List header

`id: list-header` · level: simple components · source: Tangerine

The bar above a list: title with count, search, view toggle and, for a list panel in a page, its create action.

Built from: `search-input`, `view-toggle`, `create-button`, `text-input`

Composition: The bar above a list: title with count, search, view toggle and, for a list panel in a page, its create action. List header is a simple component composed of 4 parts: Search input, View toggle (cards, table), Create button (floating on phones) and Text input. Search input, View toggle (cards, table) and Text input are optional (0..1); every other part is there exactly once (1). View toggle (cards, table) is itself composed of Segmented control and Icon. Create button (floating on phones) is itself composed of Button and Icon. Icon is used by more than one part, so it is drawn once, with a composition from each part that owns it. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 5 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["List header"] {
    <<simple component>>
  }
  class n1["Search input"] {
    <<primitive>>
  }
  class n2["View toggle (cards, table)"] {
    <<simple component>>
  }
  class n3["Segmented control"] {
    <<primitive>>
  }
  class n4["Icon"] {
    <<primitive>>
  }
  class n5["Create button (floating on phones)"] {
    <<simple component>>
  }
  class n6["Button"] {
    <<primitive>>
  }
  class n7["Text input"] {
    <<primitive>>
  }
  n0 *-- "0..1" n1
  n0 *-- "0..1" n2
  n2 *-- "1" n3
  n2 *-- "1..*" n4
  n0 *-- "1" n5
  n5 *-- "1" n6
  n5 *-- "1" n4
  n0 *-- "0..1" n7
```

### General description

The area above a list with its title, item count, search, view options and create button. It gathers the controls that change the list.

#### Use cases

- Top of a list page.
- Top of a list inside a dashboard panel.
- Putting search and create actions together.

#### When not to use it

- Page titles with no list below: use a page header.
- Complex filtering: use a filter panel.

#### Best practices

- Show the count next to the title.
- Keep controls in a predictable order.
- Put the main create action at the end.
- Stack the tools below the title on small screens.

### When to use

- The top of every list page or list panel.

### How to use

- `<div class="orca-list-header">` with `h2.orca-list-header__title` + `.orca-list-header__count`, then `.orca-list-header__tools` (search field, view toggle, create button).
- The page's Filters button goes in the page actions, not here, and opens the filter drawer.
- On phones the tools take the full width under the title.

#### Example: List header

```django
<div class="orca-list-header">
  <h2 class="orca-list-header__title">Videos <span class="orca-list-header__count">12</span></h2>
  <div class="orca-list-header__tools">
    <div class="orca-search">
      {% icon "search" %}
      <input class="orca-input orca-input--dense" type="search" placeholder=" " aria-label="Search videos">
      <button class="orca-search__clear" type="button" aria-label="Clear search" data-orca-clear>
        {% icon "close" %}
      </button>
    </div>
    <nav class="orca-segmented orca-segmented--dense orca-segmented--icons" aria-label="View">
      <a class="orca-segmented__item" href="#" aria-current="page" aria-label="Cards">
        {% icon "grid" %}
      </a>
      <a class="orca-segmented__item" href="#" aria-label="Table">
        {% icon "list" %}
      </a>
    </nav>
    <a class="orca-button orca-button--primary orca-button--dense orca-create orca-create--static" href="#">
      {% icon "plus" %}
      Add video
    </a>
  </div>
</div>
```

#### Example: Title and create action only

```django
<div class="orca-list-header">
  <h2 class="orca-list-header__title">Users <span class="orca-list-header__count">4</span></h2>
  <div class="orca-list-header__tools">
    <a class="orca-button orca-button--primary orca-button--dense orca-create orca-create--static" href="#">
      {% icon "plus" %}
      Add user
    </a>
  </div>
</div>
```

### Server code

What your views, forms, URLs or settings provide for this element.

#### Search in the list view

```python
# videos/views.py — the list header's search submits ?q=…
from django.db.models import Q
from django.views.generic import ListView


class VideoList(ListView):
    model = Video
    paginate_by = 25

    def get_queryset(self):
        qs = super().get_queryset()
        q = self.request.GET.get("q", "").strip()
        if q:
            qs = qs.filter(Q(title__icontains=q) | Q(album__title__icontains=q))
        return qs
```

**Classes:** `.orca-list-header`, `.orca-list-header__title`, `.orca-list-header__count`, `.orca-list-header__tools`

**Tokens:** `--orca-space-8`, `--orca-space-16`, `--orca-type-h3`, `--orca-type-body`, `--orca-text-muted`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Jakob's law: work the way products people already know work; Practical UI L14: Reduce travel between related actions; Doherty threshold: respond within 400 ms; show progress for anything slower

**ORCA guide items covered:** List header (search + filter + create)

---

## Summary tiles

`id: summary-tiles` · level: simple components · source: Tangerine

A row of small counts by status that also act as quick filters.

Built from: `summary-tile`

Composition: A row of small counts by status that also act as quick filters. Summary tiles is a simple component composed of 1 simple component: Summary tile. Summary tile comes one or more times (1..*). Summary tile is itself composed of Tabular number and Status dot. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 2 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Summary tiles"] {
    <<simple component>>
  }
  class n1["Summary tile"] {
    <<simple component>>
  }
  class n2["Tabular number"] {
    <<primitive>>
  }
  class n3["Status dot"] {
    <<primitive>>
  }
  n0 *-- "1..*" n1
  n1 *-- "1" n2
  n1 *-- "1" n3
```

### General description

A row of small tiles, each showing a count for a status or group. They give a quick overview and often act as shortcuts to filter a list.

#### Use cases

- Counting items by state such as online or offline.
- Showing open and closed tasks.
- Counting issues by severity.

#### When not to use it

- Trends over time: use a chart.
- Many categories: use a filter menu or a table.

#### Best practices

- Put a clear label with each number.
- Start with an 'All' tile.
- Highlight the active tile with more than colour.
- Keep to a few meaningful states.

### When to use

- Above lists with a few meaningful states: online/offline, open/closed, by severity.

### How to use

- `<ul class="orca-summary-tiles">` of links or toggle buttons `.orca-summary-tile` with `__value` and `__label` (status dot + word); the active one `aria-current="true"`.
- Include 'All' as the first tile.

#### Example: Tiles

```django
<ul class="orca-summary-tiles">
  <li>
    <a class="orca-summary-tile" href="#" aria-current="true">
      <span class="orca-summary-tile__value orca-num">12</span>
      <span class="orca-summary-tile__label">All videos</span>
    </a>
  </li>
  <li>
    <a class="orca-summary-tile" href="#">
      <span class="orca-summary-tile__value orca-num">10</span>
      <span class="orca-summary-tile__label"><span class="orca-dot orca-dot--positive"></span>Online</span>
    </a>
  </li>
  <li>
    <a class="orca-summary-tile" href="#">
      <span class="orca-summary-tile__value orca-num">1</span>
      <span class="orca-summary-tile__label"><span class="orca-dot orca-dot--caution"></span>Degraded</span>
    </a>
  </li>
  <li>
    <a class="orca-summary-tile" href="#">
      <span class="orca-summary-tile__value orca-num">1</span>
      <span class="orca-summary-tile__label"><span class="orca-dot orca-dot--negative"></span>Offline</span>
    </a>
  </li>
</ul>
```

### Server code

What your views, forms, URLs or settings provide for this element.

#### Counts by status

```python
# videos/views.py (in the list view's get_context_data)
from django.db.models import Count
from django.http import QueryDict

counts = dict(Video.objects.values_list("status").annotate(n=Count("id")))
current = self.request.GET.get("status", "")


def tile_url(status):
    query = self.request.GET.copy()          # keep the other filters
    query.pop("page", None)
    if status:
        query["status"] = status
    else:
        query.pop("status", None)
    return "?" + query.urlencode()


ctx["tiles"] = [{"label": "All videos", "value": sum(counts.values()), "url": tile_url(""), "current": not current}] + [
    {"label": label, "value": counts.get(value, 0), "url": tile_url(value), "current": current == value,
     "tone": {"published": "positive", "draft": "neutral", "failed": "negative"}.get(value, "")}
    for value, label in Video.Status.choices
]
```

**Classes:** `.orca-summary-tiles`, `.orca-summary-tile`, `.orca-summary-tile__value`, `.orca-summary-tile__label`

**Tokens:** `--orca-space-8`, `--orca-space-16`, `--orca-space-2`, `--orca-space-12`, `--orca-bg-panel`, `--orca-text`, `--orca-type-detail`, `--orca-border-strong`, `--orca-bg-hover`, `--orca-bar`, `--orca-type-stat`, `--orca-space-4`, `--orca-text-muted`

**Principles applied:** Miller's law: chunk information so working memory is not overloaded; Fitts's law: big, close, well-spaced targets are faster and safer; Tesler's law: move unavoidable complexity from the user to the system

**ORCA guide items covered:** Summary tiles

---

## Autocomplete results table

`id: autocomplete-results-table` · level: simple components · source: ORCA

Search-as-you-type results shown as a compact table with the matched text highlighted.

Built from: `search-field`, `table`, `text-link`

Composition: Search-as-you-type results shown as a compact table with the matched text highlighted. Autocomplete results table is a simple component composed of 3 parts: Search field, Table and Text link. Text link comes one or more times (1..*); every other part is there exactly once (1). Search field is itself composed of Search input, Icon and Text input. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 5 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Autocomplete results table"] {
    <<simple component>>
  }
  class n1["Search field"] {
    <<simple component>>
  }
  class n2["Search input"] {
    <<primitive>>
  }
  class n3["Icon"] {
    <<primitive>>
  }
  class n4["Text input"] {
    <<primitive>>
  }
  class n5["Table"] {
    <<primitive>>
  }
  class n6["Text link"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n1 *-- "1" n2
  n1 *-- "1..*" n3
  n1 *-- "1" n4
  n0 *-- "1" n5
  n0 *-- "1..*" n6
```

### General description

Search results shown as you type, in a compact table with the matching text highlighted. Several attributes per result help people tell them apart.

#### Use cases

- Finding records by name or code.
- Telling apart similar names on different sites.
- Quick lookup before opening a record.

#### When not to use it

- Choosing one value from a short fixed list: use a select.
- Single-field suggestions: use a plain suggestion list.

#### Best practices

- Wait a moment after typing before searching.
- Highlight the matching text.
- Limit the rows and link to the full results.
- Announce the result count to screen readers.

### When to use

- Searching records by name or code when similar results must be told apart (two 'Entrance A' on different sites).

### How to use

- A search field whose results (htmx, `hx-trigger="input changed delay:300ms"`) replace a `table.orca-table.orca-table--compact.orca-results-table`; matches wrapped in `<mark>`.
- At most 10 rows, then 'Show all 37 results'. Announce the count in a status element.

#### Example: Results

```django
<div class="orca-search-field" style="max-width: 32rem">
  <div class="orca-search">
    {% icon "search" %}
    <input class="orca-input" type="search" value="entr" aria-label="Search videos" aria-describedby="art-count">
  </div>
  <p class="orca-search-field__count" id="art-count" role="status">2 results</p>
</div>
<div class="orca-table-wrap" style="max-width: 32rem">
  <table class="orca-table orca-table--compact orca-results-table">
    <thead>
      <tr>
        <th scope="col">Video</th>
        <th scope="col">Site</th>
        <th scope="col">Status</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td>
          <a class="orca-link orca-link--plain" href="#"><mark>Entr</mark>ance A</a>
        </td>
        <td>North building</td>
        <td>Online</td>
      </tr>
      <tr>
        <td>
          <a class="orca-link orca-link--plain" href="#"><mark>Entr</mark>ance B</a>
        </td>
        <td>North building</td>
        <td>Online</td>
      </tr>
    </tbody>
  </table>
</div>
```

**Classes:** `.orca-results-table`

**Tokens:** `--orca-caution-bg-hover`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Miller's law: chunk information so working memory is not overloaded; Practical UI R12: Autocomplete for long lists; Doherty threshold: respond within 400 ms; show progress for anything slower

**ORCA guide items covered:** Autocomplete results table

---

## Parent record with child tabs

`id: parent-child-tabs` · level: simple components · source: ORCA

A parent record's summary above tabs, one per kind of child, each with its count.

Built from: `page-head`, `child-tabs`, `stat-card`

Composition: A parent record's summary above tabs, one per kind of child, each with its count. Parent record with child tabs is a simple component composed of 3 simple components: Page head, Child tabs (with counts) and Stat card. Stat card comes one or more times (1..*); every other part is there exactly once (1). Page head is itself composed of Page heading, Breadcrumbs, Create button (floating on phones) and Status dot. Child tabs (with counts) is itself composed of Count badge. Stat card is itself composed of Stat label, Delta (up, down, flat), Icon and Stat value. Icon is used by more than one part, so it is drawn once, with a composition from each part that owns it. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 12 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Parent record with child tabs"] {
    <<simple component>>
  }
  class n1["Page head"] {
    <<simple component>>
  }
  class n2["Page heading"] {
    <<simple component>>
  }
  class n3["Page title"] {
    <<primitive>>
  }
  class n4["Page subtitle"] {
    <<primitive>>
  }
  class n5["Small text"] {
    <<primitive>>
  }
  class n6["Badge"] {
    <<primitive>>
  }
  class n7["Icon"] {
    <<primitive>>
  }
  class n8["Breadcrumbs"] {
    <<simple component>>
  }
  class n9["Text link"] {
    <<primitive>>
  }
  class n10["Create button (floating on phones)"] {
    <<simple component>>
  }
  class n11["Button"] {
    <<primitive>>
  }
  class n12["Status dot"] {
    <<primitive>>
  }
  class n13["Child tabs (with counts)"] {
    <<simple component>>
  }
  class n14["Count badge"] {
    <<primitive>>
  }
  class n15["Stat card"] {
    <<simple component>>
  }
  class n16["Stat label"] {
    <<primitive>>
  }
  class n17["Delta (up, down, flat)"] {
    <<primitive>>
  }
  class n18["Stat value"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n1 *-- "1" n2
  n2 *-- "1" n3
  n2 *-- "1" n4
  n2 *-- "0..1" n5
  n2 *-- "0..1" n6
  n2 *-- "0..1" n7
  n1 *-- "0..1" n8
  n8 *-- "1..*" n9
  n1 *-- "0..1" n10
  n10 *-- "1" n11
  n10 *-- "1" n7
  n1 *-- "0..*" n12
  n0 *-- "1" n13
  n13 *-- "0..1" n14
  n0 *-- "1..*" n15
  n15 *-- "1" n16
  n15 *-- "0..1" n17
  n15 *-- "1..*" n7
  n15 *-- "1" n18
```

### General description

A page for one record with tabs for the related records it owns, such as a project with tabs for tasks and members. The main record stays visible while people browse its parts.

#### Use cases

- A customer with orders and contacts.
- A site with its devices and users.
- A project with tasks and files.

#### When not to use it

- Unrelated sections; use general navigation.
- Only one kind of related item; list it on the page.

#### Best practices

- Keep the parent's summary visible on every tab.
- Show a count on each tab.
- Give each tab its own web address.
- Name tabs after the kind of child records.

### When to use

- Records that own other records, such as a site's videos, zones and users.

### How to use

- `<div class="orca-parent">` with the page head, `.orca-parent__summary` (stat cards or key facts) and child tabs as page links; the active tab's panel holds the child list tab.
- Give each tab its own URL so it can be shared and survives a reload.

#### Example: Site

```django
<div class="orca-parent">
  <div class="orca-page-head" style="margin: 0">
    <div class="orca-page-head__text">
      <h1 class="orca-page-title">North building</h1>
      <p class="orca-page-subtitle">12 Rue de la Gare, Lille</p>
    </div>
    <div class="orca-page-head__actions">
      <a class="orca-button" href="#">
        {% icon "edit" %}
        Edit site
      </a>
    </div>
  </div>
  <div class="orca-parent__summary">
    <div class="orca-stat-card">
      <div class="orca-stat-card__head">
        <span class="orca-stat-card__icon" aria-hidden="true">
          {% icon "user" %}
        </span>
        <p class="orca-stat-label">Visitors today</p>
      </div>
      <p class="orca-stat-value">9,530</p>
    </div>
    <div class="orca-stat-card">
      <div class="orca-stat-card__head">
        <span class="orca-stat-card__icon" aria-hidden="true">
          {% icon "statistics" %}
        </span>
        <p class="orca-stat-label">Videos online</p>
      </div>
      <p class="orca-stat-value">11 of 12</p>
    </div>
  </div>
  <nav class="orca-tabs__list" aria-label="North building">
    <a class="orca-tab" href="#">Overview</a>
    <a class="orca-tab" href="#" aria-current="page">Videos <span class="orca-count orca-count--neutral">12</span></a>
    <a class="orca-tab" href="#">Zones <span class="orca-count orca-count--neutral">5</span></a>
    <a class="orca-tab" href="#">Users <span class="orca-count orca-count--neutral">3</span></a>
  </nav>
</div>
```

**Classes:** `.orca-parent`, `.orca-parent__summary`

**Tokens:** `--orca-space-16`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Miller's law: chunk information so working memory is not overloaded; Practical UI S06: Make essential content visible or discoverable; Jakob's law: work the way products people already know work

**ORCA guide items covered:** Parent record with child tabs

---

## Child list tab

`id: child-list-tab` · level: simple components · source: ORCA

One child tab's content: a list header for the parent, the children's table and an empty state.

Built from: `list-header`, `empty-state`

Composition: One child tab's content: a list header for the parent, the children's table and an empty state. Child list tab is a simple component composed of 2 simple components: List header and Empty state. List header is itself composed of Search input, View toggle (cards, table), Create button (floating on phones) and Text input. Empty state is itself composed of Illustration (empty, search, error), Empty-state title, Empty-state text, Button and Icon. Icon and Button are used by more than one part, so each is drawn once, with a composition from each part that owns one. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 8 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Child list tab"] {
    <<simple component>>
  }
  class n1["List header"] {
    <<simple component>>
  }
  class n2["Search input"] {
    <<primitive>>
  }
  class n3["View toggle (cards, table)"] {
    <<simple component>>
  }
  class n4["Segmented control"] {
    <<primitive>>
  }
  class n5["Icon"] {
    <<primitive>>
  }
  class n6["Create button (floating on phones)"] {
    <<simple component>>
  }
  class n7["Button"] {
    <<primitive>>
  }
  class n8["Text input"] {
    <<primitive>>
  }
  class n9["Empty state"] {
    <<simple component>>
  }
  class n10["Illustration (empty, search, error)"] {
    <<primitive>>
  }
  class n11["Empty-state title"] {
    <<primitive>>
  }
  class n12["Empty-state text"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n1 *-- "0..1" n2
  n1 *-- "0..1" n3
  n3 *-- "1" n4
  n3 *-- "1..*" n5
  n1 *-- "1" n6
  n6 *-- "1" n7
  n6 *-- "1" n5
  n1 *-- "0..1" n8
  n0 *-- "1" n9
  n9 *-- "1" n10
  n9 *-- "1" n11
  n9 *-- "1" n12
  n9 *-- "1" n7
  n9 *-- "0..1" n5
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
      <a class="orca-button orca-button--primary orca-button--dense orca-create orca-create--static" href="#">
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

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.; `{% orca_illustration %}` — Renders the empty, search, or error illustration as decorative SVG.

**Principles applied:** Jakob's law: work the way products people already know work; Tesler's law: move unavoidable complexity from the user to the system

**ORCA guide items covered:** Child list tab

---

## Activity feed

`id: activity-feed` · level: simple components · source: ORCA

Changes to a record or site, grouped by day, each showing who, what, when and the before and after values.

Built from: `activity-entry`, `button`

Composition: Changes to a record or site, grouped by day, each showing who, what, when and the before and after values. Activity feed is a simple component composed of 2 parts: Activity entry and Button. Activity entry comes one or more times (1..*); every other part is there exactly once (1). Activity entry is itself composed of Avatar, Badge and Time label. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 4 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Activity feed"] {
    <<simple component>>
  }
  class n1["Activity entry"] {
    <<simple component>>
  }
  class n2["Avatar"] {
    <<primitive>>
  }
  class n3["Badge"] {
    <<primitive>>
  }
  class n4["Time label"] {
    <<primitive>>
  }
  class n5["Button"] {
    <<primitive>>
  }
  n0 *-- "1..*" n1
  n1 *-- "1" n2
  n1 *-- "1" n3
  n1 *-- "1" n4
  n0 *-- "1" n5
```

### General description

A timeline of changes to a record, showing who did what and when. It builds trust and helps explain why something looks different.

#### Use cases

- History tab on a record.
- Audit logs for administrators.
- Team updates on a project.

#### When not to use it

- Notifications that need a reaction; use alerts or an inbox.
- Detailed technical logs; use a log viewer.

#### Best practices

- Group entries by day.
- Show who, what and when for each entry.
- Show old and new values for edits.
- Load older entries with a button rather than endless scrolling.
- Write entries as plain sentences.

### When to use

- A history tab on records; an audit page for administrators.

### How to use

- `<div class="orca-activity-feed">` with `<h3 class="orca-activity-feed__day">` headings and activity entries; 'Load older' at the end (never infinite scroll in an audit log).

#### Example: Feed

```django
<div class="orca-activity-feed" style="max-width: 36rem">
  <h3 class="orca-activity-feed__day">Today</h3>
  <div class="orca-activity">
    <span class="orca-avatar orca-avatar--s" aria-hidden="true">AL</span>
    <div class="orca-activity__head"><span class="orca-badge orca-badge--subtle orca-badge--info">Updated</span><strong>Ada Lovelace</strong> changed Entrance A<time class="orca-activity__time orca-time" datetime="2026-11-06T08:14">08:14</time></div>
    <dl class="orca-activity__change">
      <dt>Interval</dt>
      <dd><del>15 min</del> → <ins>5 min</ins></dd>
    </dl>
  </div>
  <h3 class="orca-activity-feed__day">Yesterday</h3>
  <div class="orca-activity">
    <span class="orca-avatar orca-avatar--s" aria-hidden="true">GH</span>
    <div class="orca-activity__head"><span class="orca-badge orca-badge--subtle orca-badge--positive">Created</span><strong>Grace Hopper</strong> added Gate 1<time class="orca-activity__time orca-time" datetime="2026-11-05T16:02">16:02</time></div>
  </div>
  <div style="padding-top: var(--orca-space-12)">
    <button class="orca-button orca-button--ghost" type="button">Load older activity</button>
  </div>
</div>
```

**Classes:** `.orca-activity-feed`, `.orca-activity-feed__day`

**Tokens:** `--orca-space-16`, `--orca-space-4`, `--orca-type-label`, `--orca-text-muted`

**Principles applied:** Peak–end rule: people judge an experience by its peak and its end; Miller's law: chunk information so working memory is not overloaded

**ORCA guide items covered:** Activity feed

---

## Delete-blocked notice

`id: delete-blocked-notice` · level: simple components · source: Tangerine

Why a record cannot be deleted yet, what depends on it and what to do next.

Built from: `callout`, `text-link`, `button`, `button-size`, `paragraph`

Composition: Why a record cannot be deleted yet, what depends on it and what to do next. Delete-blocked notice is a simple component composed of 5 parts: Callout (info, success, warning, danger), Text link, Button, Button sizes and Paragraph. Text link comes one or more times (1..*); every other part is there exactly once (1). Callout (info, success, warning, danger) is itself composed of Icon. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 5 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Delete-blocked notice"] {
    <<simple component>>
  }
  class n1["Callout (info, success, warning, danger)"] {
    <<simple component>>
  }
  class n2["Icon"] {
    <<primitive>>
  }
  class n3["Text link"] {
    <<primitive>>
  }
  class n4["Button"] {
    <<primitive>>
  }
  class n5["Button sizes"] {
    <<primitive>>
  }
  class n6["Paragraph"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n1 *-- "1" n2
  n0 *-- "1..*" n3
  n0 *-- "1" n4
  n0 *-- "1" n5
  n0 *-- "1" n6
```

### General description

A message that explains why something cannot be deleted because other records depend on it. It lists the blockers and what to do instead.

#### Use cases

- Deleting a customer who still has orders.
- Removing a category that still contains items.
- Deleting an account with active subscriptions.

#### When not to use it

- Deletes that work; use a normal confirmation.
- Errors with no clear cause; explain the actual problem instead.

#### Best practices

- Say plainly why it cannot be deleted.
- Link to each blocking record.
- Offer a safe alternative such as archiving.
- Show counts so the size of the problem is clear.

### When to use

- Deleting a record that protected relations still use (Django `ProtectedError`).

### How to use

- A negative callout titled 'Entrance A cannot be deleted yet', the reason, `<ul class="orca-blocked-list">` of linked dependants with counts, and the alternative (disable or archive) as a button.
- Build it from `ProtectedError.protected_objects`, grouped by model.

#### Example: Blocked

```django
<div class="orca-callout orca-callout--negative" role="alert" style="max-width: 36rem">
  {% icon "error" %}
  <p class="orca-callout__title">Entrance A cannot be deleted yet</p>
  <div class="orca-callout__body">
    <p class="orca-p">These still use it. Remove or move them first.</p>
    <ul class="orca-blocked-list">
      <li><a class="orca-link" href="#">2 zones</a> (Door line, Staff area)</li>
      <li><a class="orca-link" href="#">1 alert rule</a> (Over capacity)</li>
    </ul>
    <div class="orca-row">
      <button class="orca-button orca-button--dense" type="button">Disable video instead</button>
    </div>
  </div>
</div>
```

**Classes:** `.orca-blocked-list`

**Tokens:** `--orca-space-8`, `--orca-space-16`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Peak–end rule: people judge an experience by its peak and its end; Practical UI W15: Help people recover from errors; Tesler's law: move unavoidable complexity from the user to the system

**ORCA guide items covered:** Delete-blocked notice (protected delete)

---

## Confirm action panel

`id: confirm-action-panel` · level: simple components · source: Tangerine

A full-page confirmation for serious actions: what will happen, what is kept and a button naming the action.

Built from: `form-actions`, `paragraph`, `checkbox`

Composition: A full-page confirmation for serious actions: what will happen, what is kept and a button naming the action. Confirm action panel is a simple component composed of 3 parts: Form actions, Paragraph and Checkbox. Paragraph comes one or more times (1..*); every other part is there exactly once (1). Form actions is itself composed of Button. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 3 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Confirm action panel"] {
    <<simple component>>
  }
  class n1["Form actions"] {
    <<simple component>>
  }
  class n2["Button"] {
    <<primitive>>
  }
  class n3["Paragraph"] {
    <<primitive>>
  }
  class n4["Checkbox"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n1 *-- "1..*" n2
  n0 *-- "1..*" n3
  n0 *-- "1" n4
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

**Tokens:** `--orca-space-16`, `--orca-space-24`, `--orca-bg-panel`, `--orca-bar`, `--orca-negative`, `--orca-type-h4`, `--orca-text`

**Principles applied:** Practical UI B13: Scale friction to the consequence; Doherty threshold: respond within 400 ms; show progress for anything slower; Peak–end rule: people judge an experience by its peak and its end

**ORCA guide items covered:** Confirm action panel

---

## Card grid

`id: card-grid` · level: simple components · source: ORCA

Cards for records, products or people in as many equal columns as fit.

Built from: `card`

Composition: Cards for records, products or people in as many equal columns as fit. Card grid is a simple component composed of 1 simple component: Card. Card is itself composed of Card kicker, Card title and Card meta. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 3 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Card grid"] {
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

A card grid arranges cards in equal columns that adjust to the screen width. It suits browsing a collection.

#### Use cases

- Browsing products, people or media.
- Showing records with an image.
- Dashboards of equal items.

#### When not to use it

- Comparing items field by field: use a table.
- A single long list of text: use a list.

#### Best practices

- Keep cards equal in size and layout.
- Put content in the same order in each card.
- Make the whole card clickable if it opens a record.
- Keep spacing even.

### When to use

- Collections people browse: records, products, people.

### When not to use

- Records people compare field by field: use a data table.

### How to use

- `<ul class="orca-card-grid">` with one card per `<li>`; a linked card when the whole card opens the record.
- Keep every card's content in the same order so the grid reads as a table.

#### Example: Cards

```django
<ul class="orca-card-grid">
  <li class="orca-card">
    <div class="orca-card__body">
      <h3 class="orca-card-title">Harbour at dusk</h3>
      <p class="orca-card-meta">Video · 4 min</p>
    </div>
  </li>
  <li class="orca-card">
    <div class="orca-card__body">
      <h3 class="orca-card-title">Summer 2026</h3>
      <p class="orca-card-meta">Album · 36 images</p>
    </div>
  </li>
  <li class="orca-card">
    <div class="orca-card__body">
      <h3 class="orca-card-title">Ada Lovelace</h3>
      <p class="orca-card-meta">Editor · 14 videos</p>
    </div>
  </li>
</ul>
```

**Classes:** `.orca-card-grid`

**Tokens:** `--orca-space-16`

**Principles applied:** Miller's law: chunk information so working memory is not overloaded; Practical UI L11: Align the layout with a responsive grid

**Related:** `card-grid-layout`, `person-block-grid`

---

## Loading placeholder

`id: loading-placeholder` · level: simple components · source: ORCA

Placeholder cards shaped like the content while a grid or feed loads, announced to screen readers.

Built from: `card-skeleton`

Composition: Placeholder cards shaped like the content while a grid or feed loads, announced to screen readers. Loading placeholder is a simple component composed of 1 simple component: Card skeleton. Card skeleton comes one or more times (1..*). Card skeleton is itself composed of Skeleton and Aspect-ratio utilities. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 2 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Loading placeholder"] {
    <<simple component>>
  }
  class n1["Card skeleton"] {
    <<simple component>>
  }
  class n2["Skeleton"] {
    <<primitive>>
  }
  class n3["Aspect-ratio utilities"] {
    <<primitive>>
  }
  n0 *-- "1..*" n1
  n1 *-- "1" n2
  n1 *-- "0..1" n3
```

### General description

A loading placeholder shows grey shapes in the form of the content while it loads. It keeps the layout stable and shows that something is coming.

#### Use cases

- Loading a grid or feed.
- Loading more items on scroll.
- Loading content that takes over a second.

#### When not to use it

- Very quick loads: show nothing extra.
- Long processes with known progress: use a progress bar.

#### Best practices

- Match the shape of the final content.
- Mark the region as busy for screen readers.
- Replace it all at once.
- Avoid layout shifts.

### When to use

- Grids and feeds that load after the page, or load more on scroll.

### How to use

- A region with `aria-busy="true"` and `aria-label="Loading videos"` holding two or three card skeletons; replace the whole region when the content arrives.

### Accessibility

- Remove `aria-busy` when the content is in; announce the result count politely.

#### Example: Loading

```django
<div class="orca-row orca-row--16" aria-busy="true" aria-label="Loading videos" style="align-items: flex-start">
  <div style="width: 12rem; padding: var(--orca-space-16); border: var(--orca-border-width) solid var(--orca-border)">
    <div aria-hidden="true">
      <div class="orca-skeleton orca-aspect-16x9" style="margin-bottom: var(--orca-space-8)"></div>
      <div class="orca-skeleton orca-skeleton--title"></div>
    </div>
  </div>
  <div style="width: 12rem; padding: var(--orca-space-16); border: var(--orca-border-width) solid var(--orca-border)">
    <div aria-hidden="true">
      <div class="orca-skeleton orca-aspect-16x9" style="margin-bottom: var(--orca-space-8)"></div>
      <div class="orca-skeleton orca-skeleton--title"></div>
    </div>
  </div>
</div>
```

**Principles applied:** Doherty threshold: respond within 400 ms; show progress for anything slower

**Related:** `feed-skeleton`, `video-grid`

---

## No results

`id: no-results` · level: simple components · source: ORCA

What a list, table or feed shows when empty: the empty state, plus the applied filters when filters hide everything.

Built from: `empty-state`, `applied-filters`

Composition: What a list, table or feed shows when empty: the empty state, plus the applied filters when filters hide everything. No results is a simple component composed of 2 simple components: Empty state and Applied filters. Empty state is itself composed of Illustration (empty, search, error), Empty-state title, Empty-state text, Button and Icon. Applied filters is itself composed of Tag, Link (tertiary action), Icon, Button, Muted text and Small text. Button and Icon are used by more than one part, so each is drawn once, with a composition from each part that owns one. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 9 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["No results"] {
    <<simple component>>
  }
  class n1["Empty state"] {
    <<simple component>>
  }
  class n2["Illustration (empty, search, error)"] {
    <<primitive>>
  }
  class n3["Empty-state title"] {
    <<primitive>>
  }
  class n4["Empty-state text"] {
    <<primitive>>
  }
  class n5["Button"] {
    <<primitive>>
  }
  class n6["Icon"] {
    <<primitive>>
  }
  class n7["Applied filters"] {
    <<simple component>>
  }
  class n8["Tag"] {
    <<primitive>>
  }
  class n9["Link (tertiary action)"] {
    <<primitive>>
  }
  class n10["Muted text"] {
    <<primitive>>
  }
  class n11["Small text"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n1 *-- "1" n2
  n1 *-- "1" n3
  n1 *-- "1" n4
  n1 *-- "1" n5
  n1 *-- "0..1" n6
  n0 *-- "1" n7
  n7 *-- "1" n8
  n7 *-- "1" n9
  n7 *-- "1" n6
  n7 *-- "1" n5
  n7 *-- "1..*" n10
  n7 *-- "1..*" n11
```

### General description

A no-results state is what a list, table or search shows when there is nothing to display. It explains why and what to do next.

#### Use cases

- A new list with no items yet.
- A search or filter that matches nothing.
- A feed that is empty.

#### When not to use it

- Content that is still loading: show a loading state.
- Errors: use an error message.

#### Best practices

- Say whether it is empty or filtered.
- Offer a clear next step.
- Show the active filters and a Clear all action.
- Keep the tone calm.

### When to use

- Every list, table, grid and feed, for the empty and the filtered-empty cases.

### How to use

- First use: the empty state with the create action ('Add your first video').
- Filtered empty: the empty state ('No videos match these filters') above the applied filters with Clear all.

#### Example: Filtered empty

```django
<div class="orca-empty">
  {% orca_illustration "search" %}
  <h2 class="orca-empty-title">No videos match these filters</h2>
  <p class="orca-empty-text">Remove a filter, or clear them all to see every video.</p>
  <div class="orca-filter-bar__applied" style="justify-content: center">
    <span class="orca-small orca-muted">Filtered by</span>
    <span class="orca-tag">
      <span class="orca-tag__text">Album: Summer 2026</span>
      <button class="orca-tag__remove" type="button" aria-label="Remove filter Album: Summer 2026">
        {% icon "close" %}
      </button>
    </span>
    <button class="orca-button orca-button--link" type="button">Clear all</button>
  </div>
</div>
```

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.; `{% orca_illustration %}` — Renders the empty, search, or error illustration as decorative SVG.

**Principles applied:** Peak–end rule: people judge an experience by its peak and its end; Practical UI W15: Help people recover from errors; Postel's law: accept varied input, output reliable and accessible UI

**Related:** `generic-list`, `simple-data-page`, `feed-skeleton`

---
