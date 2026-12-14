# Content and media

Headings, heroes, people, posts, products, captioned media, video players and editorial blocks.

## Product item

`id: product-item` · level: simple components · source: ORCA

A product tile: square image, name, price and one action.

Built from: `image`, `button`, `sr-only`

Composition: A product tile: square image, name, price and one action. Product item is a simple component composed of 3 primitives: Image, Button and Screen-reader-only text. Button and Screen-reader-only text are optional (0..1); every other part is there exactly once (1). It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Product item"] {
    <<simple component>>
  }
  class n1["Image"] {
    <<primitive>>
  }
  class n2["Button"] {
    <<primitive>>
  }
  class n3["Screen-reader-only text"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "0..1" n2
  n0 *-- "0..1" n3
```

### General description

A tile in a shop or catalogue that shows a product's picture, name, price and a main action.

#### Use cases

- Showing items in a shop grid or list.
- Listing products in a catalogue or quote tool.
- Displaying recommended or related products.

#### When not to use it

- For detailed comparison of specs, use a table instead of tiles.
- For a single product page, use a larger detail layout.

#### Best practices

- Use a consistent image shape so tiles line up.
- Make the product name a link to the details.
- Show the current price clearly, with any old price marked as such.
- Offer just one main action per tile.
- Let long names wrap instead of cutting them off.

### When to use

- Product grids and lists in shops and catalogues.

### How to use

- `<article class="orca-product">` with `.orca-product__image` (square, reserved), `.orca-product__name` (link to the product), `.orca-product__price` (old price in `<s>` with a hidden 'was') and an action.
- Long names wrap; never truncate a product name.

#### Example: Product

```django
<article class="orca-product" style="max-width: 14rem">
  <div class="orca-product__image">
    <img class="orca-img" src="{% static "orca/img/sample-street.svg" %}" alt="">
  </div>
  <h3 class="orca-product__name">
    <a href="#">Ring light, 18 inch, dimmable</a>
  </h3>
  <p class="orca-product__price" style="margin: 0">€189<s><span class="orca-sr-only">was </span>€229</s></p>
  <button class="orca-button orca-button--dense" type="button">Add to quote</button>
</article>
<article class="orca-product" style="max-width: 14rem; margin-top: var(--orca-space-16)">
  <div class="orca-product__image">
    <img class="orca-img" src="{% static "orca/img/sample-floor.svg" %}" alt="">
  </div>
  <h3 class="orca-product__name">
    <a href="#">Wall bracket, white</a>
  </h3>
  <p class="orca-product__price" style="margin: 0">€24</p>
</article>
```

**Classes:** `.orca-product`, `.orca-product__image`, `.orca-product__name`, `.orca-product__price`

**Tokens:** `--orca-space-8`, `--orca-bg-alt`, `--orca-type-body`, `--orca-type-body-strong`, `--orca-text-muted`

**Principles applied:** Miller's law: chunk information so working memory is not overloaded; Practical UI L01: Group related information; Hick's law: fewer, clearer choices mean faster decisions; Practical UI L15: Design for long and unusual content

**ORCA guide items covered:** Product item

---

## Person block

`id: person-block` · level: simple components · source: ORCA

Avatar, name and role, optionally with a contact action.

Built from: `avatar`, `icon`, `icon-button`

Composition: Avatar, name and role, optionally with a contact action. Person block is a simple component composed of 3 primitives: Avatar, Icon and Icon button. Icon and Icon button are optional (0..1); every other part is there exactly once (1). It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Person block"] {
    <<simple component>>
  }
  class n1["Avatar"] {
    <<primitive>>
  }
  class n2["Icon"] {
    <<primitive>>
  }
  class n3["Icon button"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "0..1" n2
  n0 *-- "0..1" n3
```

### General description

A small block that shows a person's picture, name and role, sometimes with a way to contact them.

#### Use cases

- Showing the owner or assignee of a task.
- Listing contacts, team members or authors.
- Displaying the author of an article or comment.

#### When not to use it

- For a long directory of people, use a table with search.
- For full profiles, use a profile page or card.

#### Best practices

- Show the name as the person wrote it.
- Add a role or title to give context.
- Use initials when there is no photo.
- Give contact buttons accurate descriptive names.
- Keep the layout consistent wherever people appear.

### When to use

- Owners, assignees, contacts, authors.

### How to use

- `<div class="orca-person">` with an avatar and `.orca-person__text` (`__name`, `__role`); add a link or icon button for contact.
- Use the person's preferred name; never shorten it unless they chose that.

#### Example: Person

```django
<div class="orca-person">
  <span class="orca-avatar" aria-hidden="true">AL</span>
  <span class="orca-person__text">
    <span class="orca-person__name">Ada Lovelace</span>
    <span class="orca-person__role">Site manager, North building</span>
  </span>
  <a class="orca-icon-button" href="#" aria-label="Email Ada Lovelace">
    {% icon "mail" %}
  </a>
</div>
<div class="orca-person">
  <span class="orca-avatar" aria-hidden="true">GH</span>
  <span class="orca-person__text">
    <span class="orca-person__name">Grace Hopper</span>
    <span class="orca-person__role">Visitor</span>
  </span>
</div>
```

**Classes:** `.orca-person`, `.orca-person__text`, `.orca-person__name`, `.orca-person__role`

**Tokens:** `--orca-space-12`, `--orca-type-body-strong`, `--orca-type-detail`, `--orca-text-muted`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Miller's law: chunk information so working memory is not overloaded; Postel's law: accept varied input, output reliable and accessible UI

**ORCA guide items covered:** Person block

---

## Block post

`id: post-block` · level: simple components · source: ORCA

An article teaser: kicker, headline, excerpt, meta and a thumbnail.

Built from: `card-kicker`, `card-meta`

Composition: An article teaser: kicker, headline, excerpt, meta and a thumbnail. Block post is a simple component composed of 2 primitives: Card kicker and Card meta. It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Block post"] {
    <<simple component>>
  }
  class n1["Card kicker"] {
    <<primitive>>
  }
  class n2["Card meta"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
```

### General description

A short teaser for an article that shows a headline, a few lines of text, details such as date and a small image.

#### Use cases

- Listing news, blog posts or release notes.
- Showing related articles under a post.
- Showing help articles in a search result list.

#### When not to use it

- For one prominent story, use a larger featured layout.
- For plain lists of links, a simple text list is enough.

#### Best practices

- Start with a headline that tells what the article is about.
- Keep the excerpt short and cut at a natural point.
- Show the date and reading time.
- Make the headline the link.
- Move the image above the text on small screens.

### When to use

- News, release notes, help articles, blog lists.

### How to use

- `<article class="orca-post">` with text (kicker, `.orca-post__title` link, `.orca-post__excerpt` clamped to 3 lines, meta) and `.orca-post__thumb` image.
- On narrow screens the image moves above the text.

#### Example: Post

```django
<article class="orca-post" style="max-width: 36rem">
  <div>
    <p class="orca-card-kicker">Release notes</p>
    <h3 class="orca-post__title">
      <a href="#">Counting now ignores staff areas</a>
    </h3>
    <p class="orca-post__excerpt">Mark a zone as excluded and people inside it are no longer counted. Existing zones keep their behaviour until you change them.</p>
    <p class="orca-card-meta">6 November 2026 · 2 min read</p>
  </div>
  <img class="orca-post__thumb" src="{% static "orca/img/sample-floor.svg" %}" alt="">
</article>
```

**Classes:** `.orca-post`, `.orca-post__title`, `.orca-post__excerpt`, `.orca-post__thumb`

**Tokens:** `--orca-space-16`, `--orca-hairline`, `--orca-border-weak`, `--orca-space-4`, `--orca-type-title`, `--orca-text-muted`, `--orca-bg-alt`

**Principles applied:** Practical UI W04: Lead with the information people seek; Practical UI W05: Order explanations as an inverted pyramid; Practical UI W14: Give links meaningful destination names

**ORCA guide items covered:** Block post (thumbnail + headline + excerpt)

---

## Hero

`id: hero` · level: simple components · source: ORCA

The opening block of a marketing or landing page: kicker, headline, lead, actions and an image.

Built from: `button`, `hero-image`, `card-kicker`

Composition: The opening block of a marketing or landing page: kicker, headline, lead, actions and an image. Hero is a simple component composed of 3 primitives: Button, Hero image and Card kicker. Button comes one or more times (1..*); every other part is there exactly once (1). It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Hero"] {
    <<simple component>>
  }
  class n1["Button"] {
    <<primitive>>
  }
  class n2["Hero image"] {
    <<primitive>>
  }
  class n3["Card kicker"] {
    <<primitive>>
  }
  n0 *-- "1..*" n1
  n0 *-- "1" n2
  n0 *-- "1" n3
```

### General description

The large opening section of a landing page. It states what the product offers and gives one clear next step.

#### Use cases

- Opening a home or marketing page.
- Introducing a new product or campaign.
- Welcoming people at the start of onboarding.

#### When not to use it

- Do not use it in everyday application screens where people need to get work done.
- Do not use several heroes on one page.

#### Best practices

- State the benefit in a short headline.
- Offer one main action and at most one secondary action.
- Use an image that supports the message.
- Keep the text readable over any background.
- Make sure the main action is visible without scrolling.

### When to use

- Marketing, landing and onboarding pages.

### When not to use

- Application screens.

### How to use

- `<section class="orca-hero">` with `.orca-hero__text` (kicker, `h1.orca-hero__title`, `.orca-hero__lead`, actions) and `.orca-hero__media`.
- One primary action, one secondary. The headline states the benefit in under 10 words.

#### Example: Hero

```django
<section class="orca-hero">
  <div class="orca-hero__text">
    <p class="orca-card-kicker">People counting</p>
    <h1 class="orca-hero__title">Know how busy every door is, right now.</h1>
    <p class="orca-hero__lead">Publish the videos you already have.</p>
    <div class="orca-row">
      <a class="orca-button orca-button--brand" href="#">Start free trial</a>
      <a class="orca-button" href="#">See a demo</a>
    </div>
  </div>
  <div class="orca-hero__media">
    <img class="orca-hero-img" src="{% static "orca/img/sample-street.svg" %}" alt="A shop entrance seen from above">
  </div>
</section>
```

**Classes:** `.orca-hero`, `.orca-hero__text`, `.orca-hero__title`, `.orca-hero__lead`, `.orca-hero__media`

**Tokens:** `--orca-space-32`, `--orca-space-48`, `--orca-space-16`, `--orca-font-sans`, `--orca-bg-alt`

**Principles applied:** Von Restorff effect: the one thing that differs is noticed; use emphasis sparingly; Peak–end rule: people judge an experience by its peak and its end; Practical UI B03: One primary action

**ORCA guide items covered:** Hero

---

## Photo-actions bar

`id: photo-actions-bar` · level: simple components · source: ORCA

The row under a photo: like, comment and share with counts, and save at the end.

Built from: `icon-button`, `icon`

Composition: The row under a photo: like, comment and share with counts, and save at the end. Photo-actions bar is a simple component composed of 2 primitives: Icon button and Icon. Icon button and Icon come one or more times (1..*). It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Photo-actions bar"] {
    <<simple component>>
  }
  class n1["Icon button"] {
    <<primitive>>
  }
  class n2["Icon"] {
    <<primitive>>
  }
  n0 *-- "1..*" n1
  n0 *-- "1..*" n2
