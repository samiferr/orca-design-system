from .registry import ApiReference, Element, add, category

C = category(
    "identity", "Identity",
    "The product's logo and favicon, and people's avatars.",
)

add(Element(
    "logo", "Logo", C,
    "The product's logo image, or its name as a wordmark with a brand bar when no logo is set.",
    why="A consistent mark in a consistent place confirms where people are (Jakob's law). Falling back to plain type keeps "
        "every deployment branded without asking for artwork (Tesler's law).",
    when=["Top bar, sidebar header, login card, email header."],
    avoid=["Recolouring or stretching a logo file.", "More than one logo per screen."],
    how=["`{% orca_logo %}` links to '/'. `{% orca_logo href=\"\" %}` renders it without a link; `size=\"lg\"` for login screens.",
         "Configure `ORCA['BRAND']['logo']` (static path, SVG preferred) and `['name']` (alt text and wordmark)."],
    a11y=["The image alt is the product name, also for a linked logo (not 'logo')."],
    classes=[".orca-logo", ".orca-logo__img", ".orca-logo__mark", ".orca-logo--lg"],
    tokens=["brand"],
    apis=[ApiReference("{% orca_logo %}", "Renders the configured brand logo or wordmark; href and size control link behavior and large presentation.", "brand:logo,name")],
    laws=["jakob", "tesler"],
    examples=[("Logo", """<div class="orca-row orca-row--16">{% orca_logo %}{% orca_logo href="" size="lg" %}</div>""")],
    guide=["Logo"],
    related=["brand-color", "favicon"],
))

add(Element(
    "avatar", "Avatar", C,
    "A person's picture or initials in a circle (or square for organisations and devices).",
    why="Faces and initials let people recognise who did what faster than reading names (Miller's law: recognition "
        "over recall). Initials keep the layout stable when there is no photo (Postel's law).",
    when=["Next to a person's name in lists, comments, activity, the user chip.", "Square: organisations, sites, devices."],
    avoid=["An avatar with no name nearby, unless the name is in a tooltip and the people are well known."],
    how=["Image: `<span class=\"orca-avatar\"><img src=… alt=\"\"></span>` (empty alt when the name is beside it).",
         "Initials: `<span class=\"orca-avatar\" aria-hidden=\"true\">{{ user.get_full_name|orca_initials }}</span>`.",
         "Sizes: `--xs` 24, `--s` 32, default 40, `--l` 48, `--xl` 96. Square: `--square`.",
         "Presence: add `<span class=\"orca-avatar__presence orca-dot--positive\"></span>` and say the presence in text too."],
    a11y=["A standalone avatar needs the person's name: `alt` on the image, or `role=\"img\" aria-label` on initials."],
    classes=[".orca-avatar", ".orca-avatar--xs", ".orca-avatar--s", ".orca-avatar--l", ".orca-avatar--xl", ".orca-avatar--square", ".orca-avatar__presence"],
    tokens=["avatar-xs", "avatar-s", "avatar-m", "avatar-l", "avatar-xl", "neutral-bg"],
    apis=[ApiReference("orca_initials filter", "Returns initials from a person's name for a text avatar.")],
    laws=["miller", "postel"],
    examples=[("Sizes and kinds", """<div class="orca-row orca-row--16">
  <span class="orca-avatar orca-avatar--xs" aria-hidden="true">AL</span>
  <span class="orca-avatar orca-avatar--s" aria-hidden="true">AL</span>
  <span class="orca-avatar" aria-hidden="true">{{ "Grace Hopper"|orca_initials }}</span>
  <span class="orca-avatar orca-avatar--l"><img src="{% static "orca/img/sample-person.svg" %}" alt="Ada Lovelace"><span class="orca-avatar__presence orca-dot--positive"></span></span>
  <span class="orca-avatar orca-avatar--xl orca-avatar--square" role="img" aria-label="North building">NB</span>
</div>""")],
    guide=["Avatar (xs, s, l, xl)", "Avatar (square)", "Avatar initials", "Avatar image"],
))

add(Element(
    "favicon", "Favicon set", C,
    "The browser-tab and home-screen icons for the product.",
    why="People find their tab by its icon among many (Von Restorff); a consistent icon also marks installed apps.",
    when=["Every deployment."],
    how=["Set `ORCA['BRAND']['favicon']` to a 32px PNG or an SVG in your static files; `{% orca_head %}` writes the `<link rel=\"icon\">`.",
         "Installable apps also need apple-touch-icon (180px), 192px and 512px icons and a manifest in the base template.",
         "`theme-color` is written from the brand fill automatically."],
    tokens=["brand-strong"],
    apis=[ApiReference("{% orca_head %}", "Emits the configured favicon link and theme color in the document head.", "brand:favicon,color"),
          ApiReference("{% orca_brand %}", "Reads a configured brand value used by the head metadata.", "brand:all")],
    laws=["restorff"],
    examples=[("What orca_head writes", """<pre class="orca-code" style="display: block; white-space: pre-wrap">&lt;link rel="icon" href="/static/brand/favicon.svg" type="image/svg+xml"&gt;
&lt;meta name="theme-color" content="{% orca_brand "color" %}"&gt;</pre>""")],
    guide=["Favicon set", "Favicon"],
    related=["logo"],
))
