"""The ORCA documentation website.

Everything on it is generated from the package itself (catalogue, tokens, icons), so the site can never drift from
the code. Serve it with ``path("orca/", include("orca.urls"))``; export it as static HTML with
``python manage.py orca_site <folder>``. Disable with ``ORCA['DOCS_ENABLED'] = False``.
"""

from __future__ import annotations

from django.http import Http404, HttpResponsePermanentRedirect, HttpResponseRedirect, JsonResponse
from django.shortcuts import render
from django.template import Context, Template, TemplateSyntaxError
from django.urls import reverse
from django.utils.html import escape
from django.utils.safestring import mark_safe

from . import __released__, __version__, icons, javascript as js_reference, tokens
from .catalogue import registry
from .catalogue.format import format_example
from .catalogue.principles import PRINCIPLE_DESCRIPTIONS
from . import composition
from .catalogue import levels
from .catalogue.guide import LEVELS
from .conf import DARK_GROUNDS, LIGHT_GROUNDS, compute_brand, docs_enabled
from .samples import SAMPLE

# Starting points for the brand generator: (name, colour). Each is a plain brand colour; ORCA adjusts it for contrast.
BRAND_PRESETS = [("Teal", "#0f95a1"), ("Indigo", "#4f46e5"), ("Purple", "#7a1fa2"), ("Green", "#1a7f4b"),
                 ("Orange", "#d9480f"), ("Crimson", "#c2185b"), ("Slate", "#475569")]

PRELUDE = "{% load orca static %}"

# Guide pages, in reading order: (slug, title, one-line summary)
GUIDE = [
    ("installation", "Installation", "Install the package, add the app and load ORCA in your base template."),
    ("usage", "Usage", "The four levels of ORCA, from primitives to ready-made page templates, and how to build a screen with them."),
    ("brand-and-themes", "Brand and themes", "The brand tokens a project may change, and the light and dark themes."),
    ("brand-generator", "Brand generator", "Try a brand colour, theme and density on this page, then copy the ORCA settings into your project."),
    ("ai-agents", "For AI agents", "How coding agents look elements up, the hard rules they follow and how their output is checked."),
    ("principles", "Principles", "What the Practical UI and Laws of UX principles mean, and how they guide clear, consistent and accessible interfaces."),
    ("accessibility", "Accessibility", "Contrast, focus, touch targets, motion and markup commitments, and how they are tested."),
    ("localization", "Localization", "Translation, right-to-left layouts, text expansion, dates, times and numbers."),
    ("tooling", "Tooling", "Command line, lint, system checks, the build and the static documentation export."),
    ("roadmap", "Levels and roadmap", "The four ORCA levels, what puts an element in each, and what each release delivered."),
]
GUIDE_TITLES = {slug: title for slug, title, _ in GUIDE}
REFERENCE_GUIDES = {"principles", "accessibility", "roadmap"}
# Icons of the documentation sidebar (shown alone when it is collapsed to a rail).
GUIDE_ICONS = {"installation": "repository", "usage": "code", "brand-and-themes": "sun", "brand-generator": "settings", "ai-agents": "generative-ai",
               "principles": "book", "accessibility": "show", "localization": "website", "tooling": "devtools", "roadmap": "map"}
LEVEL_ICONS = {"primitive": "grid", "simple": "cluster-host", "complex": "blueprint", "template": "folder"}


# Live examples of the Usage guide page: (key, title, template). Rendered with ORCA's tags, shown with their code.
USAGE_EXAMPLES = [
    ("primitives", "A button and a status badge", """<div class="orca-row">
  <button class="orca-button orca-button--primary" type="submit">Save video</button>
  <button class="orca-button" type="button">Cancel</button>
  <span class="orca-badge orca-badge--subtle orca-badge--positive">{% icon "success" %}Online</span>
</div>"""),
    ("simple", "A form field", """<div class="orca-field" style="max-width: 24rem">
  <label class="orca-label" for="usage-email">Email address</label>
  <p class="orca-help" id="usage-email-help">We send the monthly report here.</p>
  <input class="orca-input" id="usage-email" name="email" type="email" autocomplete="email" aria-describedby="usage-email-help">
</div>"""),
    ("complex", "A chart drawn from Python data", """{% orca_chart "bar" sample.by_entrance title="Visitors by entrance" subtitle="Today" %}"""),
    ("own_component", "A component of your own: a usage meter", """<div class="orca-stack" style="max-width: 20rem">
  <div class="orca-row" style="justify-content: space-between">
    <span id="usage-meter-label">Uploads this month</span>
    <span class="orca-num orca-muted">8 of 10</span>
  </div>
  <span class="orca-progress-track" role="meter" aria-labelledby="usage-meter-label" aria-valuenow="8" aria-valuemin="0" aria-valuemax="10">
    <span class="orca-progress-fill" style="--orca-value: 80%"></span>
  </span>
</div>"""),
    ("javascript", "A toast and a copy button", """<div class="orca-row">
  <button class="orca-button" type="button" data-orca-toast="Video saved">Show a toast</button>
  <code class="orca-code" id="usage-key">orca_3f9a2c</code>
  <button class="orca-button orca-button--sm" type="button" data-orca-copy="usage-key"><span data-orca-copy-label>Copy key</span></button>
</div>"""),
]


