# Documentation site

Live examples, code blocks and samples with copy buttons, the token panel and the docs sidebar.

## Live example

`id: live-example` · level: complex components · source: ORCA

A rendered example and its source as two tabs.

Built from: `tab-bar`, `code-block`

Composition: A rendered example and its source as two tabs. Live example is a complex component composed of 2 complex components: Tab bar and Code block. Tab bar comes one or more times (1..*); every other part is there exactly once (1). Tab bar is itself composed of Count badge. Code block is itself composed of Copy button and Icon. It is complex rather than simple because it needs orca.js (data-orca-copy and 2 more) and the complex components Tab bar, Code block and Copy button. Altogether it comes down to 3 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Live example"] {
    <<complex component>>
  }
  class n1["Tab bar"] {
    <<complex component>>
  }
  class n2["Count badge"] {
    <<primitive>>
  }
  class n3["Code block"] {
    <<complex component>>
  }
  class n4["Copy button"] {
    <<complex component>>
  }
  class n5["Button"] {
    <<primitive>>
  }
  class n6["Icon"] {
    <<primitive>>
  }
  n0 *-- "1..*" n1
  n1 *-- "0..1" n2
  n0 *-- "1" n3
  n3 *-- "1..*" n4
  n4 *-- "1" n5
  n3 *-- "1..*" n6
```

### General description

A panel that shows a working example of a piece of interface next to the code that makes it.

#### Use cases

- Design-system and component documentation.
- Style guides and tutorials.
- Showing how an API or widget behaves.

#### When not to use it

- Long code files: link to the source instead.
- Screenshots of static content: use an image.

#### Best practices

- Make sure the preview and code match.
- Show the preview first, code second.
- Let people copy the code easily.
- Keep each example small and focused.

### When to use

- Design-system documentation, component galleries, internal style guides.

### How to use

- `<div class="orca-live-example">` with a tab bar (Preview, Code) and two panels; the code panel holds a code block.
- Render the preview from the same source string you print so they never differ (this site does).

#### Example: Example

```django
<div class="orca-live-example">
  <div class="orca-tabs__list" role="tablist" aria-label="Example" data-orca-tabs>
    <button class="orca-tab" role="tab" type="button" id="le-t1" aria-controls="le-p1" aria-selected="true">Preview</button>
    <button class="orca-tab" role="tab" type="button" id="le-t2" aria-controls="le-p2" aria-selected="false">Code</button>
  </div>
  <div class="orca-tabs__panel" role="tabpanel" id="le-p1" aria-labelledby="le-t1">
    <button class="orca-button orca-button--primary" type="button">Save video</button>
  </div>
  <div class="orca-tabs__panel orca-tabs__panel--code" role="tabpanel" id="le-p2" aria-labelledby="le-t2" hidden>
    <div class="orca-code-block">
      <div class="orca-code-block__head">
        <span>HTML</span>
        <button class="orca-button orca-button--ghost orca-button--sm" type="button" data-orca-copy="le-code">
          {% icon "copy" class="orca-icon--copy" %}
          {% icon "check" class="orca-icon--copied" %}
          <span data-orca-copy-label>Copy</span>
        </button>
      </div>
      <pre><code id="le-code">&lt;button class="orca-button orca-button--primary" type="button"&gt;Save video&lt;/button&gt;</code></pre>
    </div>
  </div>
</div>
```

**Classes:** `.orca-live-example`

**Tokens:** `--orca-bg-panel`, `--orca-space-8`, `--orca-space-24`, `--orca-space-16`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Jakob's law: work the way products people already know work; Tesler's law: move unavoidable complexity from the user to the system

**ORCA guide items covered:** Live example (preview and code tabs)

---

## Code block

`id: code-block` · level: complex components · source: ORCA

Multi-line code with its language and a Copy button.

Built from: `copy-button`, `icon`

Composition: Multi-line code with its language and a Copy button. Code block is a complex component composed of 2 parts: Copy button and Icon. Copy button and Icon come one or more times (1..*). Copy button is itself composed of Button. It is complex rather than simple because it needs orca.js (data-orca-copy and 2 more) and the complex component Copy button. Altogether it comes down to 2 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Code block"] {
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
  n0 *-- "1..*" n1
  n1 *-- "1" n2
  n0 *-- "1..*" n3
```

### General description

A formatted area that shows lines of code or commands in an even-width font, usually with a copy button.

#### Use cases

- Documentation with commands and examples.
- Showing settings or configuration.
- Sharing API keys or tokens that people copy.

#### When not to use it

- A single word or short name in a sentence: use inline code.
- Long files: link to the source.

#### Best practices

- Offer a Copy button and confirm it worked.
- Name the language.
- Keep samples short and runnable.
- Scroll sideways instead of wrapping lines.

### When to use

- Commands, configuration and code samples in docs and settings (API keys use the copy button).

