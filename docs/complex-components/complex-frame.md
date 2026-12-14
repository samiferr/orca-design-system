# Page frame and navigation

A sidebar that collapses and opens on phones, drawers, tab bars, the account menu and the theme settings.

## Utility navigation

`id: utility-navigation` · level: complex components · source: ORCA

Help, notifications and the user chip at the end of the top bar.

Built from: `icon-button`, `count-badge`, `user-chip`

Composition: Help, notifications and the user chip at the end of the top bar. Utility navigation is a complex component composed of 3 parts: Icon button, Count badge and User chip. Icon button comes one or more times (1..*); every other part is there exactly once (1). User chip is itself composed of Avatar and Dropdown menu. It is complex rather than simple because it needs orca.js (data-orca-menu) and the complex components User chip and Dropdown menu. Altogether it comes down to 7 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Utility navigation"] {
    <<complex component>>
  }
  class n1["Icon button"] {
    <<primitive>>
  }
  class n2["Count badge"] {
    <<primitive>>
  }
  class n3["User chip"] {
    <<complex component>>
  }
  class n4["Avatar"] {
    <<primitive>>
  }
  class n5["Dropdown menu"] {
    <<complex component>>
  }
  class n6["Popover surface"] {
    <<primitive>>
  }
  class n7["Button"] {
    <<primitive>>
  }
  class n8["Dropdown item"] {
    <<simple component>>
  }
  class n9["Icon"] {
    <<primitive>>
  }
  class n10["Keyboard key"] {
    <<primitive>>
  }
  n0 *-- "1..*" n1
  n0 *-- "1" n2
  n0 *-- "1" n3
  n3 *-- "1" n4
  n3 *-- "0..1" n5
  n5 *-- "1" n6
  n5 *-- "1" n7
  n5 *-- "1..*" n8
  n8 *-- "1" n9
  n8 *-- "0..1" n10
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
    <div class="orca-anchor">
      <button class="orca-user-chip" type="button" aria-haspopup="menu" aria-expanded="false" aria-controls="un-menu" data-orca-menu>
        <span class="orca-avatar orca-avatar--s" aria-hidden="true">AL</span>
        <span class="orca-user-chip__text">
          <span class="orca-user-chip__name">Ada Lovelace</span>
          <span class="orca-user-chip__role">Administrator</span>
        </span>
        {% icon "chevron-down" size="xs" %}
      </button>
      <ul class="orca-popover orca-popover--end" role="menu" id="un-menu" hidden>
        <li role="none">
          <a class="orca-menu__item" role="menuitem" href="#">
            {% icon "user" %}
            Profile
          </a>
        </li>
        <li role="separator" class="orca-menu__separator"></li>
        <li role="none">
          <a class="orca-menu__item" role="menuitem" href="#">
            {% icon "log-out" %}
            Sign out
          </a>
        </li>
      </ul>
    </div>
  </li>
</ul>
```

**Classes:** `.orca-utility-nav`

**Tokens:** `--orca-space-4`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Jakob's law: work the way products people already know work; Miller's law: chunk information so working memory is not overloaded

**Related:** `user-chip`

**ORCA guide items covered:** Utility navigation

---

## Tab bar

`id: tab-bar` · level: complex components · source: Tangerine

Tabs that switch between views of one object, in place or by page.

Built from: `count-badge`

Composition: Tabs that switch between views of one object, in place or by page. Tab bar is a complex component composed of 1 primitive: Count badge. Count badge is optional (0..1). It is complex rather than simple because it needs orca.js (data-orca-tabs).

```mermaid
classDiagram
  direction LR
  class n0["Tab bar"] {
    <<complex component>>
  }
  class n1["Count badge"] {
    <<primitive>>
  }
  n0 *-- "0..1" n1
```

### General description

A row of labelled tabs that switches between related views of the same content or object, showing one view at a time.

#### Use cases

- Splitting a detail page into overview, activity and settings.
- Showing different views of the same data in the same space.
- Keeping a long page short by grouping content.

#### When not to use it

- Steps that must happen in order: use a stepper.
- Unrelated pages or sections of a site: use navigation links.

#### Best practices

- Use short, clear labels.
- Always show which tab is selected.
- Support arrow keys to move between tabs.
- Keep the number of tabs small and avoid hiding critical content.

### When to use

- 2 to about 7 views of one thing: Overview, Zones, Recordings.

### When not to use

- Steps of a process: use steps.
- Unrelated destinations: use navigation.

### How to use

- In-page: `<div class="orca-tabs"><div class="orca-tabs__list" role="tablist" data-orca-tabs aria-label=…>` of `<button class="orca-tab" role="tab" aria-selected aria-controls>`; panels `role="tabpanel"` with `hidden`.
- By page (server-rendered): `<nav class="orca-tabs__list">` of `<a class="orca-tab" aria-current="page">` links.
- orca.js adds arrow keys, Home and End. On narrow screens the list scrolls sideways.

#### Example: In-page tabs

```django
<div class="orca-tabs">
  <div class="orca-tabs__list" role="tablist" aria-label="Video" data-orca-tabs>
    <button class="orca-tab" role="tab" type="button" id="tb-1" aria-controls="tp-1" aria-selected="true">Overview</button>
    <button class="orca-tab" role="tab" type="button" id="tb-2" aria-controls="tp-2" aria-selected="false">Zones<span class="orca-count orca-count--neutral">2</span></button>
    <button class="orca-tab" role="tab" type="button" id="tb-3" aria-controls="tp-3" aria-selected="false">Recordings</button>
  </div>
  <div class="orca-tabs__panel" role="tabpanel" id="tp-1" aria-labelledby="tb-1" tabindex="0">
    <p class="orca-p">Counting since 3 March. 12,480 people this week.</p>
  </div>
  <div class="orca-tabs__panel" role="tabpanel" id="tp-2" aria-labelledby="tb-2" tabindex="0" hidden>
    <p class="orca-p">2 zones: Door line, Staff area.</p>
  </div>
  <div class="orca-tabs__panel" role="tabpanel" id="tp-3" aria-labelledby="tb-3" tabindex="0" hidden>
    <p class="orca-p">No recordings in the last 24 hours.</p>
  </div>
</div>
```

#### Example: Tabs by page

```django
<nav class="orca-tabs__list" aria-label="North building">
  <a class="orca-tab" href="#" aria-current="page">Overview</a>
  <a class="orca-tab" href="#">Videos</a>
  <a class="orca-tab" href="#">Zones</a>
