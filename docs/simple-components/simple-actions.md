# Actions and controls

Groups of buttons, menu items, panel headers, the logo link and the pin control.

## Button group

`id: button-group` · level: simple components · source: ORCA

Related buttons joined into one control, or spaced as a set.

Built from: `button`, `icon`

Composition: Related buttons joined into one control, or spaced as a set. Button group is a simple component composed of 2 primitives: Button and Icon. Button comes one or more times (1..*); Icon can appear any number of times, or not at all (0..*). It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Button group"] {
    <<simple component>>
  }
  class n1["Button"] {
    <<primitive>>
  }
  class n2["Icon"] {
    <<primitive>>
  }
  n0 *-- "1..*" n1
  n0 *-- "0..*" n2
```

### General description

A button group is a set of related buttons placed together. Joined buttons act on the same thing, and spaced ones are separate actions.

#### Use cases

- Offering alternatives on one object, such as zoom in and out.
- Grouping related actions like Export and Print.
- Keeping toolbars tidy.

#### When not to use it

- Choosing one mode among several: use a segmented control or toggle buttons.
- Many actions: use a menu.

#### Best practices

- Keep a consistent style in a group.
- Label the group for screen readers.
- Keep destructive actions apart.
- Keep a group to a few buttons.

### When to use

- Joined: alternatives on one object (Zoom in, Zoom out, Reset).
- Spaced: a set of independent actions (Export, Print).

### When not to use

- Choosing a mode: use a segmented control or toggle buttons with aria-pressed.

### How to use

- `<div class="orca-button-group" role="group" aria-label=…>` of `.orca-button`; `--spaced` for 8px gaps.
- Keep the same variant within a joined group; never join a destructive button.

#### Example: Joined and spaced

```django
<div class="orca-row orca-row--16">
  <div class="orca-button-group" role="group" aria-label="Zoom">
    <button class="orca-button orca-button--dense" type="button" aria-label="Zoom out">
      {% icon "minus" %}
    </button>
    <button class="orca-button orca-button--dense" type="button">100%</button>
    <button class="orca-button orca-button--dense" type="button" aria-label="Zoom in">
      {% icon "plus" %}
    </button>
  </div>
  <div class="orca-button-group orca-button-group--spaced" role="group" aria-label="Report">
    <button class="orca-button" type="button">Export CSV</button>
    <button class="orca-button" type="button">Schedule</button>
  </div>
</div>
```

**Classes:** `.orca-button-group`, `.orca-button-group--spaced`

**Tokens:** `--orca-border-width`, `--orca-space-8`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Practical UI L01: Group related information; Fitts's law: big, close, well-spaced targets are faster and safer

**ORCA guide items covered:** Button group

---

## Dropdown item

`id: dropdown-item` · level: simple components · source: Tangerine

One action in a menu: icon, label, optional description or shortcut; danger and disabled variants.

Built from: `icon`, `kbd`

Composition: One action in a menu: icon, label, optional description or shortcut; danger and disabled variants. Dropdown item is a simple component composed of 2 primitives: Icon and Keyboard key. Keyboard key is optional (0..1); every other part is there exactly once (1). It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Dropdown item"] {
    <<simple component>>
  }
  class n1["Icon"] {
    <<primitive>>
  }
  class n2["Keyboard key"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "0..1" n2
```

### General description

A dropdown item is one action in a menu, shown as a row with a label and often an icon, description or shortcut.

#### Use cases

- Listing actions in a menu.
- Showing a shortcut next to an action.
- Explaining why an action is unavailable.

#### When not to use it

- Navigation between main sections: use navigation links.
- Setting options: use a checkbox or radio menu item.

#### Best practices

- Start labels with a verb.
- Use icons the same way on every row.
- Mark destructive items clearly.
- Say why an item is disabled.

### When to use

- Every row of a dropdown menu.

### How to use

- `<li role="none"><button class="orca-menu__item" role="menuitem" type="button">` or an `<a>` for navigation.
- Description: wrap text in `.orca-menu__text` with `.orca-menu__desc`. Shortcut: a `.orca-kbd` at the end.
- `--danger` for destructive items (confirm them); `aria-disabled="true"` with the reason in the description.

#### Example: Items