### How to use

- `<div class="orca-code-block"><div class="orca-code-block__head"><span>Python</span><button class="orca-button orca-button--ghost orca-button--sm" type="button" data-orca-copy="code-id"><span data-orca-copy-label>Copy</span></button></div><pre><code id="code-id">…</code></pre></div>`.
- The Copy button holds a copy icon and a check icon (`class="orca-icon--copy"` and `"orca-icon--copied"`); the check shows while it says Copied.
- `orca.js` colours code (using the vendored highlight.js, loaded only on pages with code) in the theme's `--orca-code-*` colours, in the JetBrains Mono font. Name the language with `data-orca-highlight="python"` on the `<code>`, or leave it out to detect it.
- Lines scroll sideways instead of wrapping; keep samples short and runnable.

#### Example: Settings

```django
<div class="orca-code-block" style="max-width: 32rem">
  <div class="orca-code-block__head">
    <span>Python</span>
    <button class="orca-button orca-button--ghost orca-button--sm" type="button" data-orca-copy="cbk-1">
      {% icon "copy" class="orca-icon--copy" %}
      {% icon "check" class="orca-icon--copied" %}
      <span data-orca-copy-label>Copy</span>
    </button>
  </div>
  <pre><code id="cbk-1" data-orca-highlight="python">ORCA = {
    "BRAND": {"name": "Acme", "color": "#0f95a1"},
}</code></pre>
</div>
```

**Classes:** `.orca-code-block`, `.orca-code-block__head`, `.orca-hl-keyword`, `.orca-hl-string`, `.orca-hl-comment`

**Tokens:** `--orca-font-mono`, `--orca-code-keyword`, `--orca-code-tag`, `--orca-code-attr`, `--orca-code-string`, `--orca-code-number`, `--orca-code-template`, `--orca-code-title`, `--orca-code-comment`, `--orca-space-16`, `--orca-bg-snippet`, `--orca-space-8`, `--orca-space-4`, `--orca-hairline`, `--orca-border-weak`, `--orca-type-label`, `--orca-text-muted`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Doherty threshold: respond within 400 ms; show progress for anything slower; Tesler's law: move unavoidable complexity from the user to the system; Practical UI T01: One legible sans serif family

**ORCA guide items covered:** Code block

---

## Live design-token panel

`id: token-panel` · level: complex components · source: ORCA

Brand token controls beside a live preview, for trying a brand before setting it.

Built from: `form-field`, `badge`, `paragraph`, `switch`, `color-input`, `button`, `text-link`

