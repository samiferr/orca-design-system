# Page frame

The fixed parts of a page: site header, top bar, page head with its actions, footer, messages and error messages.

## Header

`id: site-header` · level: simple components · source: ORCA

Header of public pages: logo, a few section links and one or two actions, sticky at the top.

Built from: `logo-link`, `call-to-action`

Composition: Header of public pages: logo, a few section links and one or two actions, sticky at the top. Header is a simple component composed of 2 simple components: Logo link and Call to action. Logo link is itself composed of Logo. Call to action is itself composed of Button. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 2 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Header"] {
    <<simple component>>
  }
  class n1["Logo link"] {
    <<simple component>>
  }
  class n2["Logo"] {
    <<primitive>>
  }
  class n3["Call to action"] {
    <<simple component>>
  }
  class n4["Button"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n1 *-- "1" n2
  n0 *-- "1" n3
  n3 *-- "1..*" n4
```

### General description

The bar at the top of a website with the logo, a few main links and one or two actions. It helps visitors know where they are and where to go.

#### Use cases

- Marketing pages and documentation sites.
- Sign-in and sign-up pages.
- Public pages with a few main sections.

#### When not to use it

- Inside an application with many sections, use a top bar and a sidebar.
- Many links are better in a menu or footer.

#### Best practices

- Put the logo at the left and link it to the home page.
- Keep to about 5 links.
- Mark the current page.
- Make one action stand out.
- Let links wrap or collapse on small screens.

### When to use

- Public and marketing pages, documentation sites, sign-in pages.

### When not to use

- Inside the application: use the top bar.

### How to use

- `<header class="orca-site-header">` with the logo, `<nav aria-label="Main"><ul class="orca-site-header__nav">` and `.orca-site-header__actions`.
- At most 5 links; the current one gets `aria-current="page"`. On phones the links wrap under the logo.

#### Example: Header

```django
<header class="orca-site-header" style="position: static">
  {% orca_logo href="#" %}
  <nav aria-label="Main">
    <ul class="orca-site-header__nav">
      <li>
        <a href="#" aria-current="page">Product</a>
      </li>
      <li>
        <a href="#">Pricing</a>
      </li>
      <li>
        <a href="#">Docs</a>
      </li>
    </ul>
  </nav>
  <div class="orca-site-header__actions">
    <a class="orca-button orca-button--ghost" href="#">Sign in</a>
    <a class="orca-button orca-button--brand" href="#">Start free trial</a>
  </div>
</header>
```

**Classes:** `.orca-site-header`, `.orca-site-header__nav`, `.orca-site-header__actions`

**Tokens:** `--orca-layer-sticky`, `--orca-space-8`, `--orca-space-24`, `--orca-bg`, `--orca-hairline`, `--orca-border`, `--orca-space-4`, `--orca-space-16`, `--orca-text`

**APIs:** `{% orca_logo %}` — Renders the configured brand logo or wordmark; href and size control link behavior and large presentation.

**Principles applied:** Jakob's law: work the way products people already know work; Hick's law: fewer, clearer choices mean faster decisions; Practical UI B03: One primary action

**ORCA guide items covered:** Header

---

## Footer

`id: footer` · level: simple components · source: ORCA

The bottom of public pages: link columns, legal text and version.

Built from: `logo-link`, `link-column`, `fine-print`

Composition: The bottom of public pages: link columns, legal text and version. Footer is a simple component composed of 3 simple components: Logo link, Link column and Fine print. Link column comes one or more times (1..*); every other part is there exactly once (1). Logo link is itself composed of Logo. Link column is itself composed of Text link. Fine print is itself composed of Text link. Text link is used by more than one part, so it is drawn once, with a composition from each part that owns it. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 2 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Footer"] {
    <<simple component>>
  }
  class n1["Logo link"] {
    <<simple component>>
  }
  class n2["Logo"] {
    <<primitive>>
  }
  class n3["Link column"] {
    <<simple component>>
  }
  class n4["Text link"] {
    <<primitive>>
  }
  class n5["Fine print"] {
    <<simple component>>
  }
  n0 *-- "1" n1
  n1 *-- "1" n2
  n0 *-- "1..*" n3
  n3 *-- "1..*" n4
  n0 *-- "1" n5
  n5 *-- "1..*" n4
```

### General description

The area at the bottom of a page with links, legal text and company details. People look there for help, contact and policy links.

#### Use cases

- Contact, help and policy links.
- Legal notices and copyright.
- Secondary links not in the main navigation.

#### When not to use it

- Primary navigation belongs in the header.
- Important actions should not hide in the footer.

#### Best practices

- Group links in columns with short titles.
- Include privacy and terms links.
- Keep it simple and consistent on every page.
- Make links big enough to tap.

### When to use

- Public and documentation sites; a slim version (legal and version only) in applications.

### How to use

- `<footer class="orca-footer">` with `.orca-footer__cols` of `<ul class="orca-footer__col">` (first item `.orca-footer__col-title`) and `.orca-footer__legal`.

#### Example: Footer

```django
<footer class="orca-footer">
  {% orca_logo href="" %}
  <div class="orca-footer__cols">
    <ul class="orca-footer__col">
      <li class="orca-footer__col-title">Product</li>
      <li>
        <a class="orca-link" href="#">Features</a>
      </li>
      <li>
        <a class="orca-link" href="#">Pricing</a>
      </li>
    </ul>
    <ul class="orca-footer__col">
      <li class="orca-footer__col-title">Help</li>
      <li>
        <a class="orca-link" href="#">Documentation</a>
      </li>
      <li>
        <a class="orca-link" href="#">Contact support</a>
      </li>
    </ul>
  </div>
  <p class="orca-footer__legal">© 2026 Acme · <a class="orca-link" href="#">Privacy</a> · <a class="orca-link" href="#">Terms</a> · Version 0.3.0</p>
</footer>
```

**Classes:** `.orca-footer`, `.orca-footer__cols`, `.orca-footer__col`, `.orca-footer__col-title`, `.orca-footer__legal`

**Tokens:** `--orca-space-24`, `--orca-space-32`, `--orca-bg-alt`, `--orca-hairline`, `--orca-border`, `--orca-type-detail`, `--orca-text-muted`, `--orca-text`, `--orca-space-4`, `--orca-type-label`

**APIs:** `{% orca_logo %}` — Renders the configured brand logo or wordmark; href and size control link behavior and large presentation.

**Principles applied:** Jakob's law: work the way products people already know work; Miller's law: chunk information so working memory is not overloaded

**ORCA guide items covered:** Footer

---

## Page head

`id: page-head` · level: simple components · source: Tangerine

The top of a page's content: breadcrumbs or back link, title, subtitle, meta info and page actions.

Built from: `page-heading`, `breadcrumbs`, `create-button`, `status-dot`

Composition: The top of a page's content: breadcrumbs or back link, title, subtitle, meta info and page actions. Page head is a simple component composed of 4 parts: Page heading, Breadcrumbs, Create button (floating on phones) and Status dot. Breadcrumbs and Create button (floating on phones) are optional (0..1); Status dot can appear any number of times, or not at all (0..*); every other part is there exactly once (1). Page heading is itself composed of Page title, Page subtitle, Small text, Badge and Icon. Breadcrumbs is itself composed of Text link. Create button (floating on phones) is itself composed of Button and Icon. Icon is used by more than one part, so it is drawn once, with a composition from each part that owns it. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 8 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Page head"] {
    <<simple component>>
  }
  class n1["Page heading"] {
    <<simple component>>
  }
  class n2["Page title"] {
    <<primitive>>
  }
  class n3["Page subtitle"] {
    <<primitive>>
  }
  class n4["Small text"] {
    <<primitive>>
  }
  class n5["Badge"] {
    <<primitive>>
  }
  class n6["Icon"] {
    <<primitive>>
  }
  class n7["Breadcrumbs"] {
    <<simple component>>
  }
  class n8["Text link"] {
    <<primitive>>
  }
  class n9["Create button (floating on phones)"] {
    <<simple component>>
  }
  class n10["Button"] {
    <<primitive>>
  }
  class n11["Status dot"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n1 *-- "1" n2
  n1 *-- "1" n3
  n1 *-- "0..1" n4
  n1 *-- "0..1" n5
  n1 *-- "0..1" n6
  n0 *-- "0..1" n7
  n7 *-- "1..*" n8
  n0 *-- "0..1" n9
  n9 *-- "1" n10
  n9 *-- "1" n6
  n0 *-- "0..*" n11
```

### General description

The top part of a page's content. It tells people where they are with a title and breadcrumbs, and offers the main actions for the page.

#### Use cases

- The top of every application page.
- Showing the title with a short description.
- Placing the main actions in a predictable spot.

#### When not to use it

- Marketing pages usually use a hero section instead.
- Actions for a single row belong in that row.

#### Best practices

- Use one clear page title.
- Show breadcrumbs or a back link to say where the page sits.
- Make one action the main one.
- Put the main action in the same place on every page.

### When to use

- The top of every application page.

### How to use

- `<div class="orca-page-head">` with `.orca-page-head__text` (breadcrumbs or back link, `h1.orca-page-title`, `.orca-page-subtitle`, `.orca-page-head__meta`) and `.orca-page-head__actions`.
- Actions: secondary buttons first, then the primary or create button; on phones they stretch full width.

#### Example: Page head

```django
<div class="orca-page-head">
  <div class="orca-page-head__text">
    <nav class="orca-breadcrumbs" aria-label="Breadcrumb">
      <ol>
        <li>
          <a class="orca-link" href="#">Sites</a>
        </li>
        <li>
          <span aria-current="page">North building</span>
        </li>
      </ol>
    </nav>
    <h1 class="orca-page-title">Videos</h1>
    <p class="orca-page-subtitle">Every video from North building.</p>
    <p class="orca-page-head__meta">
      <span class="orca-status"><span class="orca-dot orca-dot--positive"></span>11 online</span>
      <span class="orca-status"><span class="orca-dot orca-dot--negative"></span>1 offline</span>
    </p>
  </div>
  <div class="orca-page-head__actions">
    <button class="orca-button" type="button">
      {% icon "upload" %}
      Export
    </button>
    <a class="orca-button orca-button--primary orca-create orca-create--static" href="#">
      {% icon "plus" %}
      Add video
    </a>
  </div>
</div>
```

#### Example: Title and one action

```django
<div class="orca-page-head">
  <div class="orca-page-head__text">
    <h1 class="orca-page-title">North building</h1>
    <p class="orca-page-subtitle">12 Rue de la Gare, Lille</p>
  </div>
  <div class="orca-page-head__actions">
    <a class="orca-button" href="#">
      {% icon "edit" %}
      Edit site
    </a>
  </div>
</div>
```

**Classes:** `.orca-page-head`, `.orca-page-head__text`, `.orca-page-head__meta`, `.orca-page-head__actions`

**Tokens:** `--orca-space-16`, `--orca-space-24`, `--orca-space-4`, `--orca-type-detail`, `--orca-text-muted`, `--orca-space-8`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Jakob's law: work the way products people already know work; Practical UI B03: One primary action; Practical UI L03: Establish an order of importance

**ORCA guide items covered:** Page head

---

## Messages region

`id: messages-region` · level: simple components · source: Tangerine

A region under the page head that shows the result of the last action, announced politely.

Built from: `flash-message`

Composition: A region under the page head that shows the result of the last action, announced politely. Messages region is a simple component composed of 1 simple component: Flash message. Flash message is itself composed of Alert. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 4 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Messages region"] {
    <<simple component>>
  }
  class n1["Flash message"] {
    <<simple component>>
  }
  class n2["Alert"] {
    <<simple component>>
  }
  class n3["Button"] {
    <<primitive>>
  }
  class n4["Icon"] {
    <<primitive>>
  }
  class n5["Icon button"] {
    <<primitive>>
  }
  class n6["Status icon"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n1 *-- "1" n2
  n2 *-- "0..1" n3
  n2 *-- "1..*" n4
  n2 *-- "0..1" n5
  n2 *-- "1" n6
```

### General description

A fixed spot on a page where messages about the result of an action appear, such as 'Saved' or a warning. Screen readers can announce them.

#### Use cases

- Confirming that a save or delete worked.
- Showing errors that need attention.
- Messages that must stay until read.

#### When not to use it

- Short, passing confirmations suit a toast.
- Errors on one field belong next to that field.

#### Best practices

- Always show messages in the same place.
- Announce them to screen readers.
- Say what happened and what to do next.
- Let people dismiss messages.
- Do not rely on colour alone.

### When to use

- Every page, in the base template, between the page head and the content.

### How to use

- `<div class="orca-messages-region" aria-live="polite">{% orca_messages %}</div>`; errors inside use `role="alert"`.
- Toasts float elsewhere; this region keeps messages until they are read.

#### Example: Region

```django
<div class="orca-messages-region" aria-live="polite">
  <div class="orca-messages">
    <div class="orca-alert orca-alert--positive" role="status">
      {% status_icon "positive" %}
      <p class="orca-alert__body">Video “Gate 1” added. Draw its zones next.</p>
      <button class="orca-icon-button orca-icon-button--dense orca-alert__close" type="button" aria-label="Dismiss message" data-orca-dismiss>
        {% icon "close" %}
      </button>
    </div>
  </div>
</div>
```

### Server code

What your views, forms, URLs or settings provide for this element.

#### View

```python
# Any view: add a message, then redirect (needs django.contrib.messages)
from django.contrib import messages

messages.success(request, "Report sent to 3 people.")
messages.error(request, "The export failed. Try again in a few minutes.")
# The app shell renders them; in other layouts put {% orca_messages %} at the top of the content.
```

**Classes:** `.orca-messages-region`, `.orca-messages`

**Tokens:** `--orca-space-8`, `--orca-space-24`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.; `{% orca_messages %}` — Renders Django messages as dismissible ORCA alerts, with errors announced assertively.; `{% status_icon %}` — Maps positive, caution, negative, info, and neutral tones to the corresponding status glyph.

**Principles applied:** Jakob's law: work the way products people already know work; Postel's law: accept varied input, output reliable and accessible UI; Peak–end rule: people judge an experience by its peak and its end

**ORCA guide items covered:** Messages region

---

## Filter panel

`id: filter-panel` · level: simple components · source: Tangerine

Labelled groups of filters with a result count and Clear all: the content of the filter drawer.

Built from: `choice-group`, `muted-text`, `small-text`, `button`, `link-action`, `panel-title`

Composition: Labelled groups of filters with a result count and Clear all: the content of the filter drawer. Filter panel is a simple component composed of 6 parts: Choice group, Muted text, Small text, Button, Link (tertiary action) and Panel title. Small text, Button, Link (tertiary action) and Panel title are optional (0..1); Choice group comes one or more times (1..*); Muted text can appear any number of times, or not at all (0..*). Choice group is itself composed of Radio, Checkbox, Label and Help text. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 9 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Filter panel"] {
    <<simple component>>
  }
  class n1["Choice group"] {
    <<simple component>>
  }
  class n2["Radio"] {
    <<primitive>>
  }
  class n3["Checkbox"] {
    <<primitive>>
  }
  class n4["Label"] {
    <<primitive>>
  }
  class n5["Help text"] {
    <<primitive>>
  }
  class n6["Muted text"] {
    <<primitive>>
  }
  class n7["Small text"] {
    <<primitive>>
  }
  class n8["Button"] {
    <<primitive>>
  }
  class n9["Link (tertiary action)"] {
    <<primitive>>
  }
  class n10["Panel title"] {
    <<primitive>>
  }
  n0 *-- "1..*" n1
  n1 *-- "0..*" n2
  n1 *-- "0..*" n3
  n1 *-- "1" n4
  n1 *-- "0..1" n5
  n0 *-- "0..*" n6
  n0 *-- "0..1" n7
  n0 *-- "0..1" n8
  n0 *-- "0..1" n9
  n0 *-- "0..1" n10