```

### General description

A row of small buttons under a photo, such as like, comment and share, often with counts.

#### Use cases

- Letting people react to photos in a feed.
- Offering share and save in a gallery.
- Showing engagement counts under a shared image.

#### When not to use it

- For one main action on an image, a single button is clearer.
- For heavy editing actions, use a toolbar or menu.

#### Best practices

- Use familiar icons so people know what each does.
- Give every icon button a text name for screen readers.
- Show a pressed state for toggles such as like.
- Show counts beside the related action.
- Make buttons big enough to tap.

### When to use

- Photo posts, galleries, shared snapshots.

### How to use

- `<div class="orca-photo-actions">` of icon buttons with `aria-label` and `aria-pressed` for toggles, each followed by `.orca-photo-actions__count`; save goes in `.orca-photo-actions__end`.

#### Example: Actions

```django
<div class="orca-photo-actions" style="max-width: 24rem">
  <button class="orca-icon-button" type="button" aria-pressed="true" aria-label="Like" data-orca-toggle>
    {% icon "star" %}
  </button>
  <span class="orca-photo-actions__count">24</span>
  <button class="orca-icon-button" type="button" aria-label="Comment">
    {% icon "chat" %}
  </button>
  <span class="orca-photo-actions__count">3</span>
  <button class="orca-icon-button" type="button" aria-label="Share">
    {% icon "share" %}
  </button>
  <button class="orca-icon-button orca-photo-actions__end" type="button" aria-pressed="false" aria-label="Save" data-orca-toggle>
    {% icon "pin" %}
  </button>
