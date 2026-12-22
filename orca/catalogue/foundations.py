from .registry import Element, add, category

C = category(
    "foundations", "Base styles",
    "The tokens all other elements are built from: colour, type, space, shape, elevation, layers, size and motion. "
    "Use the names, never raw values. Projects may change only brand tokens.",
)

add(Element(
    "color-palette", "Colour palette", C,
    "Raw colours: a 13-step gray scale and eleven hues with nine numbered steps each.",
    why="A small, named palette keeps colour consistent and lets semantic tokens point at known values "
        "(Practical UI C18: name raw colours separately from their uses). Generating the hues in OKLCH gives every "
        "step the same perceived lightness across hues, so a chart's series read as equally important.",
    when=["Charts, zones, calendars and illustrations that need several distinct categories.",
          "Defining a new semantic token inside ORCA itself."],
    avoid=["Text, controls, backgrounds and status: use `semantic-colors`.",
           "Separating series by hue alone: also vary lightness or add a shape, label or pattern."],
    how=["Gray: `--orca-gray-0` (white) to `--orca-gray-1000` (black).",
         "Hues: `--orca-{red|orange|amber|yellow|green|teal|cyan|blue|indigo|purple|pink}-{100..900}`; 100 is lightest.",
         "For data series use `--orca-chart-1`…`--orca-chart-8`, which pick contrasting steps for each theme.",
         "Text on a hue step: steps 100–400 take `--orca-text` in light themes; 600–900 take white."],
    tokens=["gray-500", "blue-600", "chart-1", "heat-3"],
    laws=["C18", "C03", "aesthetic"],
    examples=[("Gray and one hue", """<div class="orca-row">
  <span class="orca-swatch" style="--orca-swatch: var(--orca-gray-200)"></span>
  <span class="orca-swatch" style="--orca-swatch: var(--orca-gray-500)"></span>
  <span class="orca-swatch" style="--orca-swatch: var(--orca-gray-900)"></span>
  <span class="orca-swatch" style="--orca-swatch: var(--orca-teal-200)"></span>
  <span class="orca-swatch" style="--orca-swatch: var(--orca-teal-500)"></span>
  <span class="orca-swatch" style="--orca-swatch: var(--orca-teal-800)"></span>
</div>""")],
    guide=["Colour palette", "Neutral scale (gray)", "Hue scales (eleven hues, numbered steps)"],
    related=["semantic-colors", "swatch"], source="ORCA",
))

add(Element(
    "semantic-colors", "Semantic colour tokens", C,
    "Colours named by their job: text, backgrounds, lines, interaction, status, actions, planning and data.",
    why="Components written against roles (`--orca-text-muted`, `--orca-border-strong`) work in every theme without "
        "change, and every role carries a tested contrast promise (Practical UI C09, C01).",
    when=["Every colour in every element and page."],
    avoid=["Picking a token for its look instead of its job (a muted heading is still `--orca-text`).",
           "`--orca-border` (decorative, 1.6:1) on a control: controls need `--orca-border-strong` (3:1)."],
    how=["Text: `text` (body, labels, headings), `text-muted` (help, meta), `text-inactive` (unselected nav).",
         "Backgrounds: `bg` page, `bg-alt` separate region, `bg-input` fields, `bg-hover`, `bg-active` (pressed, selected), `bg-elevated` floating.",
         "Lines: `border` decorative, `border-strong` controls, `border-weak` row separators.",
         "Status families `info`, `positive`, `caution`, `negative`, `neutral`: the bare name for marks and text, `-bg` for tints, `-fill` for solid badges.",
         "Actions: `primary*` (main action, green), `danger*` (confirmed destruction), `brand-strong*` (brand fill).",
         "Pair every status colour with an icon and a word."],
    a11y=["`text` and `text-muted` hold 4.5:1 on `bg`, `bg-alt` and `bg-input` in every theme.",
          "Known exception from Vanilla: `caution` text is 3.0:1 in light themes, so never use it alone."],
    tokens=["text", "text-muted", "bg", "bg-alt", "border-strong", "positive", "negative-bg", "primary"],
    laws=["C09", "C18", "C01", "C04"],
    examples=[("Roles in use", """<div style="background: var(--orca-bg-alt); padding: var(--orca-space-16); border: var(--orca-border-width) solid var(--orca-border)">
  <p class="orca-p">Body text uses <code class="orca-code">--orca-text</code>.</p>
  <p class="orca-p orca-muted">Secondary text uses <code class="orca-code">--orca-text-muted</code>.</p>
  <span class="orca-badge orca-badge--subtle orca-badge--positive">{% icon "success" %} Approved</span>
</div>""")],
    guide=["Semantic colour tokens"],
    related=["color-palette"],
))

