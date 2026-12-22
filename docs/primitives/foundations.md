# Base styles

The tokens all other elements are built from: colour, type, space, shape, elevation, layers, size and motion. Use the names, never raw values. Projects may change only brand tokens.

## Colour palette

`id: color-palette` · level: primitives · source: ORCA

Raw colours: a 13-step gray scale and eleven hues with nine numbered steps each.

### General description

A color palette is the fixed set of raw colors a product draws from, usually a gray scale plus a few hues in graded shades.

#### Use cases

- Choosing colors for charts and illustrations that need several distinct categories.
- Defining the colors that interface roles such as text or errors point to.
- Keeping brand and data colors consistent across pages.

#### When not to use it

- Coloring text, buttons or status directly from raw swatches; name colors by their job instead.
- Telling chart series apart by hue alone; add labels, shapes or patterns.

#### Best practices

- Keep the palette small and name every shade.
- Make neighboring shades differ enough to tell apart.
- Check text contrast against every background it sits on.
- Give each hue the same range of light to dark steps.

### When to use

- Charts, zones, calendars and illustrations that need several distinct categories.
- Defining a new semantic token inside ORCA itself.

### When not to use

- Text, controls, backgrounds and status: use `semantic-colors`.
- Separating series by hue alone: also vary lightness or add a shape, label or pattern.

### How to use

- Gray: `--orca-gray-0` (white) to `--orca-gray-1000` (black).
- Hues: `--orca-{red|orange|amber|yellow|green|teal|cyan|blue|indigo|purple|pink}-{100..900}`; 100 is lightest.
- For data series use `--orca-chart-1`…`--orca-chart-8`, which pick contrasting steps for each theme.
- Text on a hue step: steps 100–400 take `--orca-text` in light themes; 600–900 take white.

#### Example: Gray and one hue

```django
<div class="orca-row">
  <span class="orca-swatch" style="--orca-swatch: var(--orca-gray-200)"></span>
  <span class="orca-swatch" style="--orca-swatch: var(--orca-gray-500)"></span>
  <span class="orca-swatch" style="--orca-swatch: var(--orca-gray-900)"></span>
  <span class="orca-swatch" style="--orca-swatch: var(--orca-teal-200)"></span>
  <span class="orca-swatch" style="--orca-swatch: var(--orca-teal-500)"></span>
  <span class="orca-swatch" style="--orca-swatch: var(--orca-teal-800)"></span>
</div>
```

**Tokens:** `--orca-gray-500`, `--orca-blue-600`, `--orca-chart-1`, `--orca-heat-3`

**Principles applied:** Practical UI C18: Name raw colours separately from their uses; Practical UI C03: Communicate meaning beyond colour; Aesthetic–usability effect: consistent, careful visuals earn trust

**Related:** `semantic-colors`, `swatch`

**ORCA guide items covered:** Colour palette; Neutral scale (gray); Hue scales (eleven hues, numbered steps)

---

## Semantic colour tokens

`id: semantic-colors` · level: primitives · source: Tangerine

Colours named by their job: text, backgrounds, lines, interaction, status, actions, planning and data.

### General description

Semantic colors are named by their purpose, such as text, border, error or success, rather than by how they look. They let one design work in many themes.

#### Use cases

- Coloring text, backgrounds and borders consistently across a product.
- Showing status such as success, warning and error.
- Switching between light and dark themes without changing components.

#### When not to use it

- Picking a color for its look instead of its meaning; choose the role it plays.
- Using color alone to show status; add an icon and a word.

#### Best practices

- Name colors by job, not by hue.
- Test each role for readable contrast in every theme.
- Pair every status color with an icon and text.
- Use one color per meaning, everywhere.

### When to use

- Every colour in every element and page.

### When not to use

- Picking a token for its look instead of its job (a muted heading is still `--orca-text`).
- `--orca-border` (decorative, 1.6:1) on a control: controls need `--orca-border-strong` (3:1).

### How to use

- Text: `text` (body, labels, headings), `text-muted` (help, meta), `text-inactive` (unselected nav).
- Backgrounds: `bg` page, `bg-alt` separate region, `bg-input` fields, `bg-hover`, `bg-active` (pressed, selected), `bg-elevated` floating.
- Lines: `border` decorative, `border-strong` controls, `border-weak` row separators.
- Status families `info`, `positive`, `caution`, `negative`, `neutral`: the bare name for marks and text, `-bg` for tints, `-fill` for solid badges.
- Actions: `primary*` (main action, green), `danger*` (confirmed destruction), `brand-strong*` (brand fill).
- Pair every status colour with an icon and a word.

### Accessibility

- `text` and `text-muted` hold 4.5:1 on `bg`, `bg-alt` and `bg-input` in every theme.
- Known exception from Vanilla: `caution` text is 3.0:1 in light themes, so never use it alone.

#### Example: Roles in use

```django
<div style="background: var(--orca-bg-alt); padding: var(--orca-space-16); border: var(--orca-border-width) solid var(--orca-border)">
  <p class="orca-p">Body text uses <code class="orca-code">--orca-text</code>.</p>
  <p class="orca-p orca-muted">Secondary text uses <code class="orca-code">--orca-text-muted</code>.</p>
  <span class="orca-badge orca-badge--subtle orca-badge--positive">
    {% icon "success" %}
    Approved
  </span>
</div>
```

**Tokens:** `--orca-text`, `--orca-text-muted`, `--orca-bg`, `--orca-bg-alt`, `--orca-border-strong`, `--orca-positive`, `--orca-negative-bg`, `--orca-primary`

**Principles applied:** Practical UI C09: Give each palette token a role; Practical UI C18: Name raw colours separately from their uses; Practical UI C01: Check contrast for meaningful content; Practical UI C04: Reserve status colours for their meanings

**Related:** `color-palette`

**ORCA guide items covered:** Semantic colour tokens

---

## Brand colour and surfaces

`id: brand-color` · level: primitives · source: ORCA

The one brand colour, the fills derived from it, and the page surfaces it sits on.