</div>
```

**Classes:** `.orca-photo-actions`, `.orca-photo-actions__count`, `.orca-photo-actions__end`

**Tokens:** `--orca-space-4`, `--orca-negative`, `--orca-type-detail`, `--orca-space-8`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Jakob's law: work the way products people already know work; Fitts's law: big, close, well-spaced targets are faster and safer

**ORCA guide items covered:** Photo-actions bar

---

## Video card

`id: video-card` · level: simple components · source: Tangerine

A video's latest snapshot with its status, name, place and actions.

Built from: `linked-card`, `snapshot-image`, `status-dot`, `pin-button`, `icon`, `aspect-ratio`, `badge`, `icon-button`, `muted-text`, `small-text`, `tabular-number`

Composition: A video's latest snapshot with its status, name, place and actions. Video card is a simple component composed of 11 parts: Linked card, Snapshot image, Status dot, Pin button, Icon, Aspect-ratio utilities, Badge, Icon button, Muted text, Small text and Tabular number. Snapshot image, Pin button, Icon and 4 more are optional (0..1); Small text comes one or more times (1..*); every other part is there exactly once (1). Linked card is itself composed of Card. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 13 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Video card"] {
    <<simple component>>
  }
  class n1["Linked card"] {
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
  class n6["Snapshot image"] {
    <<primitive>>
  }
  class n7["Status dot"] {
    <<primitive>>
  }
  class n8["Pin button"] {
    <<primitive>>
  }
  class n9["Icon"] {
    <<primitive>>
  }
  class n10["Aspect-ratio utilities"] {
    <<primitive>>
  }
  class n11["Badge"] {
    <<primitive>>
  }
  class n12["Icon button"] {
    <<primitive>>
  }
  class n13["Muted text"] {
    <<primitive>>
  }
  class n14["Small text"] {
    <<primitive>>
  }
  class n15["Tabular number"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n1 *-- "1" n2
  n2 *-- "0..1" n3
  n2 *-- "1" n4
  n2 *-- "0..1" n5
  n0 *-- "0..1" n6
  n0 *-- "1" n7
  n0 *-- "0..1" n8
  n0 *-- "0..1" n9
  n0 *-- "1" n10
  n0 *-- "0..1" n11
  n0 *-- "0..1" n12
  n0 *-- "0..1" n13
  n0 *-- "1..*" n14
  n0 *-- "0..1" n15
```

### General description

A card that shows a video's latest picture with its name, status and quick actions.

#### Use cases

- Showing cameras or recordings in a dashboard grid.
- Listing videos in a library.
- Monitoring which live feeds are online.

#### When not to use it

- To compare many videos by data, use a table.
- To watch one video in detail, use a full player view.

#### Best practices

- Show a thumbnail first so people recognise the video.
- Mark the status with text as well as colour.
- Show when the image was taken.
- Make the whole card clickable to open the video.
- Show a clear placeholder when no image is available.

### When to use

- Video grids on dashboards and video lists.

### How to use

- A linked card with `.orca-video-card`: `.orca-ratio--16x9` snapshot (or a removed frame when offline), a badge in `.orca-video-card__flag`, body with title link and status light, footer with pin and more actions.
- Show the snapshot time and label a stale image.

#### Example: Video cards

```django
<ul class="orca-card-grid">
  <li>
    <article class="orca-card orca-card--link orca-video-card">
      <div class="orca-ratio orca-ratio--16x9">
        <img src="{% static "orca/img/sample-street.svg" %}" alt="">
        <span class="orca-frame__caption">
          <span>Snapshot</span>
          <time datetime="2026-11-06T09:14">09:14</time>
        </span>
      </div>
      <div class="orca-card__body">
        <h3 class="orca-card-title">
          <a class="orca-card__link" href="#">Entrance A</a>
        </h3>
        <span class="orca-status orca-small"><span class="orca-dot orca-dot--positive"></span>Online · North building</span>
      </div>
      <div class="orca-card__footer">
        <span class="orca-small orca-muted orca-num">1,204 today</span>
        <span class="orca-card__footer-end">
          <button class="orca-icon-button orca-icon-button--sm orca-pin" type="button" aria-pressed="true" aria-label="Unpin Entrance A" data-orca-toggle data-orca-label-on="Unpin Entrance A" data-orca-label-off="Pin Entrance A">
            {% icon "pin" %}
          </button>
        </span>
      </div>
    </article>
  </li>
  <li>
    <article class="orca-card orca-card--link orca-video-card">
      <div class="orca-ratio orca-ratio--16x9 orca-frame--removed">No image since 08:14</div>
      <span class="orca-badge orca-badge--negative orca-video-card__flag">Offline</span>
      <div class="orca-card__body">
        <h3 class="orca-card-title">
          <a class="orca-card__link" href="#">Loading dock</a>
        </h3>
        <span class="orca-status orca-small"><span class="orca-dot orca-dot--negative"></span>Offline since 08:14</span>
      </div>
      <div class="orca-card__footer">
        <span class="orca-small orca-muted">Last count 08:14</span>
        <span class="orca-card__footer-end">
          <button class="orca-icon-button orca-icon-button--sm" type="button" aria-label="More actions for Loading dock">
            {% icon "more" %}
          </button>
        </span>
      </div>
    </article>
  </li>
  <li>
    <article class="orca-card orca-card--link orca-video-card">
      <div class="orca-ratio orca-ratio--16x9">
        <img src="{% static "orca/img/sample-floor.svg" %}" alt="">
      </div>
      <div class="orca-card__body">
        <h3 class="orca-card-title">
          <a class="orca-card__link" href="#">Gate 1</a>
        </h3>
        <span class="orca-status orca-small"><span class="orca-dot orca-dot--positive"></span>Online · Warehouse</span>
      </div>
    </article>
  </li>
</ul>
```

