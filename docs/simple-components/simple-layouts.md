# Layouts

Containers that place other elements: stacks, grids, columns and split views. Plain CSS: put any element inside.

## Vertical stack

`id: vertical-stack` · level: simple components · source: ORCA

Sections stacked with one spacing step between them, in tight and loose variants.

Built from: `panel`

Composition: Sections stacked with one spacing step between them, in tight and loose variants. Vertical stack is a simple component composed of 1 simple component: Panel. Panel comes one or more times (1..*). Panel is itself composed of Panel header. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 3 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Vertical stack"] {
    <<simple component>>
  }
  class n1["Panel"] {
    <<simple component>>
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
  n0 *-- "1..*" n1
  n1 *-- "1" n2
  n2 *-- "1" n3
  n2 *-- "0..*" n4
  n2 *-- "0..1" n5
```

### General description

A layout that places sections one under another with even gaps between them.

#### Use cases

- The main column of a page.
- Sections inside a side panel.
- Forms and settings pages with several groups.

#### When not to use it

- Side-by-side content: use a grid or a split layout.

#### Best practices

- Use one consistent gap between sections.
- Make gaps between sections larger than gaps inside them.
- Control spacing from the parent, not each child.
- Keep a logical reading order.

### When to use

- The main column of almost every page; the sections of a side panel.

### How to use

- `<div class="orca-vstack">` around the sections; `--tight` (12px) inside panels, `--loose` (40px) between page regions.
- Do not add margins to the children: the stack owns the spacing.

#### Example: Stack

```django
<div class="orca-vstack">
  <section class="orca-panel" aria-label="Section one">
    <div class="orca-panel-header">
      <div class="orca-panel-header__text">
        <h2 class="orca-panel-title">Section one</h2>
      </div>
    </div>
    <div class="orca-panel__body">
      <div class="orca-skeleton orca-skeleton--text"></div>
    </div>
  </section>
  <section class="orca-panel" aria-label="Section two">
    <div class="orca-panel-header">
      <div class="orca-panel-header__text">
        <h2 class="orca-panel-title">Section two</h2>
      </div>
    </div>
    <div class="orca-panel__body">
      <div class="orca-skeleton orca-skeleton--text"></div>
    </div>
  </section>
</div>
```

**Classes:** `.orca-vstack`, `.orca-vstack--tight`, `.orca-vstack--loose`

**Tokens:** `--orca-space-24`, `--orca-space-12`, `--orca-space-40`

**Principles applied:** Practical UI L09: Set spacing by relationship; Practical UI L08: Define a limited spacing scale

**ORCA guide items covered:** Vertical stack

---

## Stat grid

`id: stat-grid` · level: simple components · source: ORCA

Stat cards in equal columns that wrap, each at least 12rem wide.

Built from: `stat-card`

Composition: Stat cards in equal columns that wrap, each at least 12rem wide. Stat grid is a simple component composed of 1 simple component: Stat card. Stat card comes one or more times (1..*). Stat card is itself composed of Stat label, Delta (up, down, flat), Icon and Stat value. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 4 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Stat grid"] {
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
  n0 *-- "1..*" n1
  n1 *-- "1" n2
  n1 *-- "0..1" n3
  n1 *-- "1..*" n4
  n1 *-- "1" n5
```

### General description

A grid of small cards each showing one key number, arranged in equal columns that wrap on small screens.

#### Use cases

- Headline numbers at the top of a dashboard.
- Summaries at the top of a record or report.
- Comparing a few key figures at a glance.

#### When not to use it

- Many details per metric: use a table or chart.
- More than about six numbers: pick the ones that matter.

#### Best practices

- Keep cards the same size so numbers are easy to compare.
- Limit the grid to 3 to 6 cards.
- Let cards wrap on narrow screens.
- Label every number clearly with its unit.

### When to use

- Headline numbers at the top of a dashboard or a parent record.

### How to use

- `<div class="orca-stat-grid">` of stat cards; keep to 3–6 cards.

#### Example: Stats

```django
<div class="orca-stat-grid">
  <div class="orca-stat-card">
    <div class="orca-stat-card__head">
      <span class="orca-stat-card__icon" aria-hidden="true">
        {% icon "statistics" %}
      </span>
      <p class="orca-stat-label">Metric 1</p>
    </div>
    <p class="orca-stat-value">1,234</p>
  </div>
  <div class="orca-stat-card">
    <div class="orca-stat-card__head">
      <span class="orca-stat-card__icon" aria-hidden="true">
        {% icon "statistics" %}
      </span>
      <p class="orca-stat-label">Metric 2</p>
    </div>
    <p class="orca-stat-value">56</p>
  </div>
  <div class="orca-stat-card">
    <div class="orca-stat-card__head">
      <span class="orca-stat-card__icon" aria-hidden="true">
        {% icon "statistics" %}
      </span>
      <p class="orca-stat-label">Metric 3</p>
    </div>
    <p class="orca-stat-value">98%</p>
  </div>
</div>
```

**Classes:** `.orca-stat-grid`

**Tokens:** `--orca-space-16`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Miller's law: chunk information so working memory is not overloaded; Practical UI L11: Align the layout with a responsive grid

**ORCA guide items covered:** Stat grid

---

## Card grid

`id: card-grid-layout` · level: simple components · source: ORCA

Cards in as many equal columns as fit, at least 15rem wide.

Built from: `card-grid`

Composition: Cards in as many equal columns as fit, at least 15rem wide. Card grid is a simple component composed of 1 simple component: Card grid. Card grid is itself composed of Card. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 3 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Card grid"] {
    <<simple component>>
  }
  class n1["Card grid"] {
    <<simple component>>
  }
  class n2["Card"] {
    <<simple component>>
  }
  class n3["Card kicker"] {
    <<primitive>>
  }
  class n4["Card title"] {
    <<primitive>>
  }
  class n5["Card meta"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n1 *-- "1" n2
  n2 *-- "0..1" n3
  n2 *-- "1" n4
  n2 *-- "0..1" n5
```

### General description

A layout that arranges cards in as many equal columns as fit the screen, from one column on phones to several on wide screens.

#### Use cases

- Browsing videos, products, people or plans.
- Collections scanned by picture or title.
- Dashboards of similar items.

#### When not to use it

- Comparing items across many attributes: use a table.
- Long text: use a single-column list.

#### Best practices

- Give every card the same shape.
- Set a minimum card width so text stays readable.
- Keep gaps even in both directions.
- Keep the order logical for keyboard and screen readers.

### When to use

- Collections browsed by picture or title: videos, products, people, plans.

### When not to use

- Items compared on several attributes: use a table.

### How to use

- `<ul class="orca-card-grid">` of `<li class="orca-card">`; override the minimum with `grid-template-columns` only for a different card type.

#### Example: Cards

```django
<ul class="orca-card-grid">
  <li class="orca-card">
    <div class="orca-card__body">
      <h3 class="orca-card-title">Card 1</h3>
      <p class="orca-card-meta">Meta line</p>
    </div>
  </li>
  <li class="orca-card">
    <div class="orca-card__body">
      <h3 class="orca-card-title">Card 2</h3>
      <p class="orca-card-meta">Meta line</p>
    </div>
  </li>
  <li class="orca-card">
    <div class="orca-card__body">
      <h3 class="orca-card-title">Card 3</h3>
      <p class="orca-card-meta">Meta line</p>
    </div>
  </li>
  <li class="orca-card">
    <div class="orca-card__body">
      <h3 class="orca-card-title">Card 4</h3>
      <p class="orca-card-meta">Meta line</p>
    </div>
  </li>
</ul>
```

**Classes:** `.orca-card-grid`

**Tokens:** `--orca-space-16`

**Principles applied:** Practical UI L11: Align the layout with a responsive grid; Jakob's law: work the way products people already know work

**ORCA guide items covered:** Card grid

---

## Two-column grid

`id: two-column-grid` · level: simple components · source: ORCA

Two equal columns from 1036px, one column below.

Built from: `panel`

Composition: Two equal columns from 1036px, one column below. Two-column grid is a simple component composed of 1 simple component: Panel. Panel comes one or more times (1..*). Panel is itself composed of Panel header. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 3 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Two-column grid"] {
    <<simple component>>
  }
  class n1["Panel"] {
    <<simple component>>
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
  n0 *-- "1..*" n1
  n1 *-- "1" n2
  n2 *-- "1" n3
  n2 *-- "0..*" n4
  n2 *-- "0..1" n5
```

### General description

A layout with two equal columns that stack into one on narrow screens.

#### Use cases

- Pairing two charts or lists of equal weight.
- Side-by-side comparisons.
- Dashboards with two panels per row.

#### When not to use it

- Main content with a side note: use a main and aside split.
- Three or more items: use a card grid.

#### Best practices

- Use it only for content of equal importance.
- Make sure the stacked order reads well on phones.
- Keep both columns similar in height.
- Keep the gap between columns consistent.

### When to use

- Pairs of charts or panels of the same importance.

### How to use

- `<div class="orca-two-col">` with exactly two children (more wrap into rows of two).

#### Example: Two columns

```django
<div class="orca-two-col">
  <section class="orca-panel" aria-label="Left">
    <div class="orca-panel-header">
      <div class="orca-panel-header__text">
        <h2 class="orca-panel-title">Left</h2>
      </div>
    </div>
    <div class="orca-panel__body">
      <div class="orca-skeleton orca-skeleton--text"></div>
    </div>
  </section>
  <section class="orca-panel" aria-label="Right">
    <div class="orca-panel-header">
      <div class="orca-panel-header__text">
        <h2 class="orca-panel-title">Right</h2>
      </div>
    </div>
    <div class="orca-panel__body">
      <div class="orca-skeleton orca-skeleton--text"></div>
    </div>
  </section>
</div>
```

**Classes:** `.orca-two-col`

**Tokens:** `--orca-space-24`

**Principles applied:** Practical UI L01: Group related information; Practical UI L11: Align the layout with a responsive grid

**ORCA guide items covered:** Two-column grid

---

## Split (main + aside)

`id: split-layout` · level: simple components · source: ORCA

A main column and a 20rem aside (at the end by default; start and wider variants) that drops below on narrow screens.

Built from: `panel`

Composition: A main column and a 20rem aside (at the end by default; start and wider variants) that drops below on narrow screens. Split (main + aside) is a simple component composed of 1 simple component: Panel. Panel comes one or more times (1..*). Panel is itself composed of Panel header. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 3 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Split (main + aside)"] {
    <<simple component>>
  }
  class n1["Panel"] {
    <<simple component>>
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
  n0 *-- "1..*" n1
  n1 *-- "1" n2
  n2 *-- "1" n3
  n2 *-- "0..*" n4
  n2 *-- "0..1" n5
```

### General description

A page layout with a wide main column and a narrower side column beside it. The side column drops below on small screens.

#### Use cases

- A form with help or summary beside it.
- A record with related items.
- A booking page with an order summary.

#### When not to use it

- Content of equal weight: use two equal columns.
- Long forms: use a single narrow column.

#### Best practices

- Put the main content first in the source order.
- Keep the aside for secondary information only.
- Move the aside below the main content on narrow screens.
- Do not hide vital content in the aside.

### When to use

- A form with help or conflicts beside it, a record with related items, a booking with its summary.

### How to use

- `<div class="orca-split">` with the main element first, then `<aside>`; `--aside-start` puts the aside first on wide screens, `--wide-aside` makes it 26rem.

#### Example: Split

```django
<div class="orca-split">
  <section class="orca-panel" aria-label="Main">
    <div class="orca-panel-header">
      <div class="orca-panel-header__text">
        <h2 class="orca-panel-title">Main</h2>
      </div>
    </div>
    <div class="orca-panel__body">
      <div class="orca-skeleton orca-skeleton--text"></div>
    </div>
  </section>
  <aside>
    <section class="orca-panel" aria-label="Aside">
      <div class="orca-panel-header">
        <div class="orca-panel-header__text">
          <h2 class="orca-panel-title">Aside</h2>
        </div>
      </div>
      <div class="orca-panel__body">
        <div class="orca-skeleton orca-skeleton--text"></div>
      </div>
    </section>
  </aside>
</div>
```

**Classes:** `.orca-split`, `.orca-split--aside-start`, `.orca-split--wide-aside`

**Tokens:** `--orca-space-32`

**Principles applied:** Practical UI L03: Establish an order of importance; Practical UI L01: Group related information

**ORCA guide items covered:** Split (main + aside)

---

## Media split

`id: media-split` · level: simple components · source: Tangerine

The live picture in two thirds, details and actions in one third; the picture stays in view as the details scroll.

Built from: `aspect-ratio`, `panel`

Composition: The live picture in two thirds, details and actions in one third; the picture stays in view as the details scroll. Media split is a simple component composed of 2 parts: Aspect-ratio utilities and Panel. Panel comes one or more times (1..*); every other part is there exactly once (1). Panel is itself composed of Panel header. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 4 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Media split"] {
    <<simple component>>
  }
  class n1["Aspect-ratio utilities"] {
    <<primitive>>
  }
  class n2["Panel"] {
    <<simple component>>
  }
  class n3["Panel header"] {
    <<simple component>>
  }
  class n4["Panel title"] {
    <<primitive>>
  }
  class n5["Button"] {
    <<primitive>>
  }
  class n6["Icon"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1..*" n2
  n2 *-- "1" n3
  n3 *-- "1" n4
  n3 *-- "0..*" n5
  n3 *-- "0..1" n6
```

### General description

A layout that shows a large picture or video beside its details and controls. The media stays in view while the rest scrolls.

#### Use cases

- Video, camera or recording pages.
- Image editors with settings.
- Maps or previews next to their options.

#### When not to use it

- Pages with little media: use a main and aside split.
- Small screens: stack the media above the details.

#### Best practices

- Keep the media visible while people adjust settings.
- Give the media about two thirds of the width.
- Stack the media first on phones.
- Reserve the media's space so the page does not jump.

### When to use

- Video, zone and recording pages; any media with its settings.

### How to use

- `<div class="orca-media-split">` with `.orca-media-split__media` (the player or snapshot) and `.orca-media-split__side` (panels).

#### Example: Media split

```django
<div class="orca-media-split">
  <div class="orca-media-split__media">
    <div class="orca-skeleton orca-aspect-16x9"></div>
  </div>
  <div class="orca-media-split__side">
    <section class="orca-panel" aria-label="Status">
      <div class="orca-panel-header">
        <div class="orca-panel-header__text">
          <h2 class="orca-panel-title">Status</h2>
        </div>
      </div>
      <div class="orca-panel__body">
        <div class="orca-skeleton orca-skeleton--text"></div>
      </div>
    </section>
    <section class="orca-panel" aria-label="Settings">
      <div class="orca-panel-header">
        <div class="orca-panel-header__text">
          <h2 class="orca-panel-title">Settings</h2>
        </div>
      </div>
      <div class="orca-panel__body">
        <div class="orca-skeleton orca-skeleton--text"></div>
      </div>
    </section>
  </div>
</div>
```

**Classes:** `.orca-media-split`, `.orca-media-split__media`, `.orca-media-split__side`

**Tokens:** `--orca-space-24`, `--orca-nav-height`, `--orca-space-16`

**Principles applied:** Practical UI L14: Reduce travel between related actions; Practical UI L01: Group related information

**ORCA guide items covered:** Media split

---

## Form grid

`id: form-grid` · level: simple components · source: ORCA

Short fields side by side in as many 16rem columns as fit; long fields span the full width.

Built from: `form-field`

Composition: Short fields side by side in as many 16rem columns as fit; long fields span the full width. Form grid is a simple component composed of 1 simple component: Form field. Form field comes one or more times (1..*). Form field is itself composed of Label, Required marker, Help text, Error text, Text input and 3 more. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 8 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Form grid"] {
    <<simple component>>
  }
  class n1["Form field"] {
    <<simple component>>
  }
  class n2["Label"] {
    <<primitive>>
  }
  class n3["Required marker"] {
    <<primitive>>
  }
  class n4["Help text"] {
    <<primitive>>
  }
  class n5["Error text"] {
    <<primitive>>
  }
  class n6["Text input"] {
    <<primitive>>
  }
  class n7["Select (native)"] {
    <<primitive>>
  }
  class n8["Textarea"] {
    <<primitive>>
  }
  class n9["Icon"] {
    <<primitive>>
  }
  n0 *-- "1..*" n1
  n1 *-- "1" n2
  n1 *-- "0..1" n3
  n1 *-- "0..1" n4
  n1 *-- "0..1" n5
  n1 *-- "0..1" n6
  n1 *-- "0..1" n7
  n1 *-- "0..1" n8
  n1 *-- "0..1" n9