def render_snippet(html: str) -> str:
    """Render an example snippet with ORCA's template tags available."""
    try:
        return Template(PRELUDE + html).render(Context({"sample": SAMPLE}))
    except TemplateSyntaxError as exc:  # surfaced by the test suite
        return f'<p class="orca-error">Example failed to render: {exc}</p>'


def _guard():
    if not docs_enabled():
        raise Http404("The ORCA documentation is disabled (ORCA['DOCS_ENABLED'] = False).")


# How the ORCA guide (the inventory ORCA was built from) names its parts. They predate the four levels.
GUIDE_PARTS = {"primitive": "Primitives", "component": "Components", "pattern": "Patterns", "template": "Templates"}

LEVEL_URLS = {"primitive": "orca:index", "simple": "orca:simple", "complex": "orca:complex", "template": "orca:templates"}


def _levels() -> list[dict]:
    return [{"key": lvl, "title": registry.LEVEL_TITLES[lvl], "url": LEVEL_URLS[lvl], "icon": LEVEL_ICONS[lvl],
             "count": len(registry.all_elements(lvl)), "nav": [(c, registry.by_category(c.key)) for c in registry.categories(lvl)]}
            for lvl in registry.RELEASED_LEVELS]


def _ctx(page: str, **extra) -> dict:
    return {
        "levels": _levels(), "nav": [(c, registry.by_category(c.key)) for c in registry.categories()],
        "guide": GUIDE, "guide_nav": [(s, t, GUIDE_ICONS.get(s, "book")) for s, t, _ in GUIDE if s not in REFERENCE_GUIDES],
        "page": page, "version": __version__, "updated": __released__, **extra,
    }


def _guide_neighbors(slug: str) -> tuple[tuple[str, str] | None, tuple[str, str] | None]:
    if slug in REFERENCE_GUIDES:
        pages = [("javascript", reverse("orca:javascript"), "JavaScript")]
        pages.extend((guide_slug, reverse("orca:guide", args=[guide_slug]), title)
                     for guide_slug, title, _ in GUIDE if guide_slug in REFERENCE_GUIDES)
        pages.append(("catalogue-json", reverse("orca:catalogue-json"), "Catalogue JSON"))
    else:
        pages = [(guide_slug, reverse("orca:guide", args=[guide_slug]), title)
                 for guide_slug, title, _ in GUIDE if guide_slug not in REFERENCE_GUIDES]

    index = next(i for i, (page_slug, _, _) in enumerate(pages) if page_slug == slug)
    previous = (pages[index - 1][1], pages[index - 1][2]) if index else None
    if index + 1 < len(pages):
        following = (pages[index + 1][1], pages[index + 1][2])
    elif slug == "tooling":
        following = (reverse("orca:index"), "Primitives")
    else:
        following = None
    return previous, following


def _stats() -> dict:
    els = registry.all_elements()
    return {
        "elements": len(els),
        "primitives": len(registry.all_elements("primitive")),
        "simple": len(registry.all_elements("simple")),
        "complex": len(registry.all_elements("complex")),
        "templates": len(registry.all_elements("template")),
        "guide_items": sum(len(v) for lvl in LEVELS.values() for v in lvl.values()),
        "categories": len(registry.categories()),
        "icons": len(icons.names()),
        "tokens": len(tokens.semantic_tokens()) + len(tokens.ALL_SCALES),
        "brand_keys": len(tokens.BRAND_TOKENS),
    }


def home(request):
    """The site has no landing page of its own: the root opens the first guide page."""
    _guard()
    return HttpResponseRedirect(reverse("orca:guide", args=[GUIDE[0][0]]))


