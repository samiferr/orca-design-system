# Marketing and documentation

Sections of marketing and documentation pages: hero, feature grid, docs page header, table of contents and nav tree.

## Docs navigation tree

`id: docs-nav-tree` · level: simple components · source: ORCA

A documentation sidebar: an optional filter box and an optional Collapse all button above a tree of sections and pages.

Built from: `nav-tree`, `search-input`, `icon-button`, `text-input`

Composition: A documentation sidebar: an optional filter box and an optional Collapse all button above a tree of sections and pages. Docs navigation tree is a simple component composed of 4 parts: Nav tree, Search input, Icon button and Text input. Nav tree is itself composed of Accordion chevron, Count badge and Icon. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 6 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Docs navigation tree"] {
    <<simple component>>
  }
  class n1["Nav tree"] {
    <<simple component>>
  }
  class n2["Accordion chevron"] {
    <<primitive>>
  }
  class n3["Count badge"] {
    <<primitive>>
  }
  class n4["Icon"] {
    <<primitive>>
  }
  class n5["Search input"] {
    <<primitive>>
  }
  class n6["Icon button"] {
    <<primitive>>
  }
  class n7["Text input"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n1 *-- "1..*" n2
  n1 *-- "1..*" n3
  n1 *-- "1..*" n4
  n0 *-- "1" n5
  n0 *-- "1" n6
  n0 *-- "1" n7
```

### General description

A side menu for documentation that groups pages into sections and often has a search box to find a page quickly.

#### Use cases

- Documentation sites with many pages.
- Help centres.
- Design-system guides.

#### When not to use it

- Sites with only a few pages: use a simple menu.
- Main product navigation: use a site menu.

#### Best practices

- Group pages into clear sections.
- Highlight the current page.
- Let people filter by name.
- Keep section names short.

### When to use

- Documentation sites and long help centres (this site uses it).

### How to use

- A search field with `data-orca-filter-list="tree-id"` above a nav tree `<ul id="tree-id">`; while filtering, matching sections open and empty ones hide.
- Both tools are optional. Leave the filter out for a short tree (under about ten pages); add the Collapse all button (`data-orca-tree-toggle aria-controls="tree-id"`, an icon button holding the `collapse` and `expand` icons) for a long one. It collapses every section while any is open, then offers Expand all, and its label follows.
- In the docs layout, pass `sidebar_search=False` to drop the filter (on by default) and `sidebar_collapse_all=True` to add the button (off by default).
- Keep the current page highlighted and scrolled into view.

#### Example: Docs tree

```django
<nav aria-label="Documentation" style="max-width: 16rem">
  <div class="orca-docs-sidebar__tools" style="margin-inline: 0">
    <div class="orca-search">
      {% icon "search" %}
      <input class="orca-input orca-input--dense" type="search" placeholder="Filter pages" aria-label="Filter pages" data-orca-filter-list="dnt">
    </div>
    <button class="orca-icon-button orca-icon-button--dense" type="button" aria-controls="dnt" aria-label="Collapse all sections" title="Collapse all sections" data-orca-tree-toggle>
      {% icon "collapse" class="orca-icon--collapse" %}
      {% icon "expand" class="orca-icon--expand" %}
    </button>
  </div>
  <ul class="orca-nav-tree" id="dnt">
    <li>
      <details open>
        <summary>
          {% icon "book" %}
          Get started
          <span class="orca-chevron">
            {% icon "chevron-down" size="xs" %}
          </span>
        </summary>
        <ul>
          <li>
            <a href="#">Installation</a>
          </li>
          <li>
            <a href="#" aria-current="page">Usage</a>
          </li>
        </ul>
      </details>
    </li>
    <li>
      <details>
        <summary>
          {% icon "grid" %}
          Forms
          <span class="orca-count orca-count--neutral">2</span>
          <span class="orca-chevron">
            {% icon "chevron-down" size="xs" %}
          </span>
        </summary>
        <ul>
          <li>
            <a href="#">Form field</a>
          </li>
          <li>
            <a href="#">Combobox</a>
          </li>
        </ul>
      </details>
    </li>
  </ul>
</nav>
```

**Classes:** `.orca-nav-tree`, `.orca-search`, `.orca-docs-sidebar__tools`

**Tokens:** `--orca-space-8`, `--orca-space-4`, `--orca-space-16`, `--orca-type-body-strong`, `--orca-bg-hover`, `--orca-text-muted`, `--orca-text`, `--orca-space-40`, `--orca-text-inactive`, `--orca-type-detail`, `--orca-bg-active`, `--orca-bar`, `--orca-accent`, `--orca-type-body`, `--orca-control-lg`, `--orca-layer-sidebar`, `--orca-sidebar-width`, `--orca-sidebar-width-collapsed`, `--orca-shadow-dragged`, `--orca-space-12`, `--orca-icon-s`, `--orca-control-md`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Hick's law: fewer, clearer choices mean faster decisions; Miller's law: chunk information so working memory is not overloaded

**ORCA guide items covered:** Docs navigation tree

---

## Marketing hero

`id: marketing-hero` · level: simple components · source: ORCA

The full-width opening band of a landing page: headline, lead, actions, proof points and image, edged with the brand bar.

Built from: `hero`, `icon`

Composition: The full-width opening band of a landing page: headline, lead, actions, proof points and image, edged with the brand bar. Marketing hero is a simple component composed of 2 parts: Hero and Icon. Icon comes one or more times (1..*); every other part is there exactly once (1). Hero is itself composed of Button, Hero image and Card kicker. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 4 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Marketing hero"] {
    <<simple component>>
  }
  class n1["Hero"] {
    <<simple component>>
  }
  class n2["Button"] {
    <<primitive>>
  }
  class n3["Hero image"] {
    <<primitive>>
  }
  class n4["Card kicker"] {
    <<primitive>>
  }
  class n5["Icon"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n1 *-- "1..*" n2
  n1 *-- "1" n3
  n1 *-- "1" n4
  n0 *-- "1..*" n5
```

### General description

A hero is the large opening section at the top of a landing page. It states the main benefit and gives one clear next step.

#### Use cases

- Introducing a product on a home page.
- Starting a campaign or launch page.
- Pointing visitors to sign up or learn more.

#### When not to use it

- Do not use it on inner pages; use a plain page heading.
- Do not use it in an application screen.

#### Best practices

- Write a headline that states the benefit.
- Offer one main button.
- Add a few real proof points.
- Use an image that shows the product.

### When to use

- The top of landing and product pages.

### How to use

- `<section class="orca-marketing-hero">` wrapping the hero component; add `<ul class="orca-marketing-hero__proof">` with 2–3 factual proof points.
- Headline under 10 words; one brand or primary button and one secondary.

#### Example: Landing hero

```django
<section class="orca-marketing-hero">
  <div class="orca-hero">
    <div class="orca-hero__text">
      <p class="orca-card-kicker">People counting</p>
      <h1 class="orca-hero__title">Know how busy every door is, right now.</h1>
      <p class="orca-hero__lead">Publish the videos you already have. Nothing to install.</p>
      <div class="orca-row">
        <a class="orca-button orca-button--brand" href="#">Start free trial</a>
        <a class="orca-button" href="#">See a demo</a>
      </div>
      <ul class="orca-marketing-hero__proof">
        <li>
          {% icon "success" size="xs" %}
          97% average accuracy
        </li>
        <li>
          {% icon "success" size="xs" %}
          Works with ONVIF videos
        </li>
      </ul>
    </div>
    <div class="orca-hero__media">
      <img class="orca-hero-img" src="{% static "orca/img/sample-street.svg" %}" alt="A shop entrance seen from above">
    </div>
  </div>
</section>
```

**Classes:** `.orca-marketing-hero`, `.orca-marketing-hero__proof`

**Tokens:** `--orca-space-64`, `--orca-space-24`, `--orca-bg-alt`, `--orca-bar`, `--orca-brand`, `--orca-grid-max-width`, `--orca-space-8`, `--orca-type-detail`, `--orca-text-muted`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Von Restorff effect: the one thing that differs is noticed; use emphasis sparingly; Hick's law: fewer, clearer choices mean faster decisions; Peak–end rule: people judge an experience by its peak and its end

**ORCA guide items covered:** Marketing hero

---

## Feature grid

`id: feature-grid` · level: simple components · source: ORCA

Three to six features, each an icon, a short title and one sentence.

Built from: `feature-item`

Composition: Three to six features, each an icon, a short title and one sentence. Feature grid is a simple component composed of 1 simple component: Feature item. Feature item comes one or more times (1..*). Feature item is itself composed of Icon. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 1 distinct primitive.

```mermaid
classDiagram
  direction LR
  class n0["Feature grid"] {
    <<simple component>>
  }
  class n1["Feature item"] {
    <<simple component>>
  }
  class n2["Icon"] {
    <<primitive>>
  }
  n0 *-- "1..*" n1
  n1 *-- "1" n2
```

### General description

A feature grid is a set of small blocks, each with an icon, a short title and a sentence. Together they summarise what a product offers.

#### Use cases

- Summarising product benefits on a landing page.
- Highlighting new releases.
- Giving an overview of a service.

#### When not to use it

- Do not use it for step-by-step instructions; use a numbered list.
- Do not use it for dense detail; link to a full page.

#### Best practices

- Use three to six features.
- Keep text lengths similar.
- Lead with the benefit in each title.
- Use icons that match the meaning.

### When to use

- Landing pages, product overviews, release highlights.

### How to use

- `<ul class="orca-feature-grid">` of `<li class="orca-feature">` with a large icon, `.orca-feature__title` and `.orca-feature__text`.
- Use one sentence of similar length per feature; link a title only when a page sits behind it.

#### Example: Features

```django
<ul class="orca-feature-grid">
  <li class="orca-feature">
    {% icon "statistics" size="l" %}
    <h3 class="orca-feature__title">Live counts</h3>
    <p class="orca-feature__text">See how many people are inside, updated every minute.</p>
  </li>
  <li class="orca-feature">
    {% icon "notifications" size="l" %}
    <h3 class="orca-feature__title">Capacity alerts</h3>
    <p class="orca-feature__text">Get an email before a room or a site is too full.</p>
  </li>
  <li class="orca-feature">
    {% icon "calendar" size="l" %}
    <h3 class="orca-feature__title">Reports by schedule</h3>
    <p class="orca-feature__text">Daily and weekly reports land in your inbox at 07:00.</p>
  </li>
</ul>
```

**Classes:** `.orca-feature-grid`, `.orca-feature`, `.orca-feature__title`, `.orca-feature__text`

**Tokens:** `--orca-space-32`, `--orca-space-24`, `--orca-space-8`, `--orca-brand`, `--orca-type-title`, `--orca-text-muted`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Miller's law: chunk information so working memory is not overloaded; Practical UI W08: Structure information for scanning; Practical UI W04: Lead with the information people seek

**ORCA guide items covered:** Feature grid

---

## Docs page header

`id: docs-page-header` · level: simple components · source: ORCA

A documentation page's breadcrumb, title, short introduction and meta (status, source, version).

Built from: `breadcrumbs`, `page-title`, `paragraph`, `badge`

Composition: A documentation page's breadcrumb, title, short introduction and meta (status, source, version). Docs page header is a simple component composed of 4 parts: Breadcrumbs, Page title, Paragraph and Badge. Badge comes one or more times (1..*); every other part is there exactly once (1). Breadcrumbs is itself composed of Text link. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 4 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Docs page header"] {
    <<simple component>>
  }
  class n1["Breadcrumbs"] {
    <<simple component>>
  }
  class n2["Text link"] {
    <<primitive>>
  }
  class n3["Page title"] {
    <<primitive>>
  }
  class n4["Paragraph"] {
    <<primitive>>
  }
  class n5["Badge"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n1 *-- "1..*" n2
  n0 *-- "1" n3
  n0 *-- "1" n4
  n0 *-- "1..*" n5
```

### General description

A documentation page header sits at the top of a docs page. It gives the trail, title, a short introduction and details like status or version.

#### Use cases

- Starting every page of a documentation site.
- Showing whether a feature is stable or in beta.
- Telling readers what a page covers.

#### When not to use it

- Do not use it on marketing pages; use a hero.
- Do not make the intro long; link to details.

#### Best practices

- Put the answer to what this page is first.
- Keep the intro to one or two sentences.
- Show status in words as well as colour.
- Use the same layout everywhere.

### When to use

- Every documentation page.

### How to use

- `<header class="orca-docs-head">` with breadcrumbs, the page title, a lead paragraph (max 2 sentences) and `.orca-docs-head__meta` badges.

#### Example: Header

```django
<header class="orca-docs-head">
  <nav class="orca-breadcrumbs" aria-label="Breadcrumb">
    <ol>
      <li>
        <a class="orca-link" href="#">Components</a>
      </li>
      <li>
        <span aria-current="page">Forms</span>
      </li>
    </ol>
  </nav>
  <h1 class="orca-page-title">Form field</h1>
  <p class="orca-p orca-p--lead">Label, hint, error and one control, wired together. Use it for every single-value field.</p>
  <div class="orca-docs-head__meta">
    <span class="orca-badge orca-badge--subtle orca-badge--positive">Released</span>
    <span class="orca-badge orca-badge--grey">Since 0.2.0</span>
  </div>
</header>
```

**Classes:** `.orca-docs-head`, `.orca-docs-head__meta`

**Tokens:** `--orca-space-8`, `--orca-space-16`, `--orca-space-24`, `--orca-hairline`, `--orca-border`

**Principles applied:** Practical UI W05: Order explanations as an inverted pyramid; Practical UI W04: Lead with the information people seek

**ORCA guide items covered:** Docs page header (title + intro)

---

## Table of contents

`id: table-of-contents` · level: simple components · source: ORCA

An "On this page" list of a long page's sections, marking the one being read.

Built from: `icon`, `chevron`

Composition: An "On this page" list of a long page's sections, marking the one being read. Table of contents is a simple component composed of 2 primitives: Icon and Accordion chevron. It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Table of contents"] {
    <<simple component>>
  }
  class n1["Icon"] {
    <<primitive>>
  }
  class n2["Accordion chevron"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
```

### General description

A table of contents lists the sections of a long page as links. It shows what the page covers and lets people jump to a section.

#### Use cases

- Guiding readers through long articles.
- Navigating documentation and guides.
- Finding a heading in release notes.

#### When not to use it

- Avoid it on short pages with few sections.
- Do not use it to move between pages; use navigation.

#### Best practices

- Use section titles as labels.
- Highlight the section being read.
- Keep it visible while scrolling on wide screens.
- List top-level headings only.

### When to use

- Long pages with several sections: documentation, articles, guides, release notes. On the Blog page, put it in the right-hand column.

### When not to use

- Pages with fewer than three sections.
- Navigating between pages: use the nav tree or tabs.

### How to use

- `<nav aria-label="On this page"><details class="orca-toc" open data-orca-toc="body-id">` with a `<summary class="orca-toc__title">` and an `<ol class="orca-toc__list">` of links to the sections' `id`s.
- Leave the list empty: `orca.js` fills it from the `h2` headings of the element named in `data-orca-toc`, adding missing ids and skipping headings inside live examples, code blocks and dialogs.
- `orca.js` marks the current section with `aria-current="location"` and keeps the list open on wide screens, closed behind its summary on narrow ones. Without script it stays open.
- Keep labels to the section's name; list `h2` only.

### Accessibility

- A `nav` landmark labelled "On this page"; the current section uses `aria-current="location"` plus bold text and a bar, not colour alone.

#### Example: On this page

```django
<nav aria-label="On this page" style="max-width: 14rem">
  <details class="orca-toc" open>
    <summary class="orca-toc__title">
      <span>On this page</span>
      <span class="orca-chevron">
        {% icon "chevron-down" size="xs" %}
      </span>
    </summary>
    <ol class="orca-toc__list">
      <li>
        <a href="#">Install</a>
      </li>
      <li>
        <a href="#" aria-current="location">Configure your brand</a>
      </li>
      <li>
        <a href="#">Load ORCA in a template</a>
      </li>
      <li>
        <a href="#">Check your templates</a>
      </li>
    </ol>
  </details>
</nav>
```

**Classes:** `.orca-toc`, `.orca-toc__title`, `.orca-toc__list`

**Tokens:** `--orca-brand`, `--orca-text-inactive`, `--orca-type-detail`, `--orca-space-8`, `--orca-type-label`, `--orca-text-muted`, `--orca-space-4`, `--orca-hairline`, `--orca-border`, `--orca-space-12`, `--orca-bar`, `--orca-text`, `--orca-bg-hover`, `--orca-weight-strong`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Miller's law: chunk information so working memory is not overloaded; Jakob's law: work the way products people already know work

**ORCA guide items covered:** Table of contents (On this page)

---