```

### General description

A set of filters in labelled groups with the number of matching results. People use it to narrow a long list or table to what they want.

#### Use cases

- Narrowing lists, tables and galleries.
- Combining several filters at once.
- Showing how many results match.

#### When not to use it

- A few simple options can be a dropdown or tabs.
- Free text search alone needs only a search field.

#### Best practices

- Group filters under clear headings.
- Show a live result count.
- Offer one 'Clear all' action.
- Put a search field first for long lists.
- Use checkboxes for choosing several values.

### When to use

- Inside the filter drawer of every page with filters.

### When not to use

- A side column of filters beside the list: page filters always open in the right drawer.

### How to use

- `<div class="orca-drawer__body orca-filter-panel">` inside the filter drawer's form (`method="get"`).
- One `<fieldset class="orca-filter-panel__group">` per dimension with checkbox lists; a search field that narrows the list goes first.
- Announce the number of results; the drawer footer's primary button repeats it ('Show 11 videos').

#### Example: Panel

```django
<form class="orca-filter-panel" method="get" aria-label="Filters" style="max-width: 15rem" onsubmit="return false">
  <div class="orca-filter-panel__head">
    <span class="orca-panel-title">Filters</span>
    <button class="orca-button orca-button--link" type="reset">Clear all</button>
  </div>
  <fieldset class="orca-filter-panel__group">
    <legend class="orca-label">Status</legend>
    <div class="orca-choice-group__items">
      <label class="orca-check"><input type="checkbox" checked><span class="orca-check__box"></span>Online <span class="orca-muted">11</span></label>
      <label class="orca-check"><input type="checkbox"><span class="orca-check__box"></span>Offline <span class="orca-muted">1</span></label>
    </div>
  </fieldset>
  <fieldset class="orca-filter-panel__group">
    <legend class="orca-label">Site</legend>
    <div class="orca-choice-group__items">
      <label class="orca-check"><input type="checkbox"><span class="orca-check__box"></span>North building</label>
      <label class="orca-check"><input type="checkbox"><span class="orca-check__box"></span>Warehouse</label>
    </div>
  </fieldset>
  <p class="orca-small orca-muted" role="status">11 videos match</p>