LEVEL_INTROS = {
    "primitive": "The basic elements: buttons, inputs, badges, text, icons, and the colour, type and spacing styles everything else uses. Break one down further and it stops being useful.",
    "simple": "Built from primitives with HTML and CSS alone: layouts, form fields, lists, cards, alerts, headers. Copy the markup, change the content. Nothing to wire up.",
    "complex": "Components that need JavaScript and backend code: menus, dialogs, pickers, data tables, charts, calendars, schedulers and planning boards. Each says what orca.js does for it and what your Python passes in, usually through one template tag.",
    "template": "Ready-to-use Django templates for whole pages: the base layouts, a user profile, list, detail and form views, a dashboard and more. Extend one, fill its blocks, and point a view at it. Each has a live preview with placeholder content.",
}


def level_index(request, level="primitive"):
    _guard()
    return render(request, "orca/docs/index.html", _ctx(
        registry.LEVEL_TITLES[level].lower(), level=level, level_title=registry.LEVEL_TITLES[level], title=registry.LEVEL_TITLES[level],
        kicker="Catalogue", level_intro=LEVEL_INTROS[level], elements=registry.all_elements(level),
        level_nav=[(c, registry.by_category(c.key)) for c in registry.categories(level)],
    ))


def primitives(request):
    return level_index(request, "primitive")


def simple_components(request):
    return level_index(request, "simple")


def complex_components(request):
    return level_index(request, "complex")


def templates(request):
    return level_index(request, "template")


def moved(request, to):
    """Addresses from before the four levels (components/, patterns/, templates/) lead to their new pages."""
    _guard()
    return HttpResponsePermanentRedirect(reverse(to))


def template_preview(request, element_id):
    """A template-level element rendered as a whole page with placeholder content (shown in an iframe)."""
    _guard()
    el = registry.get(element_id)
    if el is None or not el.preview:
        raise Http404(f"No ORCA template preview {element_id!r}")
    from .previews import context

    return render(request, el.preview_template(), context(el.id))


def _principles() -> list[dict]:
    used: dict[str, list] = {}
    for el in registry.all_elements():
        for key in el.laws:
            used.setdefault(key, []).append(el)
    laws = [{"key": k, "name": registry.LAWS[k], "description": PRINCIPLE_DESCRIPTIONS[k], "kind": "Laws of UX"} for k in registry.LAWS]
    pui = [{"key": k, "name": registry.PRACTICAL_UI[k], "description": PRINCIPLE_DESCRIPTIONS[k], "kind": "Practical UI"}
           for k in sorted(registry.PRACTICAL_UI) if k in used]
    return laws + pui


def guide(request, slug):
    _guard()
    if slug not in GUIDE_TITLES:
        raise Http404(f"No guide page {slug!r}")
    extra = {"title": GUIDE_TITLES[slug], "kicker": "Guide", "slug": slug}
    if slug == "brand-and-themes":
        extra.update(brand_tokens=tokens.BRAND_TOKENS, brand=compute_brand())
    if slug == "brand-generator":
        primary_colors = tokens.primary_defaults()
        extra.update(brand_data={"defaults": {t.key: t.default for t in tokens.BRAND_TOKENS},
                                 "grounds": {"light": list(LIGHT_GROUNDS), "dark": list(DARK_GROUNDS)},
                                 "primaryDefaults": primary_colors},
                     brand_defaults={t.key: t.default for t in tokens.BRAND_TOKENS},
                     primary_default_fill=primary_colors["light"]["--orca-primary"],
                     primary_default_on=primary_colors["light"]["--orca-primary-on"], presets=BRAND_PRESETS)
    if slug == "principles":
        extra.update(principles=_principles())
    if slug == "roadmap":
        level_defs = [{"level": lv, "released": lv.key in registry.RELEASED_LEVELS,
                       "next": lv.key not in registry.RELEASED_LEVELS and (i == 0 or registry.LEVEL_DEFS[i - 1].key in registry.RELEASED_LEVELS)}
                      for i, lv in enumerate(registry.LEVEL_DEFS)]
        extra.update(stats=_stats(), level_defs=level_defs,
                     coverage=[(GUIDE_PARTS[part], [(s, len(items)) for s, items in sections.items()])
                               for part, sections in LEVELS.items()])
    if slug == "tooling":
        extra.update(stats=_stats())
    if slug == "usage":
        extra.update(stats=_stats(), examples={k: {"title": t, "html": format_example(h), "rendered": mark_safe(render_snippet(h))}
                                               for k, t, h in USAGE_EXAMPLES})
    extra["prev"], extra["next"] = _guide_neighbors(slug)
    return render(request, f"orca/docs/guide/{slug}.html", _ctx(f"guide-{slug}", **extra))


