# Form controls and editors

Controls that need orca.js: dropdown selects, comboboxes, pickers for long lists, one-time codes, repeating rows, rich text and zone editors.

## Multi-picker

`id: multi-picker` · level: complex components · source: Tangerine

A dropdown with a filter and a checkbox list, showing the chosen values as removable tags.

Built from: `checkbox`, `search-input`, `tag`, `icon`, `button`, `text-input`, `button-size`, `link-action`, `popover`

Composition: A dropdown with a filter and a checkbox list, showing the chosen values as removable tags. Multi-picker is a complex component composed of 9 primitives: Checkbox, Search input, Tag, Icon, Button, Text input, Button sizes, Link (tertiary action) and Popover surface. Checkbox, Tag, Icon and Button come one or more times (1..*); every other part is there exactly once (1). It is complex rather than simple because it needs orca.js (data-orca-filter-list).

```mermaid
classDiagram
  direction LR
  class n0["Multi-picker"] {
    <<complex component>>
  }
  class n1["Checkbox"] {
    <<primitive>>
  }
  class n2["Search input"] {
    <<primitive>>
  }
  class n3["Tag"] {
    <<primitive>>
  }
  class n4["Icon"] {
    <<primitive>>
  }
  class n5["Button"] {
    <<primitive>>
  }
  class n6["Text input"] {
    <<primitive>>
  }
  class n7["Button sizes"] {
    <<primitive>>
  }
  class n8["Link (tertiary action)"] {
    <<primitive>>
  }
  class n9["Popover surface"] {
    <<primitive>>
  }
  n0 *-- "1..*" n1
  n0 *-- "1" n2
  n0 *-- "1..*" n3
  n0 *-- "1..*" n4
  n0 *-- "1..*" n5
  n0 *-- "1" n6
  n0 *-- "1" n7
  n0 *-- "1" n8
  n0 *-- "1" n9
```

### General description

A dropdown that lets people filter a long list and tick several items. The chosen items appear as tags that can be removed.

#### Use cases

- Assigning several people or teams to a task.
- Choosing multiple categories or tags for an item.
- Selecting several sites, devices or products from a long list.

#### When not to use it

- For a short list that fits on screen, use a checkbox group instead.
- For picking only one item, use a select or searchable dropdown.

#### Best practices

- Add a filter box when the list has more than about 10 items.
- Show chosen items as removable tags so they stay visible.
- Summarize the selection in the button, such as the number chosen.
- Provide Clear and Done buttons inside the list.
- Make every option reachable and selectable by keyboard.

### When to use

- Choosing several known items from 10 to a few hundred: videos, sites, people.

### When not to use

- A short list that fits on screen: use a checkbox group.

### How to use

- `<details class="orca-multipicker">` with `<summary class="orca-picker-btn">` (value text + chevron) and a panel `.orca-popover.orca-multipicker__panel`.
- Inside the panel: a filter input with `data-orca-filter-list`, a `.orca-multipicker__list` of checkboxes, and `.orca-multipicker__foot` with Clear and Done.
- Below: `.orca-multipicker__tags` with a removable tag per chosen value. Summary text: '3 videos', not a long list.
- Use `.orca-picker-btn__value--placeholder` until a value is selected.

#### Example: Multi-picker

```django
<div style="max-width: 20rem">
  <p class="orca-label" id="mp-label">Videos</p>
  <details class="orca-multipicker" open>
    <summary class="orca-picker-btn" aria-labelledby="mp-label mp-value">
      <span class="orca-picker-btn__value" id="mp-value">2 videos</span>
      {% icon "chevron-down" %}
    </summary>
    <div class="orca-popover orca-multipicker__panel" style="position: static; box-shadow: var(--orca-shadow-elevated)">
      <div class="orca-search">
        {% icon "search" %}
        <input class="orca-input orca-input--dense" type="search" placeholder="Filter" aria-label="Filter videos" data-orca-filter-list="mp-list">
      </div>
      <ul class="orca-multipicker__list" id="mp-list">
        <li>
          <label class="orca-check"><input type="checkbox" checked><span class="orca-check__box"></span>Entrance A</label>
        </li>
        <li>
          <label class="orca-check"><input type="checkbox" checked><span class="orca-check__box"></span>Entrance B</label>
        </li>
        <li>
          <label class="orca-check"><input type="checkbox"><span class="orca-check__box"></span>Loading dock</label>
        </li>
      </ul>
      <div class="orca-multipicker__foot">
        <button class="orca-button orca-button--link" type="button">Clear</button>
        <button class="orca-button orca-button--dense" type="button">Done</button>
      </div>
    </div>
  </details>
  <div class="orca-multipicker__tags">
    <span class="orca-tag">
      <span class="orca-tag__text">Entrance A</span>
      <button class="orca-tag__remove" type="button" aria-label="Remove Entrance A">
        {% icon "close" %}
      </button>
    </span>
    <span class="orca-tag">
      <span class="orca-tag__text">Entrance B</span>
      <button class="orca-tag__remove" type="button" aria-label="Remove Entrance B">
        {% icon "close" %}
      </button>
    </span>
  </div>
</div>
```

**Classes:** `.orca-multipicker`, `.orca-multipicker__panel`, `.orca-multipicker__list`, `.orca-multipicker__foot`, `.orca-multipicker__tags`, `.orca-picker-btn`, `.orca-picker-btn__value`, `.orca-picker-btn__value--placeholder`

**Tokens:** `--orca-space-8`, `--orca-space-4`, `--orca-bg-hover`, `--orca-hairline`, `--orca-border-weak`, `--orca-control-md`, `--orca-space-16`, `--orca-bg-input`, `--orca-text`, `--orca-radius-none`, `--orca-type-body`, `--orca-duration-fast`, `--orca-ease-out`, `--orca-bg-active`, `--orca-negative-bg`, `--orca-control-lg`, `--orca-text-muted`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Practical UI R12: Autocomplete for long lists; Practical UI S06: Make essential content visible or discoverable; Hick's law: fewer, clearer choices mean faster decisions

**ORCA guide items covered:** Multi-picker

---

## Language switcher

`id: language-switcher` · level: complex components · source: ORCA

A select of languages, each named in its own language, posting to Django's set_language view.

Built from: `select`, `button`, `icon`, `label`, `sr-only`

Composition: A select of languages, each named in its own language, posting to Django's set_language view. Language switcher is a complex component composed of 5 primitives: Select (native), Button, Icon, Label and Screen-reader-only text. It is complex rather than simple because it needs orca.js (data-orca-autosubmit) and server code.

```mermaid
classDiagram
  direction LR
  class n0["Language switcher"] {
    <<complex component>>
  }
  class n1["Select (native)"] {
    <<primitive>>
  }
  class n2["Button"] {
    <<primitive>>
  }
  class n3["Icon"] {
    <<primitive>>
  }
  class n4["Label"] {
    <<primitive>>
  }
  class n5["Screen-reader-only text"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
  n0 *-- "1" n3
  n0 *-- "1" n4
  n0 *-- "1" n5
```