```

### General description

A form layout that puts short related fields side by side and lets long fields use the full width.

#### Use cases

- Settings pages with many short fields.
- Address and connection details.
- Pairs such as host and port or from and to.

#### When not to use it

- Ordinary forms: one column is easier to follow.
- Long answers: give them the full width.

#### Best practices

- Only pair fields that belong together.
- Let long fields such as notes span the full width.
- Keep the reading order logical when the grid collapses.
- Keep labels above their fields.

### When to use

- Settings pages with many short fields; address and connection details.

### When not to use

- Ordinary forms: use one column (narrow form).

### How to use

- `<div class="orca-form-grid">` of fields; add `.orca-form-grid__full` to textareas and anything long.

#### Example: Connection

```django
<div class="orca-form-grid">
  <div class="orca-field">
    <label class="orca-label" for="fg-h">Host</label>
    <input class="orca-input" id="fg-h">
  </div>
  <div class="orca-field">
    <label class="orca-label" for="fg-p">Port</label>
    <input class="orca-input orca-input--w8" id="fg-p" inputmode="numeric">
  </div>
  <div class="orca-field orca-form-grid__full">
    <label class="orca-label" for="fg-n">Notes <span class="orca-optional">(optional)</span></label>
    <textarea class="orca-textarea" id="fg-n" rows="2"></textarea>
  </div>