add(Element(
    "brand-color", "Brand colour and surfaces", C,
    "The one brand colour, the fills derived from it, and the page surfaces it sits on.",
    why="One brand colour plus neutrals is usually enough (Practical UI C07). Deriving the text-carrying fill "
        "automatically keeps any brand colour readable, moving the contrast work from the developer to the system "
        "(Tesler's law).",
    when=["One brand moment per page: the top bar, brand button, logo mark or a highlight rule.",
          "Re-branding: set `ORCA['BRAND']['color']` and nothing else."],
    avoid=["More than one brand-filled element per screen (Von Restorff: emphasis loses power when repeated).",
           "Showing status: brand never means success, warning or error.",
           "Links and checked controls: use the accent colour."],
    how=["`--orca-brand`: the colour as given, for decorative marks and 3px bars (needs only 3:1).",
         "`--orca-brand-strong`: fills that carry text, darkened until `--orca-brand-on` reads at 4.5:1.",
         "`--orca-brand-strong-hover` / `-active`: derived hover and pressed fills.",
         "Surfaces: page `--orca-bg`, set-apart regions `--orca-bg-alt`, floating `--orca-bg-elevated`.",
         "Set it in settings; any adjustment ORCA makes is reported as a system-check warning (`orca.W001`)."],
    a11y=["Never show state by brand colour alone; selection uses the accent and a shape."],
    tokens=["brand", "brand-strong", "brand-strong-hover", "brand-on", "bg", "bg-alt", "bg-elevated"],
    laws=["C07", "C08", "restorff", "tesler"],
    examples=[("Brand moments", """<div class="orca-stack">
  <span class="orca-row">{% orca_logo href="" %}</span>
  <hr class="orca-divider orca-divider--brand">
  <button class="orca-button orca-button--brand" type="button">Start free trial</button>
</div>""")],
    guide=["Brand colour and surfaces"],
    related=["accent-color", "button", "logo"], source="ORCA",
))

add(Element(
    "accent-color", "Accent colour", C,
    "The single interactive colour: links, checked ticks, radios, switches, progress, selected days.",
    why="One consistent action colour teaches people what they can act on (Practical UI C07); using it for every "
        "'on' state makes selection recognisable at a glance.",
    when=["Links, checked ticks, radios and switches, progress fills, selected calendar days, "
          "accent outlines and badges."],
    avoid=["Static headings or decorative icons: action colour on non-interactive things misleads (C07).",
           "Large fills behind long text."],
    how=["Use `var(--orca-accent)`; hover is `var(--orca-accent-hover)`.",
         "Set `ORCA['BRAND']['accent']` (light) and optionally `accent_dark`; ORCA adjusts it to 4.5:1.",
         "Text on an accent fill is `var(--orca-bg)`."],
    a11y=["Holds 4.5:1 on `bg` and `bg-alt` in every theme, so it works for link text."],
    tokens=["accent", "accent-hover"],
    laws=["C07", "jakob"],
    examples=[
        ("Accent links", """<p class="orca-p">Read the <a class="orca-link" href="#">retention policy</a>.</p>"""),
        ("Selected controls", """<div class="orca-stack">
  <label class="orca-check"><input type="checkbox" name="daily-report" checked><span class="orca-check__box"></span>Email me a daily report</label>
  <label class="orca-switch"><input type="checkbox" name="autoplay" role="switch" checked><span class="orca-switch__track"></span><span>Autoplay videos</span></label>
</div>"""),
        ("Progress", """<div class="orca-stack">
  <span id="accent-progress-label">Video export</span>
  <progress class="orca-progress" value="64" max="100" aria-labelledby="accent-progress-label">64%</progress>
  <span class="orca-small orca-muted">64% complete</span>
</div>"""),
    ],
    guide=["Accent colour"],
    related=["text-link", "checkbox"], source="ORCA",
))