### General description

The brand color is the one signature color that identifies a product. It marks a few key moments, such as the logo, top bar or a main button.

#### Use cases

- Coloring the logo, header bar or a single main call to action.
- Re-skinning a product for a new brand.
- Adding a small highlight rule or accent mark.

#### When not to use it

- Showing success, warning or error; use status colors instead.
- Filling many elements on one screen; repeated emphasis stops standing out.

#### Best practices

- Use the brand color sparingly so it keeps its impact.
- Check that text on brand fills has enough contrast.
- Pair it with neutral grays for most of the page.
- Do not rely on it alone to show state.

### When to use

- One brand moment per page: the top bar, brand button, logo mark or a highlight rule.
- Re-branding: set `ORCA['BRAND']['color']` and nothing else.

### When not to use

- More than one brand-filled element per screen (Von Restorff: emphasis loses power when repeated).
- Showing status: brand never means success, warning or error.
- Links and checked controls: use the accent colour.

### How to use

- `--orca-brand`: the colour as given, for decorative marks and 3px bars (needs only 3:1).
- `--orca-brand-strong`: fills that carry text, darkened until `--orca-brand-on` reads at 4.5:1.
- `--orca-brand-strong-hover` / `-active`: derived hover and pressed fills.
- Surfaces: page `--orca-bg`, set-apart regions `--orca-bg-alt`, floating `--orca-bg-elevated`.
- Set it in settings; any adjustment ORCA makes is reported as a system-check warning (`orca.W001`).

### Accessibility

- Never show state by brand colour alone; selection uses the accent and a shape.

#### Example: Brand moments

```django
<div class="orca-stack">
  <span class="orca-row">
    {% orca_logo href="" %}
  </span>
  <hr class="orca-divider orca-divider--brand">
  <button class="orca-button orca-button--brand" type="button">Start free trial</button>
</div>
```

**Tokens:** `--orca-brand`, `--orca-brand-strong`, `--orca-brand-strong-hover`, `--orca-brand-on`, `--orca-bg`, `--orca-bg-alt`, `--orca-bg-elevated`

**Principles applied:** Practical UI C07: Prefer one purposeful action colour; Practical UI C08: Choose and adapt the brand colour deliberately; Von Restorff effect: the one thing that differs is noticed; use emphasis sparingly; Tesler's law: move unavoidable complexity from the user to the system

**Related:** `accent-color`, `button`, `logo`

**ORCA guide items covered:** Brand colour and surfaces

---

## Accent colour

`id: accent-color` · level: primitives · source: ORCA

The single interactive colour: links, checked ticks, radios, switches, progress, selected days.

### General description

The accent color is the single color that signals something is interactive or selected, such as links, checked boxes and active controls.

#### Use cases

- Coloring links so people see what they can click.
- Showing checked, on or selected states.
- Filling progress indicators and highlighting selected dates.

#### When not to use it

- Coloring static headings or decorative icons; this makes people think they are clickable.
- Large fills behind long text; they are hard to read.

#### Best practices

- Use one action color across the whole product.
- Make sure link text reaches readable contrast on every background.
- Do not depend on color alone; add underlines or shapes.
- Reserve the color for things people can act on.

### When to use

- Links, checked ticks, radios and switches, progress fills, selected calendar days, accent outlines and badges.

### When not to use

- Static headings or decorative icons: action colour on non-interactive things misleads (C07).
- Large fills behind long text.

### How to use

- Use `var(--orca-accent)`; hover is `var(--orca-accent-hover)`.
- Set `ORCA['BRAND']['accent']` (light) and optionally `accent_dark`; ORCA adjusts it to 4.5:1.
- Text on an accent fill is `var(--orca-bg)`.

### Accessibility

- Holds 4.5:1 on `bg` and `bg-alt` in every theme, so it works for link text.

#### Example: Accent links

```django
<p class="orca-p">Read the <a class="orca-link" href="#">retention policy</a>.</p>
```

#### Example: Selected controls

```django
<div class="orca-stack">
  <label class="orca-check"><input type="checkbox" name="daily-report" checked><span class="orca-check__box"></span>Email me a daily report</label>
  <label class="orca-switch">
    <input type="checkbox" name="autoplay" role="switch" checked>
    <span class="orca-switch__track"></span>
    <span>Autoplay videos</span>
  </label>
</div>
```

#### Example: Progress

```django
<div class="orca-stack">
  <span id="accent-progress-label">Video export</span>
  <progress class="orca-progress" value="64" max="100" aria-labelledby="accent-progress-label">64%</progress>
  <span class="orca-small orca-muted">64% complete</span>
</div>
```

**Tokens:** `--orca-accent`, `--orca-accent-hover`

**Principles applied:** Practical UI C07: Prefer one purposeful action colour; Jakob's law: work the way products people already know work

**Related:** `text-link`, `checkbox`

**ORCA guide items covered:** Accent colour

---

## Fonts and type styles

`id: typography` · level: primitives · source: Tangerine

Google Sans Flex (variable) for interface text, JetBrains Mono for code, on a fixed type scale.

### General description

Typography is the choice and arrangement of fonts, sizes and weights so text is easy to read and its importance is clear.

#### Use cases

- Setting headings, body text, labels and captions.
- Showing code in a monospaced font.
- Building a clear visual hierarchy on a page.

#### When not to use it

- Inventing new sizes and weights for each page; use a fixed scale.
- Setting long text in all capitals; use it only for short labels.

#### Best practices

- Use one readable font family with few weights.
- Size text in relative units so it follows the user's settings.
- Limit line length to about 70 characters.
- Use tabular figures for numbers in tables.

### When to use

- Every piece of text; pick the style by role: heading, title, body, detail, help, label or code.

### When not to use

- New sizes or weights in page CSS.
- Weights outside 400–700 or faux bold and italic styles.
- All caps for anything longer than a short label (W07).

### How to use