```django
<ul class="orca-popover" role="menu" style="position: static; display: block" aria-label="Example items">
  <li role="none">
    <button class="orca-menu__item" role="menuitem" type="button">
      {% icon "copy" %}
      Copy link
      <kbd class="orca-kbd">Ctrl C</kbd>
    </button>
  </li>
  <li role="none">
    <button class="orca-menu__item" role="menuitem" type="button">
      {% icon "upload" %}
      <span class="orca-menu__text">Export<span class="orca-menu__desc">CSV with one row per hour</span></span>
    </button>
  </li>
  <li role="none">
    <button class="orca-menu__item" role="menuitem" type="button" aria-disabled="true">
      {% icon "archive" %}
      <span class="orca-menu__text">Archive<span class="orca-menu__desc">Stop the run first</span></span>
    </button>
  </li>
  <li role="none">
    <button class="orca-menu__item orca-menu__item--danger" role="menuitem" type="button">
      {% icon "delete" %}
      Delete
    </button>
  </li>
</ul>
```

**Classes:** `.orca-menu__item`, `.orca-menu__item--danger`, `.orca-menu__text`, `.orca-menu__desc`

**Tokens:** `--orca-space-8`, `--orca-control-md`, `--orca-space-4`, `--orca-space-16`, `--orca-text`, `--orca-type-body`, `--orca-bg-hover`, `--orca-focus-width`, `--orca-focus`, `--orca-opacity-disabled`, `--orca-control-lg`, `--orca-negative`, `--orca-type-detail`, `--orca-text-muted`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Miller's law: chunk information so working memory is not overloaded; Practical UI W04: Lead with the information people seek; Practical UI B07: Explain necessary disabled states

**ORCA guide items covered:** Dropdown item

---

## Panel header

`id: panel-header` · level: simple components · source: Tangerine

A panel's top: title, short description and actions.

Built from: `panel-title`, `button`, `icon`

