# Menus and actions

Dropdown menus, record and row action menus, and copy buttons.

## Dropdown menu

`id: dropdown-menu` · level: complex components · source: Tangerine

A button that opens a list of actions.

Built from: `popover`, `button`, `dropdown-item`

Composition: A button that opens a list of actions. Dropdown menu is a complex component composed of 3 parts: Popover surface, Button and Dropdown item. Dropdown item comes one or more times (1..*); every other part is there exactly once (1). Dropdown item is itself composed of Icon and Keyboard key. It is complex rather than simple because it needs orca.js (data-orca-menu). Altogether it comes down to 4 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Dropdown menu"] {
    <<complex component>>
  }
  class n1["Popover surface"] {
    <<primitive>>
  }
  class n2["Button"] {
    <<primitive>>
  }
  class n3["Dropdown item"] {
    <<simple component>>
  }
  class n4["Icon"] {
    <<primitive>>
  }
  class n5["Keyboard key"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
  n0 *-- "1..*" n3
  n3 *-- "1" n4
  n3 *-- "0..1" n5
```

### General description

A dropdown menu is a button that opens a list of actions. It hides less common actions to keep the screen simple.

#### Use cases

- Grouping secondary actions on a record.
- Account or user menus.
- An 'Add' button with several kinds.

#### When not to use it

- Choosing a value for a field: use a select.
- The main action: show it as a visible button.

#### Best practices

- Make the menu work with the keyboard.
- Put destructive items last.
- Use short verb labels.
- Close on Escape and return focus.

### When to use

- More than two secondary actions on an object; account menus; 'Add' menus with several kinds.

### When not to use

- Choosing a value: use a select or dropdown select.
- The one main action: show it as a button.

### How to use

- `<div class="orca-anchor">` with `<button class="orca-button" type="button" aria-haspopup="menu" aria-expanded="false" aria-controls="m1" data-orca-menu>` and `<ul class="orca-popover" role="menu" id="m1" hidden>`.
- Items are dropdown items. Group with `.orca-menu__separator` and `.orca-menu__group` labels; put destructive items last.
- `orca-popover--end` aligns it to the button's end edge; `--up` opens upwards near the bottom of the screen.

### Accessibility

- orca.js: Enter/Space/Down open on the first item, Up on the last; arrows move; Escape closes and returns focus.

#### Example: Actions menu

```django
<div class="orca-anchor">
  <button class="orca-button" type="button" aria-haspopup="menu" aria-expanded="false" aria-controls="dm-1" data-orca-menu>
    Actions
    {% icon "chevron-down" %}
  </button>
  <ul class="orca-popover" role="menu" id="dm-1" hidden>
    <li role="none">
      <button class="orca-menu__item" role="menuitem" type="button">
        {% icon "edit" %}
        Rename
      </button>
    </li>
    <li role="none">
      <button class="orca-menu__item" role="menuitem" type="button">
        {% icon "copy" %}
        Duplicate
      </button>
    </li>
    <li role="none">
      <a class="orca-menu__item" role="menuitem" href="#">
        {% icon "external-link" %}
        Open stream
      </a>
    </li>
    <li role="separator" class="orca-menu__separator"></li>
    <li role="none">
      <button class="orca-menu__item orca-menu__item--danger" role="menuitem" type="button">
        {% icon "delete" %}
        Delete
      </button>
    </li>
  </ul>
</div>
```

**Classes:** `.orca-anchor`, `.orca-popover`, `.orca-popover--end`, `.orca-popover--up`, `.orca-menu__separator`, `.orca-menu__group`

**Tokens:** `--orca-layer-dropdown`, `--orca-space-2`, `--orca-space-4`, `--orca-bg-elevated`, `--orca-text`, `--orca-shadow-elevated`, `--orca-hairline`, `--orca-border-weak`, `--orca-space-8`, `--orca-space-16`, `--orca-type-label`, `--orca-text-muted`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Hick's law: fewer, clearer choices mean faster decisions; Practical UI S04: Reveal secondary information when needed; Jakob's law: work the way products people already know work

**ORCA guide items covered:** Dropdown menu

---

## Copy button

`id: copy-button` · level: complex components · source: ORCA

A value with a Copy button that confirms 'Copied' in place and for screen readers.

Built from: `button`

Composition: A value with a Copy button that confirms 'Copied' in place and for screen readers. Copy button is a complex component composed of 1 primitive: Button. It is complex rather than simple because it needs orca.js (data-orca-copy and data-orca-copy-label).

```mermaid
classDiagram
  direction LR
  class n0["Copy button"] {
    <<complex component>>
  }
  class n1["Button"] {
    <<primitive>>
  }
  n0 *-- "1" n1
```

### General description

A copy button copies a value to the clipboard in one click and confirms that it worked.

#### Use cases

- Copying API keys, links or IDs.
- Copying commands or addresses.
- Avoiding typing mistakes with exact values.

#### When not to use it

- Long documents: offer a download instead.
- Secrets that must not be shown: do not display them.

#### Best practices

- Show the value next to the button.
- Confirm with 'Copied' and announce it to screen readers.
- Give a fallback if the clipboard is blocked.
- Keep the label clear.

### When to use

- IDs, API keys, addresses, links, commands.

### How to use

- `<div class="orca-copy"><code class="orca-copy__value" id="v1">…</code><button class="orca-button" type="button" data-orca-copy="v1">{% icon "copy" class="orca-icon--copy" %}{% icon "check" class="orca-icon--copied" %}<span data-orca-copy-label>Copy</span></button></div>`.
- For 1.5 s the label reads 'Copied', the copy icon becomes a check mark and the change is announced. Where the clipboard is blocked, the value is selected instead.

#### Example: Copy a stream address

```django
<div class="orca-copy">
  <code class="orca-copy__value" id="cp-1">https://media.example.com/v/4821</code>
  <button class="orca-button" type="button" data-orca-copy="cp-1">
    {% icon "copy" class="orca-icon--copy" %}
    {% icon "check" class="orca-icon--copied" %}
    <span data-orca-copy-label>Copy</span>
  </button>
</div>
```

**Classes:** `.orca-copy`, `.orca-copy__value`, `.orca-icon--copy`, `.orca-icon--copied`

**Tokens:** `--orca-space-12`, `--orca-bg-code`, `--orca-hairline`, `--orca-border`, `--orca-type-code`, `--orca-positive`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Doherty threshold: respond within 400 ms; show progress for anything slower; Tesler's law: move unavoidable complexity from the user to the system

**ORCA guide items covered:** Copy button (copied confirmation)

---

## Record actions

`id: record-actions` · level: complex components · source: Tangerine

On a record's page: one visible main action and a 'More actions' menu for the rest.

Built from: `icon-button`, `dropdown-menu`

Composition: On a record's page: one visible main action and a 'More actions' menu for the rest. Record actions is a complex component composed of 2 parts: Icon button and Dropdown menu. Dropdown menu is itself composed of Popover surface, Button and Dropdown item. It is complex rather than simple because it needs orca.js (data-orca-menu) and the complex component Dropdown menu. Altogether it comes down to 5 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Record actions"] {
    <<complex component>>
  }
  class n1["Icon button"] {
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
  n0 *-- "1" n2
  n2 *-- "1" n3
  n2 *-- "1" n4
  n2 *-- "1..*" n5
  n5 *-- "1" n6
  n5 *-- "0..1" n7
```

### General description

Record actions put the main action of a record in view and tuck the others into a 'More actions' menu.

#### Use cases

- The header of a detail page.
- A card with several actions.
- Keeping a toolbar simple.

#### When not to use it

- Records with one action: show only a button.
- Many equal actions: consider a toolbar.

#### Best practices

- Show one main action.
- Name the record in the menu button's label.
- Put destructive actions last.
- Ask before destructive actions.

### When to use

- The header of detail pages and cards with several actions.

### How to use

- `<div class="orca-record-actions">` with the main action as a button and an icon button (`aria-label="More actions for Entrance A"`) opening a dropdown menu.
- Destructive actions go last in the menu and ask for confirmation.

#### Example: Record actions

```django
<div class="orca-record-actions orca-anchor">
  <a class="orca-button" href="#">
    {% icon "edit" %}
    Edit video
  </a>
  <button class="orca-icon-button orca-icon-button--outlined" type="button" aria-label="More actions for Entrance A" aria-haspopup="menu" aria-expanded="false" aria-controls="ra-menu" data-orca-menu>
    {% icon "more" %}
  </button>
  <ul class="orca-popover orca-popover--end" role="menu" id="ra-menu" hidden>
    <li role="none">
      <button class="orca-menu__item" role="menuitem" type="button">
        {% icon "pin" %}
        Pin to dashboard
      </button>
    </li>
    <li role="none">
      <button class="orca-menu__item" role="menuitem" type="button">
        {% icon "restart" %}
        Restart stream
      </button>
    </li>
    <li role="separator" class="orca-menu__separator"></li>
    <li role="none">
      <button class="orca-menu__item orca-menu__item--danger" role="menuitem" type="button">
        {% icon "delete" %}
        Delete video
      </button>
    </li>
  </ul>
</div>
```

**Classes:** `.orca-record-actions`

**Tokens:** `--orca-space-4`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Hick's law: fewer, clearer choices mean faster decisions; Practical UI B03: One primary action; Practical UI B13: Scale friction to the consequence

**ORCA guide items covered:** Record actions (one button + overflow menu)

---

## Row actions

`id: row-actions` · level: complex components · source: ORCA

Small actions at the end of a table row: one or two ghost buttons and an overflow menu.

Built from: `icon-button`, `dropdown-menu`

Composition: Small actions at the end of a table row: one or two ghost buttons and an overflow menu. Row actions is a complex component composed of 2 parts: Icon button and Dropdown menu. Icon button and Dropdown menu are optional (0..1). Dropdown menu is itself composed of Popover surface, Button and Dropdown item. It is complex rather than simple because it needs orca.js (data-orca-menu) and the complex component Dropdown menu. Altogether it comes down to 5 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Row actions"] {
    <<complex component>>
  }
  class n1["Icon button"] {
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
  n0 *-- "0..1" n1
  n0 *-- "0..1" n2
  n2 *-- "1" n3
  n2 *-- "1" n4
  n2 *-- "1..*" n5
  n5 *-- "1" n6
  n5 *-- "0..1" n7
```

### General description

Row actions are small buttons at the end of a table row that act on that row, with extra actions in a menu.

#### Use cases

- Editing or viewing a row.
- Opening a menu of more actions.
- Acting on a row without leaving the table.

#### When not to use it

- Actions for many rows at once: use bulk selection.
- Hover-only actions: they fail on touch screens and keyboards.

#### Best practices

- Show at most two actions.
- Name the row in each button's label.
- Keep actions always visible.
- Use a quiet button style.

### When to use

- The last column of data tables.

### How to use

- `<td><div class="orca-row-actions">` with `orca-button--ghost orca-button--sm` buttons or icon buttons whose `aria-label` names the row ('Edit Entrance A').
- At most two visible actions; the rest in a menu.

#### Example: In a row

```django
<table class="orca-table" style="max-width: 32rem">
  <tbody>
    <tr>
      <td>Entrance A</td>
      <td>
        <span class="orca-status"><span class="orca-dot orca-dot--positive"></span>Online</span>
      </td>
      <td>
        <div class="orca-row-actions orca-anchor">
          <a class="orca-button orca-button--ghost orca-button--sm" href="#">Edit</a>
          <button class="orca-icon-button orca-icon-button--sm" type="button" aria-label="More actions for Entrance A" aria-haspopup="menu" aria-expanded="false" aria-controls="rwa-menu" data-orca-menu>
            {% icon "more" %}
          </button>
          <ul class="orca-popover orca-popover--end" role="menu" id="rwa-menu" hidden>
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
      </td>
    </tr>
  </tbody>
</table>
```

#### Example: Two visible actions, no menu

```django
<table class="orca-table" style="max-width: 32rem">
  <tbody>
    <tr>
      <td>Gate 1</td>
      <td>
        <div class="orca-row-actions">
          <a class="orca-button orca-button--ghost orca-button--sm" href="#">Edit</a>
          <button class="orca-button orca-button--ghost orca-button--sm" type="button">Disable</button>
        </div>
      </td>
    </tr>
  </tbody>
</table>
```

**Classes:** `.orca-row-actions`

**Tokens:** `--orca-space-4`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Practical UI L14: Reduce travel between related actions; Practical UI B05: Keep low-priority actions quieter; Fitts's law: big, close, well-spaced targets are faster and safer

**ORCA guide items covered:** Row actions

---