- Heading: `--orca-type-h1`…`h6`, `--orca-type-page-title`, `--orca-type-display`.
- Use 400 for body and detail, 500 for buttons, 600 for labels and subheadings, and 700 for page titles.
- Title: `--orca-type-title` (panel and card titles, 18/24 600); body: `--orca-type-body` (16/24) and `--orca-type-body-strong` (600).
- Detail: `--orca-type-detail` (14/20) for meta, validation messages and timestamps; help text: `--orca-type-help` (13/18) for form hints; `--orca-type-label` (12/16 600) for table headers, badges, kickers and stat card labels.
- Figure: `--orca-type-figure` (28/36 600) for a stat card's number.
- Google Sans Flex uses optical sizing automatically: body and UI text get text proportions, while display text gets display proportions. Keep `font-optical-sizing: auto` enabled.
- Use `--orca-tracking-tight` for display and large headings and `--orca-tracking-snug` for subheadings and page titles.
- Code: `--orca-type-code` with `--orca-font-mono` (JetBrains Mono, self-hosted; it keeps 0/O and 1/l/I distinct). Code blocks use the `--orca-code-*` tokens.
- Numbers in tables and stats get `font-variant-numeric: tabular-nums` (`.orca-num`).
- Apply as `font: var(--orca-type-body)`. Brand tokens `font_sans` / `font_mono` swap the families.

### Accessibility

- Sizes are in rem so they follow the user's font-size setting; the root grows to 18px above 1681px.
- Running text is capped at `--orca-measure` (70ch).

#### Example: The scale

```django
<div class="orca-stack">
  <p class="orca-h3">Heading 3 · 24/32 600</p>
  <p class="orca-panel-title">Title · 18/24 600</p>
  <p class="orca-p">Body · 16/24 400</p>
  <p class="orca-small orca-muted">Detail · 14/20 400</p>
  <p class="orca-card-kicker">Label · 12/16 600</p>
  <code class="orca-code">Code · JetBrains Mono</code>
</div>
```

#### Example: Font families

```django
<div class="orca-stack">
  <p class="orca-p">Interface text · Google Sans Flex</p>
  <code class="orca-code">const index = 0; // 0/O and 1/l/I</code>
</div>
```

#### Example: Measure and numbers

```django
<div class="orca-stack">
  <p class="orca-p" style="max-width: var(--orca-measure)">Keep running text to a comfortable line length so readers can track each line without losing their place.</p>
  <p class="orca-p">Monthly total: <span class="orca-num">1,234.50</span></p>
</div>
```

**Tokens:** `--orca-type-h1`, `--orca-type-title`, `--orca-type-body`, `--orca-type-detail`, `--orca-type-help`, `--orca-type-label`, `--orca-type-code`, `--orca-weight-regular`, `--orca-weight-medium`, `--orca-weight-strong`, `--orca-tracking-tight`, `--orca-tracking-snug`, `--orca-font-sans`, `--orca-font-mono`

**Principles applied:** Practical UI T01: One legible sans serif family; Practical UI T04: Limit the working set of weights; Practical UI T05: Build sizes from a type scale; Practical UI T07: Comfortable line spacing; Practical UI T09: Limit reading measure; Aesthetic–usability effect: consistent, careful visuals earn trust

**Related:** `heading`, `paragraph`

**ORCA guide items covered:** Fonts; Type scale; Type styles (heading, title, body, detail); Monospace font

---

## Spacing scale

`id: spacing` · level: primitives · source: Tangerine

Eleven spacing steps on the 8px unit, named by their pixel value.

### General description

Spacing is the empty room around and between elements. A fixed scale of steps makes layouts consistent and shows which things belong together.

#### Use cases

- Setting padding, margins and gaps between elements.
- Grouping related items closer than unrelated ones.
- Separating sections without lines or boxes.

#### When not to use it

- Picking one-off values such as 10px or 18px; use the scale.
- Using the same gap at every level; it hides the grouping.

#### Best practices

- Base all spacing on one unit, such as 8px.
- Work from the inside out: the smallest gap sits closest to the content.
- Use space before adding borders.
- Keep gaps larger between groups than within them.

### When to use

- Every margin, padding and gap.

### When not to use

- Values off the scale (6px, 10px, 18px).
- Using the same gap at every nesting level: it flattens grouping.

### How to use

- `--orca-space-2` label to field · `--orca-space-4` menu rows and help text · `-8` icon to label, related controls, between options · `-12` inside tabs and small control padding · `-16` button and input side padding, card padding, between fields · `-24` between sections · `-32` between page regions · `-48` alert text inset.
- Work from the inside out: the innermost gap is smallest.
- For a tighter interface, use `ORCA['DENSITY'] = 'dense'` or `data-density="dense"` on a region instead of inventing smaller spacing values.
- Utilities: `.orca-stack` (column, 8px), `.orca-row` (wrapping row, 8px; `.orca-row--16`).

#### Example: Nested groups

```django
<div style="padding: var(--orca-space-16); border: var(--orca-border-width) solid var(--orca-border); display: grid; gap: var(--orca-space-24)">
  <div style="display: grid; gap: var(--orca-space-4)">
    <p class="orca-panel-title">Profile</p>
    <p class="orca-small orca-muted">Name and role stay together.</p>
  </div>
  <div style="display: grid; gap: var(--orca-space-4)">
    <p class="orca-panel-title">Activity</p>
    <p class="orca-small orca-muted">A larger gap separates this group.</p>
  </div>
</div>
```

#### Example: Scale steps

```django
<div class="orca-stack">
  <p class="orca-p" style="padding-inline-start: var(--orca-space-8); border-inline-start: var(--orca-bar) solid var(--orca-accent)">Related content · 8</p>
  <p class="orca-p" style="padding-inline-start: var(--orca-space-24); border-inline-start: var(--orca-bar) solid var(--orca-accent)">Separate section · 24</p>
  <p class="orca-p" style="padding-inline-start: var(--orca-space-48); border-inline-start: var(--orca-bar) solid var(--orca-accent)">Large inset · 48</p>
</div>
```