Composition: Brand token controls beside a live preview, for trying a brand before setting it. Live design-token panel is a complex component composed of 7 parts: Form field, Badge, Paragraph, Switch, Colour input, Button and Text link. Form field and Colour input come one or more times (1..*); every other part is there exactly once (1). Form field is itself composed of Label, Required marker, Help text, Error text, Text input and 3 more. It is complex rather than simple because it needs orca.js (data-orca-token). Altogether it comes down to 14 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Live design-token panel"] {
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
  class n10["Badge"] {
    <<primitive>>
  }
  class n11["Paragraph"] {
    <<primitive>>
  }
  class n12["Switch"] {
    <<primitive>>
  }
  class n13["Colour input"] {
    <<primitive>>
  }
  class n14["Button"] {
    <<primitive>>
  }
  class n15["Text link"] {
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
  n0 *-- "1" n10
  n0 *-- "1" n11
  n0 *-- "1" n12
  n0 *-- "1..*" n13
  n0 *-- "1" n14
  n0 *-- "1" n15
```

### General description

A design-token panel lets people change brand values such as colours and see the effect on sample components straight away.

#### Use cases

- Trying brand colours before applying them.
- Documenting how a design system is customised.
- Branding settings pages for admins.

#### When not to use it

- Do not use it for ordinary user preferences; use settings forms.
- Do not use it for production changes without a save step.

#### Best practices

- Preview on real components.
- Update the preview instantly.
- Show contrast results next to each colour.
- Offer a way to reset.

### When to use

- Design-system documentation; an admin 'branding' page that writes settings.

### How to use

- `<div class="orca-token-panel">` with `.orca-token-panel__controls` (colour inputs carrying `data-orca-token="--orca-brand-strong"` and `aria-controls` pointing at the preview) and `.orca-token-panel__preview` (real components).
- The preview only shows the effect; ORCA adjusts contrast when the value is saved in `settings.ORCA['BRAND']`. Show the resulting contrast next to the input.

#### Example: Try a brand colour

```django
<div class="orca-token-panel">
  <div class="orca-token-panel__controls">
    <div class="orca-field">
      <label class="orca-label" for="tp-brand">Brand fill</label>
      <div class="orca-color">
        <input type="color" id="tp-brand" value="#0f95a1" data-orca-token="--orca-brand-strong" aria-controls="tp-preview">
      </div>
    </div>
    <div class="orca-field">
      <label class="orca-label" for="tp-accent">Accent</label>
      <div class="orca-color">
        <input type="color" id="tp-accent" value="#0066cc" data-orca-token="--orca-accent" aria-controls="tp-preview">
      </div>
    </div>
  </div>
  <div class="orca-token-panel__preview" id="tp-preview">
    <div class="orca-row">
      <button class="orca-button orca-button--brand" type="button">Start free trial</button>
      <span class="orca-badge orca-badge--brand">Pro</span>
    </div>
    <p class="orca-p">Read the <a class="orca-link" href="#">retention policy</a>.</p>
    <label class="orca-switch">
      <input type="checkbox" role="switch" checked>
      <span class="orca-switch__track"></span>
      <span>Email alerts</span>
    </label>
  </div>
</div>
```

**Classes:** `.orca-token-panel`, `.orca-token-panel__controls`, `.orca-token-panel__preview`

**Tokens:** `--orca-space-24`, `--orca-space-16`, `--orca-bg-panel`, `--orca-border-width`, `--orca-border`, `--orca-space-12`, `--orca-bg-alt`

**Principles applied:** Practical UI C08: Choose and adapt the brand colour deliberately; Practical UI C09: Give each palette token a role; Doherty threshold: respond within 400 ms; show progress for anything slower

**ORCA guide items covered:** Live design-token panel

---

## Code samples block

`id: code-samples` · level: complex components · source: ORCA

One example in several languages or frameworks, as tabs of code blocks.

Built from: `tab-bar`, `code-block`

Composition: One example in several languages or frameworks, as tabs of code blocks. Code samples block is a complex component composed of 2 complex components: Tab bar and Code block. Tab bar and Code block come one or more times (1..*). Tab bar is itself composed of Count badge. Code block is itself composed of Copy button and Icon. It is complex rather than simple because it needs orca.js (data-orca-copy and 2 more) and the complex components Tab bar, Code block and Copy button. Altogether it comes down to 3 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Code samples block"] {
    <<complex component>>
  }
  class n1["Tab bar"] {
    <<complex component>>
  }
  class n2["Count badge"] {
    <<primitive>>
  }
  class n3["Code block"] {
    <<complex component>>
  }
  class n4["Copy button"] {
    <<complex component>>
  }
  class n5["Button"] {
    <<primitive>>
  }
  class n6["Icon"] {
    <<primitive>>
  }
  n0 *-- "1..*" n1
  n1 *-- "0..1" n2
  n0 *-- "1..*" n3
  n3 *-- "1..*" n4
  n4 *-- "1" n5
  n3 *-- "1..*" n6
```

### General description

A code samples block shows the same example in several languages or tools, usually as tabs. Readers pick their own and copy it.

#### Use cases

- Showing API requests in different languages.
- Giving install steps for several platforms.
- Comparing framework versions of an example.

#### When not to use it

- Do not use it for a single language; show one code block.
- Do not use it for long programs; link to a repository.

#### Best practices

- Remember the language the reader chose.
- Add a copy button to each block.
- Keep examples equivalent.
- Keep samples short and runnable.

### When to use

- API documentation, installation instructions for several platforms.

### How to use

- `<div class="orca-live-example">` with a tab bar (one tab per language) and code blocks as panels; remember the last chosen language.

#### Example: Samples

```django
<div class="orca-live-example">
  <div class="orca-tabs__list" role="tablist" aria-label="Language" data-orca-tabs>
    <button class="orca-tab" role="tab" type="button" id="cs-1" aria-controls="cs-p1" aria-selected="true">Python</button>
    <button class="orca-tab" role="tab" type="button" id="cs-2" aria-controls="cs-p2" aria-selected="false">curl</button>
  </div>
  <div class="orca-tabs__panel orca-tabs__panel--code" role="tabpanel" id="cs-p1" aria-labelledby="cs-1">
    <div class="orca-code-block">
      <div class="orca-code-block__head">
        <span>Python</span>
        <button class="orca-button orca-button--ghost orca-button--sm" type="button" data-orca-copy="cs-c1">
          {% icon "copy" class="orca-icon--copy" %}
          {% icon "check" class="orca-icon--copied" %}
          <span data-orca-copy-label>Copy</span>
        </button>
      </div>
      <pre><code id="cs-c1">requests.get("https://api.example.com/v1/counts", params={"site": "north"})</code></pre>
    </div>
  </div>
  <div class="orca-tabs__panel orca-tabs__panel--code" role="tabpanel" id="cs-p2" aria-labelledby="cs-2" hidden>
    <div class="orca-code-block">
      <div class="orca-code-block__head">
        <span>Shell</span>
        <button class="orca-button orca-button--ghost orca-button--sm" type="button" data-orca-copy="cs-c2">
          {% icon "copy" class="orca-icon--copy" %}
          {% icon "check" class="orca-icon--copied" %}
          <span data-orca-copy-label>Copy</span>
        </button>
      </div>
      <pre><code id="cs-c2">curl "https://api.example.com/v1/counts?site=north"</code></pre>
    </div>
  </div>
</div>
```

**Classes:** `.orca-live-example`, `.orca-code-block`

**Tokens:** `--orca-bg-panel`, `--orca-space-8`, `--orca-space-24`, `--orca-space-16`, `--orca-bg-snippet`, `--orca-font-mono`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Hick's law: fewer, clearer choices mean faster decisions; Tesler's law: move unavoidable complexity from the user to the system

**ORCA guide items covered:** Code samples block

---

## Docs sidebar tree

`id: docs-sidebar` · level: complex components · source: ORCA

The documentation sidebar: an optional filter box and an optional Collapse all button over grouped, collapsible page links, with the current page open.

Built from: `docs-nav-tree`

Composition: The documentation sidebar: an optional filter box and an optional Collapse all button over grouped, collapsible page links, with the current page open. Docs sidebar tree is a complex component composed of 1 simple component: Docs navigation tree. Docs navigation tree comes one or more times (1..*). Docs navigation tree is itself composed of Nav tree, Search input, Icon button and Text input. It is complex rather than simple because it needs orca.js (data-orca-filter-list and data-orca-tree-toggle). Altogether it comes down to 6 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Docs sidebar tree"] {
    <<complex component>>
  }
  class n1["Docs navigation tree"] {
    <<simple component>>
  }
  class n2["Nav tree"] {
    <<simple component>>
  }
  class n3["Accordion chevron"] {
    <<primitive>>
  }
  class n4["Count badge"] {
    <<primitive>>
  }
  class n5["Icon"] {
    <<primitive>>
  }
  class n6["Search input"] {
    <<primitive>>
  }
  class n7["Icon button"] {
    <<primitive>>
  }
  class n8["Text input"] {
    <<primitive>>
  }
  n0 *-- "1..*" n1
  n1 *-- "1" n2
  n2 *-- "1..*" n3
  n2 *-- "1..*" n4
  n2 *-- "1..*" n5
  n1 *-- "1" n6
  n1 *-- "1" n7
  n1 *-- "1" n8
