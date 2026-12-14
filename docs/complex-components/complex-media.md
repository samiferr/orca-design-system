# Media

Players with chapters, live streams, image galleries and carousels.

## Carousel

`id: carousel` · level: complex components · source: ORCA

One slide at a time with previous and next buttons, dots and a count.

Built from: `carousel-dot`, `icon-button`, `media-frame`, `icon`

Composition: One slide at a time with previous and next buttons, dots and a count. Carousel is a complex component composed of 4 primitives: Carousel dot, Icon button, Aspect-ratio frame and Icon. Carousel dot, Icon button, Aspect-ratio frame and Icon come one or more times (1..*). It is complex rather than simple because it needs orca.js (data-orca-carousel and 3 more).

```mermaid
classDiagram
  direction LR
  class n0["Carousel"] {
    <<complex component>>
  }
  class n1["Carousel dot"] {
    <<primitive>>
  }
  class n2["Icon button"] {
    <<primitive>>
  }
  class n3["Aspect-ratio frame"] {
    <<primitive>>
  }
  class n4["Icon"] {
    <<primitive>>
  }
  n0 *-- "1..*" n1
  n0 *-- "1..*" n2
  n0 *-- "1..*" n3
  n0 *-- "1..*" n4
```

### General description

A set of items shown one at a time with controls to move forward and back. It fits several related images into a small space.

#### Use cases

- Photo galleries for a product or event.
- Browsing a short series of related snapshots.
- Showing screenshots in a small area on phones.

#### When not to use it

- Important content people must not miss; show it on the page.
- Long collections; use a grid or list.

#### Best practices

- Show previous and next buttons plus a position count.
- Do not advance slides automatically.
- Give every image its own text description.
- Support swiping on touch and arrow keys on keyboards.

### When to use

- A few related images: snapshots of an event, product photos.

### When not to use

- Important content people must not miss: list it.
- Auto-advancing slides.

### How to use

- `<section class="orca-carousel" data-orca-carousel aria-roledescription="carousel" aria-label=…>` with a `.orca-carousel__track` list of slides and `.orca-carousel__controls` (prev and next icon buttons with `data-orca-prev`/`data-orca-next`, dots with `data-orca-slide="i"`, `.orca-carousel__count`).
- Each slide's image has its own alt text; hidden slides get `aria-hidden` from orca.js.

#### Example: Event snapshots

```django
<section class="orca-carousel" data-orca-carousel aria-roledescription="carousel" aria-label="Event snapshots" style="max-width: 24rem">
  <ul class="orca-carousel__track">
    <li>
      <div class="orca-ratio orca-ratio--16x9">
        <img src="{% static "orca/img/sample-street.svg" %}" alt="08:14, two people at the door">
      </div>
    </li>
    <li>
      <div class="orca-ratio orca-ratio--16x9">
        <img src="{% static "orca/img/sample-floor.svg" %}" alt="Floor plan with the door highlighted">
      </div>
    </li>
    <li>
      <div class="orca-ratio orca-ratio--16x9">
        <img src="{% static "orca/img/sample-street.svg" %}" alt="08:15, the door is clear">
      </div>
    </li>
  </ul>
  <div class="orca-carousel__controls">
    <button class="orca-icon-button" type="button" aria-label="Previous image" data-orca-prev>
      {% icon "chevron-left" %}
    </button>
    <div class="orca-carousel__dots">
      <button class="orca-carousel-dot" type="button" aria-label="Image 1" data-orca-slide="0"></button>
      <button class="orca-carousel-dot" type="button" aria-label="Image 2" data-orca-slide="1"></button>
      <button class="orca-carousel-dot" type="button" aria-label="Image 3" data-orca-slide="2"></button>
    </div>
    <button class="orca-icon-button" type="button" aria-label="Next image" data-orca-next>
      {% icon "chevron-right" %}
    </button>
    <span class="orca-carousel__count" aria-live="polite">1 of 3</span>
  </div>
</section>
```

**Classes:** `.orca-carousel`, `.orca-carousel__track`, `.orca-carousel__controls`, `.orca-carousel__dots`, `.orca-carousel__count`