add(Element(
    "typography", "Fonts and type styles", C,
    "Google Sans Flex (variable) for interface text, JetBrains Mono for code, on a fixed type scale.",
    why="A variable sans serif gives the interface a clear weight hierarchy and optical sizing (Practical UI T01, T04); "
        "a fixed scale makes hierarchy predictable (T05).",
    when=["Every piece of text; pick the style by role: heading, title, body, detail, help, label or code."],
    avoid=["New sizes or weights in page CSS.", "Weights outside 400–700 or faux bold and italic styles.",
           "All caps for anything longer than a short label (W07)."],
    how=["Heading: `--orca-type-h1`…`h6`, `--orca-type-page-title`, `--orca-type-display`.",
         "Use 400 for body and detail, 500 for buttons, 600 for labels and subheadings, and 700 for page titles.",
         "Title: `--orca-type-title` (panel and card titles, 18/24 600); body: `--orca-type-body` (16/24) and `--orca-type-body-strong` (600).",
         "Detail: `--orca-type-detail` (14/20) for meta, validation messages and timestamps; help text: `--orca-type-help` (13/18) for form hints; `--orca-type-label` (12/16 600) for table headers, badges, kickers and stat card labels.",
         "Figure: `--orca-type-figure` (28/36 600) for a stat card's number.",
         "Google Sans Flex uses optical sizing automatically: body and UI text get text proportions, while display text gets display proportions. Keep `font-optical-sizing: auto` enabled.",
         "Use `--orca-tracking-tight` for display and large headings and `--orca-tracking-snug` for subheadings and page titles.",
         "Code: `--orca-type-code` with `--orca-font-mono` (JetBrains Mono, self-hosted; it keeps 0/O and 1/l/I distinct). Code blocks use the `--orca-code-*` tokens.",
         "Numbers in tables and stats get `font-variant-numeric: tabular-nums` (`.orca-num`).",
         "Apply as `font: var(--orca-type-body)`. Brand tokens `font_sans` / `font_mono` swap the families."],
    a11y=["Sizes are in rem so they follow the user's font-size setting; the root grows to 18px above 1681px.",
          "Running text is capped at `--orca-measure` (70ch)."],
    tokens=["type-h1", "type-title", "type-body", "type-detail", "type-help", "type-label", "type-code", "weight-regular",
            "weight-medium", "weight-strong", "tracking-tight", "tracking-snug", "font-sans", "font-mono"],
    laws=["T01", "T04", "T05", "T07", "T09", "aesthetic"],
    examples=[("The scale", """<div class="orca-stack">
  <p class="orca-h3">Heading 3 · 24/32 600</p>
  <p class="orca-panel-title">Title · 18/24 600</p>
  <p class="orca-p">Body · 16/24 400</p>
  <p class="orca-small orca-muted">Detail · 14/20 400</p>
  <p class="orca-card-kicker">Label · 12/16 600</p>
  <code class="orca-code">Code · JetBrains Mono</code>
</div>"""),
        ("Font families", """<div class="orca-stack">
  <p class="orca-p">Interface text · Google Sans Flex</p>
  <code class="orca-code">const index = 0; // 0/O and 1/l/I</code>
</div>"""),
        ("Measure and numbers", """<div class="orca-stack">
  <p class="orca-p" style="max-width: var(--orca-measure)">Keep running text to a comfortable line length so readers can track each line without losing their place.</p>
  <p class="orca-p">Monthly total: <span class="orca-num">1,234.50</span></p>
</div>""")],
    guide=["Fonts", "Type scale", "Type styles (heading, title, body, detail)", "Monospace font"],
    related=["heading", "paragraph"],
))