#### Example: Layout utilities

```django
<div class="orca-stack">
  <div class="orca-row">
    <span class="orca-badge orca-badge--grey">Draft</span>
    <span class="orca-badge orca-badge--grey">Review</span>
    <span class="orca-badge orca-badge--grey">Published</span>
  </div>
  <div class="orca-row orca-row--16">
    <button class="orca-button" type="button">Back</button>
    <button class="orca-button" type="button">Continue</button>
  </div>
</div>
```

**Tokens:** `--orca-space-2`, `--orca-space-4`, `--orca-space-8`, `--orca-space-12`, `--orca-space-16`, `--orca-space-24`, `--orca-space-32`, `--orca-space-40`, `--orca-space-48`, `--orca-space-64`, `--orca-space-96`

**Principles applied:** Miller's law: chunk information so working memory is not overloaded; Practical UI L08: Define a limited spacing scale; Practical UI L09: Set spacing by relationship; Practical UI L01: Group related information

**Related:** `divider`

**ORCA guide items covered:** Spacing scale (8 px)

---

## Borders

`id: borders` · level: primitives · source: Tangerine

Three line weights: 1px hairline, 1.5px outline, 3px emphasis bar.

### General description

Borders are lines drawn around or between elements to outline them and separate content. A few set line weights keep them consistent.

#### Use cases

- Outlining buttons, cards, alerts and fields.
- Separating rows in tables and lists.
- Marking the selected tab or a highlight.

#### When not to use it

- Boxing every group; use spacing first and keep borders for real separation.
- Using faint decorative lines as the edge of a control; controls need stronger contrast.

#### Best practices

- Use only a few line weights and give each a meaning.
- Give control outlines enough contrast to see.
- Keep thick lines for emphasis only.
- Pick line color by purpose, decorative or functional.

### When to use

- Hairline: rules, table header line, row separators.
- 1.5px: outlines of buttons, cards and tick boxes.
- 3px: the selected tab, the focus ring, a highlight rule.

### When not to use

- Borders that box every group (Practical UI L01): use space first.

### How to use

- Width tokens: `--orca-hairline`, `--orca-border-width`, `--orca-bar`.
- Colour tokens: `--orca-border` (decorative), `--orca-border-strong` (controls, 3:1), `--orca-border-weak` (rows).

#### Example: Decorative separators

```django
<div class="orca-stack">
  <p class="orca-p">A paragraph ends here.</p>
  <hr class="orca-divider orca-divider--flush">
  <p class="orca-p">A hairline separates related content.</p>
</div>
```

#### Example: Control boundaries

```django
<div class="orca-stack">
  <button class="orca-button" type="button">Outlined action</button>
  <div class="orca-field">
    <label class="orca-label" for="border-project">Project name</label>
    <input class="orca-input" id="border-project" type="text" value="Quarterly review">
  </div>
</div>
```

#### Example: Emphasis and focus

```django
<div class="orca-stack">
  <hr class="orca-divider orca-divider--highlight orca-divider--flush">
  <a class="orca-link" href="#">Focus a link to see its outline</a>
</div>
```

**Tokens:** `--orca-hairline`, `--orca-border-width`, `--orca-bar`, `--orca-focus-width`, `--orca-border`, `--orca-border-strong`, `--orca-border-weak`

**Principles applied:** Practical UI R18: Keep control boundaries visible; Practical UI S02: Remove styles that compete without communicating

**Related:** `divider`

**ORCA guide items covered:** Borders

---

## Corner radii

`id: radii` · level: primitives · source: Tangerine

ORCA is square; only round marks and bar ends are rounded.

### General description

Corner radii set how rounded the corners of elements are. A consistent corner style gives a product a recognizable look.

#### Use cases

- Setting square or rounded corners on buttons, cards and fields.
- Making circles for avatars, status dots and radio buttons.
- Giving pills and progress tracks their rounded ends.

#### When not to use it

- Mixing many corner styles in one screen; choose a small set.
- Rounding checkboxes like radio buttons; shape tells people which is which.

#### Best practices

- Define radii as named values, even for zero.
- Use round shapes only for round things.
- Apply the same radius to the same kind of element.
- Keep nested corners visually consistent.

### When to use

- `--orca-radius-none` for every box: buttons, fields, cards, menus, dialogs, badges, tags.
- `--orca-radius-round` for radios, status dots, avatars, step markers, the switch handle.
- `--orca-radius-pill` for the switch track and count badges; `--orca-radius-bar` for progress tracks.

### When not to use

- Rounding a checkbox: square means pick many, round means pick one (Practical UI R07).

### How to use

- Use the tokens even for 0, so a later rounding change only edits a token.

#### Example: Square surfaces

```django
<div class="orca-row orca-row--16">
  <button class="orca-button" type="button">Button</button>
  <span class="orca-badge orca-badge--grey">Badge</span>
  <span class="orca-tag">Keyword</span>
</div>
```

#### Example: Round identity and status marks

```django
<div class="orca-row orca-row--16">
  <span class="orca-avatar orca-avatar--s">AL</span>
  <span class="orca-dot orca-dot--positive" aria-hidden="true"></span>
  <span class="orca-small">Available</span>
  <span class="orca-radio">
    <input type="radio" name="radius-demo" checked>
    <span class="orca-radio__dot"></span>
    <span>One choice</span>
  </span>
</div>
```

#### Example: Bar ends

```django
<div class="orca-stack">
  <span id="radius-progress-label">Upload progress</span>
  <progress class="orca-progress" value="64" max="100" aria-labelledby="radius-progress-label">64%</progress>
  <span class="orca-small orca-muted">The track uses the bar radius, not a rounded card.</span>
</div>
```

**Tokens:** `--orca-radius-none`, `--orca-radius-round`, `--orca-radius-pill`, `--orca-radius-bar`

**Principles applied:** Aesthetic–usability effect: consistent, careful visuals earn trust; Practical UI R07: Keep recognisable control features

**ORCA guide items covered:** Corner radii (rounding)

---