</form>
```

#### Example: Groups only, in a drawer body

```django
<div class="orca-filter-panel" style="max-width: 15rem">
  <fieldset class="orca-filter-panel__group">
    <legend class="orca-label">Status</legend>
    <div class="orca-choice-group__items">
      <label class="orca-check"><input type="checkbox" checked><span class="orca-check__box"></span>Published</label>
      <label class="orca-check"><input type="checkbox"><span class="orca-check__box"></span>Draft</label>
    </div>
  </fieldset>
</div>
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

**Classes:** `.orca-filter-panel`, `.orca-filter-panel__head`, `.orca-filter-panel__group`

**Tokens:** `--orca-space-16`, `--orca-space-8`, `--orca-hairline`, `--orca-border-weak`, `--orca-type-body-strong`, `--orca-space-4`

**Principles applied:** Miller's law: chunk information so working memory is not overloaded; Doherty threshold: respond within 400 ms; show progress for anything slower; Practical UI S04: Reveal secondary information when needed

**ORCA guide items covered:** Filter panel

---

## Page landmarks

`id: page-landmarks` · level: simple components · source: ORCA

The regions every page has: skip navigation, the main landmark and a place for dialogs.

Built from: `skip-navigation`

Composition: The regions every page has: skip navigation, the main landmark and a place for dialogs. Page landmarks is a simple component composed of 1 simple component: Skip navigation. Skip navigation is itself composed of Skip link. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 1 distinct primitive.