**Tokens:** `--orca-space-8`, `--orca-type-detail`, `--orca-text-muted`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Practical UI S06: Make essential content visible or discoverable; Jakob's law: work the way products people already know work

**ORCA guide items covered:** Carousel

---

## Recording player

`id: recording-player` · level: complex components · source: Tangerine

A recorded clip with the native player, a timeline of event marks and an event list that jumps to each moment.

Built from: `video-player`

Composition: A recorded clip with the native player, a timeline of event marks and an event list that jumps to each moment. Recording player is a complex component composed of 1 simple component: Video player. Video player is itself composed of Video frame, Recording frame, Time label, Aspect-ratio utilities and Status dot. It is complex rather than simple because it needs orca.js (data-orca-seek). Altogether it comes down to 5 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Recording player"] {
    <<complex component>>
  }
  class n1["Video player"] {
    <<simple component>>
  }
  class n2["Video frame"] {
    <<primitive>>
  }
  class n3["Recording frame"] {
    <<primitive>>
  }
  class n4["Time label"] {
    <<primitive>>
  }
  class n5["Aspect-ratio utilities"] {
    <<primitive>>
  }
  class n6["Status dot"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n1 *-- "1" n2
  n1 *-- "0..1" n3
  n1 *-- "0..1" n4
  n1 *-- "1" n5
  n1 *-- "0..1" n6
```

### General description

A recording player plays a saved video and shows marks on a timeline for important moments. A list of events lets people jump straight to each one.

#### Use cases

- Reviewing footage after an alert.
- Checking incidents in recorded clips.
- Finding key moments in a long recording.

#### When not to use it

- Do not use it for live video; use a live view.
- Do not use it for short decorative clips; use a plain video element.

#### Best practices

- Use the browser's own video controls.
- Label timeline marks with time and event.
- Add captions when the clip has speech.
- Show a loading message while it prepares.

### When to use

- Alert details, incident reviews, recorded runs.

### How to use

- `<div class="orca-player">` with a video frame (`<video id=… controls preload="metadata">`), `.orca-player__timeline` of `.orca-player__mark` buttons (`style="--orca-at: 25%"`, `data-orca-seek="seconds"`, `aria-controls`), and `.orca-player__events` buttons with time and description.
- Show 'Loading…' with `role="status"` until metadata arrives; give the clip a caption track when it has speech.

#### Example: Player

```django
<div class="orca-player" style="max-width: 32rem">
  <div class="orca-ratio orca-ratio--16x9">
    <video class="orca-video" id="rp-v" controls preload="none" poster="{% static "orca/img/sample-street.svg" %}" aria-label="Entrance A, 08:10 to 08:20"></video>
  </div>
  <div class="orca-player__timeline" role="group" aria-label="Events in this clip">
    <button class="orca-player__mark" type="button" style="--orca-at: 25%; --orca-event: var(--orca-caution)" aria-label="08:12:30, over capacity" data-orca-seek="150" aria-controls="rp-v"></button>
    <button class="orca-player__mark" type="button" style="--orca-at: 62%; --orca-event: var(--orca-negative)" aria-label="08:16:12, door blocked" data-orca-seek="372" aria-controls="rp-v"></button>
  </div>
  <ul class="orca-player__events">
    <li>
      <button type="button" data-orca-seek="150" aria-controls="rp-v"><time>08:12:30</time>Over capacity, 1,560 inside</button>
    </li>
    <li>
      <button type="button" data-orca-seek="372" aria-controls="rp-v"><time>08:16:12</time>Door blocked for 40 s</button>
    </li>
  </ul>
</div>
```

**Classes:** `.orca-player`, `.orca-player__timeline`, `.orca-player__mark`, `.orca-player__events`

**Tokens:** `--orca-space-8`, `--orca-bg-alt`, `--orca-hairline`, `--orca-border`, `--orca-bar`, `--orca-accent`, `--orca-space-4`, `--orca-border-weak`, `--orca-text`, `--orca-type-detail`, `--orca-bg-hover`, `--orca-text-muted`

**APIs:** `--orca-at` — Positions a timeline marker across the track as a fraction from 0 to 1.; `--orca-event` — Sets an event's raw chart color; it defaults to the ORCA accent color.

**Principles applied:** Tesler's law: move unavoidable complexity from the user to the system; Fitts's law: big, close, well-spaced targets are faster and safer; Postel's law: accept varied input, output reliable and accessible UI

**ORCA guide items covered:** Recording player

---

## Image gallery

`id: image-gallery` · level: complex components · source: ORCA

A large main image with a row of thumbnails and a count; clicking a thumbnail swaps the image.

Built from: `media-frame`, `thumbnail-strip`, `muted-text`, `small-text`

Composition: A large main image with a row of thumbnails and a count; clicking a thumbnail swaps the image. Image gallery is a complex component composed of 4 parts: Aspect-ratio frame, Thumbnail strip, Muted text and Small text. Thumbnail strip is itself composed of Image. It is complex rather than simple because it needs orca.js (data-orca-gallery and 4 more). Altogether it comes down to 4 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Image gallery"] {
    <<complex component>>
  }
  class n1["Aspect-ratio frame"] {
    <<primitive>>
  }
  class n2["Thumbnail strip"] {
    <<simple component>>
  }
  class n3["Image"] {
    <<primitive>>
  }
  class n4["Muted text"] {
    <<primitive>>
  }
  class n5["Small text"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
  n2 *-- "1..*" n3
  n0 *-- "1" n4
  n0 *-- "1" n5
```

### General description

An image gallery shows one large image with a row of small previews below. Clicking a preview swaps the large image.

#### Use cases

- Showing product photos.
- Comparing before and after pictures.
- Browsing several snapshots of one event.

#### When not to use it

- Avoid it for a single image; just show the image.
- Avoid it for hundreds of images; use a paged grid.

#### Best practices

- Give every image useful alternative text.
- Show which image is selected and how many exist.
- Make previews big enough to tap.
- Load previews at small sizes.

### When to use

- Several snapshots of one event; product photos; before/after views.

### How to use

- `<div class="orca-gallery" data-orca-gallery>` with a frame holding `<img data-orca-gallery-stage>`, a count (`data-orca-gallery-count`, polite), and `<ul class="orca-gallery__thumbs">` of `<button class="orca-gallery__thumb" data-orca-gallery-src=… data-orca-gallery-alt=…>`.
- The current thumb has `aria-current="true"`; each thumb's button is named after its image.

#### Example: Gallery

```django
<div class="orca-gallery" data-orca-gallery style="max-width: 28rem">
  <div class="orca-ratio orca-ratio--4x3">
    <img src="{% static "orca/img/sample-street.svg" %}" alt="08:14, two people at the door" data-orca-gallery-stage>
  </div>
  <p class="orca-small orca-muted" data-orca-gallery-count aria-live="polite">1 of 2</p>
  <ul class="orca-gallery__thumbs">
    <li>
      <button class="orca-gallery__thumb" type="button" aria-current="true" aria-label="Image 1, 08:14" data-orca-gallery-src="{% static "orca/img/sample-street.svg" %}" data-orca-gallery-alt="08:14, two people at the door">
        <img class="orca-img orca-img--cover" src="{% static "orca/img/sample-street.svg" %}" alt="">
      </button>
    </li>
    <li>
      <button class="orca-gallery__thumb" type="button" aria-label="Image 2, floor plan" data-orca-gallery-src="{% static "orca/img/sample-floor.svg" %}" data-orca-gallery-alt="Floor plan with the door marked">
        <img class="orca-img orca-img--cover" src="{% static "orca/img/sample-floor.svg" %}" alt="">
      </button>
    </li>
  </ul>
</div>
```

**Classes:** `.orca-gallery`, `.orca-gallery__thumbs`, `.orca-gallery__thumb`

**Tokens:** `--orca-space-8`, `--orca-border-width`, `--orca-bg-alt`, `--orca-text`

**Principles applied:** Practical UI S06: Make essential content visible or discoverable; Fitts's law: big, close, well-spaced targets are faster and safer

**ORCA guide items covered:** Image gallery (stage, thumbnails, dots)

---