## Shadows and elevation

`id: shadows` · level: primitives · source: Tangerine

Six Material Design–inspired shadow levels (0–5), with semantic aliases for cards, floating surfaces and dragged items.

### General description

Shadows suggest depth and relative height. ORCA provides six Material Design–inspired levels with separate key and ambient layers, from flat to the highest lift.

#### Use cases

- Lifting menus, dropdowns, popovers and toasts above content.
- Showing a dragged item, dialog or other floating surface.
- Giving an interactive card a restrained hover lift.

#### When not to use it

- Putting shadows on every card and panel; use a border or background tint.
- Using heavy shadows for decoration; they add noise.
- Treating shadow elevation as a replacement for the page's z-index stacking order.

#### Best practices

- Reserve levels 1–5 for raised surfaces; use level 0 for resting content.
- Use the fixed two-layer key and ambient shadows instead of custom blurs.
- In dark themes, pair a shadow with the lighter elevated surface.
- Keep visual elevation separate from z-index stacking order.

### When to use

- `shadow-0`: resting cards, panels and page sections.
- `shadow-1` / `shadow-card`: the subtle hover lift of an interactive card.
- `shadow-2` / `shadow-elevated`: menus, dropdown lists and popovers.
- `shadow-3` and `shadow-4`: intermediate levels for floating surfaces that need more separation.
- `shadow-5` / `shadow-dragged`: dragged items, floating action buttons and prominent overlays such as dialogs, drawers and toasts.

### When not to use

- Shadows on resting cards, panels or page sections: use a border or `bg-alt`.
- Using a shadow as a substitute for the named `z-index` layers; stacking order and visual elevation are separate.

### How to use

- Use the fixed `.orca-elevation-0` … `.orca-elevation-5` utilities instead of custom shadow values.
- Utilities 2–5 also set `--orca-bg-elevated`; this surface contrast helps elevation remain visible in dark themes.
- Semantic aliases keep component intent clear: `shadow-card` is level 1, `shadow-elevated` is level 2, and `shadow-dragged` is level 5.

### Accessibility

- Do not rely on shadow alone to communicate state or focus; retain visible labels, focus indicators and surface contrast.

#### Example: Resting and interactive cards

```django
<div class="orca-row orca-row--16">
  <article class="orca-card">
    <div class="orca-card__body">
      <h3 class="orca-card-title">At rest</h3>
      <p class="orca-p">A border defines this panel.</p>
    </div>
  </article>
  <article class="orca-card orca-card--link">
    <div class="orca-card__body">
      <h3 class="orca-card-title">
        <a class="orca-card__link" href="#">Interactive</a>
      </h3>
      <p class="orca-p">Hover to see its restrained lift.</p>
    </div>
  </article>
</div>
```

#### Example: Floating surfaces

```django
<div class="orca-row orca-row--16">
  <div class="orca-elevation-2" style="padding: var(--orca-space-16)">Menu or popover</div>
  <div class="orca-elevation-5" style="padding: var(--orca-space-16)">Dragged item</div>
</div>
```

#### Example: Elevation utilities

```django
<div class="orca-row orca-row--16">
  <div class="orca-elevation-0" style="padding: var(--orca-space-8)">0 · flat</div>
  <div class="orca-elevation-1" style="padding: var(--orca-space-8)">1 · card hover</div>
  <div class="orca-elevation-2" style="padding: var(--orca-space-8)">2 · menu</div>
  <div class="orca-elevation-3" style="padding: var(--orca-space-8)">3 · raised surface</div>
  <div class="orca-elevation-4" style="padding: var(--orca-space-8)">4 · higher surface</div>
  <div class="orca-elevation-5" style="padding: var(--orca-space-8)">5 · prominent overlay</div>
</div>
```

**Classes:** `.orca-elevation-0`, `.orca-elevation-1`, `.orca-elevation-2`, `.orca-elevation-3`, `.orca-elevation-4`, `.orca-elevation-5`

**Tokens:** `--orca-shadow-0`, `--orca-shadow-1`, `--orca-shadow-2`, `--orca-shadow-3`, `--orca-shadow-4`, `--orca-shadow-5`, `--orca-shadow-card`, `--orca-shadow-elevated`, `--orca-shadow-dragged`, `--orca-bg-elevated`

**Principles applied:** Practical UI C12: Use elevation consistently; Practical UI L05: Use depth to support navigation and priority

**ORCA guide items covered:** Shadows (card, elevated, dragged); Elevation utilities

---

## Layers (z-index)

`id: layers` · level: primitives · source: ORCA

A fixed stacking order from page content to the skip link.

### General description

Layers define the stacking order of elements that overlap, such as sticky headers, menus, dialogs and notifications.

#### Use cases

- Keeping dropdowns above the content around them.
- Making sure notifications are not hidden behind dialogs.
- Placing sticky headers and sidebars correctly.

#### When not to use it

- Using ever larger random z-index numbers; use named levels.
- Layering many elements at once; reduce overlap where possible.

#### Best practices

- Define a fixed, named stacking order in one place.
- Order levels by how urgent the element is.
- Reference names, not raw numbers.
- Let the skip link and tooltips sit on top.

### When to use

- Any positioned element that must sit above or below another.

### When not to use

- Raw z-index numbers.

### How to use

- Order: `layer-base` 0 < `raised` 1 < `sticky` 10 < `sidebar` 20 < `dropdown` 100 < `drawer` 150 < `dialog` 200 < `toast` 300 < `tooltip` 400 < `skip` 1000.
- Use the matching `z-index: var(--orca-layer-…)` token; ORCA's toast stack already uses `--orca-layer-toast`.
- A toast that must appear above a native modal dialog must be inside that dialog; a z-index cannot move an element out of the browser top layer.

#### Example: Dialog layer