add(Element(
    "spacing", "Spacing scale", C,
    "Eleven spacing steps on the 8px unit, named by their pixel value.",
    why="A small set of spacing options removes guesswork and makes grouping visible: related things sit closer "
        "than unrelated things (Miller's law, Practical UI L08, L09).",
    when=["Every margin, padding and gap."],
    avoid=["Values off the scale (6px, 10px, 18px).", "Using the same gap at every nesting level: it flattens grouping."],
    how=["`--orca-space-2` label to field · `--orca-space-4` menu rows and help text · `-8` icon to label, related controls, between options · "
         "`-12` inside tabs and small control padding · `-16` button and input side padding, card padding, between fields · "
         "`-24` between sections · `-32` between page regions · `-48` alert text inset.",
         "Work from the inside out: the innermost gap is smallest.",
         "For a tighter interface, use `ORCA['DENSITY'] = 'dense'` or `data-density=\"dense\"` on a region instead of inventing smaller spacing values.",
         "Utilities: `.orca-stack` (column, 8px), `.orca-row` (wrapping row, 8px; `.orca-row--16`)."],
    tokens=["space-2", "space-4", "space-8", "space-12", "space-16", "space-24", "space-32", "space-40", "space-48", "space-64", "space-96"],
    laws=["miller", "L08", "L09", "L01"],
    examples=[
        ("Nested groups", """<div style="padding: var(--orca-space-16); border: var(--orca-border-width) solid var(--orca-border); display: grid; gap: var(--orca-space-24)">
  <div style="display: grid; gap: var(--orca-space-4)"><p class="orca-panel-title">Profile</p><p class="orca-small orca-muted">Name and role stay together.</p></div>
  <div style="display: grid; gap: var(--orca-space-4)"><p class="orca-panel-title">Activity</p><p class="orca-small orca-muted">A larger gap separates this group.</p></div>
</div>"""),
        ("Scale steps", """<div class="orca-stack">
  <p class="orca-p" style="padding-inline-start: var(--orca-space-8); border-inline-start: var(--orca-bar) solid var(--orca-accent)">Related content · 8</p>
  <p class="orca-p" style="padding-inline-start: var(--orca-space-24); border-inline-start: var(--orca-bar) solid var(--orca-accent)">Separate section · 24</p>
  <p class="orca-p" style="padding-inline-start: var(--orca-space-48); border-inline-start: var(--orca-bar) solid var(--orca-accent)">Large inset · 48</p>
</div>"""),
        ("Layout utilities", """<div class="orca-stack">
  <div class="orca-row"><span class="orca-badge orca-badge--grey">Draft</span><span class="orca-badge orca-badge--grey">Review</span><span class="orca-badge orca-badge--grey">Published</span></div>
  <div class="orca-row orca-row--16"><button class="orca-button" type="button">Back</button><button class="orca-button" type="button">Continue</button></div>
</div>"""),
    ],
    guide=["Spacing scale (8 px)"],
    related=["divider"],
))

add(Element(
    "borders", "Borders", C,
    "Three line weights: 1px hairline, 1.5px outline, 3px emphasis bar.",
    why="Consistent line weights make structure readable without decoration (Practical UI S02); the 3px bar is "
        "reserved for emphasis so it keeps its meaning.",
    when=["Hairline: rules, table header line, row separators.", "1.5px: outlines of buttons, cards and tick boxes.",
          "3px: the selected tab, the focus ring, a highlight rule."],
    avoid=["Borders that box every group (Practical UI L01): use space first."],
    how=["Width tokens: `--orca-hairline`, `--orca-border-width`, `--orca-bar`.",
         "Colour tokens: `--orca-border` (decorative), `--orca-border-strong` (controls, 3:1), `--orca-border-weak` (rows)."],
    tokens=["hairline", "border-width", "bar", "focus-width", "border", "border-strong", "border-weak"],
    laws=["R18", "S02"],
    examples=[
        ("Decorative separators", """<div class="orca-stack">
  <p class="orca-p">A paragraph ends here.</p>
  <hr class="orca-divider orca-divider--flush">
  <p class="orca-p">A hairline separates related content.</p>
</div>"""),
        ("Control boundaries", """<div class="orca-stack">
  <button class="orca-button" type="button">Outlined action</button>
  <div class="orca-field"><label class="orca-label" for="border-project">Project name</label><input class="orca-input" id="border-project" type="text" value="Quarterly review"></div>
</div>"""),
        ("Emphasis and focus", """<div class="orca-stack">
  <hr class="orca-divider orca-divider--highlight orca-divider--flush">
  <a class="orca-link" href="#">Focus a link to see its outline</a>
</div>"""),
    ],
    guide=["Borders"],
    related=["divider"],
))