</nav>
```

**Classes:** `.orca-tabs`, `.orca-tabs__list`, `.orca-tab`, `.orca-tabs__panel`, `.orca-tabs--brand`

**Tokens:** `--orca-hairline`, `--orca-border`, `--orca-space-8`, `--orca-tab-height`, `--orca-space-16`, `--orca-text-inactive`, `--orca-type-body`, `--orca-duration-snap`, `--orca-ease-in`, `--orca-bg-hover`, `--orca-text`, `--orca-bar`, `--orca-accent`, `--orca-control-lg`, `--orca-brand`

**Principles applied:** Miller's law: chunk information so working memory is not overloaded; Jakob's law: work the way products people already know work

**Related:** `child-tabs`

**ORCA guide items covered:** Tab bar

---

## Settings toggle

`id: settings-toggle` · level: complex components · source: ORCA

An icon button that opens the display settings panel (theme, density).

Built from: `icon-button`, `icon`

Composition: An icon button that opens the display settings panel (theme, density). Settings toggle is a complex component composed of 2 primitives: Icon button and Icon. It is complex rather than simple because it needs orca.js (data-orca-disclose and data-orca-theme-choice).

```mermaid
classDiagram
  direction LR
  class n0["Settings toggle"] {
    <<complex component>>
  }
  class n1["Icon button"] {
    <<primitive>>
  }
  class n2["Icon"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
```

### General description

A button, usually an icon, that opens or closes a panel of display or app settings without leaving the page.

#### Use cases

- Opening quick display settings such as theme or density.
- Showing options that are used rarely.
- Keeping the main screen simple while settings stay close.

#### When not to use it

- Important settings people need often: show them directly.
- Large sets of preferences: use a full settings page.

#### Best practices

- Use a familiar icon with a text label for assistive tools.
- Tell screen readers if the panel is open or closed.
- Let Escape close the panel.
- Save changes right away and show the result.

### When to use

- Top bar or page head of products with display settings.

### How to use

- `<button class="orca-icon-button" type="button" aria-label="Display settings" aria-expanded="false" aria-controls="panel-id" data-orca-disclose>{% icon "sliders" %}</button>`.
- The panel is a separate pattern (settings panel) and can hold the theme toggle.

#### Example: Settings toggle

```django
<button class="orca-icon-button orca-icon-button--outlined" type="button" aria-label="Display settings" aria-expanded="false" aria-controls="st-panel" data-orca-disclose>
  {% icon "sliders" %}
</button>
<div id="st-panel" hidden style="margin-top: var(--orca-space-8); padding: var(--orca-space-16); max-width: 22rem" class="orca-elevation-2">
  <fieldset class="orca-segmented" data-orca-theme-choice>
    <legend class="orca-label">Theme</legend>
    <label class="orca-segmented__item"><input type="radio" name="st-theme" value="auto" checked>Auto</label>
    <label class="orca-segmented__item"><input type="radio" name="st-theme" value="light">Light</label>
    <label class="orca-segmented__item"><input type="radio" name="st-theme" value="dark">Dark</label>
  </fieldset>
</div>
```

**Classes:** `.orca-icon-button`

**Tokens:** `--orca-control-md`, `--orca-border-width`, `--orca-radius-none`, `--orca-icon`, `--orca-duration-snap`, `--orca-ease-in`, `--orca-bg-hover`, `--orca-bg-active`, `--orca-opacity-disabled`, `--orca-control-lg`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Hick's law: fewer, clearer choices mean faster decisions; Practical UI S04: Reveal secondary information when needed

**Related:** `theme-toggle`

**ORCA guide items covered:** Settings toggle

---

## User chip

`id: user-chip` · level: complex components · source: Tangerine

Avatar, name and role of the signed-in person; opens the account menu.

Built from: `avatar`, `dropdown-menu`

Composition: Avatar, name and role of the signed-in person; opens the account menu. User chip is a complex component composed of 2 parts: Avatar and Dropdown menu. Dropdown menu is optional (0..1); every other part is there exactly once (1). Dropdown menu is itself composed of Popover surface, Button and Dropdown item. It is complex rather than simple because it needs orca.js (data-orca-menu) and the complex component Dropdown menu. Altogether it comes down to 5 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["User chip"] {
    <<complex component>>
  }
  class n1["Avatar"] {
    <<primitive>>
  }
  class n2["Dropdown menu"] {
    <<complex component>>
  }
  class n3["Popover surface"] {
    <<primitive>>
  }
  class n4["Button"] {
    <<primitive>>
  }
  class n5["Dropdown item"] {
    <<simple component>>
  }
  class n6["Icon"] {
    <<primitive>>
  }
  class n7["Keyboard key"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "0..1" n2
  n2 *-- "1" n3
  n2 *-- "1" n4
  n2 *-- "1..*" n5
  n5 *-- "1" n6
  n5 *-- "0..1" n7
```

### General description

A small element in the top corner showing the signed-in person's avatar, name and role. It usually opens an account menu.

#### Use cases

- Top bars of web applications.
- Opening profile, settings and sign out.
- Showing which account is active.

#### When not to use it

- Public pages with no sign-in; show a Sign in button instead.
- Long lists of people; use a table row or card.

#### Best practices

- Place it at the top right.
- Show the name or give the button an accessible name.
- Include Sign out in the menu.
- Let it shrink to just the avatar on small screens.

### When to use

- The end of the top bar.

### How to use

- `<button class="orca-user-chip" type="button" aria-haspopup="menu" aria-expanded="false" data-orca-menu aria-controls=…>` with a small avatar and `.orca-user-chip__text` (`__name`, `__role`), inside an `.orca-anchor` with the menu.
- Menu: Profile, Settings, separator, Sign out. Below 620px only the avatar shows; the button keeps the name as its accessible name.

#### Example: User chip

```django
<div class="orca-anchor">
  <button class="orca-user-chip" type="button" aria-haspopup="menu" aria-expanded="false" aria-controls="uc-menu" data-orca-menu>
    <span class="orca-avatar orca-avatar--s" aria-hidden="true">AL</span>
    <span class="orca-user-chip__text">
      <span class="orca-user-chip__name">Ada Lovelace</span>
      <span class="orca-user-chip__role">Administrator</span>
    </span>
    {% icon "chevron-down" size="xs" %}
  </button>
  <ul class="orca-popover orca-popover--end" role="menu" id="uc-menu" hidden>
    <li role="none">
      <a class="orca-menu__item" role="menuitem" href="#">
        {% icon "user" %}
        Profile
      </a>
    </li>
    <li role="none">
      <a class="orca-menu__item" role="menuitem" href="#">
        {% icon "settings" %}
        Settings
      </a>
    </li>
    <li role="separator" class="orca-menu__separator"></li>
    <li role="none">
      <a class="orca-menu__item" role="menuitem" href="#">
        {% icon "log-out" %}
        Sign out
      </a>
    </li>
  </ul>
</div>
```

#### Example: Without a menu

```django
<span class="orca-user-chip">
  <span class="orca-avatar orca-avatar--s" aria-hidden="true">AL</span>
  <span class="orca-user-chip__text">
    <span class="orca-user-chip__name">Ada Lovelace</span>
  </span>
</span>
```

**Classes:** `.orca-user-chip`, `.orca-user-chip__text`, `.orca-user-chip__name`, `.orca-user-chip__role`

**Tokens:** `--orca-space-8`, `--orca-control-md`, `--orca-space-2`, `--orca-text`, `--orca-type-body`, `--orca-bg-hover`, `--orca-font-sans`, `--orca-text-muted`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Jakob's law: work the way products people already know work; Peak–end rule: people judge an experience by its peak and its end

**ORCA guide items covered:** User chip

---

## Theme toggle

`id: theme-toggle` · level: complex components · source: Tangerine

A segmented choice of Auto, Light and Dark themes, remembered per browser.

Built from: `segmented-control`, `icon`, `label`

Composition: A segmented choice of Auto, Light and Dark themes, remembered per browser. Theme toggle is a complex component composed of 3 primitives: Segmented control, Icon and Label. Icon comes one or more times (1..*); every other part is there exactly once (1). It is complex rather than simple because it needs orca.js (data-orca-theme-choice and data-orca-theme-toggle).

```mermaid
classDiagram
  direction LR
  class n0["Theme toggle"] {
    <<complex component>>
  }
  class n1["Segmented control"] {
    <<primitive>>
  }
  class n2["Icon"] {
    <<primitive>>
  }
  class n3["Label"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1..*" n2
  n0 *-- "1" n3
```

### General description

A control to switch the look of an interface between themes such as light and dark. It follows the system setting by default and remembers the choice.

#### Use cases

- Settings and account pages.
- Top bar shortcut for switching between light and dark.
- Reading in different lighting.

#### When not to use it

- Basic colour changes with no real need; follow the system setting.
- Sites with a single fixed look.

#### Best practices

- Offer an automatic option that follows the system setting.
- Show all choices at once.
- Remember the choice for the next visit.
- Apply it before the page appears to avoid flashes.

### When to use

- Settings panels and account settings.

### How to use

- `<fieldset class="orca-segmented" data-orca-theme-choice>` with a legend and three radio labels `.orca-segmented__item` (values auto, light, dark).
- orca.js applies and remembers the theme; ORCA's head script restores it before the page paints.
- A compact top-bar alternative is a theme toggle button (`data-orca-theme-toggle`).

#### Example: Theme choice

```django
<fieldset class="orca-segmented" data-orca-theme-choice>
  <legend class="orca-label">Theme</legend>
  <label class="orca-segmented__item"><input type="radio" name="tt-theme" value="auto" checked>Auto</label>
  <label class="orca-segmented__item">
    <input type="radio" name="tt-theme" value="light">
    {% icon "sun" %}
    Light
  </label>
  <label class="orca-segmented__item">
    <input type="radio" name="tt-theme" value="dark">
    {% icon "moon" %}
    Dark
  </label>
</fieldset>
```

**Classes:** `.orca-segmented`, `.orca-segmented__item`

**Tokens:** `--orca-space-8`, `--orca-control-md`, `--orca-space-16`, `--orca-border-width`, `--orca-border-weak`, `--orca-text`, `--orca-type-body`, `--orca-bg-hover`, `--orca-accent`, `--orca-bg`, `--orca-focus-width`, `--orca-focus`, `--orca-control-lg`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Practical UI R11: Visible choices for small sets; Tesler's law: move unavoidable complexity from the user to the system; Postel's law: accept varied input, output reliable and accessible UI

**ORCA guide items covered:** Theme toggle; Themes (light, dark); Appearances (Lumen, Tangerine)

---

## Email button (with fallback link)

`id: email-fallback` · level: complex components · source: Tangerine

An email button with the address shown and a Copy button, for when no mail app opens.

Built from: `copy-button`, `icon`

Composition: An email button with the address shown and a Copy button, for when no mail app opens. Email button (with fallback link) is a complex component composed of 2 parts: Copy button and Icon. Icon comes one or more times (1..*); every other part is there exactly once (1). Copy button is itself composed of Button. It is complex rather than simple because it needs orca.js (data-orca-copy and data-orca-copy-label) and the complex component Copy button. Altogether it comes down to 2 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Email button (with fallback link)"] {
    <<complex component>>
  }
  class n1["Copy button"] {
    <<complex component>>
  }
  class n2["Button"] {
    <<primitive>>
  }
  class n3["Icon"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n1 *-- "1" n2
  n0 *-- "1..*" n3
```

### General description

An email link paired with the visible address and a Copy button. It covers people whose device has no mail app set up.

#### Use cases

- Contact and support pages.
- Sharing a report by email.
- Any link that starts an email.

#### When not to use it

- Long conversations; use a contact form or a chat tool.
- Sensitive details in the link; avoid putting personal data in it.

#### Best practices

- Show the address in plain text.
- Add a Copy button and confirm when copied.
- Prefill a clear subject line.
- Keep personal data out of the link.

### When to use

- Contact and support actions, sharing a report by email.

### How to use

- `<div class="orca-stack">` with the mailto button, then a copy button component holding the address.
- Prefill the subject with `?subject=` (URL-encoded); never put personal data in the URL.

#### Example: Email support

```django
<div class="orca-stack" style="align-items: flex-start">
  <a class="orca-button" href="mailto:support@example.com?subject=Video%20offline">
    {% icon "mail" %}
    Email support
  </a>
  <div class="orca-copy">
    <code class="orca-copy__value" id="ef-addr">support@example.com</code>
    <button class="orca-button orca-button--dense" type="button" data-orca-copy="ef-addr">
      {% icon "copy" class="orca-icon--copy" %}
      {% icon "check" class="orca-icon--copied" %}
      <span data-orca-copy-label>Copy address</span>
    </button>
  </div>
</div>
```

**Classes:** `.orca-copy`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Postel's law: accept varied input, output reliable and accessible UI; Peak–end rule: people judge an experience by its peak and its end

**ORCA guide items covered:** Email button (with fallback link)

---

## Collapse toggle

`id: collapse-toggle` · level: complex components · source: ORCA

An icon button that collapses or expands a region and remembers the choice. Its label says what a press will do.

Built from: `icon-button`, `icon`

Composition: An icon button that collapses or expands a region and remembers the choice. Its label says what a press will do. Collapse toggle is a complex component composed of 2 primitives: Icon button and Icon. It is complex rather than simple because it needs orca.js (data-orca-sidebar-toggle).

```mermaid
classDiagram
  direction LR
  class n0["Collapse toggle"] {
    <<complex component>>
  }
  class n1["Icon button"] {
    <<primitive>>
  }
  class n2["Icon"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
```

### General description

A button that folds a panel or sidebar away and brings it back. It gives people more room for content without removing the panel.

#### Use cases

- Collapsing a sidebar menu down to icons.
- Hiding a side panel on small screens.
- Giving more width to a table or editor.

#### When not to use it

- Hiding content people need to finish a task; keep it visible instead.
- Showing or hiding a short block of text; use an accordion or disclosure.

#### Best practices

- Say what the button will do, and update the label when the state changes.
- Tell assistive technology whether the region is open with the expanded state.
- Remember the choice for the next visit.
- Keep the button in the same spot in both states.

### When to use

- The foot of a collapsible sidebar; side panels that can shrink to a rail.

### How to use

- `<button class="orca-icon-button orca-sidebar__toggle" type="button" aria-controls=… aria-expanded="true" aria-label="Collapse navigation" data-orca-sidebar-toggle>{% icon "chevron-left" %}</button>`.
- The script flips `aria-expanded`, the label and the chevron, and stores the state.

### Accessibility

- `aria-expanded` and `aria-controls` tell assistive technology what the button changes.

#### Example: Collapse toggle

```django
<button class="orca-icon-button orca-sidebar__toggle" type="button" aria-controls="ct-demo" aria-expanded="true" aria-label="Collapse navigation" data-orca-sidebar-toggle>
  {% icon "chevron-left" %}
</button>
```

**Classes:** `.orca-sidebar__toggle`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Practical UI S04: Reveal secondary information when needed; Postel's law: accept varied input, output reliable and accessible UI

**Related:** `sidebar`

---

## Top bar

`id: top-bar` · level: complex components · source: Tangerine

The application's top bar: menu button, logo, main sections, search and user tools.

Built from: `logo-link`, `primary-navigation`, `utility-navigation`, `search-input`, `text-input`

Composition: The application's top bar: menu button, logo, main sections, search and user tools. Top bar is a complex component composed of 5 parts: Logo link, Primary navigation, Utility navigation, Search input and Text input. Logo link is itself composed of Logo. Utility navigation is itself composed of Icon button, Count badge and User chip. It is complex rather than simple because it needs orca.js (data-orca-menu) and the complex components Utility navigation, User chip and Dropdown menu. Altogether it comes down to 11 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Top bar"] {
    <<complex component>>
  }
  class n1["Logo link"] {
    <<simple component>>
  }
  class n2["Logo"] {
    <<primitive>>
  }
  class n3["Primary navigation"] {
    <<primitive>>
  }
  class n4["Utility navigation"] {
    <<complex component>>
  }
  class n5["Icon button"] {
    <<primitive>>
  }
  class n6["Count badge"] {
    <<primitive>>
  }
  class n7["User chip"] {
    <<complex component>>
  }
  class n8["Avatar"] {
    <<primitive>>
  }
  class n9["Dropdown menu"] {
    <<complex component>>
  }
  class n10["Popover surface"] {
    <<primitive>>
  }
  class n11["Button"] {
    <<primitive>>
  }
  class n12["Dropdown item"] {
    <<simple component>>
  }
  class n13["Icon"] {
    <<primitive>>
  }
  class n14["Keyboard key"] {
    <<primitive>>
  }
  class n15["Search input"] {
    <<primitive>>
  }
  class n16["Text input"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n1 *-- "1" n2
  n0 *-- "1" n3
  n0 *-- "1" n4
  n4 *-- "1..*" n5
  n4 *-- "1" n6
  n4 *-- "1" n7
  n7 *-- "1" n8
  n7 *-- "0..1" n9
  n9 *-- "1" n10
  n9 *-- "1" n11
  n9 *-- "1..*" n12
  n12 *-- "1" n13
  n12 *-- "0..1" n14
  n0 *-- "1" n15
  n0 *-- "1" n16
```

### General description

The bar across the top of a web application. It usually holds the menu, the logo, main sections, search and tools for the signed-in person.

#### Use cases

- Every signed-in page of an application.
- Giving quick access to search and notifications.
- Showing the signed-in person and their menu.

#### When not to use it

- Public marketing pages suit a simple site header.
- Long lists of sections fit better in a sidebar.

#### Best practices

- Keep it the same on every page.
- Keep it low in height so content stays in view.
- Move links into a menu on small screens.
- Label icon-only buttons for screen readers.
- Make sure text stays readable against the bar colour.

### When to use

- Every authenticated page of an application.

### How to use

- `<header class="orca-topbar">` with `.orca-topbar__start` (menu or sidebar toggle, logo, primary navigation) and `.orca-topbar__end` (search, utility navigation).
- It is the wise_people_analyzer bar: `--orca-brand-bar` (the brand colour mixed with 30% black, darkened further if white text would fall below 4.5:1) with `--orca-brand-bar-on` text.
- Below 1036px, navigation and search move into the drawer, opened by the menu button.

#### Example: Top bar

```django
<div class="orca-stack" style="gap: var(--orca-space-16)">
  <header class="orca-topbar" style="position: static">
    <div class="orca-topbar__start">
      <button class="orca-icon-button orca-icon-button--dense" type="button" aria-label="Open menu">
        {% icon "menu" %}
      </button>
      {% orca_logo href="#" %}
      <nav aria-label="Main">
        <ul class="orca-topnav">
          <li>
            <a href="#" aria-current="page">Dashboard</a>
          </li>
          <li>
            <a href="#">Videos</a>
          </li>
          <li>
            <a href="#">Reports</a>
          </li>
        </ul>
      </nav>
    </div>
    <div class="orca-topbar__end">
      <div class="orca-search">
        {% icon "search" %}
        <input class="orca-input orca-input--dense" type="search" placeholder="Search" aria-label="Search">
      </div>
      <ul class="orca-utility-nav">
        <li>
          <a class="orca-icon-button orca-has-count" href="#" aria-label="Notifications, 3 unread">
            {% icon "notifications" %}
            <span class="orca-count" aria-hidden="true">3</span>
          </a>
        </li>
        <li>
          <div class="orca-anchor">
            <button class="orca-user-chip" type="button" aria-haspopup="menu" aria-expanded="false" aria-controls="tb-menu" data-orca-menu>
              <span class="orca-avatar orca-avatar--s" aria-hidden="true">AL</span>
              <span class="orca-user-chip__text">
                <span class="orca-user-chip__name">Ada Lovelace</span>
              </span>
              {% icon "chevron-down" size="xs" %}
            </button>
            <ul class="orca-popover orca-popover--end" role="menu" id="tb-menu" hidden>
              <li role="none">
                <a class="orca-menu__item" role="menuitem" href="#">
                  {% icon "user" %}
                  Profile
                </a>
              </li>
              <li role="separator" class="orca-menu__separator"></li>
              <li role="none">
                <a class="orca-menu__item" role="menuitem" href="#">
                  {% icon "log-out" %}
                  Sign out
                </a>
              </li>
            </ul>
          </div>
        </li>
      </ul>
    </div>
  </header>
</div>
```

**Classes:** `.orca-topbar`, `.orca-topbar__start`, `.orca-topbar__end`

**Tokens:** `--orca-brand-bar`, `--orca-brand-bar-on`, `--orca-brand-bar-hover`, `--orca-layer-sticky`, `--orca-space-8`, `--orca-nav-height`, `--orca-space-16`, `--orca-brand-bar-active`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.; `{% orca_logo %}` — Renders the configured brand logo or wordmark; href and size control link behavior and large presentation.

**Principles applied:** Jakob's law: work the way products people already know work; Practical UI F03: Reduce the total effort of a task; Fitts's law: big, close, well-spaced targets are faster and safer

**ORCA guide items covered:** Top bar

---

## Sidebar

`id: sidebar` · level: complex components · source: Tangerine

Side navigation for an application: grouped section links that collapse to an icon rail, remembered per person.

Built from: `sidebar-link`, `nav-tree`, `collapse-toggle`, `text-input`, `search-input`

Composition: Side navigation for an application: grouped section links that collapse to an icon rail, remembered per person. Sidebar is a complex component composed of 5 parts: Sidebar link, Nav tree, Collapse toggle, Text input and Search input. Nav tree, Text input and Search input are optional (0..1); Sidebar link comes one or more times (1..*); every other part is there exactly once (1). Sidebar link is itself composed of Icon and Count badge. Nav tree is itself composed of Accordion chevron, Count badge and Icon. Collapse toggle is itself composed of Icon button and Icon. Icon and Count badge are used by more than one part, so each is drawn once, with a composition from each part that owns one. It is complex rather than simple because it needs orca.js (data-orca-filter-list and 2 more) and the complex component Collapse toggle. Altogether it comes down to 6 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Sidebar"] {
    <<complex component>>
  }
  class n1["Sidebar link"] {
    <<simple component>>
  }
  class n2["Icon"] {
    <<primitive>>
  }
  class n3["Count badge"] {
    <<primitive>>
  }
  class n4["Nav tree"] {
    <<simple component>>
  }
  class n5["Accordion chevron"] {
    <<primitive>>
  }
  class n6["Collapse toggle"] {
    <<complex component>>
  }
  class n7["Icon button"] {
    <<primitive>>
  }
  class n8["Text input"] {
    <<primitive>>
  }
  class n9["Search input"] {
    <<primitive>>
  }
  n0 *-- "1..*" n1
  n1 *-- "1..*" n2
  n1 *-- "1..*" n3
  n0 *-- "0..1" n4
  n4 *-- "1..*" n5
  n4 *-- "1..*" n3
  n4 *-- "1..*" n2
  n0 *-- "1" n6
  n6 *-- "1" n7
  n6 *-- "1" n2
  n0 *-- "0..1" n8
  n0 *-- "0..1" n9
```

### General description

A vertical list of links down the side of an application. It shows the main sections at all times and often collapses to icons.

#### Use cases

- Applications with many sections.
- Grouping links by area, such as admin.
- Giving dense screens more room when collapsed.

#### When not to use it

- Sites with only a few sections work with a top bar.
- On phones, show these links in a drawer instead.

#### Best practices

- Group related links under short headings.
- Mark the current page.
- Remember whether the person collapsed it.
- Give icons text labels or tooltips.
- Keep the order stable between visits.

### When to use

- Applications with more than about 5 sections.

### How to use

- `<div class="orca-app">` holds `<nav class="orca-sidebar" id=… aria-label="Sections">` and `<main class="orca-app__main">`.
- Sections: `.orca-sidebar__section` with an optional `.orca-sidebar__label` and side links; `.orca-sidebar__foot` holds the collapse toggle (`data-orca-sidebar-toggle aria-controls=…`).
- Collapsed (`data-collapsed="true"`): labels are hidden visually but still read by screen readers, and the rail keeps icons. Give each link a `title` for tooltips.
- The state is remembered per sidebar in `localStorage` under `orca-sidebar:<id>`, so give the sidebar an `id`.
- For long navigation, put a nav tree in a section: first-level `<summary>`s start with an icon, the section holding the current page is open. Above it, `.orca-sidebar__tools` holds a filter (`data-orca-filter-list`) and Collapse all (`data-orca-tree-toggle`); it stays at the top while the menu scrolls.
- Collapsed with a nav tree, the rail keeps each section's icon and the tools and pages are hidden; while the pointer or keyboard focus is in it, the whole menu opens over the page without moving it.
- Below 620px the sidebar hides; put the same links in a drawer opened from the top bar.

#### Example: Sidebar with collapse

```django
<div class="orca-app" style="min-height: 22rem; border: var(--orca-border-width) solid var(--orca-border)">
  <nav class="orca-sidebar" id="sb-demo" aria-label="Sections" data-collapsed="false">
    <div class="orca-sidebar__section">
      <ul class="orca-side-nav">
        <li>
          <a class="orca-side-link" href="#" aria-current="page">
            {% icon "home" %}
            <span class="orca-side-link__label">Dashboard</span>
          </a>
        </li>
        <li>
          <a class="orca-side-link" href="#">
            {% icon "snapshot" %}
            <span class="orca-side-link__label">Videos</span>
            <span class="orca-count orca-count--neutral">12</span>
          </a>
        </li>
        <li>
          <a class="orca-side-link" href="#">
            {% icon "statistics" %}
            <span class="orca-side-link__label">Reports</span>
          </a>
        </li>
      </ul>
    </div>
    <div class="orca-sidebar__section">
      <p class="orca-sidebar__label">Admin</p>
      <ul class="orca-side-nav">
        <li>
          <a class="orca-side-link" href="#">
            {% icon "user" %}
            <span class="orca-side-link__label">Users</span>
          </a>
        </li>
        <li>
          <a class="orca-side-link" href="#">
            {% icon "settings" %}
            <span class="orca-side-link__label">Settings</span>
          </a>
        </li>
      </ul>
    </div>
    <div class="orca-sidebar__foot">
      <button class="orca-icon-button orca-sidebar__toggle" type="button" aria-controls="sb-demo" aria-expanded="true" aria-label="Collapse navigation" data-orca-sidebar-toggle>
        {% icon "chevron-left" %}
      </button>
    </div>
  </nav>
  <main class="orca-app__main">
    <h1 class="orca-page-title">Dashboard</h1>
  </main>
</div>
```

#### Example: Sidebar with a nav tree

```django
<div class="orca-app" style="min-height: 26rem; border: var(--orca-border-width) solid var(--orca-border)">
  <nav class="orca-sidebar" id="sb-tree" aria-label="Sections" data-collapsed="false">
    <div class="orca-sidebar__tools">
      <div class="orca-search">
        {% icon "search" %}
        <input class="orca-input orca-input--dense" type="search" placeholder="Filter the menu" aria-label="Filter the menu" data-orca-filter-list="sb-tree-list">
      </div>
      <button class="orca-icon-button orca-icon-button--dense" type="button" aria-controls="sb-tree-list" aria-label="Collapse all sections" title="Collapse all sections" data-orca-tree-toggle>
        {% icon "collapse" class="orca-icon--collapse" %}
        {% icon "expand" class="orca-icon--expand" %}
      </button>
    </div>
    <div class="orca-sidebar__section">
      <ul class="orca-side-nav">
        <li>
          <a class="orca-side-link" href="#" title="Home">
            {% icon "home" %}
            <span class="orca-side-link__label">Home</span>
          </a>
        </li>
      </ul>
    </div>
    <div class="orca-sidebar__section">
      <ul class="orca-nav-tree" id="sb-tree-list">
        <li>
          <details open>
            <summary>
              {% icon "snapshot" %}
              Devices
              <span class="orca-chevron">
                {% icon "chevron-down" size="xs" %}
              </span>
            </summary>
            <ul>
              <li>
                <a href="#" aria-current="page">Videos</a>
              </li>
              <li>
                <a href="#">Media servers</a>
              </li>
            </ul>
          </details>
        </li>
        <li>
          <details>
            <summary>
              {% icon "settings" %}
              Settings
              <span class="orca-chevron">
                {% icon "chevron-down" size="xs" %}
              </span>
            </summary>
            <ul>
              <li>
                <a href="#">Users</a>
              </li>
              <li>
                <a href="#">Roles</a>
              </li>
            </ul>
          </details>
        </li>
      </ul>
    </div>
    <div class="orca-sidebar__foot">
      <button class="orca-icon-button orca-sidebar__toggle" type="button" aria-controls="sb-tree" aria-expanded="true" aria-label="Collapse navigation" data-orca-sidebar-toggle>
        {% icon "chevron-left" %}
      </button>
    </div>
  </nav>
  <main class="orca-app__main">
    <h1 class="orca-page-title">
      {% icon "snapshot" size="m" %}
      Videos
    </h1>
  </main>
</div>
```

**Classes:** `.orca-app`, `.orca-app__main`, `.orca-sidebar`, `.orca-sidebar__section`, `.orca-sidebar__label`, `.orca-sidebar__tools`, `.orca-sidebar__foot`

**Tokens:** `--orca-nav-height`, `--orca-layer-drawer`, `--orca-shadow-dragged`, `--orca-space-16`, `--orca-space-24`, `--orca-space-48`, `--orca-sidebar-width`, `--orca-bg-panel`, `--orca-hairline`, `--orca-border`, `--orca-duration-fast`, `--orca-ease-out`, `--orca-sidebar-width-collapsed`, `--orca-layer-sidebar`, `--orca-space-12`, `--orca-border-weak`, `--orca-space-4`, `--orca-type-label`, `--orca-text-muted`, `--orca-layer-raised`, `--orca-space-8`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Miller's law: chunk information so working memory is not overloaded; Tesler's law: move unavoidable complexity from the user to the system; Jakob's law: work the way products people already know work

**ORCA guide items covered:** Sidebar

---

## Drawer

`id: drawer` · level: complex components · source: Tangerine

A panel that slides in over the page from one edge, built on the native dialog.

Built from: `dialog-title`, `icon-button`, `button`, `icon`

Composition: A panel that slides in over the page from one edge, built on the native dialog. Drawer is a complex component composed of 4 primitives: Dialog title, Icon button, Button and Icon. Button comes one or more times (1..*); every other part is there exactly once (1). It is complex rather than simple because it needs orca.js (data-orca-dialog-close and 2 more).

```mermaid
classDiagram
  direction LR
  class n0["Drawer"] {
    <<complex component>>
  }
  class n1["Dialog title"] {
    <<primitive>>
  }
  class n2["Icon button"] {
    <<primitive>>
  }
  class n3["Button"] {
    <<primitive>>
  }
  class n4["Icon"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
  n0 *-- "1..*" n3
  n0 *-- "1" n4
```

### General description

A panel that slides in from the edge of the screen over the page. People can do a task there while still seeing the page behind it.

#### Use cases

- Navigation on phones.
- Filters and quick settings.
- Details of a selected row.

#### When not to use it

- Long forms need their own page.
- A short yes or no question suits a dialog.

#### Best practices

- Trap focus inside while it is open.
- Close it with Escape, the close button or a click outside.
- Give it a clear title.
- Return focus to the button that opened it.
- Keep its content short.

### When to use

- Navigation on phones, filters, details of a selected row, quick settings.

### When not to use

- Long forms: use a page.

### How to use

- `<dialog class="orca-drawer" id=… aria-labelledby=… data-orca-light-dismiss>` with `.orca-drawer__header` (title + close), `.orca-drawer__body`, `.orca-drawer__footer`.
- Open with `data-orca-dialog-open="id"`; `--left` for navigation. A click on the backdrop closes it.

#### Example: Details drawer

```django
<button class="orca-button" type="button" data-orca-dialog-open="dr-demo">Show video details</button>
<dialog class="orca-drawer" id="dr-demo" aria-labelledby="dr-demo-t" data-orca-light-dismiss>
  <div class="orca-drawer__header">
    <h2 class="orca-dialog-title" id="dr-demo-t">Entrance A</h2>
    <button class="orca-icon-button" type="button" aria-label="Close" data-orca-dialog-close>
      {% icon "close" %}
    </button>
  </div>
  <div class="orca-drawer__body">
    <dl class="orca-kv orca-kv--stacked">
      <div>
        <dt>Status</dt>
        <dd>Online</dd>
      </div>
      <div>
        <dt>Today</dt>
        <dd>4,812 visitors</dd>
      </div>
    </dl>
  </div>
  <div class="orca-drawer__footer">
    <a class="orca-button orca-button--primary" href="#">Open video</a>
    <button class="orca-button" type="button" data-orca-dialog-close>Close</button>
  </div>
</dialog>
```

**Classes:** `.orca-drawer`, `.orca-drawer--left`, `.orca-drawer__header`, `.orca-drawer__body`, `.orca-drawer__footer`

**Tokens:** `--orca-bg-elevated`, `--orca-text`, `--orca-shadow-dragged`, `--orca-duration-brisk`, `--orca-ease-out`, `--orca-bg-overlay`, `--orca-space-16`, `--orca-space-8`, `--orca-space-24`, `--orca-hairline`, `--orca-border`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Practical UI L14: Reduce travel between related actions; Postel's law: accept varied input, output reliable and accessible UI; Fitts's law: big, close, well-spaced targets are faster and safer

**ORCA guide items covered:** Drawer

---

## Top actions header

`id: top-actions-header` · level: complex components · source: Tangerine

A thin row above a detail or form page with a back link on one side and page actions on the other.

Built from: `back-link`, `record-actions`

Composition: A thin row above a detail or form page with a back link on one side and page actions on the other. Top actions header is a complex component composed of 2 parts: Back link and Record actions. Back link is itself composed of Icon. Record actions is itself composed of Icon button and Dropdown menu. Icon is used by more than one part, so it is drawn once, with a composition from each part that owns it. It is complex rather than simple because it needs orca.js (data-orca-menu) and the complex components Record actions and Dropdown menu. Altogether it comes down to 5 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Top actions header"] {
    <<complex component>>
  }
  class n1["Back link"] {
    <<simple component>>
  }
  class n2["Icon"] {
    <<primitive>>
  }
  class n3["Record actions"] {
    <<complex component>>
  }
  class n4["Icon button"] {
    <<primitive>>
  }
  class n5["Dropdown menu"] {
    <<complex component>>
  }
  class n6["Popover surface"] {
    <<primitive>>
  }
  class n7["Button"] {
    <<primitive>>
  }
  class n8["Dropdown item"] {
    <<simple component>>
  }
  class n9["Keyboard key"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n1 *-- "1" n2
  n0 *-- "1" n3
  n3 *-- "1" n4
  n3 *-- "1" n5
  n5 *-- "1" n6
  n5 *-- "1" n7
  n5 *-- "1..*" n8
  n8 *-- "1" n2
  n8 *-- "0..1" n9
```

### General description

A thin row at the top of a detail or form page with a back link on one side and the page's actions on the other.

#### Use cases

- Detail pages reached from a list.
- Form pages with Save and Cancel actions.
- Tablet and phone layouts that need little height.

#### When not to use it

- Pages needing a title and subtitle need a full page head.
- Navigation between sections belongs in the main navigation.

#### Best practices

- Name the place the back link goes to.
- Keep the actions few.
- Put less common actions in a 'More' menu.
- Label icon-only buttons.

### When to use

- Detail and form pages reached from a list, especially on tablets and phones.

### How to use

- `<div class="orca-top-actions">` with a back link and `.orca-top-actions__end` (record actions).

#### Example: Top actions

```django
<div class="orca-top-actions">
  <a class="orca-back-link" href="#">
    {% icon "chevron-left" size="xs" %}
    Back to videos
  </a>
  <div class="orca-top-actions__end">
    <div class="orca-record-actions orca-anchor">
      <a class="orca-button orca-button--dense" href="#">
        {% icon "edit" %}
        Edit
      </a>
      <button class="orca-icon-button orca-icon-button--dense orca-icon-button--outlined" type="button" aria-label="More actions for Entrance A" aria-haspopup="menu" aria-expanded="false" aria-controls="tah-menu" data-orca-menu>
        {% icon "more" %}
      </button>
      <ul class="orca-popover orca-popover--end" role="menu" id="tah-menu" hidden>
        <li role="none">
          <button class="orca-menu__item" role="menuitem" type="button">
            {% icon "pin" %}
            Pin to dashboard
          </button>
        </li>
        <li role="none">
          <button class="orca-menu__item orca-menu__item--danger" role="menuitem" type="button">
            {% icon "delete" %}
            Delete video
          </button>
        </li>
      </ul>
    </div>
  </div>
</div>
```

**Classes:** `.orca-top-actions`, `.orca-top-actions__end`

**Tokens:** `--orca-space-8`, `--orca-space-16`, `--orca-hairline`, `--orca-border-weak`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Fitts's law: big, close, well-spaced targets are faster and safer; Practical UI B09: Position multi-step navigation carefully

**ORCA guide items covered:** Top actions header (back link + actions)

---

## Settings panel

`id: settings-panel` · level: complex components · source: Tangerine

Grouped display preferences, theme and density, applied live. ORCA has one appearance; the project sets brand colours.

Built from: `theme-toggle`, `switch`

Composition: Grouped display preferences, theme and density, applied live. ORCA has one appearance; the project sets brand colours. Settings panel is a complex component composed of 2 parts: Theme toggle and Switch. Theme toggle is itself composed of Segmented control, Icon and Label. It is complex rather than simple because it needs orca.js (data-orca-theme-choice) and the complex component Theme toggle. Altogether it comes down to 4 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Settings panel"] {
    <<complex component>>
  }
  class n1["Theme toggle"] {
    <<complex component>>
  }
  class n2["Segmented control"] {
    <<primitive>>
  }
  class n3["Icon"] {
    <<primitive>>
  }
  class n4["Label"] {
    <<primitive>>
  }
  class n5["Switch"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n1 *-- "1" n2
  n1 *-- "1..*" n3
  n1 *-- "1" n4
  n0 *-- "1" n5
```

### General description

A panel where people adjust how the interface looks and behaves, such as theme, density or reduced motion. Changes take effect straight away.

#### Use cases

- Theme and density choices.
- Accessibility preferences such as reduced motion.
- Account preferences.

#### When not to use it

- Rarely changed technical settings belong on a settings page.
- Preferences everyone must share are project settings, not personal ones.

#### Best practices

- Group related options under clear headings.
- Apply changes at once and show the result.
- Remember choices for each person.
- Offer sensible defaults.
- Use plain labels for each option.

### When to use

- A drawer or popover opened by the settings toggle; an account preferences page.

### How to use

- `<div class="orca-settings-panel">` of `<fieldset class="orca-settings-panel__group">`: the theme toggle (Auto, Light, Dark), and switches for personal preferences such as reduced motion or compact tables.
- Apply at once and remember per person. Brand colour, accent and rounding are project settings (brand tokens), not personal: ORCA keeps one shape language.

#### Example: Panel

```django
<div class="orca-settings-panel" style="max-width: 24rem">
  <fieldset class="orca-segmented orca-settings-panel__group" data-orca-theme-choice style="flex-direction: row">
    <legend class="orca-label">Theme</legend>
    <label class="orca-segmented__item"><input type="radio" name="sp-theme" value="auto" checked>Auto</label>
    <label class="orca-segmented__item">
      <input type="radio" name="sp-theme" value="light">
      {% icon "sun" %}
      Light
    </label>
    <label class="orca-segmented__item">
      <input type="radio" name="sp-theme" value="dark">
      {% icon "moon" %}
      Dark
    </label>
  </fieldset>
  <fieldset class="orca-settings-panel__group">
    <legend>Tables</legend>
    <label class="orca-switch">
      <input type="checkbox" role="switch">
      <span class="orca-switch__track"></span>
      <span>Compact rows</span>
    </label>
  </fieldset>
</div>
```

**Classes:** `.orca-settings-panel`, `.orca-settings-panel__group`

**Tokens:** `--orca-space-24`, `--orca-space-8`, `--orca-type-body-strong`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Tesler's law: move unavoidable complexity from the user to the system; Doherty threshold: respond within 400 ms; show progress for anything slower; Practical UI R14: Checkbox or switch according to timing

**ORCA guide items covered:** Settings panel (appearance, theme, accent, rounding, card shadow)

---

## Filter drawer

`id: filter-drawer` · level: complex components · source: Tangerine

Page filters in a right drawer opened by a Filters button in the page actions, with Show results and Clear all.

Built from: `filter-button`, `drawer`, `filter-panel`

Composition: Page filters in a right drawer opened by a Filters button in the page actions, with Show results and Clear all. Filter drawer is a complex component composed of 3 parts: Filter button, Drawer and Filter panel. Filter button is itself composed of Button, Count badge, Icon and Screen-reader-only text. Drawer is itself composed of Dialog title, Icon button, Button and Icon. Filter panel is itself composed of Choice group, Muted text, Small text, Button, Link (tertiary action) and Panel title. Button and Icon are used by more than one part, so each is drawn once, with a composition from each part that owns one. It is complex rather than simple because it needs orca.js (data-orca-dialog-close and 2 more), server code and the complex components Filter button and Drawer. Altogether it comes down to 14 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Filter drawer"] {
    <<complex component>>
  }
  class n1["Filter button"] {
    <<complex component>>
  }
  class n2["Button"] {
    <<primitive>>
  }
  class n3["Count badge"] {
    <<primitive>>
  }
  class n4["Icon"] {
    <<primitive>>
  }
  class n5["Screen-reader-only text"] {
    <<primitive>>
  }
  class n6["Drawer"] {
    <<complex component>>
  }
  class n7["Dialog title"] {
    <<primitive>>
  }
  class n8["Icon button"] {
    <<primitive>>
  }
  class n9["Filter panel"] {
    <<simple component>>
  }
  class n10["Choice group"] {
    <<simple component>>
  }
  class n11["Radio"] {
    <<primitive>>
  }
  class n12["Checkbox"] {
    <<primitive>>
  }
  class n13["Label"] {
    <<primitive>>
  }
  class n14["Help text"] {
    <<primitive>>
  }
  class n15["Muted text"] {
    <<primitive>>
  }
  class n16["Small text"] {
    <<primitive>>
  }
  class n17["Link (tertiary action)"] {
    <<primitive>>
  }
  class n18["Panel title"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n1 *-- "1" n2
  n1 *-- "1" n3
  n1 *-- "1" n4
  n1 *-- "1" n5
  n0 *-- "1" n6
  n6 *-- "1" n7
  n6 *-- "1" n8
  n6 *-- "1..*" n2
  n6 *-- "1" n4
  n0 *-- "1" n9
  n9 *-- "1..*" n10
  n10 *-- "0..*" n11
  n10 *-- "0..*" n12
  n10 *-- "1" n13
  n10 *-- "0..1" n14
  n9 *-- "0..*" n15
  n9 *-- "0..1" n16
  n9 *-- "0..1" n2
  n9 *-- "0..1" n17
  n9 *-- "0..1" n18
```

### General description

A drawer that holds a page's filters. A button opens it, people choose filters, and the results update behind it.

#### Use cases

- Filtering lists, tables and galleries.
- Pages with many filters.
- Reports and boards.

#### When not to use it

- One or two simple filters can sit above the results.
- Quick sorting is better as a dropdown.

#### Best practices

- Show the number of applied filters on the button.
- Use a clear 'Show results' button with the count.
- List applied filters above the results so they can be removed.
- Offer 'Clear all'.
- Open it from the same place on every page.

### When to use

- Every page with filters, at every screen width: lists, tables, galleries, boards and reports.

### When not to use

- A row of filter fields above the results or a side column of filters: both move here.
- The Filters button in the list header or toolbar: it belongs to the page actions.

### How to use

- The Filters button (filter icon, number of applied filters) is in the page actions: `{% block page_actions %}`, `.orca-page-head__actions`. It has `data-orca-dialog-open="filters"`; put it before the primary action.
- `<dialog class="orca-drawer" id="filters" data-orca-light-dismiss>` (right side) holding a GET form: header with title and Close, `.orca-drawer__body.orca-filter-panel`, footer with 'Show 11 videos' (primary, the count updates live) and 'Clear all'.
- Above the results, the `filter-bar` lists the applied filters as removable tags.

#### Example: Filters from the page actions

```django
<div class="orca-page-head">
  <div class="orca-page-head__text">
    <h1 class="orca-page-title">Videos</h1>
    <p class="orca-page-subtitle">128 videos in the library.</p>
  </div>
  <div class="orca-page-head__actions">
    <button class="orca-button" type="button" data-orca-dialog-open="fd-demo">
      {% icon "filter" %}
      Filters
      <span class="orca-count orca-count--accent" aria-hidden="true">1</span>
      <span class="orca-sr-only">, 1 active</span>
    </button>
    <a class="orca-button orca-button--primary" href="#">
      {% icon "plus" %}
      Add video
    </a>
  </div>
</div>
<dialog class="orca-drawer" id="fd-demo" aria-labelledby="fd-demo-t" data-orca-light-dismiss>
  <form method="dialog" style="display: contents">
    <div class="orca-drawer__header">
      <h2 class="orca-dialog-title" id="fd-demo-t">Filters</h2>
      <button class="orca-icon-button" type="button" aria-label="Close" data-orca-dialog-close>
        {% icon "close" %}
      </button>
    </div>
    <div class="orca-drawer__body orca-filter-panel">
      <fieldset class="orca-filter-panel__group">
        <legend class="orca-label">Status</legend>
        <div class="orca-choice-group__items">
          <label class="orca-check"><input type="checkbox" checked><span class="orca-check__box"></span>Published</label>
          <label class="orca-check"><input type="checkbox"><span class="orca-check__box"></span>Draft</label>
        </div>
      </fieldset>
    </div>
    <div class="orca-drawer__footer">
      <button class="orca-button orca-button--primary" type="submit" value="apply">Show 11 videos</button>
      <button class="orca-button orca-button--ghost" type="reset">Clear all</button>
    </div>
  </form>
</dialog>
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

**Classes:** `.orca-drawer`, `.orca-filter-panel`

**Tokens:** `--orca-bg-elevated`, `--orca-text`, `--orca-shadow-dragged`, `--orca-duration-brisk`, `--orca-ease-out`, `--orca-bg-overlay`, `--orca-space-16`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Practical UI S04: Reveal secondary information when needed; Hick's law: fewer, clearer choices mean faster decisions; Jakob's law: work the way products people already know work; Doherty threshold: respond within 400 ms; show progress for anything slower

**ORCA guide items covered:** Filter drawer

---