```django
<button class="orca-button" type="button" data-orca-dialog-open="layers-dialog">Open dialog</button>
<dialog class="orca-dialog" id="layers-dialog" aria-labelledby="layers-dialog-title" style="z-index: var(--orca-layer-dialog)">
  <form method="dialog">
    <div class="orca-dialog__header">
      <h2 class="orca-dialog-title" id="layers-dialog-title">Save settings</h2>
      <button class="orca-icon-button" type="button" aria-label="Close" data-orca-dialog-close>
        {% icon "close" %}
      </button>
    </div>
    <div class="orca-dialog__body">
      <p class="orca-p">Choose Save settings to apply your changes.</p>
    </div>
    <div class="orca-dialog__footer">
      <button class="orca-button orca-button--primary" type="submit" value="save">Save settings</button>
      <button class="orca-button" type="submit" value="cancel">Cancel</button>
    </div>
  </form>
</dialog>
```

#### Example: Toast layer

```django
<div class="orca-stack">
  <button class="orca-button" type="button" data-orca-toast="Settings saved" data-orca-toast-tone="positive">Show toast</button>
  <p class="orca-small orca-muted">ORCA positions its toast stack with <code class="orca-code">--orca-layer-toast</code>.</p>
</div>
```

#### Example: Dropdown layer

```django
<div class="orca-anchor">
  <button class="orca-button" type="button" aria-haspopup="menu" aria-expanded="false" aria-controls="layers-menu" data-orca-menu>
    Actions
    {% icon "chevron-down" %}
  </button>
  <ul class="orca-popover" role="menu" id="layers-menu" hidden style="z-index: var(--orca-layer-dropdown)">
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
  </ul>
</div>
```

#### Example: Skip link visible on focus

```django
<div style="position: relative; min-height: var(--orca-space-64); overflow: hidden">
  <a class="orca-skip-link" href="#layers-main" style="z-index: var(--orca-layer-skip)">Skip to main content</a>
  <p class="orca-p">Tab into this example to reveal the skip link.</p>
  <div id="layers-main" tabindex="-1" class="orca-p">Main content starts here.</div>
</div>
```

**Tokens:** `--orca-layer-base`, `--orca-layer-raised`, `--orca-layer-sticky`, `--orca-layer-sidebar`, `--orca-layer-dropdown`, `--orca-layer-drawer`, `--orca-layer-dialog`, `--orca-layer-toast`, `--orca-layer-tooltip`, `--orca-layer-skip`

**Principles applied:** Peak–end rule: people judge an experience by its peak and its end

**ORCA guide items covered:** Layers

---

## Control heights

`id: control-heights` · level: primitives · source: Tangerine

Five heights shared by buttons, single-line fields, selects and toggles: sm, dense, md, lg, xl.

### General description

Control heights are the standard sizes shared by buttons, fields and selects, so controls line up and are big enough to tap.

#### Use cases

- Aligning buttons and fields in a row or toolbar.
- Making denser controls for tables and filter bars.
- Making larger controls for touch screens.

#### When not to use it

- Mixing heights in one row of controls.
- Small controls on touch screens; make targets at least 44px.

#### Best practices

- Offer a few fixed heights, not custom ones.
- Make touch targets at least 44px high.
- Use the default height unless space is tight.
- Grow controls automatically on touch devices.

### When to use

- md (40px) by default; dense (37px) in top bars and filter bars; sm (22.5px) inside table rows; lg (44px) for touch-first screens; xl (48px) for phone primary actions.

### When not to use

- Mixing heights in one row of controls.

### How to use

- Modifiers: `--sm`, `--dense`, `--lg`, `--xl` on `.orca-button`, `.orca-input`, `.orca-select`, `.orca-icon-button`.
- On coarse pointers and below 620px every control grows to `--orca-control-lg` (44px) automatically.

#### Example: Button heights

```django
<div class="orca-stack">
  <div class="orca-row">
    <button class="orca-button orca-button--sm" type="button">Small</button>
    <button class="orca-button orca-button--dense" type="button">Dense</button>
    <button class="orca-button" type="button">Default</button>
    <button class="orca-button orca-button--lg" type="button">Large</button>
    <button class="orca-button orca-button--xl" type="button">Extra large</button>
  </div>
  <p class="orca-small orca-muted">Coarse pointers and narrow screens raise small and dense controls to the touch minimum.</p>
</div>
```

#### Example: Aligned fields and actions

```django
<div class="orca-row" style="align-items: flex-end">
  <div class="orca-field">
    <label class="orca-label" for="height-search">Search</label>
    <input class="orca-input" id="height-search" type="search" value="Invoices">
  </div>
  <button class="orca-button" type="button">Find</button>
  <div class="orca-field">
    <label class="orca-label" for="height-sort">Sort results</label>
    <select class="orca-select" id="height-sort">
      <option>Newest first</option>
    </select>
  </div>
</div>
```

**Tokens:** `--orca-control-sm`, `--orca-control-dense`, `--orca-control-md`, `--orca-control-lg`, `--orca-control-xl`

**Principles applied:** Fitts's law: big, close, well-spaced targets are faster and safer; Practical UI B11: Make targets large and separated

**ORCA guide items covered:** Control heights (sm, md, lg, xl)

---

## Motion

`id: motion` · level: primitives · source: Tangerine

Short, purposeful transitions explain interface changes; ORCA keeps feedback quick and respects reduced-motion preferences.

### General description

Motion is movement and transition in an interface, such as fades and slides, used to give feedback and explain what changed.

#### Use cases

- Giving feedback on hover and press.
- Showing something opening, arriving or closing.
- Showing progress or loading.

#### When not to use it

- Decorative animation that slows people down.
- Long or looping effects, except loading indicators; keep feedback fast.

#### Best practices

- Keep interface animations short, under about 400 milliseconds.
- Use the same timing for the same kind of change.
- Respect the reduced-motion setting and show the end state.
- Use easing that decelerates for things that arrive.

### When to use

- Use snap for immediate hover feedback, fast for small control changes, and brisk for switches, accordions and drawers.
- Use ease-in for an element leaving or a hover fading, and ease-out for a state arriving.
- Keep motion tied to a visible state change so it helps explain what just happened.

### When not to use