add(Element(
    "radii", "Corner radii", C,
    "ORCA is square; only round marks and bar ends are rounded.",
    why="One consistent shape language is part of the system's recognisable look (Aesthetic–usability effect); "
        "rounding reserved for round marks (radios, dots, avatars) keeps those marks distinct from boxes (checkboxes).",
    when=["`--orca-radius-none` for every box: buttons, fields, cards, menus, dialogs, badges, tags.",
          "`--orca-radius-round` for radios, status dots, avatars, step markers, the switch handle.",
          "`--orca-radius-pill` for the switch track and count badges; `--orca-radius-bar` for progress tracks."],
    avoid=["Rounding a checkbox: square means pick many, round means pick one (Practical UI R07)."],
    how=["Use the tokens even for 0, so a later rounding change only edits a token."],
    tokens=["radius-none", "radius-round", "radius-pill", "radius-bar"],
    laws=["aesthetic", "R07"],
    examples=[
        ("Square surfaces", """<div class="orca-row orca-row--16">
  <button class="orca-button" type="button">Button</button>
  <span class="orca-badge orca-badge--grey">Badge</span>
  <span class="orca-tag">Keyword</span>
</div>"""),
        ("Round identity and status marks", """<div class="orca-row orca-row--16">
  <span class="orca-avatar orca-avatar--s">AL</span>
  <span class="orca-dot orca-dot--positive" aria-hidden="true"></span><span class="orca-small">Available</span>
  <span class="orca-radio"><input type="radio" name="radius-demo" checked><span class="orca-radio__dot"></span><span>One choice</span></span>
</div>"""),
        ("Bar ends", """<div class="orca-stack">
  <span id="radius-progress-label">Upload progress</span>
  <progress class="orca-progress" value="64" max="100" aria-labelledby="radius-progress-label">64%</progress>
  <span class="orca-small orca-muted">The track uses the bar radius, not a rounded card.</span>
</div>"""),
    ],
    guide=["Corner radii (rounding)"],
))

add(Element(
    "shadows", "Shadows and elevation", C,
    "Six Material Design–inspired shadow levels (0–5), with semantic aliases for cards, floating surfaces and dragged items.",
    why="Depth signals what sits above the page and what can be moved (Practical UI C12, L05). A crisp key shadow "
        "and a softer ambient shadow make each level distinct without relying on one overly diffuse blur.",
    when=["`shadow-0`: resting cards, panels and page sections.",
          "`shadow-1` / `shadow-card`: the subtle hover lift of an interactive card.",
          "`shadow-2` / `shadow-elevated`: menus, dropdown lists and popovers.",
          "`shadow-3` and `shadow-4`: intermediate levels for floating surfaces that need more separation.",
          "`shadow-5` / `shadow-dragged`: dragged items, floating action buttons and prominent overlays such as dialogs, drawers and toasts."],
    avoid=["Shadows on resting cards, panels or page sections: use a border or `bg-alt`.",
           "Using a shadow as a substitute for the named `z-index` layers; stacking order and visual elevation are separate."],
    how=["Use the fixed `.orca-elevation-0` … `.orca-elevation-5` utilities instead of custom shadow values.",
         "Utilities 2–5 also set `--orca-bg-elevated`; this surface contrast helps elevation remain visible in dark themes.",
         "Semantic aliases keep component intent clear: `shadow-card` is level 1, `shadow-elevated` is level 2, and `shadow-dragged` is level 5."],
    a11y=["Do not rely on shadow alone to communicate state or focus; retain visible labels, focus indicators and surface contrast."],
    tokens=["shadow-0", "shadow-1", "shadow-2", "shadow-3", "shadow-4", "shadow-5",
            "shadow-card", "shadow-elevated", "shadow-dragged", "bg-elevated"],
    classes=[".orca-elevation-0", ".orca-elevation-1", ".orca-elevation-2", ".orca-elevation-3",
             ".orca-elevation-4", ".orca-elevation-5"],
    laws=["C12", "L05"],
    examples=[
        ("Resting and interactive cards", """<div class="orca-row orca-row--16">
  <article class="orca-card"><div class="orca-card__body"><h3 class="orca-card-title">At rest</h3><p class="orca-p">A border defines this panel.</p></div></article>
  <article class="orca-card orca-card--link"><div class="orca-card__body"><h3 class="orca-card-title"><a class="orca-card__link" href="#">Interactive</a></h3><p class="orca-p">Hover to see its restrained lift.</p></div></article>
</div>"""),
        ("Floating surfaces", """<div class="orca-row orca-row--16">
  <div class="orca-elevation-2" style="padding: var(--orca-space-16)">Menu or popover</div>
  <div class="orca-elevation-5" style="padding: var(--orca-space-16)">Dragged item</div>
</div>"""),
        ("Elevation utilities", """<div class="orca-row orca-row--16">
  <div class="orca-elevation-0" style="padding: var(--orca-space-8)">0 · flat</div>
  <div class="orca-elevation-1" style="padding: var(--orca-space-8)">1 · card hover</div>
  <div class="orca-elevation-2" style="padding: var(--orca-space-8)">2 · menu</div>
  <div class="orca-elevation-3" style="padding: var(--orca-space-8)">3 · raised surface</div>
  <div class="orca-elevation-4" style="padding: var(--orca-space-8)">4 · higher surface</div>
  <div class="orca-elevation-5" style="padding: var(--orca-space-8)">5 · prominent overlay</div>
</div>"""),
    ],
    guide=["Shadows (card, elevated, dragged)", "Elevation utilities"],
))