```mermaid
classDiagram
  direction LR
  class n0["Page landmarks"] {
    <<simple component>>
  }
  class n1["Skip navigation"] {
    <<simple component>>
  }
  class n2["Skip link"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n1 *-- "1" n2
```

### General description

Page landmarks are the main regions every page has, such as a skip link, the main content and navigation. They let assistive technology jump straight to the content.

#### Use cases

- Letting keyboard users skip repeated navigation.
- Helping screen-reader users move between regions.
- Giving dialogs one place to open.

#### When not to use it

- Dividing content for looks only: use plain containers.
- Multiple main areas: use only one per page.

#### Best practices

- Use one main region per page.
- Make the skip link the first thing to tab to.
- Label regions that appear more than once.
- Use real landmark elements.

### When to use

- Every page: the base layout writes them, so pages never do.

### How to use

- `<body>` starts with the skip navigation; `<main id="main" tabindex="-1">` holds the content; dialogs and drawers go in `{% block modal %}` after `</main>`.

### Accessibility

- One `<main>` per page; dialogs outside it are opened with `showModal()` so the page behind is inert.

#### Example: Landmarks (press Tab inside this example)

```django
<div style="position: relative; overflow: hidden; border: var(--orca-border-width) solid var(--orca-border)">
  <a class="orca-skip-link" href="#pl-main">Skip to main content</a>
  <div id="pl-main" tabindex="-1" style="padding: var(--orca-space-16)">
    <p class="orca-p">Main content.</p>
  </div>
</div>
```