- Using motion as decoration or delaying a control response.
- Interface feedback longer than 0.333s; duration-slow is reserved, not a normal interaction choice.
- Looping motion except for spinners, skeletons and indeterminate progress.

### How to use

- Use `--orca-duration-snap` (0.1s) for button, tab and row hover; `--orca-duration-fast` (0.165s) for field fills, chevrons and card lift.
- Use `--orca-duration-brisk` (0.333s) for switches, accordions, drawers and progress; the 0.5s slow token is reserved.
- Use `--orca-ease-in` for hover fading away and `--orca-ease-out` for a new state arriving.
- The global `prefers-reduced-motion: reduce` rule shortens transitions and animations and disables smooth scrolling.

### Accessibility

- Respect `prefers-reduced-motion`; the ORCA base stylesheet reduces animation and transition durations and disables smooth scrolling.
- Do not communicate state through movement alone: retain visible text, shape, focus and status changes.

#### Example: Button hover · snap

```django
<button class="orca-button" type="button" style="transition: background-color var(--orca-duration-snap) var(--orca-ease-in)">Hover for quick feedback</button>
```

#### Example: Switch state · brisk

```django
<label class="orca-switch">
  <input type="checkbox" role="switch">
  <span class="orca-switch__track"></span>
  <span>Show archived items</span>
</label>
```

#### Example: Accordion summary · brisk

```django
<div class="orca-accordion">
  <details>
    <summary>
      <span class="orca-accordion__marker orca-accordion__marker--plus">
        {% icon "plus" size="xs" %}
      </span>
      <span class="orca-accordion__marker orca-accordion__marker--minus">
        {% icon "minus" size="xs" %}
      </span>
      Why did this report change?
    </summary>
    <div class="orca-accordion__panel">
      <p class="orca-p">The content follows the disclosure control; motion stays attached to the user's action.</p>
    </div>
  </details>
</div>
```

#### Example: Reduced-motion support

```django
<p class="orca-p">The ORCA base stylesheet respects <code class="orca-code">prefers-reduced-motion</code> and shortens transitions and animations.</p>
```

**Tokens:** `--orca-duration-snap`, `--orca-duration-fast`, `--orca-duration-brisk`, `--orca-duration-slow`, `--orca-ease-in`, `--orca-ease-out`

**Principles applied:** Doherty threshold: respond within 400 ms; show progress for anything slower; Von Restorff effect: the one thing that differs is noticed; use emphasis sparingly

**ORCA guide items covered:** Animation; Motion

---

## Aspect-ratio utilities

`id: aspect-ratio` · level: primitives · source: ORCA

Reserve the space of images and video before they load.

### General description

An aspect ratio is the proportion of an element's width to its height. Setting it ahead of time reserves space before the content loads.

#### Use cases

- Reserving room for images and video while they load.
- Keeping thumbnails and cards a consistent shape.
- Framing embedded maps or charts.

#### When not to use it

- Leaving media without set dimensions; the page jumps when it loads.
- Stretching images to fit; crop or letterbox instead.

#### Best practices

- Set the ratio before the media loads.
- Use common ratios such as 16:9, 4:3 and 1:1.
- Crop images to fill the frame without distortion.
- Write alt text for every image.

### When to use

- Any image, video, snapshot or chart whose size is unknown until it loads.

### How to use

- Wrapper: put `.orca-ratio orca-ratio--16x9` around the media. The wrapper reserves the space, clips overflow, paints `--orca-bg-alt` while loading and crops direct `img`, `video`, `iframe` and `canvas` children with `object-fit: cover`. Modifiers: 1x1, 4x3, 3x2, 16x9, 21x9 and 3x4; add `.orca-ratio--contain` to letterbox instead of crop.
- Single element: add `.orca-aspect-16x9` (also 1x1, 4x3, 3x2, 21x9) directly to the media when no wrapper is wanted. It only sets `aspect-ratio`, so give the element a width and `object-fit: cover` yourself.
- Custom ratio: keep the `.orca-ratio` wrapper and set `style="--orca-ratio: 5 / 4"`. The custom property overrides its default 16 / 9 without needing a modifier class.

#### Example: Landscape image · 16:9

```django
<figure class="orca-vstack orca-vstack--tight">
  <div class="orca-ratio orca-ratio--16x9" style="max-width: 40rem">
    <img src="{% static "orca/img/sample-aspect-landscape.jpg" %}" alt="City street with yellow taxis between tall buildings" loading="lazy">
  </div>
  <figcaption class="orca-small orca-muted">The frame reserves its space before the image loads.</figcaption>
</figure>
```

#### Example: Portrait media · 3:4

```django
<div class="orca-ratio orca-ratio--3x4" style="max-width: 20rem">
  <img src="{% static "orca/img/sample-aspect-portrait.jpg" %}" alt="Smiling woman in a red top" loading="lazy">
</div>
```

#### Example: Square avatar crop

```django
<div class="orca-ratio orca-ratio--1x1" style="max-width: 12rem">
  <img src="{% static "orca/img/sample-aspect-square.jpg" %}" alt="Headshot of a smiling man" loading="lazy">
</div>
```

#### Example: Single element and custom ratio

```django
<div class="orca-row orca-row--16" style="align-items: flex-start">
  <figure class="orca-vstack orca-vstack--tight" style="flex: 1 1 14rem; max-width: 20rem; margin: 0">
    <img class="orca-aspect-4x3" src="{% static "orca/img/sample-aspect-landscape.jpg" %}" alt="City street with yellow taxis between tall buildings" loading="lazy" style="width: 100%; object-fit: cover">
    <figcaption class="orca-small orca-muted"><strong>Single element:</strong> <code class="orca-code">.orca-aspect-4x3</code> on the image itself, with a width and <code class="orca-code">object-fit: cover</code>.</figcaption>
  </figure>
  <figure class="orca-vstack orca-vstack--tight" style="flex: 1 1 14rem; max-width: 20rem; margin: 0">
    <div class="orca-ratio" style="--orca-ratio: 5 / 4">
      <img src="{% static "orca/img/sample-aspect-square.jpg" %}" alt="Headshot of a smiling man" loading="lazy">
    </div>
    <figcaption class="orca-small orca-muted"><strong>Custom ratio:</strong> a <code class="orca-code">.orca-ratio</code> wrapper with <code class="orca-code">--orca-ratio: 5 / 4</code> instead of a modifier class.</figcaption>
  </figure>
</div>
```