### General description

A control that lets people change the language of a site or app. Each language is shown in its own name.

#### Use cases

- Letting visitors switch a site between supported languages.
- Setting the interface language in an account menu.
- Offering translations in a footer of a public website.

#### When not to use it

- Do not guess language from location alone; offer a choice as well.
- For a site in one language, leave the switcher out.

#### Best practices

- Write each language in its own language, such as Deutsch or Français.
- Do not use flags, since one flag does not stand for one language.
- Place it in a predictable spot, such as the header or footer.
- Keep the person on the same page after switching.
- Mark each option with its language code so screen readers read it correctly.

### When to use

- Products in two or more languages; place it in the user menu or footer.

### How to use

- `<form action="{% url 'set_language' %}" method="post">` with csrf, a `next` hidden input and a select of `LANGUAGES` showing `language.name_local`.
- Add `data-orca-autosubmit` to the select and keep a visible Change button inside `<noscript>`.
- Add `lang` to each option so screen readers pronounce names correctly.

#### Example: Language switcher

```django
<form class="orca-row" method="post" action="#" onsubmit="return false">
  <label class="orca-label" for="lang" style="margin: 0">
    {% icon "website" %}
    <span class="orca-sr-only">Language</span>
  </label>
  <select class="orca-select orca-select--dense" id="lang" name="language" style="width: auto" data-orca-autosubmit>
    <option value="en" lang="en" selected>English</option>
    <option value="fr" lang="fr">Français</option>
    <option value="de" lang="de">Deutsch</option>
    <option value="ar" lang="ar">العربية</option>
  </select>
  <noscript>
    <button class="orca-button orca-button--dense" type="submit">Change</button>
  </noscript>
</form>
```

### Server code

What your views, forms, URLs or settings provide for this element.

#### URLs and settings

```python
# project/urls.py — Django's set_language view receives the switcher's form
from django.urls import include, path

urlpatterns = [
    path("i18n/", include("django.conf.urls.i18n")),   # the form posts to {% url 'set_language' %}
]

# project/settings.py
MIDDLEWARE = [
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.locale.LocaleMiddleware",      # after sessions, before common
    "django.middleware.common.CommonMiddleware",
]
LANGUAGES = [("en", "English"), ("fr", "Français"), ("de", "Deutsch")]
```

**Classes:** `.orca-row`

**Tokens:** `--orca-space-8`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Jakob's law: work the way products people already know work; Postel's law: accept varied input, output reliable and accessible UI

**ORCA guide items covered:** Language switcher

---

## Filter button

`id: filter-button` · level: complex components · source: ORCA

A button that opens the filters, showing how many are active.

Built from: `button`, `count-badge`, `icon`, `sr-only`

Composition: A button that opens the filters, showing how many are active. Filter button is a complex component composed of 4 primitives: Button, Count badge, Icon and Screen-reader-only text. It is complex rather than simple because it needs orca.js (data-orca-disclose).

```mermaid
classDiagram
  direction LR
  class n0["Filter button"] {
    <<complex component>>
  }
  class n1["Button"] {
    <<primitive>>
  }
  class n2["Count badge"] {
    <<primitive>>
  }
  class n3["Icon"] {
    <<primitive>>
  }
  class n4["Screen-reader-only text"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
  n0 *-- "1" n3
  n0 *-- "1" n4
```

### General description

A button that opens a panel of filters and shows how many are active. It keeps the page simple until filters are needed.

#### Use cases

- Narrowing a product or record list by many attributes.
- Showing advanced filters that do not fit in a toolbar.
- Telling people at a glance that a list is already filtered.

#### When not to use it

- For one or two simple filters, show them directly instead of hiding them.
- For free-text narrowing, use a search field.

#### Best practices

- Show the number of active filters on the button.
- Show active filters as removable tags outside the panel.
- Offer a clear all option.
- Tell the person how many results the filters give.
- Announce the open or closed state to assistive technology.

### When to use

- Lists with more filters than fit in the toolbar.

### How to use

- `<button class="orca-button" type="button" aria-expanded="false" aria-controls="filters" data-orca-disclose>{% icon "filter" %}Filters<span class="orca-count orca-count--accent">2</span></button>`.
- Explain the count to screen readers: `<span class="orca-sr-only">, 2 active</span>`.
- Also show active filters as removable tags with a Clear all link.

#### Example: Filter button with panel

```django
<button class="orca-button" type="button" aria-expanded="false" aria-controls="fb-panel" data-orca-disclose>
  {% icon "filter" %}
  Filters
  <span class="orca-count orca-count--accent" aria-hidden="true">2</span>
  <span class="orca-sr-only">, 2 active</span>
</button>
<div id="fb-panel" hidden style="margin-top: var(--orca-space-8); padding: var(--orca-space-16); background: var(--orca-bg-alt)">
  <label class="orca-check"><input type="checkbox" checked><span class="orca-check__box"></span>Online only</label>
</div>
```

**Classes:** `.orca-button`, `.orca-count--accent`

**Tokens:** `--orca-control-md`, `--orca-border-width`, `--orca-space-8`, `--orca-space-24`, `--orca-border-strong`, `--orca-radius-none`, `--orca-bg`, `--orca-text`, `--orca-type-body`, `--orca-weight-medium`, `--orca-duration-snap`, `--orca-ease-in`, `--orca-bg-hover`, `--orca-bg-active`, `--orca-neutral-bg`, `--orca-neutral-bg-hover`, `--orca-neutral-bg-active`, `--orca-opacity-disabled`, `--orca-space-4`, `--orca-control-lg`, `--orca-accent`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Practical UI S04: Reveal secondary information when needed; Hick's law: fewer, clearer choices mean faster decisions; Practical UI S06: Make essential content visible or discoverable

**Related:** `table-toolbar`

**ORCA guide items covered:** Filter button

---

## Dropdown select (picker)

`id: dropdown-select` · level: complex components · source: Tangerine

A select-style button that opens a listbox whose options can have a description.

Built from: `popover`, `icon`, `label`

Composition: A select-style button that opens a listbox whose options can have a description. Dropdown select (picker) is a complex component composed of 3 primitives: Popover surface, Icon and Label. It is complex rather than simple because it needs orca.js (data-orca-listbox and data-orca-listbox-wrap).

```mermaid
classDiagram
  direction LR
  class n0["Dropdown select (picker)"] {
    <<complex component>>
  }
  class n1["Popover surface"] {
    <<primitive>>
  }
  class n2["Icon"] {
    <<primitive>>
  }
  class n3["Label"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
  n0 *-- "1" n3
```

### General description

A button that opens a list of options, where each option can include a short description or icon.

#### Use cases