**Classes:** `.orca-video-card`, `.orca-video-card__flag`

**Tokens:** `--orca-hairline`, `--orca-border-weak`, `--orca-space-8`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Miller's law: chunk information so working memory is not overloaded; Von Restorff effect: the one thing that differs is noticed; use emphasis sparingly; Practical UI C03: Communicate meaning beyond colour

**ORCA guide items covered:** Video card

---

## Page heading

`id: page-heading` · level: simple components · source: ORCA

The page title, a one-sentence subtitle and an optional line of facts and status badges.

Built from: `page-title`, `page-subtitle`, `small-text`, `badge`, `icon`

Composition: The page title, a one-sentence subtitle and an optional line of facts and status badges. Page heading is a simple component composed of 5 primitives: Page title, Page subtitle, Small text, Badge and Icon. Small text, Badge and Icon are optional (0..1); every other part is there exactly once (1). It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Page heading"] {
    <<simple component>>
  }
  class n1["Page title"] {
    <<primitive>>
  }
  class n2["Page subtitle"] {
    <<primitive>>
  }
  class n3["Small text"] {
    <<primitive>>
  }
  class n4["Badge"] {
    <<primitive>>
  }
  class n5["Icon"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
  n0 *-- "0..1" n3
  n0 *-- "0..1" n4
  n0 *-- "0..1" n5
```

### General description

The block at the top of a page that gives its title, often with a short description and status details. It tells people where they are and what the page is for.

#### Use cases

- Top of an application page or settings page.
- Top of a documentation page.
- Record pages that show a status next to the title.

#### When not to use it

- Long introductions; put those in the page body.
- Repeating the site name as the title; name the page itself.

#### Best practices

- Use exactly one main heading per page.
- Keep the title short and specific.
- Add one sentence of subtitle at most.
- Show status with a word as well as a colour.
- Place it in the same spot on every page.

### When to use

- Inside the page head of application pages and documentation pages.

### How to use

- `<div class="orca-page-head__text">` with `h1.orca-page-title`, `p.orca-page-subtitle` and `p.orca-page-head__meta` (facts in small text, status as badges with a word).

### Accessibility

- The title is the page's only `<h1>`.

#### Example: Page heading

```django
<div class="orca-page-head__text">
  <h1 class="orca-page-title">Videos</h1>
  <p class="orca-page-subtitle">Every video from North building.</p>
  <p class="orca-page-head__meta">
    <span class="orca-badge orca-badge--subtle orca-badge--positive">
      {% icon "success" %}
      Published
    </span>
    <span class="orca-small">Updated 2 minutes ago</span>
  </p>
</div>
```

#### Example: Title and subtitle

```django
<div class="orca-page-head__text">
  <h1 class="orca-page-title">Albums</h1>
  <p class="orca-page-subtitle">Group videos and images by event.</p>
</div>
```

**Classes:** `.orca-page-head__text`, `.orca-page-head__meta`

**Tokens:** `--orca-space-4`, `--orca-space-16`, `--orca-type-detail`, `--orca-text-muted`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Jakob's law: work the way products people already know work; Practical UI W04: Lead with the information people seek; Practical UI L03: Establish an order of importance

**Related:** `page-head`, `docs-page-header`

---

## Section heading

`id: section-heading` · level: simple components · source: ORCA

A section title with an optional short introduction.

Built from: `section-title`, `paragraph`

Composition: A section title with an optional short introduction. Section heading is a simple component composed of 2 primitives: Section title and Paragraph. It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Section heading"] {
    <<simple component>>
  }
  class n1["Section title"] {
    <<primitive>>
  }
  class n2["Paragraph"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
```

### General description

A title that introduces a section of a page, sometimes with a short intro. It helps people scan and decide whether to read the section.

#### Use cases

- Dividing a long form into groups.
- Settings pages with several topics.
- Documentation and articles with several parts.

#### When not to use it

- Labelling a single control; use a form label instead.
- Styling plain text bigger; use headings only to introduce real sections.

#### Best practices

- Keep heading levels in order without skipping.
- Make the title say what the section is about.
- Keep any intro to one or two sentences.
- Use the same style for every section on a page.

### When to use

- Form sections, settings groups, documentation sections.

### How to use

- `<h2 class="orca-section-title">` then `<p class="orca-p">` of one or two sentences.
- Keep heading levels in order.

#### Example: Section heading

```django
<h2 class="orca-section-title">Thumbnails</h2>
<p class="orca-p orca-muted">How often thumbnails are taken and how long videos are kept.</p>
```

**Classes:** `.orca-section-title`

**Tokens:** `--orca-type-h3`, `--orca-text`

**Principles applied:** Practical UI W05: Order explanations as an inverted pyramid; Practical UI L01: Group related information

**Related:** `form-section`

---

## Feature item

`id: feature-item` · level: simple components · source: ORCA

One feature: an icon, a short title and one sentence.

Built from: `icon`

Composition: One feature: an icon, a short title and one sentence. Feature item is a simple component composed of 1 primitive: Icon. It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Feature item"] {
    <<simple component>>
  }
  class n1["Icon"] {
    <<primitive>>
  }
  n0 *-- "1" n1
```

### General description

A small block that presents one feature with an icon, a short title and a sentence. Several together give a quick overview of what something offers.

#### Use cases

- Feature lists on a product or marketing page.
- Showing first steps on an empty dashboard.
- Summarising benefits on a landing page.

#### When not to use it

- Content that needs long explanation; write a full section or article.
- Steps that must be done in order; use a numbered list.

#### Best practices

- Write the title as a benefit in a few words.
- Keep the description to one sentence.
- Use icons that fit the meaning, and treat them as decoration.
- Use the same layout for every item in a group.

### When to use

- Feature grids on marketing pages; 'What you can do' lists on empty dashboards.

### How to use

- `<li class="orca-feature">{% icon "statistics" size="l" %}<h3 class="orca-feature__title">…</h3><p class="orca-feature__text">…</p></li>`.
- Title: the benefit, in two to four words.

### Accessibility

- The icon is decorative; the title carries the meaning.

#### Example: Feature item

```django
<ul style="list-style: none; margin: 0; padding: 0; max-width: 18rem">
  <li class="orca-feature">
    {% icon "notifications" size="l" %}
    <h3 class="orca-feature__title">Upload alerts</h3>
    <p class="orca-feature__text">Get an email when a video fails to process.</p>
  </li>