**Classes:** `.orca-skip-link`

**Tokens:** `--orca-space-8`, `--orca-layer-skip`, `--orca-space-16`, `--orca-bg-elevated`, `--orca-text`, `--orca-type-body-strong`, `--orca-shadow-elevated`

**Principles applied:** Jakob's law: work the way products people already know work; Tesler's law: move unavoidable complexity from the user to the system; Practical UI F01: Design for a diverse audience

**Related:** `base-layout`

---

## Error message

`id: error-message` · level: simple components · source: ORCA

What an error page says: the code, what happened in plain words, what to do, and a way back.

Built from: `logo-link`, `back-link`, `illustration`, `empty-title`, `empty-text`, `button`

Composition: What an error page says: the code, what happened in plain words, what to do, and a way back. Error message is a simple component composed of 6 parts: Logo link, Back link, Illustration (empty, search, error), Empty-state title, Empty-state text and Button. Logo link is itself composed of Logo. Back link is itself composed of Icon. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 6 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Error message"] {
    <<simple component>>
  }
  class n1["Logo link"] {
    <<simple component>>
  }
  class n2["Logo"] {
    <<primitive>>
  }
  class n3["Back link"] {
    <<simple component>>
  }
  class n4["Icon"] {
    <<primitive>>
  }
  class n5["Illustration (empty, search, error)"] {
    <<primitive>>
  }
  class n6["Empty-state title"] {
    <<primitive>>
  }
  class n7["Empty-state text"] {
    <<primitive>>
  }
  class n8["Button"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n1 *-- "1" n2
  n0 *-- "1" n3
  n3 *-- "1" n4
  n0 *-- "1" n5
  n0 *-- "1" n6
  n0 *-- "1" n7
  n0 *-- "1" n8
```

### General description

An error page tells people that something went wrong, such as a missing page or a server problem, in plain words and offers a way forward.

#### Use cases

- Showing a page not found (404).
- Showing no access (403) or server error (500).
- Replacing a section that cannot load.

#### When not to use it

- Mistakes in a form: show inline field errors.
- Short-lived issues: show a banner or toast.

#### Best practices

- Say what happened in plain words.
- Offer a clear next step.
- Do not blame the person.
- Never show technical traces.

### When to use

- 403, 404 and 500 pages; a section that cannot load at all.

### How to use

- `<div class="orca-error-layout">` with the logo link, an illustration, `.orca-error-layout__code`, the empty-state title and text, and one action (Go to the dashboard) plus a back link.
- Never blame the person; never show a stack trace.

#### Example: Not found

```django
<div class="orca-error-layout" style="min-height: 0">
  {% orca_logo href="#" %}
  <div class="orca-error-layout__body">
    {% orca_illustration "search" %}
    <p class="orca-error-layout__code">404</p>
    <h1 class="orca-empty-title">This page does not exist</h1>
    <p class="orca-empty-text">The link may be old, or the page was moved.</p>
    <a class="orca-button orca-button--primary" href="#">Go to the dashboard</a>
    <a class="orca-back-link" href="#">
      {% icon "chevron-left" size="xs" %}
      Back to the previous page
    </a>
  </div>
</div>
```

**Classes:** `.orca-error-layout`, `.orca-error-layout__body`, `.orca-error-layout__code`

**Tokens:** `--orca-space-48`, `--orca-space-24`, `--orca-space-16`, `--orca-type-label`, `--orca-text-muted`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.; `{% orca_illustration %}` — Renders the empty, search, or error illustration as decorative SVG.; `{% orca_logo %}` — Renders the configured brand logo or wordmark; href and size control link behavior and large presentation.

**Principles applied:** Peak–end rule: people judge an experience by its peak and its end; Practical UI W15: Help people recover from errors; Jakob's law: work the way products people already know work

**Related:** `error-layouts`

---