- Choosing a role and seeing what each role can do.
- Picking a plan with a line explaining its limits.
- Selecting an option that needs a second line to tell it apart.

#### When not to use it

- When options are plain words, use the native select; it works better everywhere.
- When people must compare choices side by side, use radio buttons.

#### Best practices

- Keep the list to a manageable length, often 5 to 15 options.
- Show the current choice on the button.
- Support arrow keys, Enter and Escape.
- Return focus to the button when the list closes.
- Keep descriptions short and written in plain words.

### When to use

- 5–15 options that need a description or an icon to tell them apart.

### When not to use

- Plain options: the native select is more robust.
- Choices to compare side by side: use radio cards or a choice group.

### How to use

- Wrapper `.orca-anchor.orca-anchor--block` with `data-orca-listbox-wrap`; button `.orca-picker-btn` with `data-orca-listbox`, `aria-haspopup="listbox"`, `aria-expanded`, `aria-controls`; a hidden input carrying the value.
- List: `<ul class="orca-popover" role="listbox" hidden>` with `<li class="orca-option" role="option" tabindex="-1" data-value=…>`.
- orca.js handles click, arrow keys, Home/End, Enter, Escape and returning focus.

### Accessibility

- Name the button by its visible label and value: `aria-labelledby="label-id value-id"`.

#### Example: Role picker

```django
<div class="orca-anchor orca-anchor--block" data-orca-listbox-wrap style="max-width: 20rem">
  <span class="orca-label" id="dd-label">Role</span>
  <button class="orca-picker-btn" type="button" data-orca-listbox aria-haspopup="listbox" aria-expanded="false" aria-controls="dd-list" aria-labelledby="dd-label dd-value">
    <span class="orca-picker-btn__value" id="dd-value">Viewer</span>
    {% icon "chevron-down" %}
  </button>
  <input type="hidden" name="role" value="viewer">
  <ul class="orca-popover" id="dd-list" role="listbox" aria-labelledby="dd-label" hidden>
    <li class="orca-option" role="option" tabindex="-1" data-value="viewer" data-label="Viewer" aria-selected="true">
      <span class="orca-option__text">Viewer<span class="orca-option__desc">Sees dashboards and reports.</span></span>
    </li>
    <li class="orca-option" role="option" tabindex="-1" data-value="operator" data-label="Operator" aria-selected="false">
      <span class="orca-option__text">Operator<span class="orca-option__desc">Also manages videos and runs.</span></span>
    </li>
    <li class="orca-option" role="option" tabindex="-1" data-value="admin" data-label="Administrator" aria-selected="false">
      <span class="orca-option__text">Administrator<span class="orca-option__desc">Also manages users and settings.</span></span>
    </li>
  </ul>
</div>
```

**Classes:** `.orca-picker-btn`, `.orca-picker-btn__value`, `.orca-picker-btn__value--placeholder`, `.orca-popover`, `.orca-option`, `.orca-option__text`, `.orca-option__desc`, `.orca-anchor`

**Tokens:** `--orca-control-md`, `--orca-space-8`, `--orca-space-16`, `--orca-bg-input`, `--orca-text`, `--orca-radius-none`, `--orca-type-body`, `--orca-duration-fast`, `--orca-ease-out`, `--orca-bg-hover`, `--orca-bg-active`, `--orca-negative-bg`, `--orca-control-lg`, `--orca-text-muted`, `--orca-layer-dropdown`, `--orca-space-2`, `--orca-space-4`, `--orca-bg-elevated`, `--orca-shadow-elevated`, `--orca-focus-width`, `--orca-focus`, `--orca-weight-strong`, `--orca-accent`, `--orca-opacity-disabled`, `--orca-type-detail`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Jakob's law: work the way products people already know work; Practical UI R12: Autocomplete for long lists; Hick's law: fewer, clearer choices mean faster decisions

**ORCA guide items covered:** Dropdown select (picker)

---

## Combobox (autocomplete)

`id: combobox` · level: complex components · source: ORCA

A text input that suggests matching options as people type. The value must be one of them.

Built from: `popover`, `sr-only`, `form-field`

