# Page frame

The fixed parts of a page: site header, top bar, page head with its actions, footer, messages and error messages.

## Header

`id: site-header` · level: simple components · source: ORCA

Header of public pages: logo, a few section links and one or two actions, sticky at the top.

Built from: `logo-link`, `primary-navigation`, `call-to-action`

Composition: Header of public pages: logo, a few section links and one or two actions, sticky at the top. Header is a simple component composed of 3 simple components: Logo link, Primary navigation and Call to action. Logo link is itself composed of Logo. Primary navigation is itself composed of Text link. Call to action is itself composed of Button and Text link. Text link is used by more than one part, so it is drawn once, with a composition from each part that owns it. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 3 distinct primitives.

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
  class n3["Primary navigation"] {
    <<simple component>>
  }
  class n4["Text link"] {
    <<primitive>>
  }
  class n5["Call to action"] {
    <<simple component>>
  }
  class n6["Button"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n1 *-- "1" n2
  n0 *-- "1" n3
  n3 *-- "1" n4
  n0 *-- "1" n5
  n5 *-- "1" n6
  n5 *-- "1" n4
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

**Principles applied:** Jakob's law: work the way products people already know work; Hick's law: fewer, clearer choices mean faster decisions; Practical UI B03: One primary action

**ORCA guide items covered:** Header

---

## Top bar

`id: top-bar` · level: simple components · source: Tangerine

The application's top bar: menu button, logo, main sections, search and user tools.

Built from: `logo-link`, `primary-navigation`, `utility-navigation`, `search-field`

Composition: The application's top bar: menu button, logo, main sections, search and user tools. Top bar is a simple component composed of 4 simple components: Logo link, Primary navigation, Utility navigation and Search field. Logo link is itself composed of Logo. Primary navigation is itself composed of Text link. Utility navigation is itself composed of Icon button, Count badge and Avatar. Search field adds its own parts, shown in the diagram. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 6 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Top bar"] {
    <<simple component>>
  }
  class n1["Logo link"] {
    <<simple component>>
  }
  class n2["Logo"] {
    <<primitive>>
  }
  class n3["Primary navigation"] {
    <<simple component>>
  }
  class n4["Text link"] {
    <<primitive>>
  }
  class n5["Utility navigation"] {
    <<simple component>>
  }
  class n6["Icon button"] {
    <<primitive>>
  }
  class n7["Count badge"] {
    <<primitive>>
  }
  class n8["Avatar"] {
    <<primitive>>
  }
  class n9["Search field"] {
    <<simple component>>
  }
  class n10["Search input"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n1 *-- "1" n2
  n0 *-- "1" n3
  n3 *-- "1" n4
  n0 *-- "1" n5
  n5 *-- "1" n6
  n5 *-- "1" n7
  n5 *-- "1" n8
  n0 *-- "1" n9
  n9 *-- "1" n10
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
      <a class="orca-icon-button orca-has-count" href="#" aria-label="Notifications, 3 unread">
        {% icon "notifications" %}
        <span class="orca-count" aria-hidden="true">3</span>
      </a>
      <button class="orca-user-chip" type="button">
        <span class="orca-avatar orca-avatar--s" aria-hidden="true">AL</span>
        <span class="orca-user-chip__text">
          <span class="orca-user-chip__name">Ada Lovelace</span>
        </span>
      </button>
    </div>
  </header>
</div>
```

**Classes:** `.orca-topbar`, `.orca-topbar__start`, `.orca-topbar__end`

**Tokens:** `--orca-brand-bar`, `--orca-brand-bar-on`, `--orca-brand-bar-hover`

**Principles applied:** Jakob's law: work the way products people already know work; Practical UI F03: Reduce the total effort of a task; Fitts's law: big, close, well-spaced targets are faster and safer

**ORCA guide items covered:** Top bar

---

## Footer

`id: footer` · level: simple components · source: ORCA

The bottom of public pages: link columns, legal text and version.

Built from: `logo-link`, `link-column`, `fine-print`

Composition: The bottom of public pages: link columns, legal text and version. Footer is a simple component composed of 3 simple components: Logo link, Link column and Fine print. Logo link is itself composed of Logo. Link column is itself composed of Text link. Fine print is itself composed of Small text and Text link. Text link is used by more than one part, so it is drawn once, with a composition from each part that owns it. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 3 distinct primitives.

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
  class n6["Small text"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n1 *-- "1" n2
  n0 *-- "1" n3
  n3 *-- "1" n4
  n0 *-- "1" n5
  n5 *-- "1" n6
  n5 *-- "1" n4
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
        <a href="#">Features</a>
      </li>
      <li>
        <a href="#">Pricing</a>
      </li>
    </ul>
    <ul class="orca-footer__col">
      <li class="orca-footer__col-title">Help</li>
      <li>
        <a href="#">Documentation</a>
      </li>
      <li>
        <a href="#">Contact support</a>
      </li>
    </ul>
  </div>
  <p class="orca-footer__legal">© 2026 Acme · <a href="#">Privacy</a> · <a href="#">Terms</a> · Version 0.3.0</p>
</footer>
```

**Classes:** `.orca-footer`, `.orca-footer__cols`, `.orca-footer__col`, `.orca-footer__col-title`, `.orca-footer__legal`

**Principles applied:** Jakob's law: work the way products people already know work; Miller's law: chunk information so working memory is not overloaded

**ORCA guide items covered:** Footer

---

## Page head

`id: page-head` · level: simple components · source: Tangerine

The top of a page's content: breadcrumbs or back link, title, subtitle, meta info and page actions.

Built from: `page-heading`, `breadcrumbs`, `create-button`

Composition: The top of a page's content: breadcrumbs or back link, title, subtitle, meta info and page actions. Page head is a simple component composed of 3 simple components: Page heading, Breadcrumbs and Create button (floating on phones). Page heading is itself composed of Page title, Page subtitle, Small text and Badge. Breadcrumbs is itself composed of Text link and Chevron separator. Create button (floating on phones) is itself composed of Button and Floating action button (FAB). It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 8 distinct primitives.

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
  class n6["Breadcrumbs"] {
    <<simple component>>
  }
  class n7["Text link"] {
    <<primitive>>
  }
  class n8["Chevron separator"] {
    <<primitive>>
  }
  class n9["Create button (floating on phones)"] {
    <<simple component>>
  }
  class n10["Button"] {
    <<primitive>>
  }
  class n11["Floating action button (FAB)"] {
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
  n0 *-- "1" n9
  n9 *-- "1" n10
  n9 *-- "1" n11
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
          <a href="#">Sites</a>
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

**Classes:** `.orca-page-head`, `.orca-page-head__text`, `.orca-page-head__meta`, `.orca-page-head__actions`

**Principles applied:** Jakob's law: work the way products people already know work; Practical UI B03: One primary action; Practical UI L03: Establish an order of importance

**ORCA guide items covered:** Page head

---

## Messages region

`id: messages-region` · level: simple components · source: Tangerine

A region under the page head that shows the result of the last action, announced politely.

Built from: `flash-message`

Composition: A region under the page head that shows the result of the last action, announced politely. Messages region is a simple component composed of 1 simple component: Flash message. Flash message is itself composed of Alert. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 3 distinct primitives.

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
  class n3["Alert icon"] {
    <<primitive>>
  }
  class n4["Alert title"] {
    <<primitive>>
  }
  class n5["Button"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n1 *-- "1" n2
  n2 *-- "1" n3
  n2 *-- "1" n4
  n2 *-- "1" n5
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

**Principles applied:** Jakob's law: work the way products people already know work; Postel's law: accept varied input, output reliable and accessible UI; Peak–end rule: people judge an experience by its peak and its end

**ORCA guide items covered:** Messages region

---

## Filter panel

`id: filter-panel` · level: simple components · source: Tangerine

Labelled groups of filters with a result count and Clear all: the content of the filter drawer.

Built from: `choice-group`, `panel-header`, `search-field`

Composition: Labelled groups of filters with a result count and Clear all: the content of the filter drawer. Filter panel is a simple component composed of 3 simple components: Choice group, Panel header and Search field. Choice group is itself composed of Radio, Checkbox and Label. Panel header is itself composed of Panel title and Button. Search field is itself composed of Search input. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 6 distinct primitives.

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
  class n5["Panel header"] {
    <<simple component>>
  }
  class n6["Panel title"] {
    <<primitive>>
  }
  class n7["Button"] {
    <<primitive>>
  }
  class n8["Search field"] {
    <<simple component>>
  }
  class n9["Search input"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n1 *-- "1" n2
  n1 *-- "1" n3
  n1 *-- "1" n4
  n0 *-- "1" n5
  n5 *-- "1" n6
  n5 *-- "1" n7
  n0 *-- "1" n8
  n8 *-- "1" n9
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
    <legend>Status</legend>
    <div class="orca-choice-group__items">
      <label class="orca-check"><input type="checkbox" checked><span class="orca-check__box"></span>Online <span class="orca-muted">11</span></label>
      <label class="orca-check"><input type="checkbox"><span class="orca-check__box"></span>Offline <span class="orca-muted">1</span></label>
    </div>
  </fieldset>
  <fieldset class="orca-filter-panel__group">
    <legend>Site</legend>
    <div class="orca-choice-group__items">
      <label class="orca-check"><input type="checkbox"><span class="orca-check__box"></span>North building</label>
      <label class="orca-check"><input type="checkbox"><span class="orca-check__box"></span>Warehouse</label>
    </div>
  </fieldset>
  <p class="orca-small orca-muted" role="status">11 videos match</p>
</form>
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

**Principles applied:** Miller's law: chunk information so working memory is not overloaded; Doherty threshold: respond within 400 ms; show progress for anything slower; Practical UI S04: Reveal secondary information when needed

**ORCA guide items covered:** Filter panel

---

## Error message

`id: error-message` · level: simple components · source: ORCA

What an error page says: the code, what happened in plain words, what to do, and a way back.

Built from: `empty-state`, `logo-link`, `back-link`

Composition: What an error page says: the code, what happened in plain words, what to do, and a way back. Error message is a simple component composed of 3 simple components: Empty state, Logo link and Back link. Empty state is itself composed of Illustration (empty, search, error), Empty-state title, Empty-state text and Button. Logo link is itself composed of Logo. Back link is itself composed of Text link and Icon. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 7 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Error message"] {
    <<simple component>>
  }
  class n1["Empty state"] {
    <<simple component>>
  }
  class n2["Illustration (empty, search, error)"] {
    <<primitive>>
  }
  class n3["Empty-state title"] {
    <<primitive>>
  }
  class n4["Empty-state text"] {
    <<primitive>>
  }
  class n5["Button"] {
    <<primitive>>
  }
  class n6["Logo link"] {
    <<simple component>>
  }
  class n7["Logo"] {
    <<primitive>>
  }
  class n8["Back link"] {
    <<simple component>>
  }
  class n9["Text link"] {
    <<primitive>>
  }
  class n10["Icon"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n1 *-- "1" n2
  n1 *-- "1" n3
  n1 *-- "1" n4
  n1 *-- "1" n5
  n0 *-- "1" n6
  n6 *-- "1" n7
  n0 *-- "1" n8
  n8 *-- "1" n9
  n8 *-- "1" n10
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
  </div>
</div>
```

**Classes:** `.orca-error-layout`, `.orca-error-layout__body`, `.orca-error-layout__code`

**Principles applied:** Peak–end rule: people judge an experience by its peak and its end; Practical UI W15: Help people recover from errors; Jakob's law: work the way products people already know work

**Related:** `error-layouts`

---