</ul>
```

**Classes:** `.orca-feature`, `.orca-feature__title`, `.orca-feature__text`

**Tokens:** `--orca-space-8`, `--orca-brand`, `--orca-type-title`, `--orca-text-muted`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Miller's law: chunk information so working memory is not overloaded; Practical UI W01: Make every word useful

**Related:** `feature-grid`

---

## Captioned media

`id: captioned-media` · level: simple components · source: ORCA

An image or video in a fixed-ratio frame, with a caption or flag on a solid bar.

Built from: `media-frame`, `snapshot-image`

Composition: An image or video in a fixed-ratio frame, with a caption or flag on a solid bar. Captioned media is a simple component composed of 2 primitives: Aspect-ratio frame and Snapshot image. It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Captioned media"] {
    <<simple component>>
  }
  class n1["Aspect-ratio frame"] {
    <<primitive>>
  }
  class n2["Snapshot image"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
```

### General description

An image or video shown in a fixed frame, with a caption explaining it. The fixed shape stops the page from jumping while the media loads.

#### Use cases

- Photos in articles and posts.
- Gallery images with a source and time.
- Screenshots that need an explanation.

#### When not to use it

- Purely decorative pictures; skip the caption.
- Long explanations; put them in the body text next to the image.

#### Best practices

- Reserve the frame size before the media loads.
- Write alt text that says what matters in the image.
- Keep captions short and place them consistently.
- Make caption text readable on any image.
- Add source and date when they help.

### When to use

- Photo posts, gallery stages, story images, editors that draw over an image.

### How to use

- `<figure class="orca-ratio orca-ratio--16x9"><img …><figcaption class="orca-frame__caption">…</figcaption></figure>`.
- Without a caption, use the frame alone: `<div class="orca-ratio orca-ratio--4x3"><img …></div>`.

### Accessibility

- Alt text says what matters in the image; the caption shows source and time to everyone.

#### Example: Captioned image

```django
<figure class="orca-ratio orca-ratio--16x9" style="max-width: 20rem; margin: 0">
  <img src="{% static "orca/img/sample-street.svg" %}" alt="City street at night">
  <figcaption class="orca-frame__caption">
    <span>Harbour timelapse</span>
    <time datetime="2026-11-06T08:14:03">08:14:03</time>
  </figcaption>
</figure>
```

**Classes:** `.orca-ratio`, `.orca-frame__caption`

**Tokens:** `--orca-bg-alt`, `--orca-space-8`, `--orca-space-4`, `--orca-type-detail`

**APIs:** `--orca-ratio` — Sets the plot's aspect ratio as width / height; the CSS default applies when unset.

**Principles applied:** Doherty threshold: respond within 400 ms; show progress for anything slower; Practical UI T12: Make text over photos readable

**Related:** `photo-post`, `image-gallery`, `story-feature`

---

## Thumbnail strip

`id: thumbnail-strip` · level: simple components · source: ORCA

A row of thumbnail buttons that pick the image shown and mark the current one.

Built from: `image`

Composition: A row of thumbnail buttons that pick the image shown and mark the current one. Thumbnail strip is a simple component composed of 1 primitive: Image. Image comes one or more times (1..*). It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Thumbnail strip"] {
    <<simple component>>
  }
  class n1["Image"] {
    <<primitive>>
  }
  n0 *-- "1..*" n1
```

### General description

A row of small preview images that people click to choose which large image to see. It shows what is available at a glance.

#### Use cases

- Product or photo galleries.
- Choosing a frame or version of a video.
- Media pickers with a limited number of items.

#### When not to use it

- Very large sets of images; use a grid with paging or search.
- Images that look the same at a small size; use text labels.

#### Best practices

- Mark the current thumbnail with more than a colour change.
- Give each thumbnail a name for screen readers.
- Keep thumbnails the same size and shape.
- Let people use arrow keys and tabbing to move through them.

### When to use

- Image galleries and media pickers with up to about twenty items.

### How to use

- `<ul class="orca-gallery__thumbs"><li><button class="orca-gallery__thumb" type="button" aria-current="true" aria-label="Image 1, 08:14"><img src=… alt=""></button></li>…</ul>`.

### Accessibility

- Each button is named after its image; `aria-current` marks the one shown.

#### Example: Thumbnails

```django
<ul class="orca-gallery__thumbs">
  <li>
    <button class="orca-gallery__thumb" type="button" aria-current="true" aria-label="Image 1, street">
      <img class="orca-img orca-img--cover" src="{% static "orca/img/sample-street.svg" %}" alt="">
    </button>
  </li>
  <li>
    <button class="orca-gallery__thumb" type="button" aria-label="Image 2, floor plan">
      <img class="orca-img orca-img--cover" src="{% static "orca/img/sample-floor.svg" %}" alt="">
    </button>
  </li>
</ul>
```

**Classes:** `.orca-gallery__thumbs`, `.orca-gallery__thumb`

**Tokens:** `--orca-space-8`, `--orca-border-width`, `--orca-bg-alt`, `--orca-text`

**Principles applied:** Miller's law: chunk information so working memory is not overloaded; Practical UI C03: Communicate meaning beyond colour

**Related:** `image-gallery`

---

## Video player

`id: video-player` · level: simple components · source: ORCA

A native video with a live or recording flag and the current time.

Built from: `video-frame`, `recording-frame`, `time-label`, `aspect-ratio`, `status-dot`

Composition: A native video with a live or recording flag and the current time. Video player is a simple component composed of 5 primitives: Video frame, Recording frame, Time label, Aspect-ratio utilities and Status dot. Recording frame, Time label and Status dot are optional (0..1); every other part is there exactly once (1). It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Video player"] {
    <<simple component>>
  }
  class n1["Video frame"] {
    <<primitive>>
  }
  class n2["Recording frame"] {
    <<primitive>>
  }
  class n3["Time label"] {
    <<primitive>>
  }
  class n4["Aspect-ratio utilities"] {
    <<primitive>>
  }
  class n5["Status dot"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "0..1" n2
  n0 *-- "0..1" n3
  n0 *-- "1" n4
  n0 *-- "0..1" n5
```