Composition: A text input that suggests matching options as people type. The value must be one of them. Combobox (autocomplete) is a complex component composed of 3 parts: Popover surface, Screen-reader-only text and Form field. Form field is itself composed of Label, Required marker, Help text, Error text, Text input and 3 more. It is complex rather than simple because it needs orca.js (data-orca-combobox and 2 more). Altogether it comes down to 10 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Combobox (autocomplete)"] {
    <<complex component>>
  }
  class n1["Popover surface"] {
    <<primitive>>
  }
  class n2["Screen-reader-only text"] {
    <<primitive>>
  }
  class n3["Form field"] {
    <<simple component>>
  }
  class n4["Label"] {
    <<primitive>>
  }
  class n5["Required marker"] {
    <<primitive>>
  }
  class n6["Help text"] {
    <<primitive>>
  }
  class n7["Error text"] {
    <<primitive>>
  }
  class n8["Text input"] {
    <<primitive>>
  }
  class n9["Select (native)"] {
    <<primitive>>
  }
  class n10["Textarea"] {
    <<primitive>>
  }
  class n11["Icon"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
  n0 *-- "1" n3
  n3 *-- "1" n4
  n3 *-- "0..1" n5
  n3 *-- "0..1" n6
  n3 *-- "0..1" n7
  n3 *-- "0..1" n8
  n3 *-- "0..1" n9
  n3 *-- "0..1" n10
  n3 *-- "0..1" n11
```

### General description

A text box that suggests matching options as people type. The final value must be one of the suggestions.

#### Use cases

- Choosing a country, city or person from a long list.
- Finding a product or record by typing part of its name.
- Selecting an item when people know its name already.

#### When not to use it

- For short lists of about 15 items or fewer, use a normal select.
- When any text is allowed, use a plain input with optional suggestions.

#### Best practices

- Start suggesting after one or two typed letters.
- Highlight the part of each suggestion that matches the typed text.
- Show no more than about 10 suggestions at a time.
- Support arrow keys, Enter and Escape.
- Show a clear message when nothing matches.

### When to use

- Choosing one item from a long known list: a country, a video, a person, a product.

### When not to use

- Free text with optional hints: use auto-suggest.
- Fewer than about 15 options: a select.

### How to use

- Wrapper `.orca-combobox` with `data-orca-combobox-wrap`; `<input class="orca-input" role="combobox" aria-autocomplete="list" aria-expanded="false" aria-controls="list-id" data-orca-combobox>` and a hidden input for the value.
- Options `<li class="orca-option" role="option" id=… data-value=…>` in a hidden `.orca-popover` listbox; show at most 10.
- Server results: swap the listbox content with htmx (`hx-get`, `hx-trigger="input changed delay:300ms"`, `hx-target`).
- Add a status element (`data-orca-status`) to announce the number of suggestions.

### Accessibility

- Keyboard: Down opens and moves, Enter picks, Escape closes then clears; focus stays in the input (`aria-activedescendant`).

#### Example: Country

```django
<div class="orca-field orca-combobox" data-orca-combobox-wrap style="max-width: 20rem">
  <label class="orca-label" for="cb-in">Country</label>
  <input class="orca-input" id="cb-in" role="combobox" aria-autocomplete="list" aria-expanded="false" aria-controls="cb-list" autocomplete="off" data-orca-combobox data-orca-status="cb-status">
  <input type="hidden" name="country">
  <ul class="orca-popover" id="cb-list" role="listbox" aria-label="Countries" hidden style="top: 100%">
    <li class="orca-option" role="option" id="cb-1" data-value="DZ">Algeria</li>
    <li class="orca-option" role="option" id="cb-2" data-value="BE">Belgium</li>
    <li class="orca-option" role="option" id="cb-3" data-value="CA">Canada</li>
    <li class="orca-option" role="option" id="cb-4" data-value="FR">France</li>
    <li class="orca-option" role="option" id="cb-5" data-value="DE">Germany</li>
    <li class="orca-option" role="option" id="cb-6" data-value="MA">Morocco</li>
    <li class="orca-option" role="option" id="cb-7" data-value="TN">Tunisia</li>
    <li class="orca-popover__empty" hidden>No country matches. Check the spelling.</li>
  </ul>
  <span class="orca-sr-only" id="cb-status" role="status"></span>
</div>
```

**Classes:** `.orca-combobox`, `.orca-popover`, `.orca-option`, `.orca-popover__empty`

**Tokens:** `--orca-layer-dropdown`, `--orca-space-2`, `--orca-space-4`, `--orca-bg-elevated`, `--orca-text`, `--orca-shadow-elevated`, `--orca-space-8`, `--orca-control-md`, `--orca-space-16`, `--orca-type-body`, `--orca-bg-hover`, `--orca-focus-width`, `--orca-focus`, `--orca-weight-strong`, `--orca-accent`, `--orca-opacity-disabled`, `--orca-control-lg`, `--orca-type-detail`, `--orca-text-muted`

**Principles applied:** Practical UI R12: Autocomplete for long lists; Hick's law: fewer, clearer choices mean faster decisions; Doherty threshold: respond within 400 ms; show progress for anything slower

**Related:** `auto-suggest`

**ORCA guide items covered:** Combobox (input + suggestions); Autocomplete input

---

## OTP input

`id: otp-input` · level: complex components · source: ORCA

A one-time-code field: label, digit boxes, hint, error and a resend link.

Built from: `otp-digit`, `help-text`, `countdown-label`, `button`, `text-input`, `label`, `link-action`, `small-text`

Composition: A one-time-code field: label, digit boxes, hint, error and a resend link. OTP input is a complex component composed of 8 primitives: OTP digit box, Help text, Countdown label, Button, Text input, Label, Link (tertiary action) and Small text. OTP digit box and Text input come one or more times (1..*); every other part is there exactly once (1). It is complex rather than simple because it needs orca.js (data-orca-otp).

```mermaid
classDiagram
  direction LR
  class n0["OTP input"] {
    <<complex component>>
  }
  class n1["OTP digit box"] {
    <<primitive>>
  }
  class n2["Help text"] {
    <<primitive>>
  }
  class n3["Countdown label"] {
    <<primitive>>
  }
  class n4["Button"] {
    <<primitive>>
  }
  class n5["Text input"] {
    <<primitive>>
  }
  class n6["Label"] {
    <<primitive>>
  }
  class n7["Link (tertiary action)"] {
    <<primitive>>
  }
  class n8["Small text"] {
    <<primitive>>
  }
  n0 *-- "1..*" n1
  n0 *-- "1" n2
  n0 *-- "1" n3
  n0 *-- "1" n4
  n0 *-- "1..*" n5
  n0 *-- "1" n6
  n0 *-- "1" n7
  n0 *-- "1" n8
```

### General description

A set of boxes for typing a one-time code, such as a six-digit number sent by text or email to confirm identity.

#### Use cases

- Confirming a login with two-step verification.
- Verifying a phone number or email address.
- Approving a sensitive action such as a payment.

#### When not to use it

- For long passwords, use a password field; codes are meant to be short and single-use.
- Do not use codes where a simpler check would do.

#### Best practices

- Tell people where the code was sent and how long it lasts.
- Allow pasting the whole code and browser autofill.
- Offer a Send a new code option after a short wait.
- Show errors that say whether the code was wrong or expired.
- Use a numeric keypad on phones.

### When to use

- Verification and two-factor steps.

### How to use

- `<fieldset class="orca-otp">` with the legend, help ('We sent a 6-digit code to …'), the OTP digit boxes (`data-orca-otp`), errors above the boxes and a 'Send a new code' button after the countdown.
- Auto-submit on the last digit only if the server answers in under a second.

#### Example: Verification code

```django
<fieldset class="orca-choice-group" aria-describedby="otp-help">
  <legend class="orca-label">Verification code</legend>
  <div class="orca-help" id="otp-help">We sent a 6-digit code to a••••@acme.com. It expires in <span class="orca-countdown" role="timer">9:41</span>.</div>
  <div class="orca-row" data-orca-otp>
    {% for i in "123456" %}
      <input class="orca-input orca-otp-digit" inputmode="numeric" maxlength="1" aria-label="Digit {{ i }} of 6"{% if forloop.first %} autocomplete="one-time-code"{% endif %}>
    {% endfor %}
  </div>
  <p class="orca-small">Didn't get it? <button class="orca-button orca-button--link" type="button">Send a new code</button></p>
</fieldset>
```

**Classes:** `.orca-choice-group`, `.orca-row`

**Tokens:** `--orca-space-8`, `--orca-negative`

**Principles applied:** Peak–end rule: people judge an experience by its peak and its end; Tesler's law: move unavoidable complexity from the user to the system; Postel's law: accept varied input, output reliable and accessible UI

**ORCA guide items covered:** OTP input

---

## Property row

`id: property-row` · level: complex components · source: ORCA

An editable key and value pair with a remove button, repeated to edit free-form properties.

Built from: `text-input`, `icon-button`, `label`, `icon`

Composition: An editable key and value pair with a remove button, repeated to edit free-form properties. Property row is a complex component composed of 4 primitives: Text input, Icon button, Label and Icon. Text input and Label come one or more times (1..*); every other part is there exactly once (1). It is complex rather than simple because it needs orca.js (data-orca-add-row and 3 more) and server code.

```mermaid
classDiagram
  direction LR
  class n0["Property row"] {
    <<complex component>>
  }
  class n1["Text input"] {
    <<primitive>>
  }
  class n2["Icon button"] {
    <<primitive>>
  }
  class n3["Label"] {
    <<primitive>>
  }
  class n4["Icon"] {
    <<primitive>>
  }
  n0 *-- "1..*" n1
  n0 *-- "1" n2
  n0 *-- "1..*" n3
  n0 *-- "1" n4
```

### General description

A row with an editable name and value and a remove button, repeated so people can add their own custom fields. It handles lists that vary in length.

#### Use cases

- Editing custom properties or labels.
- Adding request headers or environment values.
- Entering metadata with no fixed set of fields.

#### When not to use it

- Known fixed fields; use ordinary form fields.
- Choosing from a set of allowed values; use select or checkboxes.

#### Best practices

- Give an Add button that is easy to find and clear.
- Name each remove button after the row, such as 'Remove property site-code'.
- Label both fields, even if the labels repeat.
- Check for empty or duplicate names before saving.

### When to use

- Custom properties, labels, HTTP headers, environment values.

### How to use

- `<div class="orca-property-rows" id=…>` of `<div class="orca-property-row" data-orca-row>` (key field, value field, remove icon button `data-orca-remove-row`).
- An add-row button with `data-orca-add-row="template-id"` clones a `<template>`; Django formsets: use `__prefix__` in the template and point `data-orca-total` at TOTAL_FORMS.
- Name the remove button after the key ('Remove property site-code').

#### Example: Properties

```django
<div class="orca-property-rows" id="pr-list">
  <div class="orca-property-row" data-orca-row>
    <div>
      <label class="orca-label" for="pr-k0">Key</label>
      <input class="orca-input" id="pr-k0" value="site-code">
    </div>
    <div>
      <label class="orca-label" for="pr-v0">Value</label>
      <input class="orca-input" id="pr-v0" value="NB-01">
    </div>
    <button class="orca-icon-button" type="button" aria-label="Remove property site-code" data-orca-remove-row>
      {% icon "delete" %}
    </button>
  </div>
</div>
<template id="pr-tpl">
  <div class="orca-property-row" data-orca-row>
    <div>
      <label class="orca-label" for="pr-k__prefix__">Key</label>
      <input class="orca-input" id="pr-k__prefix__">
    </div>
    <div>
      <label class="orca-label" for="pr-v__prefix__">Value</label>
      <input class="orca-input" id="pr-v__prefix__">
    </div>
    <button class="orca-icon-button" type="button" aria-label="Remove property" data-orca-remove-row>
      {% icon "delete" %}
    </button>
  </div>
</template>
<button class="orca-button orca-button--ghost" type="button" data-orca-add-row="pr-tpl" aria-controls="pr-list" style="margin-top: var(--orca-space-8)">
  {% icon "plus" %}
  Add property
</button>
```

### Server code

What your views, forms, URLs or settings provide for this element.

#### Formset

```python
# videos/forms.py
from django import forms

from .models import Chapter, Video

ChapterFormSet = forms.inlineformset_factory(
    Video, Chapter, fields=["title", "starts_at"], extra=0, can_delete=True,
)


# videos/views.py
from django.shortcuts import get_object_or_404, redirect, render

from .forms import ChapterFormSet
from .models import Video


def edit_chapters(request, pk):
    video = get_object_or_404(Video, pk=pk)
    formset = ChapterFormSet(request.POST or None, instance=video, prefix="chapters")
    if request.method == "POST" and formset.is_valid():
        formset.save()
        return redirect("video-detail", pk=video.pk)
    # Template: {{ formset.management_form }}, one [data-orca-row] per form, and a <template id="chapter-row">
    # holding {{ formset.empty_form }} (its names contain __prefix__). The add-row button points at it with
    # data-orca-add-row="chapter-row" and data-orca-total="id_chapters-TOTAL_FORMS".
    return render(request, "videos/chapters.html", {"video": video, "formset": formset})
```

**Classes:** `.orca-property-row`, `.orca-property-rows`

**Tokens:** `--orca-space-8`, `--orca-type-detail`, `--orca-space-4`, `--orca-space-12`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Tesler's law: move unavoidable complexity from the user to the system; Postel's law: accept varied input, output reliable and accessible UI

**ORCA guide items covered:** Property row (key, value, remove)

---

## Schedule editor

`id: schedule-editor` · level: complex components · source: Tangerine

A weekly schedule of rows (day, start, end) with presets, add and remove, and overlap checks.

Built from: `add-row-button`, `preset-buttons`, `text-input`, `schedule-row`

Composition: A weekly schedule of rows (day, start, end) with presets, add and remove, and overlap checks. Schedule editor is a complex component composed of 4 parts: Add-row button, Preset buttons, Text input and Schedule row. Text input comes one or more times (1..*); every other part is there exactly once (1). Add-row button is itself composed of Button and Icon. Preset buttons is itself composed of Tag. Schedule row is itself composed of Select (native), Time input, Remove-row button and Error text. Icon is used by more than one part, so it is drawn once, with a composition from each part that owns it. It is complex rather than simple because it needs orca.js (data-orca-add-row and 3 more), server code and the complex components Add-row button, Schedule row and Remove-row button. Altogether it comes down to 8 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Schedule editor"] {
    <<complex component>>
  }
  class n1["Add-row button"] {
    <<complex component>>
  }
  class n2["Button"] {
    <<primitive>>
  }
  class n3["Icon"] {
    <<primitive>>
  }
  class n4["Preset buttons"] {
    <<simple component>>
  }
  class n5["Tag"] {
    <<primitive>>
  }
  class n6["Text input"] {
    <<primitive>>
  }
  class n7["Schedule row"] {
    <<complex component>>
  }
  class n8["Select (native)"] {
    <<primitive>>
  }
  class n9["Time input"] {
    <<primitive>>
  }
  class n10["Remove-row button"] {
    <<complex component>>
  }
  class n11["Icon button"] {
    <<primitive>>
  }
  class n12["Error text"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n1 *-- "1" n2
  n1 *-- "1" n3
  n0 *-- "1" n4
  n4 *-- "1..*" n5
  n0 *-- "1..*" n6
  n0 *-- "1" n7
  n7 *-- "0..1" n8
  n7 *-- "1..*" n9
  n7 *-- "1" n10
  n10 *-- "1" n11
  n10 *-- "1" n3
  n7 *-- "0..1" n12
```

### General description

A form control for setting weekly times, built from rows of day, start and end time that can be added or removed.

#### Use cases

- Setting opening hours for a shop or service.
- Defining when a recording or alert is active.
- Choosing quiet hours for notifications.

#### When not to use it

- For a single date and time, use a date and time picker.
- For a repeating rule like every second Tuesday, use a recurrence form.

#### Best practices

- Offer presets such as business hours for common cases.
- Let people add and remove rows easily.
- Warn when rows overlap as soon as they are entered.
- Show a time format people recognise.
- Make each row's remove button describe which row it removes.

### When to use

- Capture schedules, opening hours, alert quiet hours.

### How to use

- A form section with preset buttons, the schedule rows (`<div class="orca-schedule" id=…>`), an add-row button with its `<template>`, and overlap warnings in invalid rows.
- Django: a formset; the template uses `__prefix__` and `data-orca-total` points at TOTAL_FORMS.

#### Example: Capture schedule

```django
<fieldset class="orca-choice-group" style="max-width: 40rem">
  <legend class="orca-label">Capture schedule</legend>
  <div class="orca-presets" role="group" aria-label="Presets">
    <button class="orca-tag" type="button" aria-pressed="true">Opening hours</button>
    <button class="orca-tag" type="button" aria-pressed="false">Around the clock</button>
  </div>
  <div class="orca-schedule" id="se-rows">
    <div class="orca-schedule-row" data-orca-row>
      <select class="orca-select" aria-label="Day">
        <option>Weekdays</option>
        <option>Saturday</option>
      </select>
      <input class="orca-input" type="time" value="08:00" aria-label="From">
      <span class="orca-schedule-row__sep" aria-hidden="true">–</span>
      <input class="orca-input" type="time" value="19:00" aria-label="To">
      <button class="orca-icon-button" type="button" aria-label="Remove weekdays 08:00 to 19:00" data-orca-remove-row>
        {% icon "delete" %}
      </button>
    </div>
    <div class="orca-schedule-row" data-orca-row>
      <select class="orca-select" aria-label="Day">
        <option>Weekdays</option>
        <option selected>Saturday</option>
      </select>
      <input class="orca-input" type="time" value="09:00" aria-label="From">
      <span class="orca-schedule-row__sep" aria-hidden="true">–</span>
      <input class="orca-input" type="time" value="18:00" aria-label="To">
      <button class="orca-icon-button" type="button" aria-label="Remove Saturday 09:00 to 18:00" data-orca-remove-row>
        {% icon "delete" %}
      </button>
    </div>
  </div>
  <template id="se-tpl">
    <div class="orca-schedule-row" data-orca-row>
      <select class="orca-select" aria-label="Day">
        <option>Weekdays</option>
        <option>Saturday</option>
        <option>Sunday</option>
      </select>
      <input class="orca-input" type="time" aria-label="From">
      <span class="orca-schedule-row__sep" aria-hidden="true">–</span>
      <input class="orca-input" type="time" aria-label="To">
      <button class="orca-icon-button" type="button" aria-label="Remove row" data-orca-remove-row>
        {% icon "delete" %}
      </button>
    </div>
  </template>
  <div>
    <button class="orca-button orca-button--ghost" type="button" data-orca-add-row="se-tpl" aria-controls="se-rows">
      {% icon "plus" %}
      Add hours
    </button>
  </div>
</fieldset>
```

### Server code

What your views, forms, URLs or settings provide for this element.

#### Formset

```python
# videos/forms.py
from django import forms

from .models import OpeningHours, Video

OpeningHoursFormSet = forms.inlineformset_factory(
    Video, OpeningHours, fields=["weekday", "opens", "closes"], extra=0, can_delete=True,
)


# videos/views.py
from django.shortcuts import get_object_or_404, redirect, render

from .forms import OpeningHoursFormSet
from .models import Video


def edit_hourss(request, pk):
    video = get_object_or_404(Video, pk=pk)
    formset = OpeningHoursFormSet(request.POST or None, instance=video, prefix="hourss")
    if request.method == "POST" and formset.is_valid():
        formset.save()
        return redirect("video-detail", pk=video.pk)
    # Template: {{ formset.management_form }}, one [data-orca-row] per form, and a <template id="hours-row">
    # holding {{ formset.empty_form }} (its names contain __prefix__). The add-row button points at it with
    # data-orca-add-row="hours-row" and data-orca-total="id_hourss-TOTAL_FORMS".
    return render(request, "videos/hourss.html", {"video": video, "formset": formset})
```

**Classes:** `.orca-schedule`

**Tokens:** `--orca-space-8`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Tesler's law: move unavoidable complexity from the user to the system; Peak–end rule: people judge an experience by its peak and its end; Practical UI R21: Validate after leaving a field when context matters

**ORCA guide items covered:** Schedule editor

---

## Zone/line editor

`id: zone-editor` · level: complex components · source: Tangerine

Draw a counting zone by clicking its corners on the video image, with the zone list beside it.

Built from: `zone-row`, `panel-title`, `button`, `button-size`

Composition: Draw a counting zone by clicking its corners on the video image, with the zone list beside it. Zone/line editor is a complex component composed of 4 parts: Zone row, Panel title, Button and Button sizes. Button and Button sizes come one or more times (1..*); every other part is there exactly once (1). Zone row is itself composed of Zone swatch, Badge, Muted text, Tabular number, Icon and Icon button. It is complex rather than simple because it needs orca.js (data-orca-zone-action and 2 more) and server code. Altogether it comes down to 9 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Zone/line editor"] {
    <<complex component>>
  }
  class n1["Zone row"] {
    <<simple component>>
  }
  class n2["Zone swatch"] {
    <<primitive>>
  }
  class n3["Badge"] {
    <<primitive>>
  }
  class n4["Muted text"] {
    <<primitive>>
  }
  class n5["Tabular number"] {
    <<primitive>>
  }
  class n6["Icon"] {
    <<primitive>>
  }
  class n7["Icon button"] {
    <<primitive>>
  }
  class n8["Panel title"] {
    <<primitive>>
  }
  class n9["Button"] {
    <<primitive>>
  }
  class n10["Button sizes"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n1 *-- "1" n2
  n1 *-- "0..1" n3
  n1 *-- "0..1" n4
  n1 *-- "0..1" n5
  n1 *-- "1" n6
  n1 *-- "1" n7
  n0 *-- "1" n8
  n0 *-- "1..*" n9
  n0 *-- "1..*" n10
```

### General description

A tool for drawing shapes or lines over an image or map by clicking points, next to a list of the shapes drawn.

#### Use cases

- Marking areas of interest on a camera image.
- Drawing a delivery or coverage area.
- Defining regions to include or exclude on a floor plan.

#### When not to use it

- For choosing from fixed areas, use a list or select instead of drawing.
- For precise measurements, offer typed coordinates instead of drawing only.

#### Best practices

- Offer undo and clear so mistakes cost little.
- Show a status line saying what to do next.
- Provide typed coordinate fields as an alternative to drawing.
- Show a label and colour for each shape.
- Store the shapes as simple data the server can check.

### When to use

- Defining counting zones, lines and excluded areas on a video view.

### How to use

- `<div class="orca-zone-editor" data-orca-zone-editor>` with `.orca-zone-editor__stage` (the snapshot image + an empty `<svg viewBox="0 0 100 100" preserveAspectRatio="none">`), a toolbar (`data-orca-zone-action="undo|clear|close"`), a status line (`data-orca-zone-status`, polite) and a hidden input receiving the points as JSON percentages.
- Beside it: the zone rows, plus a coordinates form as the keyboard alternative.

### Accessibility

- Drawing needs a pointer; provide numeric corner fields for keyboard and screen-reader users.

#### Example: Draw a zone

```django
<div class="orca-zone-editor" data-orca-zone-editor>
  <div>
    <div class="orca-zone-editor__stage" style="--orca-zone: var(--orca-teal-400)">
      <img src="{% static "orca/img/sample-street.svg" %}" alt="Entrance A video view">
      <svg viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"></svg>
    </div>
    <input type="hidden" name="points" value="[[30,62],[62,60],[66,92],[26,94]]">
    <div class="orca-zone-editor__toolbar">
      <button class="orca-button orca-button--dense" type="button" data-orca-zone-action="close">Close shape</button>
      <button class="orca-button orca-button--dense" type="button" data-orca-zone-action="undo">
        {% icon "rotate-left" %}
        Undo point
      </button>
      <button class="orca-button orca-button--ghost orca-button--dense" type="button" data-orca-zone-action="clear">Clear</button>
    </div>
    <p class="orca-zone-editor__hint" data-orca-zone-status aria-live="polite"></p>
  </div>
  <div>
    <p class="orca-panel-title">Zones</p>
    <div class="orca-zone-row">
      <span class="orca-zone-swatch" style="--orca-zone: var(--orca-teal-400)"></span>
      <span class="orca-zone-row__name">Door line</span>
      <span class="orca-zone-row__count orca-num">4 points</span>
      <button class="orca-icon-button orca-icon-button--sm" type="button" aria-label="Edit Door line">
        {% icon "edit" %}
      </button>
    </div>
  </div>
</div>
```

### Server code

What your views, forms, URLs or settings provide for this element.

#### Form

```python
# videos/forms.py — the editor writes the points as JSON into a hidden field
import json

from django import forms


class RegionForm(forms.Form):
    name = forms.CharField()
    points = forms.CharField(widget=forms.HiddenInput)

    def clean_points(self):
        try:
            points = json.loads(self.cleaned_data["points"])
        except ValueError:
            raise forms.ValidationError("Draw the region again: its points could not be read.")
        if len(points) < 3 or not all(len(p) == 2 and all(0 <= v <= 100 for v in p) for p in points):
            raise forms.ValidationError("Draw at least three points inside the image.")
        return points   # [[x, y], …] in percent of the image; store it in a JSONField
```

**Classes:** `.orca-zone-editor`, `.orca-zone-editor__stage`, `.orca-zone-editor__toolbar`, `.orca-zone-editor__hint`

**Tokens:** `--orca-space-16`, `--orca-gray-900`, `--orca-teal-400`, `--orca-focus-width`, `--orca-focus`, `--orca-space-8`, `--orca-type-detail`, `--orca-text-muted`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.; `--orca-zone` — Sets a zone's raw CSS color; the zone editor defaults to --orca-teal-400.

**Principles applied:** Practical UI F03: Reduce the total effort of a task; Postel's law: accept varied input, output reliable and accessible UI; Peak–end rule: people judge an experience by its peak and its end

**ORCA guide items covered:** Zone/line editor

---

## Properties editor

`id: properties-editor` · level: complex components · source: ORCA

A list of key and value rows with add and remove, for free-form metadata.

Built from: `property-row`, `add-row-button`

Composition: A list of key and value rows with add and remove, for free-form metadata. Properties editor is a complex component composed of 2 complex components: Property row and Add-row button. Property row is itself composed of Text input, Icon button, Label and Icon. Add-row button is itself composed of Button and Icon. Icon is used by more than one part, so it is drawn once, with a composition from each part that owns it. It is complex rather than simple because it needs orca.js (data-orca-add-row and 3 more), server code and the complex components Property row and Add-row button. Altogether it comes down to 5 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Properties editor"] {
    <<complex component>>
  }
  class n1["Property row"] {
    <<complex component>>
  }
  class n2["Text input"] {
    <<primitive>>
  }
  class n3["Icon button"] {
    <<primitive>>
  }
  class n4["Label"] {
    <<primitive>>
  }
  class n5["Icon"] {
    <<primitive>>
  }
  class n6["Add-row button"] {
    <<complex component>>
  }
  class n7["Button"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n1 *-- "1..*" n2
  n1 *-- "1" n3
  n1 *-- "1..*" n4
  n1 *-- "1" n5
  n0 *-- "1" n6
  n6 *-- "1" n7
  n6 *-- "1" n5
```

### General description

A list of key and value rows where people add their own details. It suits free-form data without a fixed structure.

#### Use cases

- Adding custom fields or labels to a record.
- Editing HTTP headers or settings pairs.
- Storing extra metadata that varies between items.

#### When not to use it

- For known fields, use normal form fields; they are clearer and easier to validate.
- For large structured data, use an import or a dedicated editor.

#### Best practices

- Provide clear Key and Value labels on every row.
- Reject duplicate keys with an error on the repeated row.
- Trim extra spaces without bothering the person.
- Make Add and Remove buttons easy to find and name.
- Keep focus on the new row after adding it.

### When to use

- Custom properties, labels, headers, metadata on records.

### How to use

- A fieldset with a legend and help, the property rows, an add-row button and its template.
- Reject duplicate keys with an error on the second row; trim spaces silently.

#### Example: Properties

```django
<fieldset class="orca-choice-group" style="max-width: 40rem">
  <legend class="orca-label">Properties</legend>
  <div class="orca-help">Extra details shown on reports. Keys must be unique.</div>
  <div class="orca-property-rows" id="pe-list">
    <div class="orca-property-row" data-orca-row>
      <div>
        <label class="orca-label" for="pe-k0">Key</label>
        <input class="orca-input" id="pe-k0" value="cost-centre">
      </div>
      <div>
        <label class="orca-label" for="pe-v0">Value</label>
        <input class="orca-input" id="pe-v0" value="NB-OPS">
      </div>
      <button class="orca-icon-button" type="button" aria-label="Remove property cost-centre" data-orca-remove-row>
        {% icon "delete" %}
      </button>
    </div>
  </div>
  <template id="pe-tpl">
    <div class="orca-property-row" data-orca-row>
      <div>
        <label class="orca-label" for="pe-k__prefix__">Key</label>
        <input class="orca-input" id="pe-k__prefix__">
      </div>
      <div>
        <label class="orca-label" for="pe-v__prefix__">Value</label>
        <input class="orca-input" id="pe-v__prefix__">
      </div>
      <button class="orca-icon-button" type="button" aria-label="Remove property" data-orca-remove-row>
        {% icon "delete" %}
      </button>
    </div>
  </template>
  <div>
    <button class="orca-button orca-button--ghost" type="button" data-orca-add-row="pe-tpl" aria-controls="pe-list">
      {% icon "plus" %}
      Add property
    </button>
  </div>
</fieldset>
```

### Server code

What your views, forms, URLs or settings provide for this element.

#### Formset

```python
# videos/forms.py
from django import forms

from .models import Property, Video

PropertyFormSet = forms.inlineformset_factory(
    Video, Property, fields=["key", "value"], extra=0, can_delete=True,
)


# videos/views.py
from django.shortcuts import get_object_or_404, redirect, render

from .forms import PropertyFormSet
from .models import Video


def edit_propertys(request, pk):
    video = get_object_or_404(Video, pk=pk)
    formset = PropertyFormSet(request.POST or None, instance=video, prefix="propertys")
    if request.method == "POST" and formset.is_valid():
        formset.save()
        return redirect("video-detail", pk=video.pk)
    # Template: {{ formset.management_form }}, one [data-orca-row] per form, and a <template id="property-row">
    # holding {{ formset.empty_form }} (its names contain __prefix__). The add-row button points at it with
    # data-orca-add-row="property-row" and data-orca-total="id_propertys-TOTAL_FORMS".
    return render(request, "videos/propertys.html", {"video": video, "formset": formset})
```

**Classes:** `.orca-property-rows`

**Tokens:** `--orca-space-12`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Tesler's law: move unavoidable complexity from the user to the system; Postel's law: accept varied input, output reliable and accessible UI

**ORCA guide items covered:** Properties editor (key and value rows)

---

## Rich text editor

`id: rich-text-editor` · level: complex components · source: ORCA

A text area with a small formatting toolbar (bold, italic, lists, link) that saves HTML to a field.

Built from: `form-field`, `formatting-toolbar`

Composition: A text area with a small formatting toolbar (bold, italic, lists, link) that saves HTML to a field. Rich text editor is a complex component composed of 2 simple components: Form field and Formatting toolbar. Form field is itself composed of Label, Required marker, Help text, Error text, Text input and 3 more. Formatting toolbar is itself composed of Icon button, Divider and Icon. Icon is used by more than one part, so it is drawn once, with a composition from each part that owns it. It is complex rather than simple because it needs orca.js (data-orca-richtext and data-orca-rt) and server code. Altogether it comes down to 10 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Rich text editor"] {
    <<complex component>>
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
  class n10["Formatting toolbar"] {
    <<simple component>>
  }
  class n11["Icon button"] {
    <<primitive>>
  }
  class n12["Divider"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n1 *-- "1" n2
  n1 *-- "0..1" n3
  n1 *-- "0..1" n4
  n1 *-- "0..1" n5
  n1 *-- "0..1" n6
  n1 *-- "0..1" n7
  n1 *-- "0..1" n8
  n1 *-- "0..1" n9
  n0 *-- "1" n10
  n10 *-- "1..*" n11
  n10 *-- "1" n12
  n10 *-- "1" n9
```

### General description

A text area with a small toolbar for formatting, such as bold, italic, lists and links. It produces formatted text.

#### Use cases

- Writing notes, comments or descriptions that need simple formatting.
- Composing messages with links and lists.
- Editing short content like a product description.

#### When not to use it

- For plain notes, use a normal text area.
- For long documents or code, use a dedicated editor.

#### Best practices

- Offer only the few formatting options people really need.
- Label every toolbar button and show its pressed state.
- Support common keyboard shortcuts such as Ctrl+B.
- Clean and sanitize the saved HTML on the server.
- Keep a plain text fallback when scripts do not run.

### When to use

- Notes, descriptions and messages that need simple formatting.

### When not to use

- Code or structured data; long documents (use a dedicated editor).

### How to use

- `<div class="orca-richtext" data-orca-richtext>` with `.orca-richtext__toolbar` (icon buttons `data-orca-rt="bold|italic|insertUnorderedList|insertOrderedList|createLink|removeFormat"` with `aria-pressed`), a `<div class="orca-richtext__area" contenteditable="true" role="textbox" aria-multiline="true" aria-labelledby=…>` and a hidden `<textarea name=…>` that receives the HTML.
- Always sanitize the HTML on the server (allow p, strong, em, ul, ol, li, a[href]).

### Accessibility

- The toolbar is a `role="toolbar"` with a label; buttons have names and pressed states.

#### Example: Editor

```django
<div class="orca-field" style="max-width: 36rem">
  <span class="orca-label" id="rt-label">Note</span>
  <div class="orca-richtext" data-orca-richtext>
    <div class="orca-richtext__toolbar" role="toolbar" aria-label="Formatting">
      <button class="orca-icon-button orca-icon-button--dense" type="button" data-orca-rt="bold" aria-pressed="false" aria-label="Bold">
        <b>B</b>
      </button>
      <button class="orca-icon-button orca-icon-button--dense" type="button" data-orca-rt="italic" aria-pressed="false" aria-label="Italic">
        <i>I</i>
      </button>
      <span class="orca-divider orca-divider--vertical" role="separator"></span>
      <button class="orca-icon-button orca-icon-button--dense" type="button" data-orca-rt="insertUnorderedList" aria-pressed="false" aria-label="Bulleted list">
        {% icon "list" %}
      </button>
      <button class="orca-icon-button orca-icon-button--dense" type="button" data-orca-rt="createLink" aria-label="Add link">
        {% icon "get-link" %}
      </button>
    </div>
    <div class="orca-richtext__area" contenteditable="true" role="textbox" aria-multiline="true" aria-labelledby="rt-label" data-placeholder="Write a note">
      <p>Video moved <strong>30 cm left</strong> on 3 March.</p>
    </div>
    <textarea name="note" hidden></textarea>
  </div>
</div>
```

### Server code

What your views, forms, URLs or settings provide for this element.

#### Form

```python
# videos/forms.py — the editor syncs its HTML into a hidden field; clean it before saving
import nh3   # pip install nh3

from django import forms

ALLOWED = {"p", "br", "strong", "b", "em", "i", "ul", "ol", "li", "a"}


class DescriptionForm(forms.Form):
    description = forms.CharField(widget=forms.HiddenInput, required=False)

    def clean_description(self):
        return nh3.clean(self.cleaned_data["description"], tags=ALLOWED, link_rel="noopener noreferrer")
```

**Classes:** `.orca-richtext`, `.orca-richtext__toolbar`, `.orca-richtext__area`

**Tokens:** `--orca-border-width`, `--orca-border-strong`, `--orca-bg-input`, `--orca-space-4`, `--orca-hairline`, `--orca-border-weak`, `--orca-bg-alt`, `--orca-bg-active`, `--orca-space-12`, `--orca-space-16`, `--orca-type-body`, `--orca-focus-width`, `--orca-focus`, `--orca-space-8`, `--orca-accent`, `--orca-text-muted`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Hick's law: fewer, clearer choices mean faster decisions; Jakob's law: work the way products people already know work; Postel's law: accept varied input, output reliable and accessible UI

**ORCA guide items covered:** Rich text editor

---