add(Element(
    "layers", "Layers (z-index)", C,
    "A fixed stacking order from page content to the skip link.",
    why="A named stacking order prevents the 'z-index: 9999' arms race and keeps overlapping elements predictable. "
        "Native modal dialogs enter the browser top layer, so a toast that must appear above one belongs inside the dialog.",
    when=["Any positioned element that must sit above or below another."],
    avoid=["Raw z-index numbers."],
    how=["Order: `layer-base` 0 < `raised` 1 < `sticky` 10 < `sidebar` 20 < `dropdown` 100 < `drawer` 150 < `dialog` 200 < `toast` 300 < `tooltip` 400 < `skip` 1000.",
         "Use the matching `z-index: var(--orca-layer-…)` token; ORCA's toast stack already uses `--orca-layer-toast`.",
         "A toast that must appear above a native modal dialog must be inside that dialog; a z-index cannot move an element out of the browser top layer."],
    tokens=["layer-base", "layer-raised", "layer-sticky", "layer-sidebar", "layer-dropdown", "layer-drawer", "layer-dialog", "layer-toast", "layer-tooltip", "layer-skip"],
    laws=["peak-end"],
    examples=[
        ("Dialog layer", """<button class="orca-button" type="button" data-orca-dialog-open="layers-dialog">Open dialog</button>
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
</dialog>"""),
        ("Toast layer", """<div class="orca-stack">
  <button class="orca-button" type="button" data-orca-toast="Settings saved" data-orca-toast-tone="positive">Show toast</button>
  <p class="orca-small orca-muted">ORCA positions its toast stack with <code class="orca-code">--orca-layer-toast</code>.</p>
</div>"""),
        ("Dropdown layer", """<div class="orca-anchor">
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
</div>"""),
        ("Skip link visible on focus", """<div style="position: relative; min-height: var(--orca-space-64); overflow: hidden">
  <a class="orca-skip-link" href="#layers-main" style="z-index: var(--orca-layer-skip)">Skip to main content</a>
  <p class="orca-p">Tab into this example to reveal the skip link.</p>
  <div id="layers-main" tabindex="-1" class="orca-p">Main content starts here.</div>
</div>"""),
    ],
    guide=["Layers"], source="ORCA",
))

add(Element(
    "control-heights", "Control heights", C,
    "Five heights shared by buttons, single-line fields, selects and toggles: sm, dense, md, lg, xl.",
    why="Controls that share a height line up in rows and toolbars (alignment), and the 44px touch minimum is applied "
        "in one place for every control (Fitts's law, Practical UI B11).",
    when=["md (40px) by default; dense (37px) in top bars and filter bars; sm (22.5px) inside table rows; "
          "lg (44px) for touch-first screens; xl (48px) for phone primary actions."],
    avoid=["Mixing heights in one row of controls."],
    how=["Modifiers: `--sm`, `--dense`, `--lg`, `--xl` on `.orca-button`, `.orca-input`, `.orca-select`, `.orca-icon-button`.",
         "On coarse pointers and below 620px every control grows to `--orca-control-lg` (44px) automatically."],
    tokens=["control-sm", "control-dense", "control-md", "control-lg", "control-xl"],
    laws=["fitts", "B11"],
    examples=[
        ("Button heights", """<div class="orca-stack">
  <div class="orca-row">
    <button class="orca-button orca-button--sm" type="button">Small</button>
    <button class="orca-button orca-button--dense" type="button">Dense</button>
    <button class="orca-button" type="button">Default</button>
    <button class="orca-button orca-button--lg" type="button">Large</button>
    <button class="orca-button orca-button--xl" type="button">Extra large</button>
  </div>
  <p class="orca-small orca-muted">Coarse pointers and narrow screens raise small and dense controls to the touch minimum.</p>
</div>"""),
        ("Aligned fields and actions", """<div class="orca-row" style="align-items: flex-end">
  <div class="orca-field"><label class="orca-label" for="height-search">Search</label><input class="orca-input" id="height-search" type="search" value="Invoices"></div>
  <button class="orca-button" type="button">Find</button>
  <div class="orca-field"><label class="orca-label" for="height-sort">Sort results</label><select class="orca-select" id="height-sort"><option>Newest first</option></select></div>
</div>"""),
    ],
    guide=["Control heights (sm, md, lg, xl)"],
))