### General description

A player that shows a video with play, pause, volume and a progress bar. It can also flag a live or recorded feed.

#### Use cases

- Tutorials and product demos.
- Live streams.
- Recordings people review, such as meetings or camera footage.

#### When not to use it

- Very short, silent loops; use an animated image or short silent video.
- Content that is mostly text; write it out instead.

#### Best practices

- Show controls and keep them keyboard accessible.
- Never start playing with sound automatically.
- Provide captions for speech.
- Show a poster image and load the video only when needed.
- Say clearly when a stream is live.

### When to use

- Recorded clips, live streams, tutorials.

### How to use

- `<div class="orca-ratio orca-ratio--16x9"><video class="orca-video" controls preload="metadata" poster=…></video></div>`.
- Live or recording: add `.orca-frame--recording` and `<span class="orca-frame__flag">` with a pulsing dot and the word.
- Never autoplay with sound.

### Accessibility

- Add captions for speech; name the video with `aria-label` when no visible title is nearby.

#### Example: Live video

```django
<div class="orca-ratio orca-ratio--16x9 orca-frame--recording" style="max-width: 20rem">
  <video class="orca-video" controls preload="none" poster="{% static "orca/img/sample-street.svg" %}" aria-label="Harbour, live"></video>
  <span class="orca-frame__flag"><span class="orca-dot orca-dot--sm orca-dot--pulse"></span>Live · <time class="orca-time" datetime="2026-11-06T08:14">08:14</time></span>
</div>
```

#### Example: Recorded clip

```django
<div class="orca-ratio orca-ratio--16x9" style="max-width: 20rem">
  <video class="orca-video" controls preload="none" poster="{% static "orca/img/sample-street.svg" %}" aria-label="Entrance A, 08:10 to 08:20"></video>
</div>
```

**Classes:** `.orca-video`, `.orca-frame--recording`, `.orca-frame__flag`

**Tokens:** `--orca-border-width`, `--orca-negative`, `--orca-space-8`, `--orca-space-4`, `--orca-space-2`, `--orca-type-label`

**Principles applied:** Jakob's law: work the way products people already know work; Postel's law: accept varied input, output reliable and accessible UI; Von Restorff effect: the one thing that differs is noticed; use emphasis sparingly; Practical UI C03: Communicate meaning beyond colour

**Related:** `recording-player`, `live-stream-panel`

---

## Call to action

`id: call-to-action` · level: simple components · source: ORCA

The one or two actions a section asks for: a primary button and an optional quieter one.

Built from: `button`

Composition: The one or two actions a section asks for: a primary button and an optional quieter one. Call to action is a simple component composed of 1 primitive: Button. Button comes one or more times (1..*). It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Call to action"] {
    <<simple component>>
  }
  class n1["Button"] {
    <<primitive>>
  }
  n0 *-- "1..*" n1
```

### General description

The button or link that asks people to take the next step, such as signing up. A section usually has one main action and sometimes a quieter second choice.

#### Use cases

- Hero sections and page headers.
- Empty pages that need a first step.
- Emails with one clear task.

#### When not to use it

- Giving several equal options; pick one main action and make the rest quieter.
- Navigation to other pages; use regular links.

#### Best practices

- Use one main action per section.
- Start the label with a verb that says what happens.
- Make the main action look stronger than the alternative.
- Keep the button large enough to tap easily.

### When to use

- Site headers, heroes, email frames, empty pages.

### When not to use

- Three or more actions: keep one and move the rest to a menu or link.

### How to use

- `<div class="orca-site-header__actions"><a class="orca-button orca-button--ghost" href=…>Sign in</a><a class="orca-button orca-button--brand" href=…>Start free trial</a></div>`.
- In emails, use a table-based link button with the address written below it.

#### Example: Call to action

```django
<div class="orca-site-header__actions">
  <a class="orca-button orca-button--ghost" href="#">Sign in</a>
  <a class="orca-button orca-button--brand" href="#">Start free trial</a>
</div>
```

**Classes:** `.orca-site-header__actions`

**Tokens:** `--orca-space-8`

**Principles applied:** Practical UI B03: One primary action; Practical UI B05: Keep low-priority actions quieter; Hick's law: fewer, clearer choices mean faster decisions

**Related:** `site-header`, `email-frame`, `hero`

---

## Fine print

`id: fine-print` · level: simple components · source: ORCA

Small legal and version text on one line, with policy links.

Built from: `text-link`

Composition: Small legal and version text on one line, with policy links. Fine print is a simple component composed of 1 primitive: Text link. Text link comes one or more times (1..*). It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Fine print"] {
    <<simple component>>
  }
  class n1["Text link"] {
    <<primitive>>
  }
  n0 *-- "1..*" n1
```

### General description

Small text for legal notes, copyright, version numbers and policy links. It has to be available but should not compete with the main content.

#### Use cases

- Page footers.
- Email footers.
- Sign-in and sign-up pages with terms and privacy links.

#### When not to use it

- Important conditions people must know before acting; place them next to the action in normal text.
- Hiding key information in tiny text.

#### Best practices

- Keep it readable with enough contrast and size.
- Keep it on a single line where possible.
- Link to full policies rather than copying them.
- Place it in the same spot on every page.

### When to use

- Footers, email footers, sign-in pages.

### How to use

- `<p class="orca-footer__legal">© 2026 Acme · <a href=…>Privacy</a> · <a href=…>Terms</a> · Version 0.4.0</p>`.

#### Example: Fine print

```django
<p class="orca-footer__legal">© 2026 Acme · <a class="orca-link" href="#">Privacy</a> · <a class="orca-link" href="#">Terms</a> · Version 0.4.0</p>
```

**Classes:** `.orca-footer__legal`

**Principles applied:** Practical UI S02: Remove styles that compete without communicating; Practical UI T13: Keep quieter text legible

**Related:** `footer`, `email-frame`

---

## Live stream panel

`id: live-stream-panel` · level: simple components · source: Tangerine

A live video view with its state, a live flag and live counts beside it.