def _color_palette_references() -> list[dict]:
    rows = [
        {
            "name": f"--orca-gray-{step}",
            "usage": "Neutral palette",
            "description": f"Raw neutral step {step} ({value}); use it to define semantic colours or as a data palette, not directly for interface roles.",
            "swatch": value,
        }
        for step, value in tokens.NEUTRAL
    ]
    rows.extend(
        {
            "name": f"--orca-{name}",
            "usage": "Charts, zones and calendars",
            "description": f"Raw {name.rsplit('-', 1)[0]} hue, step {name.rsplit('-', 1)[1]} ({value}); steps run from light to dark at comparable perceived lightness.",
            "swatch": value,
        }
        for name, value in tokens.hue_scale()
    )
    rows.extend(
        {
            "name": f"--orca-{token.name}",
            "usage": token.usage,
            "light": token.light,
            "dark": token.dark or token.light,
            "swatch": f"var(--orca-{token.name})",
        }
        for token in tokens.chart_tokens()
    )
    return rows


def _semantic_color_references() -> list[dict]:
    return [
        {
            "name": f"--orca-{token.name}",
            "group": token.group,
            "usage": token.usage,
            "light": token.light,
            "dark": token.dark or token.light,
        }
        for token in tokens.semantic_tokens()
    ]


def _brand_color_references(brand) -> list[dict]:
    settings = {token.key: token for token in tokens.BRAND_TOKENS}
    usage = {
        "--orca-brand": "Brand colour for decorative marks and thin brand rules.",
        "--orca-brand-strong": "Text-bearing brand fill, kept at 4.5:1 contrast with its text colour.",
        "--orca-brand-strong-hover": "Hover fill for text-bearing brand surfaces.",
        "--orca-brand-strong-active": "Pressed fill for text-bearing brand surfaces.",
        "--orca-brand-on": "Text and icons on text-bearing brand fills.",
        "--orca-brand-bar": "Top-bar fill derived from the brand colour for white text.",
        "--orca-brand-bar-hover": "Hover fill for the top bar.",
        "--orca-brand-bar-active": "Pressed fill for the top bar.",
        "--orca-brand-bar-on": "Fixed white text and icons on the top bar.",
        "--orca-accent": "Interactive colour for links, checked controls and selection.",
        "--orca-accent-hover": "Hover colour for interactive accents.",
        "--orca-primary": "Fill of the main action.",
        "--orca-primary-hover": "Hover fill of the main action.",
        "--orca-primary-active": "Pressed fill of the main action.",
        "--orca-primary-on": "Text and icons on the main action.",
    }
    rows = []
    for name, light in brand.css["light"].items():
        if not name.startswith(("--orca-brand", "--orca-accent", "--orca-primary")):
            continue
        if name == "--orca-brand-on":
            setting_keys = ("on_color",)
        elif name == "--orca-brand-bar-on":
            setting_keys = ()
        elif name.startswith("--orca-brand-strong"):
            setting_keys = ("color", "on_color")
        elif name.startswith("--orca-primary-on"):
            setting_keys = ("primary_on",)
        elif name.startswith("--orca-primary"):
            setting_keys = ("primary",)
        elif name.startswith("--orca-accent"):
            setting_keys = ("accent", "accent_dark")
        else:
            setting_keys = ("color",)
        rows.append({
            "name": name,
            "settings": [
                {"key": key, "usage": settings[key].usage,
                 "theme": "Light" if key == "accent" else "Dark" if key == "accent_dark" else ""}
                for key in setting_keys
            ],
            "fixed": "Fixed ORCA colour" if not setting_keys else "",
            "usage": usage[name],
            "light": light,
            "dark": brand.css["dark"][name],
            "swatch": f"var({name})",
        })

    rows.extend(
        {
            "name": f"--orca-{token.name}",
            "settings": [],
            "fixed": "Fixed ORCA token",
            "usage": token.usage,
            "light": token.light,
            "dark": token.dark or token.light,
            "swatch": f"var(--orca-{token.name})",
        }
        for token in tokens.semantic_tokens() if token.group == "Grounds"
    )
    return rows


def _primitive_neighbors(element_id: str) -> tuple[tuple[str, str], tuple[str, str] | None]:
    primitives = [el for category in registry.categories("primitive") for el in registry.by_category(category.key)]
    index = next(i for i, el in enumerate(primitives) if el.id == element_id)
    previous = (reverse("orca:element", args=[primitives[index - 1].id]), primitives[index - 1].name) if index else (reverse("orca:index"), "Primitives")
    following = (reverse("orca:element", args=[primitives[index + 1].id]), primitives[index + 1].name) if index + 1 < len(primitives) else None
    return previous, following