add(Element(
    "motion", "Motion", C,
    "Short, purposeful transitions explain interface changes; ORCA keeps feedback quick and respects reduced-motion preferences.",
    why="Motion is useful when it connects an action to its result: a hover responds, a switch changes state, or a panel opens. "
        "A consistent scale keeps feedback within the 400 ms Doherty threshold, while the global reduced-motion rule "
        "minimizes transitions and animations for people who ask for less motion.",
    when=["Use snap for immediate hover feedback, fast for small control changes, and brisk for switches, accordions and drawers.",
          "Use ease-in for an element leaving or a hover fading, and ease-out for a state arriving.",
          "Keep motion tied to a visible state change so it helps explain what just happened."],
    avoid=["Using motion as decoration or delaying a control response.",
           "Interface feedback longer than 0.333s; duration-slow is reserved, not a normal interaction choice.",
           "Looping motion except for spinners, skeletons and indeterminate progress."],
    how=["Use `--orca-duration-snap` (0.1s) for button, tab and row hover; `--orca-duration-fast` (0.165s) for field fills, chevrons and card lift.",
         "Use `--orca-duration-brisk` (0.333s) for switches, accordions, drawers and progress; the 0.5s slow token is reserved.",
         "Use `--orca-ease-in` for hover fading away and `--orca-ease-out` for a new state arriving.",
         "The global `prefers-reduced-motion: reduce` rule shortens transitions and animations and disables smooth scrolling."],
    a11y=["Respect `prefers-reduced-motion`; the ORCA base stylesheet reduces animation and transition durations and disables smooth scrolling.",
          "Do not communicate state through movement alone: retain visible text, shape, focus and status changes."],
    tokens=["duration-snap", "duration-fast", "duration-brisk", "duration-slow", "ease-in", "ease-out"],
    laws=["doherty", "restorff"],
    examples=[
        ("Button hover · snap", """<button class="orca-button" type="button" style="transition: background-color var(--orca-duration-snap) var(--orca-ease-in)">Hover for quick feedback</button>"""),
        ("Switch state · brisk", """<label class="orca-switch"><input type="checkbox" role="switch"><span class="orca-switch__track"></span><span>Show archived items</span></label>"""),
        ("Accordion summary · brisk", """<div class="orca-accordion"><details>
  <summary><span class="orca-accordion__marker orca-accordion__marker--plus">{% icon "plus" size="xs" %}</span><span class="orca-accordion__marker orca-accordion__marker--minus">{% icon "minus" size="xs" %}</span>Why did this report change?</summary>
  <div class="orca-accordion__panel"><p class="orca-p">The content follows the disclosure control; motion stays attached to the user's action.</p></div>
</details></div>"""),
        ("Reduced-motion support", """<p class="orca-p">The ORCA base stylesheet respects <code class="orca-code">prefers-reduced-motion</code> and shortens transitions and animations.</p>"""),
    ],
    guide=["Animation", "Motion"],
))