**Classes:** `.orca-ratio`, `.orca-ratio--1x1`, `.orca-ratio--4x3`, `.orca-ratio--3x2`, `.orca-ratio--16x9`, `.orca-ratio--21x9`, `.orca-ratio--3x4`, `.orca-ratio--contain`, `.orca-aspect-1x1`, `.orca-aspect-4x3`, `.orca-aspect-3x2`, `.orca-aspect-16x9`, `.orca-aspect-21x9`

**Principles applied:** Doherty threshold: respond within 400 ms; show progress for anything slower

**ORCA guide items covered:** Aspect-ratio utilities

---

## Scrollbar style

`id: scrollbar` · level: primitives · source: ORCA

A thin, token-coloured scrollbar for inner regions that scroll independently from the page.

### General description

A scrollbar shows that content continues beyond the visible area and lets people move through it. Inner regions can have their own slim scrollbar.

#### Use cases

- Scrolling long panels, menus and sidebars.
- Scrolling code blocks and long lists inside a page.
- Showing that a region holds more content.

#### When not to use it

- Restyling the main page scrollbar; leave the system default.
- Hiding scrollbars completely; people lose the cue that more exists.

#### Best practices

- Keep scrollbars visible and with enough contrast.
- Limit nested scrolling regions where possible.
- Give scroll areas a clear height so the edge is obvious.
- Make sure keyboard users can scroll them.

### When to use

- A panel, code sample, sidebar or menu needs its own vertical or horizontal scrolling.
- Long content should stay available inside a bounded region without stretching the whole page.

### When not to use

- Styling or hiding the page's main scrollbar: leave it to the browser and operating system.
- Hiding an inner scrollbar when it is the only cue that more content is available.
- Making a scrollable region keyboard-inaccessible or removing its visible focus indicator.

### How to use

- Add `.orca-scroll` to the element that owns overflow; it sets `overflow: auto` and a thin themed scrollbar.
- Give a region a meaningful accessible name and `tabindex="0"` when keyboard users need to focus and scroll it.
- Use a token-based max size to bound a panel; let its content determine the scrolling direction when possible.
- Pair keyboard-focusable regions with visible scroll instructions linked through `aria-describedby`.
- Scrollbar colours follow `--orca-border-strong`; the transparent track keeps the surface visible.

### Accessibility

- Keep the scrollbar visible as a cue that more content is available.
- Make independently scrollable regions reachable by keyboard and give each region an accessible name.
- Name the arrow keys in visible instructions and associate them with the region using `aria-describedby`.
- Do not rely on a scrollbar alone to expose essential content; provide visible labels and natural page structure.

#### Example: Scrollable list

```django
<p class="orca-small orca-muted" id="recent-activity-scroll-help">Focus the list and press the Down Arrow to read older activity.</p>
<div class="orca-scroll" role="region" aria-label="Recent activity" aria-describedby="recent-activity-scroll-help" tabindex="0" style="max-block-size: calc(var(--orca-space-96) + var(--orca-space-64)); padding: var(--orca-space-8); border: var(--orca-border-width) solid var(--orca-border)">
  <ul class="orca-stack">
    <li>Quarterly report created</li>
    <li>Owner changed to Priya Shah</li>
    <li>3 new comments added</li>
    <li>Review requested from Alex Chen</li>
    <li>Revenue forecast updated</li>
    <li>Finance team mentioned you</li>
    <li>Attachment added to project</li>
    <li>Review completed by Alex Chen</li>
    <li>Due date moved to 18 December</li>
    <li>Quarterly report shared with the team</li>
    <li>Budget assumptions updated</li>
    <li>Report approved by Priya Shah</li>
  </ul>
</div>
```

#### Example: Scrollable code sample

```django
<p class="orca-small orca-muted" id="orca-config-scroll-help">Focus the configuration and use the arrow keys to inspect every line.</p>
<pre class="orca-scroll" role="region" aria-label="Long configuration example" aria-describedby="orca-config-scroll-help" tabindex="0" style="max-block-size: calc(var(--orca-space-96) + var(--orca-space-64)); max-inline-size: var(--orca-measure); padding: var(--orca-space-8); border: var(--orca-border-width) solid var(--orca-border)"><code>ORCA = {
    "BRAND": {
        "name": "Northstar",
        "logo": "brand/logo.svg",
        "font_sans": '"Inter", "Segoe UI", "Helvetica Neue", "Noto Sans", sans-serif',
        "font_mono": '"JetBrains Mono", "SFMono-Regular", Consolas, monospace',
    },
    "DENSITY": "dense",
    "THEME": "auto",
    "DOCS_ENABLED": True,
}</code></pre>
```

#### Example: Horizontal overflow

```django
<p class="orca-small orca-muted" id="report-period-scroll-help">Focus the report and use the Left and Right Arrow keys to see every month.</p>
<div class="orca-scroll" role="region" aria-label="Monthly report periods" aria-describedby="report-period-scroll-help" tabindex="0" style="max-inline-size: var(--orca-measure); padding: var(--orca-space-8); border: var(--orca-border-width) solid var(--orca-border); white-space: nowrap">
  <span>January 2026 · February 2026 · March 2026 · April 2026 · May 2026 · June 2026 · July 2026 · August 2026 · September 2026 · October 2026 · November 2026 · December 2026</span>
</div>
```

**Classes:** `.orca-scroll`

**Tokens:** `--orca-border-strong`

**Principles applied:** Practical UI S06: Make essential content visible or discoverable

**ORCA guide items covered:** Scrollbar style

---