```

### General description

A docs sidebar is the navigation column of a documentation site. It lists pages in groups, often with a search box to filter them.

#### Use cases

- Browsing the pages of a large docs site.
- Finding a page by typing part of its name.
- Showing where the current page sits.

#### When not to use it

- Avoid it for a very small site; use a short top menu.
- Avoid it as a search replacement across all content.

#### Best practices

- Group pages under clear headings.
- Open the group of the current page.
- Offer a filter box.
- Turn it into a drawer on phones.

### When to use

- Documentation sites. This site puts the filter and tree inside the sidebar pattern so they collapse to a rail.

### How to use

- `<nav class="orca-docs-sidebar" aria-label="Documentation">` with an optional dense search input (`data-orca-filter-list`), an optional Collapse all button (`data-orca-tree-toggle`) and the docs navigation tree, the first two in one `.orca-docs-sidebar__tools` row; on narrow screens it moves into a left drawer.

#### Example: Sidebar

```django
<nav class="orca-docs-sidebar" aria-label="Documentation">
  <div class="orca-docs-sidebar__tools">
    <div class="orca-search">
      {% icon "search" %}
      <input class="orca-input orca-input--dense" type="search" placeholder="Filter pages" aria-label="Filter pages" data-orca-filter-list="dsb">
    </div>
    <button class="orca-icon-button orca-icon-button--dense" type="button" aria-controls="dsb" aria-label="Collapse all sections" title="Collapse all sections" data-orca-tree-toggle>
      {% icon "collapse" class="orca-icon--collapse" %}
      {% icon "expand" class="orca-icon--expand" %}
    </button>
  </div>
  <ul class="orca-nav-tree" id="dsb">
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
          {% icon "blueprint" %}
          Patterns
          <span class="orca-count orca-count--neutral">2</span>
          <span class="orca-chevron">
            {% icon "chevron-down" size="xs" %}
          </span>
        </summary>
        <ul>
          <li>
            <a href="#">Data table</a>
          </li>
          <li>
            <a href="#">Month calendar</a>
          </li>
        </ul>
      </details>
    </li>
  </ul>
</nav>
```

**Classes:** `.orca-docs-sidebar`, `.orca-docs-sidebar__tools`

**Tokens:** `--orca-space-16`, `--orca-bg-panel`, `--orca-space-12`, `--orca-space-8`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Miller's law: chunk information so working memory is not overloaded; Hick's law: fewer, clearer choices mean faster decisions

**ORCA guide items covered:** Docs sidebar tree

---