Composition: A panel's top: title, short description and actions. Panel header is a simple component composed of 3 primitives: Panel title, Button and Icon. Icon is optional (0..1); Button can appear any number of times, or not at all (0..*); every other part is there exactly once (1). It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Panel header"] {
    <<simple component>>
  }
  class n1["Panel title"] {
    <<primitive>>
  }
  class n2["Button"] {
    <<primitive>>
  }
  class n3["Icon"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "0..*" n2
  n0 *-- "0..1" n3
```

### General description

The top row of a panel or card with its title, a short description and actions. It says what the panel shows and what can be done with it.

#### Use cases

- Dashboard panels and cards.
- Table and chart frames.
- Settings sections in a panel.

#### When not to use it

- Page titles; use a page heading.
- Panels with no title or actions; skip the header.

#### Best practices

- Keep the title short and about one topic.
- Place actions next to the title.
- Limit actions to the most useful few.
- Let actions wrap on narrow screens.

### When to use

- Every panel, table card and chart frame.

### How to use

- `<div class="orca-panel-header">` with `.orca-panel-header__text` (`h2.orca-panel-title` + `.orca-panel-header__desc`) and `.orca-panel-header__actions` (ghost or dense buttons).
- Actions wrap under the title on narrow panels.

#### Example: Panel header

```django
<div class="orca-panel-header" style="max-width: 36rem">
  <div class="orca-panel-header__text">
    <h2 class="orca-panel-title">People inside</h2>
    <p class="orca-panel-header__desc">All entrances, updated every minute</p>
  </div>
  <div class="orca-panel-header__actions">
    <button class="orca-button orca-button--ghost orca-button--dense" type="button">
      {% icon "restart" %}
      Refresh
    </button>
    <a class="orca-button orca-button--dense" href="#">Open report</a>
  </div>
</div>
```

#### Example: Title only

```django
<div class="orca-panel-header" style="max-width: 36rem">
  <div class="orca-panel-header__text">
    <h2 class="orca-panel-title">Notes</h2>
  </div>
</div>
```

**Classes:** `.orca-panel-header`, `.orca-panel-header__text`, `.orca-panel-header__desc`, `.orca-panel-header__actions`

**Tokens:** `--orca-space-8`, `--orca-space-16`, `--orca-space-2`, `--orca-type-detail`, `--orca-text-muted`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Practical UI L14: Reduce travel between related actions; Miller's law: chunk information so working memory is not overloaded

**ORCA guide items covered:** Panel header

---

## Pin control

`id: pin-control` · level: simple components · source: Tangerine

A pin toggle that shows 'Pinned' in words and announces changes.

Built from: `pin-button`, `icon`, `icon-button`

Composition: A pin toggle that shows 'Pinned' in words and announces changes. Pin control is a simple component composed of 3 primitives: Pin button, Icon and Icon button. It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Pin control"] {
    <<simple component>>
  }
  class n1["Pin button"] {
    <<primitive>>
  }
  class n2["Icon"] {
    <<primitive>>
  }
  class n3["Icon button"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
  n0 *-- "1" n3
```

### General description

A toggle that pins an item so it stays easy to find, for instance at the top of a list or on a dashboard. It shows whether the item is pinned.

#### Use cases

- Pinning favourites to a dashboard.
- Keeping important items at the top of a list.
- Saving shortcuts to frequently used pages.

#### When not to use it

- Marking something as done; use a checkbox.
- Saving to a personal collection; use a bookmark or favourite action.

#### Best practices

- Show the state in words as well as the icon.
- Announce the change to screen readers.
- Save at once and undo if saving fails.
- Name the item being pinned in the label.

### When to use

- Detail pages and cards of items that can be pinned to a dashboard or list top.

### How to use

- `<span class="orca-pin-control">` with a pin button (`id`, `aria-pressed`, `data-orca-toggle`, `data-orca-state-on="Pinned"`, `data-orca-state-off="Not pinned"`) and `<span class="orca-pin-control__state" data-orca-state-for="button-id">`.
- Save on the server (htmx `hx-post`); revert and show an alert if it fails.

#### Example: Pin control

```django
<span class="orca-pin-control">
  <button class="orca-icon-button orca-pin" id="pc-pin" type="button" aria-pressed="true" aria-label="Pin Entrance A to the dashboard" data-orca-toggle data-orca-state-on="Pinned" data-orca-state-off="Not pinned">
    {% icon "pin" %}
  </button>
  <span class="orca-pin-control__state" data-orca-state-for="pc-pin">Pinned</span>
</span>
```

**Classes:** `.orca-pin-control`, `.orca-pin-control__state`

**Tokens:** `--orca-space-4`, `--orca-type-detail`, `--orca-text-muted`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Doherty threshold: respond within 400 ms; show progress for anything slower; Practical UI C03: Communicate meaning beyond colour

**ORCA guide items covered:** Pin control

---

## Logo link

`id: logo-link` · level: simple components · source: ORCA

The product logo as a link to the home page.

Built from: `logo`

Composition: The product logo as a link to the home page. Logo link is a simple component composed of 1 primitive: Logo. It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Logo link"] {
    <<simple component>>
  }
  class n1["Logo"] {
    <<primitive>>
  }
  n0 *-- "1" n1
```

### General description

A logo that links to the home page. It tells people whose site they are on and gives them a quick way back to the start.

#### Use cases

- Header or top bar of a website or app.
- Footer, so people can return home after reading to the end.
- Sign-in pages and emails that carry the brand.

#### When not to use it

- Placing it next to a separate Home link that goes to the same page; keep just one.
- Using the logo as the only way to reach important sections; add real navigation.

#### Best practices

- Put it in the top left, where people look for it.
- Give the link a name that includes the brand name.
- Give the image useful alt text or use the name as text.
- Link to the home page, and skip the link when already on it.

### When to use

- Top bar, site header, footer, sign-in card, error pages and emails.

### When not to use

- A second home link beside it.

### How to use

- `{% orca_logo href="/" %}`: the brand logo (or the name as a wordmark) inside a link named after the product.
- Leave `href` empty where the page is already home, such as sign-in; the logo is then not a link.

### Accessibility

- The link is named after the product, from `settings.ORCA["BRAND"]["name"]`.

#### Example: Logo link

```django
{% orca_logo href="#" %}
```

**Classes:** `.orca-logo`

**Tokens:** `--orca-space-8`, `--orca-text`, `--orca-font-sans`

**APIs:** `{% orca_logo %}` — Renders the configured brand logo or wordmark; href and size control link behavior and large presentation.

**Principles applied:** Jakob's law: work the way products people already know work; Fitts's law: big, close, well-spaced targets are faster and safer

**Related:** `top-bar`, `site-header`, `footer`

---