def element(request, element_id):
    _guard()
    el = registry.get(element_id)
    if el is None:
        raise Http404(f"No ORCA element {element_id!r}")
    if el.preview:
        src = reverse("orca:preview", args=[el.id])
        frame = f'<iframe class="orca-template-preview" id="preview-{el.id}" src="{src}" title="Preview: {escape(el.name)}" loading="lazy"></iframe>'
        examples = [{"title": "Live preview", "html": el.example_list()[0][1], "rendered": mark_safe(frame), "preview_url": src,
                     "frame_id": f"preview-{el.id}"}]
    else:
        examples = [{"title": t, "html": format_example(h), "rendered": mark_safe(render_snippet(h))} for t, h in el.examples]
    related = [registry.get(r) for r in el.related if registry.get(r)]
    uses = [registry.get(u) for u in el.uses if registry.get(u)]
    used_by = [e for e in registry.all_elements() if el.id in e.uses]
    category = next(c for c in registry.categories() if c.key == el.category)
    level_url = reverse(LEVEL_URLS.get(el.level, "orca:index"))
    template = {
        "color-palette": "orca/docs/color-palette.html",
        "semantic-colors": "orca/docs/semantic-colors.html",
        "brand-color": "orca/docs/brand-color.html",
    }.get(el.id, "orca/docs/element.html")
    palette_references = _color_palette_references() if el.id == "color-palette" else []
    semantic_references = _semantic_color_references() if el.id == "semantic-colors" else []
    brand_references = _brand_color_references(compute_brand()) if el.id == "brand-color" else []
    palette_prev, palette_next = _primitive_neighbors(el.id) if el.id in {"color-palette", "semantic-colors", "brand-color"} else (None, None)
    return render(request, template, _ctx(
        el.id, el=el, examples=examples, related=related, uses=uses, used_by=used_by, title=el.name, needs=levels.needs(el),
        composition=composition.svg(el.id), composition_text=composition.explain(el.id), composition_primitives=composition.primitives(el.id) if el.level != "primitive" else [],
        level_title=registry.LEVEL_TITLES[el.level], level_url=level_url,
        palette_references=palette_references, semantic_references=semantic_references,
        brand_references=brand_references,
        prev=palette_prev, next=palette_next,
        kicker=f"{registry.LEVEL_TITLES[el.level]} · {category.title}",
        breadcrumbs=[(registry.LEVEL_TITLES[el.level], level_url), (category.title, f"{level_url}#cat-{category.key}")],
    ))


def token_list(request):
    _guard()
    brand = compute_brand()
    return render(request, "orca/docs/tokens.html", _ctx(
        "tokens", title="Tokens", kicker="Reference", semantic=tokens.semantic_tokens(), scales=tokens.ALL_SCALES, brand=brand,
        brand_rows=[(k, v, brand.css["dark"][k]) for k, v in brand.css["light"].items()],
        brand_tokens=tokens.BRAND_TOKENS, neutral=tokens.NEUTRAL, hues=tokens.HUES, steps=list(tokens.STEPS),
    ))


def icon_list(request):
    _guard()
    items = [(name, mark_safe(icons.svg(name, size="m"))) for name in icons.names()]
    return render(request, "orca/docs/icons.html", _ctx("icons", title="Icons", kicker="Reference", items=items, aliases=sorted(icons.ALIASES.items())))


def javascript(request):
    """The reference of orca.js: every data attribute, the window.ORCA functions and the events, with the elements that use each."""
    _guard()
    examples = [(el, " ".join(h for _, h in el.example_list())) for el in registry.all_elements()]

    def seen_in(attr: str) -> list:
        return [el for el, html in examples if attr in html][:3]

    groups = [{"group": g, "hooks": [{"hook": h, "name": h.attr.split("=")[0], "seen_in": seen_in(h.attr.split("=")[0])} for h in g.hooks]}
              for g in js_reference.GROUPS]
    return render(request, "orca/docs/javascript.html", _ctx(
        "javascript", title="JavaScript", kicker="Reference", groups=groups, api=js_reference.API, events=js_reference.EVENTS,
        hook_count=len(js_reference.attributes()),
    ))


def catalogue_json(request):
    _guard()
    return JsonResponse(registry.as_json(), json_dumps_params={"ensure_ascii": False, "indent": 1})