</div>
```

**Classes:** `.orca-form-grid`, `.orca-form-grid__full`

**Tokens:** `--orca-space-24`

**Principles applied:** Practical UI L01: Group related information; Practical UI R01: Keep the main form flow in one column; Practical UI R06: Match input width to the expected answer

**ORCA guide items covered:** Form grid

---

## Narrow form

`id: narrow-form` · level: simple components · source: ORCA

One column of fields at most 36rem wide.

Built from: `form-stack`

Composition: One column of fields at most 36rem wide. Narrow form is a simple component composed of 1 simple component: Form stack. Form stack is itself composed of Form field. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 8 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Narrow form"] {
    <<simple component>>
  }
  class n1["Form stack"] {
    <<simple component>>
  }
  class n2["Form field"] {
    <<simple component>>
  }
  class n3["Label"] {
    <<primitive>>
  }
  class n4["Required marker"] {
    <<primitive>>
  }
  class n5["Help text"] {
    <<primitive>>
  }
  class n6["Error text"] {
    <<primitive>>
  }
  class n7["Text input"] {
    <<primitive>>
  }
  class n8["Select (native)"] {
    <<primitive>>
  }
  class n9["Textarea"] {
    <<primitive>>
  }
  class n10["Icon"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n1 *-- "1..*" n2
  n2 *-- "1" n3
  n2 *-- "0..1" n4
  n2 *-- "0..1" n5
  n2 *-- "0..1" n6
  n2 *-- "0..1" n7
  n2 *-- "0..1" n8
  n2 *-- "0..1" n9
  n2 *-- "0..1" n10
```