Built from: `panel`, `recording-frame`, `status-dot`, `stat-label`, `icon-button`, `small-text`, `stat-value`, `aspect-ratio`

Composition: A live video view with its state, a live flag and live counts beside it. Live stream panel is a simple component composed of 8 parts: Panel, Recording frame, Status dot, Stat label, Icon button, Small text, Stat value and Aspect-ratio utilities. Status dot, Stat label, Icon button and Stat value come one or more times (1..*); every other part is there exactly once (1). Panel is itself composed of Panel header. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 10 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Live stream panel"] {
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
  class n6["Recording frame"] {
    <<primitive>>
  }
  class n7["Status dot"] {
    <<primitive>>
  }
  class n8["Stat label"] {
    <<primitive>>
  }
  class n9["Icon button"] {
    <<primitive>>
  }
  class n10["Small text"] {
    <<primitive>>
  }
  class n11["Stat value"] {
    <<primitive>>
  }
  class n12["Aspect-ratio utilities"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n1 *-- "1" n2
  n2 *-- "1" n3
  n2 *-- "0..*" n4
  n2 *-- "0..1" n5
  n0 *-- "1" n6
  n0 *-- "1..*" n7
  n0 *-- "1..*" n8
  n0 *-- "1..*" n9
  n0 *-- "1" n10
  n0 *-- "1..*" n11
  n0 *-- "1" n12
```

### General description

A live stream panel shows live video next to its state and current numbers, so one glance tells the whole story.

#### Use cases

- Monitoring cameras or feeds.
- Watching a live event with live stats.
- Building a monitoring wall.

#### When not to use it

- Do not use it for saved clips; use a recording player.
- Do not autoplay sound; it surprises people.

#### Best practices

- Label the stream as live.
- Show clearly when the stream is offline.
- Keep counts close to the picture.
- Offer pause and full-screen controls.

### When to use

- Video detail pages and monitoring walls.

### How to use

- A panel with a panel header (video name, status light, Pause/Full-screen actions), a 16:9 frame with the stream and a `.orca-frame__flag` ('Live'), and `.orca-live-panel__stats` (stat label/value pairs).
- If the stream drops, replace it with the removed frame and a message; never leave a frozen image unannounced.

#### Example: Live

```django
<section class="orca-panel orca-live-panel" aria-labelledby="ls-t" style="max-width: 32rem">
  <div class="orca-panel-header">
    <div class="orca-panel-header__text">
      <h2 class="orca-panel-title" id="ls-t">Entrance A</h2>
      <span class="orca-status orca-small"><span class="orca-dot orca-dot--positive"></span>Online · 25 fps</span>
    </div>
    <div class="orca-panel-header__actions">
      <button class="orca-icon-button orca-icon-button--dense" type="button" aria-label="Pause stream">
        {% icon "pause" %}
      </button>
      <button class="orca-icon-button orca-icon-button--dense" type="button" aria-label="Full screen">
        {% icon "expand" %}
      </button>
    </div>
  </div>
  <div class="orca-panel__body">
    <div class="orca-ratio orca-ratio--16x9">
      <img src="{% static "orca/img/sample-street.svg" %}" alt="Live view of Entrance A">
      <span class="orca-frame__flag"><span class="orca-dot orca-dot--sm orca-dot--pulse"></span>Live</span>
    </div>
    <div class="orca-live-panel__stats" style="margin-top: var(--orca-space-12)">
      <div>
        <p class="orca-stat-label">In, last hour</p>
        <p class="orca-stat-value">412</p>
      </div>
      <div>
        <p class="orca-stat-label">Out, last hour</p>
        <p class="orca-stat-value">398</p>
      </div>
      <div>
        <p class="orca-stat-label">Inside now</p>
        <p class="orca-stat-value">1,204</p>
      </div>
    </div>
  </div>
</section>
```

**Classes:** `.orca-live-panel`, `.orca-live-panel__stats`

**Tokens:** `--orca-space-8`, `--orca-space-24`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Miller's law: chunk information so working memory is not overloaded; Practical UI C03: Communicate meaning beyond colour; Peak–end rule: people judge an experience by its peak and its end

**ORCA guide items covered:** Live stream panel

---

## Photo post

`id: photo-post` · level: simple components · source: ORCA

A shared photo with its poster, time, actions and caption.

Built from: `person-block`, `media-frame`, `photo-actions-bar`

Composition: A shared photo with its poster, time, actions and caption. Photo post is a simple component composed of 3 parts: Person block, Aspect-ratio frame and Photo-actions bar. Person block is itself composed of Avatar, Icon and Icon button. Photo-actions bar is itself composed of Icon button and Icon. Icon and Icon button are used by more than one part, so each is drawn once, with a composition from each part that owns one. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 4 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Photo post"] {
    <<simple component>>
  }
  class n1["Person block"] {
    <<simple component>>
  }
  class n2["Avatar"] {
    <<primitive>>
  }
  class n3["Icon"] {
    <<primitive>>
  }
  class n4["Icon button"] {
    <<primitive>>
  }
  class n5["Aspect-ratio frame"] {
    <<primitive>>
  }
  class n6["Photo-actions bar"] {
    <<simple component>>
  }
  n0 *-- "1" n1
  n1 *-- "1" n2
  n1 *-- "0..1" n3
  n1 *-- "0..1" n4
  n0 *-- "1" n5
  n0 *-- "1" n6
  n6 *-- "1..*" n4
  n6 *-- "1..*" n3
```

### General description

A photo post is a shared picture with the author, time, actions and caption. It is the building block of feeds and team updates.

#### Use cases

- Sharing snapshots in a team feed.
- Showing community posts.
- Posting progress photos with comments.

#### When not to use it

- Do not use it for a collection of many images; use a gallery.
- Do not use it for official documents; use a file list.

#### Best practices

- Show who posted and when.
- Add alternative text to the photo.
- Keep the caption near the photo.
- Make like and comment buttons easy to tap.

### When to use

- Shared snapshots, community or team feeds.

### How to use

- `<article class="orca-photo-post">` with `.orca-photo-post__head` (person block + relative time), the photo in a 4:3 frame with alt text, `.orca-photo-post__foot` (photo-actions bar + `.orca-photo-post__caption`).

#### Example: Post

```django
<article class="orca-photo-post">
  <div class="orca-photo-post__head">
    <div class="orca-person">
      <span class="orca-avatar orca-avatar--s" aria-hidden="true">GH</span>
      <span class="orca-person__text">
        <span class="orca-person__name">Grace Hopper</span>
        <time class="orca-person__role" datetime="2026-11-06T08:30">2 hours ago</time>
      </span>
    </div>
  </div>
  <div class="orca-ratio orca-ratio--4x3">
    <img src="{% static "orca/img/sample-street.svg" %}" alt="Still from the new warehouse gate video">
  </div>
  <div class="orca-photo-post__foot">
    <div class="orca-photo-actions">
      <button class="orca-icon-button" type="button" aria-pressed="false" aria-label="Like" data-orca-toggle>
        {% icon "star" %}
      </button>
      <span class="orca-photo-actions__count">8</span>
      <button class="orca-icon-button" type="button" aria-label="Comment">
        {% icon "chat" %}
      </button>
      <span class="orca-photo-actions__count">2</span>
    </div>
    <p class="orca-photo-post__caption"><strong>Grace Hopper</strong> Gate 1 video is up. It goes live tomorrow.</p>
  </div>
</article>
```

**Classes:** `.orca-photo-post`, `.orca-photo-post__head`, `.orca-photo-post__foot`, `.orca-photo-post__caption`

**Tokens:** `--orca-bg-panel`, `--orca-space-12`, `--orca-space-16`, `--orca-space-8`, `--orca-space-4`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Jakob's law: work the way products people already know work

**ORCA guide items covered:** Photo post (user info + photo + actions + caption)

---

## Story feature

`id: story-feature` · level: simple components · source: ORCA

A featured article: large image, kicker, headline, lead and meta, side by side on wide screens.

Built from: `card-kicker`, `card-meta`

Composition: A featured article: large image, kicker, headline, lead and meta, side by side on wide screens. Story feature is a simple component composed of 2 primitives: Card kicker and Card meta. It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Story feature"] {
    <<simple component>>
  }
  class n1["Card kicker"] {
    <<primitive>>
  }
  class n2["Card meta"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
```

### General description

A large featured article block with a big image, headline, intro text and details. It highlights the top story on a page.

#### Use cases

- Showing the lead story on a news or blog page.
- Featuring a case study or announcement.
- Highlighting the newest release notes.

#### When not to use it

- For lists of many stories, use smaller teaser blocks.
- Do not feature several stories at once; the highlight is lost.

#### Best practices

- Use one strong image with a helpful description.
- Write a headline that tells the story.
- Keep the intro to a few lines.
- Show the date and reading time.
- Stack image and text on small screens.

### When to use

- The top story of a news, blog or release-notes page.

### How to use

- `<article class="orca-story">` with `.orca-story__media` (4:3 image with alt text) and the text (kicker, `h2.orca-story__title` linked, `.orca-story__lead`, card meta).

#### Example: Story

```django
<article class="orca-story">
  <div class="orca-story__media">
    <img src="{% static "orca/img/sample-street.svg" %}" alt="Shoppers entering the north building">
  </div>
  <div>
    <p class="orca-card-kicker">Case study</p>
    <h2 class="orca-story__title">
      <a href="#">How North building cut queues by a third</a>
    </h2>
    <p class="orca-story__lead">Live counts showed the 13:00 peak; two more tills open at 12:45 now.</p>
    <p class="orca-card-meta">6 November 2026 · 4 min read</p>
  </div>
</article>
```

**Classes:** `.orca-story`, `.orca-story__media`, `.orca-story__title`, `.orca-story__lead`

**Tokens:** `--orca-space-24`, `--orca-bg-alt`, `--orca-space-8`, `--orca-font-sans`, `--orca-space-12`, `--orca-text-muted`

**Principles applied:** Von Restorff effect: the one thing that differs is noticed; use emphasis sparingly; Practical UI W05: Order explanations as an inverted pyramid

**ORCA guide items covered:** Story feature

---

## Factoid

`id: factoid` · level: simple components · source: ORCA

One striking number with a short statement and its source.

Built from: `big-number`

Composition: One striking number with a short statement and its source. Factoid is a simple component composed of 1 simple component: Big number. Big number is itself composed of Tabular number. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 1 distinct primitive.

```mermaid
classDiagram
  direction LR
  class n0["Factoid"] {
    <<simple component>>
  }
  class n1["Big number"] {
    <<simple component>>
  }
  class n2["Tabular number"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n1 *-- "1" n2
```

### General description

A single large number or fact with a short sentence and its source. It makes one result easy to remember.

#### Use cases

- Highlighting a key result in a report or case study.
- Adding a striking statistic to a landing page.
- Summarizing one finding in a story.

#### When not to use it

- For several figures together, use a grid of summary tiles.
- For data that needs context over time, use a chart.

#### Best practices

- Show one number only and make it large.
- Explain in a sentence what the number means.
- Always give the source and date.
- Use a number you can back up.
- Keep text readable against the background.

### When to use

- Reports, case studies and landing pages to highlight one result.

### When not to use

- Several factoids in a row: use a KPI grid or summary tiles.

### How to use

- `<figure class="orca-factoid">` with `.orca-factoid__number`, `<figcaption>` holding `.orca-factoid__text` and `.orca-factoid__source`.

#### Example: Factoid

```django
<figure class="orca-factoid" style="margin: 0">
  <span class="orca-factoid__number orca-num">−34%</span>
  <figcaption>
    <p class="orca-factoid__text">waiting time at the tills after opening two more at peak</p>
    <p class="orca-factoid__source">North building, October 2026</p>
  </figcaption>
</figure>
```

**Classes:** `.orca-factoid`, `.orca-factoid__number`, `.orca-factoid__text`, `.orca-factoid__source`

**Tokens:** `--orca-space-4`, `--orca-space-16`, `--orca-bar`, `--orca-brand`, `--orca-font-sans`, `--orca-type-title`, `--orca-type-detail`, `--orca-text-muted`

**Principles applied:** Von Restorff effect: the one thing that differs is noticed; use emphasis sparingly; Peak–end rule: people judge an experience by its peak and its end; Practical UI W11: Make numbers scannable

**ORCA guide items covered:** Factoid

---