add(Element(
    "aspect-ratio", "Aspect-ratio utilities", C,
    "Reserve the space of images and video before they load.",
    why="Reserving space stops the page jumping when media arrives, which feels faster and avoids mis-taps "
        "(Doherty threshold: perceived performance; Fitts's law).",
    when=["Any image, video, snapshot or chart whose size is unknown until it loads."],
    how=["Wrapper: put `.orca-ratio orca-ratio--16x9` around the media. The wrapper reserves the space, clips overflow, paints `--orca-bg-alt` while loading and crops direct `img`, `video`, `iframe` and `canvas` children with `object-fit: cover`. Modifiers: 1x1, 4x3, 3x2, 16x9, 21x9 and 3x4; add `.orca-ratio--contain` to letterbox instead of crop.",
         "Single element: add `.orca-aspect-16x9` (also 1x1, 4x3, 3x2, 21x9) directly to the media when no wrapper is wanted. It only sets `aspect-ratio`, so give the element a width and `object-fit: cover` yourself.",
         "Custom ratio: keep the `.orca-ratio` wrapper and set `style=\"--orca-ratio: 5 / 4\"`. The custom property overrides its default 16 / 9 without needing a modifier class."],
    classes=[".orca-ratio", ".orca-ratio--1x1", ".orca-ratio--4x3", ".orca-ratio--3x2", ".orca-ratio--16x9", ".orca-ratio--21x9", ".orca-ratio--3x4", ".orca-ratio--contain", ".orca-aspect-1x1", ".orca-aspect-4x3", ".orca-aspect-3x2", ".orca-aspect-16x9", ".orca-aspect-21x9"],
    laws=["doherty"],
    examples=[
        ("Landscape image · 16:9", """<figure class="orca-vstack orca-vstack--tight">
  <div class="orca-ratio orca-ratio--16x9" style="max-width: 40rem">
    <img src="{% static "orca/img/sample-aspect-landscape.jpg" %}" alt="City street with yellow taxis between tall buildings" loading="lazy">
  </div>
  <figcaption class="orca-small orca-muted">The frame reserves its space before the image loads.</figcaption>
</figure>"""),
        ("Portrait media · 3:4", """<div class="orca-ratio orca-ratio--3x4" style="max-width: 20rem">
  <img src="{% static "orca/img/sample-aspect-portrait.jpg" %}" alt="Smiling woman in a red top" loading="lazy">
</div>"""),
        ("Square avatar crop", """<div class="orca-ratio orca-ratio--1x1" style="max-width: 12rem">
  <img src="{% static "orca/img/sample-aspect-square.jpg" %}" alt="Headshot of a smiling man" loading="lazy">
</div>"""),
        ("Single element and custom ratio", """<div class="orca-row orca-row--16" style="align-items: flex-start">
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
</div>"""),
    ],
    guide=["Aspect-ratio utilities"], source="ORCA",
))

add(Element(
    "scrollbar", "Scrollbar style", C,
    "A thin, token-coloured scrollbar for inner regions that scroll independently from the page.",
    why="A visible scrollbar tells people that a panel, code sample or menu contains more content (Practical UI S06). "
        "ORCA styles only the inner region with a thin thumb using `--orca-border-strong`; the browser and operating system "
        "still provide the scrolling behavior, input-device support and main page scrollbar.",
    when=["A panel, code sample, sidebar or menu needs its own vertical or horizontal scrolling.",
          "Long content should stay available inside a bounded region without stretching the whole page."],
    avoid=["Styling or hiding the page's main scrollbar: leave it to the browser and operating system.",
           "Hiding an inner scrollbar when it is the only cue that more content is available.",
           "Making a scrollable region keyboard-inaccessible or removing its visible focus indicator."],
    how=["Add `.orca-scroll` to the element that owns overflow; it sets `overflow: auto` and a thin themed scrollbar.",
         "Give a region a meaningful accessible name and `tabindex=\"0\"` when keyboard users need to focus and scroll it.",
         "Use a token-based max size to bound a panel; let its content determine the scrolling direction when possible.",
         "Pair keyboard-focusable regions with visible scroll instructions linked through `aria-describedby`.",
         "Scrollbar colours follow `--orca-border-strong`; the transparent track keeps the surface visible."],
    a11y=["Keep the scrollbar visible as a cue that more content is available.",
          "Make independently scrollable regions reachable by keyboard and give each region an accessible name.",
          "Name the arrow keys in visible instructions and associate them with the region using `aria-describedby`.",
          "Do not rely on a scrollbar alone to expose essential content; provide visible labels and natural page structure."],
    classes=[".orca-scroll"], tokens=["border-strong"],
    laws=["S06"],
    examples=[
        ("Scrollable list", """<p class="orca-small orca-muted" id="recent-activity-scroll-help">Focus the list and press the Down Arrow to read older activity.</p>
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
</div>"""),
        ("Scrollable code sample", """<p class="orca-small orca-muted" id="orca-config-scroll-help">Focus the configuration and use the arrow keys to inspect every line.</p>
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
}</code></pre>"""),
        ("Horizontal overflow", """<p class="orca-small orca-muted" id="report-period-scroll-help">Focus the report and use the Left and Right Arrow keys to see every month.</p>
<div class="orca-scroll" role="region" aria-label="Monthly report periods" aria-describedby="report-period-scroll-help" tabindex="0" style="max-inline-size: var(--orca-measure); padding: var(--orca-space-8); border: var(--orca-border-width) solid var(--orca-border); white-space: nowrap">
  <span>January 2026 · February 2026 · March 2026 · April 2026 · May 2026 · June 2026 · July 2026 · August 2026 · September 2026 · October 2026 · November 2026 · December 2026</span>
</div>"""),
    ],
    guide=["Scrollbar style"], source="ORCA",
))