### General description

A form layout with a single column of fields that is kept narrow so lines are short and easy to follow.

#### Use cases

- Sign-up, login and contact forms.
- Create and edit pages.
- Settings forms.

#### When not to use it

- Forms with many short related fields: consider a form grid.
- Wide data entry like tables: use a full-width layout.

#### Best practices

- Put fields in one column, top to bottom.
- Keep the form around 36rem wide or less.
- Group related fields under clear headings.
- Put the main action at the end of the form.

### When to use

- Every ordinary form: create, edit, settings, sign-up.

### How to use

- `<div class="orca-narrow-form">` around the form; the generic form templates use it.

#### Example: Form

```django
<div class="orca-narrow-form">
  <div class="orca-form-stack">
    <div class="orca-field">
      <label class="orca-label" for="nf-a">Name</label>
      <input class="orca-input" id="nf-a">
    </div>
    <div class="orca-field">
      <label class="orca-label" for="nf-b">Email</label>
      <input class="orca-input" id="nf-b" type="email">
    </div>
    <div class="orca-form-actions">
      <button class="orca-button orca-button--primary" type="button">Save</button>
    </div>
  </div>
</div>
```

**Classes:** `.orca-narrow-form`

**Principles applied:** Practical UI R01: Keep the main form flow in one column; Practical UI T09: Limit reading measure

**ORCA guide items covered:** Narrow form

---
