# Page layouts

Layouts you extend for every page: base, app shell, sign-in, errors, emails, home, feed, marketing, blog and docs.

## Base layout

`id: base-layout` · level: page templates · source: ORCA

The root every ORCA page extends: the html element (language, theme, density), the head with styles and theme setup, the skip link, and slots for body, modal and scripts.

Built from: `page-landmarks`, `icon`

Composition: The root every ORCA page extends: the html element (language, theme, density), the head with styles and theme setup, the skip link, and slots for body, modal and scripts. Base layout is a page template composed of 2 components: Page landmarks and Icon. Select a component to open its own composition.

```mermaid
classDiagram
  direction LR
  class n0["Base layout"] {
    <<page template>>
  }
  class n1["Page landmarks"] {
    <<simple component>>
  }
  class n2["Icon"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
```

### General description

The basic page skeleton that every page of a site shares: document setup, language, head content, a skip link and places for the page body and scripts.

#### Use cases

- Making every page start from the same, correct HTML structure.
- Setting the language, title and theme once.
- Adding shared scripts and styles in one place.

#### When not to use it

- Pages that need a header, sidebar or footer: extend a layout that includes them.
- Small fragments loaded inside a page: return only the fragment.

#### Best practices

- Set the page language.
- Provide a skip link to the main content.
- Load shared styles in the head and scripts at the end.
- Keep page-specific code out of the shared base.

### When to use

- Only for pages without ORCA chrome (a print view, an embed); otherwise extend the app shell, auth, error, marketing or docs layout.

### How to use

- Extend it: `{% extends "orca/layouts/base.html" %}`, then fill only the blocks you need.
- Set `lang` in the context (or override `html_attrs`) for non-English pages.
- Put page-specific CSS in `extra_head` and scripts in `extra_scripts`; never replace `head` unless you also call `orca_head`.

Extend: `{% extends "orca/layouts/base.html" %}`

Blocks: `title`, `title_suffix`, `head`, `theme_bootstrap`, `extra_head`, `body_class`, `skip_link`, `body`, `modal`, `scripts`, `extra_scripts`, `html_attrs`, `content`

### Context it reads

- `title`
- `lang`: the page language (default "en").

#### Example: Usage

```django
{% templatetag openblock %}
extends "orca/layouts/base.html"
{% templatetag closeblock %}
{% templatetag openblock %}
block title
{% templatetag closeblock %}
Print view
{% templatetag openblock %}
endblock
{% templatetag closeblock %}
{% templatetag openblock %}
block content
{% templatetag closeblock %}
…
{% templatetag openblock %}
endblock
{% templatetag closeblock %}
```

### Server code

What your views, forms, URLs or settings provide for this element.

#### View

```python
# videos/views.py
from django.utils.translation import get_language
from django.views.generic import TemplateView


class Landing(TemplateView):
    template_name = "videos/landing.html"   # {% extends "orca/layouts/base.html" %}

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx.update(title="Welcome", lang=get_language())   # <html lang="…"> and the <title>
        return ctx
```

**Principles applied:** Tesler's law: move unavoidable complexity from the user to the system; Jakob's law: work the way products people already know work

---

## App shell

`id: app-shell` · level: page templates · source: ORCA

The application frame: top bar with brand, sidebar that collapses to a rail (a drawer on phones), and a main column with breadcrumbs, title, subtitle, actions, messages and content.

Built from: `base-layout`, `top-bar`, `sidebar`, `page-head`, `messages-region`

Composition: The application frame: top bar with brand, sidebar that collapses to a rail (a drawer on phones), and a main column with breadcrumbs, title, subtitle, actions, messages and content. App shell is a page template composed of 5 components: Base layout, Top bar, Sidebar, Page head and Messages region. Select a component to open its own composition.

```mermaid
classDiagram
  direction LR
  class n0["App shell"] {
    <<page template>>
  }
  class n1["Base layout"] {
    <<page template>>
  }
  class n2["Top bar"] {
    <<complex component>>
  }
  class n3["Sidebar"] {
    <<complex component>>
  }
  class n4["Page head"] {
    <<simple component>>
  }
  class n5["Messages region"] {
    <<simple component>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
  n0 *-- "1" n3
  n0 *-- "1" n4
  n0 *-- "1" n5
```

### General description

The standard frame of a web application: a top bar, a side navigation and a main area for the page title, actions and content.

#### Use cases

- Building signed-in screens such as lists, forms and dashboards.
- Keeping navigation fixed while content changes.
- Giving every page the same place for title and actions.

#### When not to use it

- Public marketing pages: use a simpler site layout with a header and footer.
- Sign-in or error pages: use a focused layout without navigation.

#### Best practices

- Keep navigation in the same place on every page.
- Let the sidebar collapse to save space.
- Turn the sidebar into a drawer on phones.
- Provide a skip link to the main content.

### When to use

- Every signed-in page of an application: lists, details, forms, dashboards, calendars.

### How to use

- Extend it: `{% extends "orca/layouts/app.html" %}`, then fill only the blocks you need.
- Fill `content`; set `title` and `nav` in the context (or override `sidebar_nav`).
- Use `page_content` only to wrap the whole page area; its default keeps the page head, messages, content and footer blocks available.
- Put the page's main button in `page_actions` (one primary, Practical UI B03).
- On phones the menu button (`data-orca-sidebar-open`) opens the sidebar over the page; Escape closes it.

### Accessibility

- One `main` landmark with id `main` for the skip link; the sidebar is a `nav` labelled “Sections”.

Extend: `{% extends "orca/layouts/app.html" %}`

Blocks: `title`, `title_suffix`, `head`, `theme_bootstrap`, `extra_head`, `body_class`, `skip_link`, `body`, `modal`, `scripts`, `extra_scripts`, `top_bar`, `brand`, `top_nav`, `top_bar_end`, `sidebar`, `sidebar_nav`, `sidebar_extra`, `page_content`, `page_head`, `breadcrumbs`, `page_title`, `page_subtitle`, `page_actions`, `messages`, `content`, `footer`

### Context it reads

- `title`: the page title (also the browser tab, followed by the brand name).
- `subtitle`: one sentence under the title.
- `breadcrumbs`: a list of `(label, url)`; the current page comes last with an empty url.
- `nav`: sidebar sections, each `{"label": …, "items": [{"label", "url", "icon", "count", "current"}]}`.
- `user`: the top bar shows the user chip when signed in.
- `messages`: Django messages appear under the page head automatically.

#### Example: Child template

```django
{% extends "orca/layouts/app.html" %}
{% load orca %}
{% block page_actions %}
  <button class="orca-button" type="button">Secondary action</button>
  <a class="orca-button orca-button--primary orca-create" href="#">
    {% icon "plus" %}
    Main action
  </a>
{% endblock %}
{% block content %}
  <div style="display: grid; place-items: center; min-height: 20rem; padding: var(--orca-space-24); border: 2px dashed var(--orca-border-strong); color: var(--orca-text-muted); font: var(--orca-type-body); text-align: center">
    <p style="margin: 0">Page content: fill the <code>content</code> block.</p>
  </div>
{% endblock %}
```

### Server code

What your views, forms, URLs or settings provide for this element.

#### Context processor and view

```python
# videos/context_processors.py — add "videos.context_processors.orca" to TEMPLATES["OPTIONS"]["context_processors"]
from django.urls import reverse


def orca(request):
    """The sidebar of the app shell, on every page."""
    path = request.path

    def item(label, name, icon, count=None):
        url = reverse(name)
        return {"label": label, "url": url, "icon": icon, "count": count, "current": path.startswith(url)}

    return {"nav": [
        {"label": "Library", "items": [item("Videos", "video-list", "play"), item("Albums", "album-list", "folder")]},
        {"label": "Admin", "items": [item("Users", "user-list", "user"), item("Settings", "settings", "settings")]},
    ]}


# videos/views.py — any view that renders a template extending orca/layouts/app.html
from django.views.generic import TemplateView


class Overview(TemplateView):
    template_name = "videos/overview.html"   # {% extends "orca/layouts/app.html" %}
    extra_context = {
        "title": "Overview",
        "subtitle": "Everything that happened in your library today.",
        "breadcrumbs": [("Library", "/videos/"), ("Overview", "")],
    }
    # `messages` and `user` come from Django's context processors; ORCA shows them in the shell.
```

**Classes:** `.orca-shell__menu`

**Principles applied:** Jakob's law: work the way products people already know work; Practical UI L03: Establish an order of importance; Practical UI B03: One primary action; Tesler's law: move unavoidable complexity from the user to the system

**ORCA guide items covered:** App shell

---

## Auth layout

`id: auth-layout` · level: page templates · source: ORCA

A centred card for sign-in, password reset and other pages shown before sign-in.

Built from: `base-layout`, `login-card`

Composition: A centred card for sign-in, password reset and other pages shown before sign-in. Auth layout is a page template composed of 2 components: Base layout and Login card. Select a component to open its own composition.

```mermaid
classDiagram
  direction LR
  class n0["Auth layout"] {
    <<page template>>
  }
  class n1["Base layout"] {
    <<page template>>
  }
  class n2["Login card"] {
    <<simple component>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
```

### General description

A simple, focused page for signing in, creating an account or resetting a password, usually with one centred card and no navigation.

#### Use cases

- Sign-in and sign-up pages.
- Password reset and email confirmation pages.
- Invitation or locked-out account pages.

#### When not to use it

- Pages for signed-in users: use the app layout with navigation.
- Long registration with many steps: use a multi-step form layout.

#### Best practices

- Show one task and remove distractions.
- Label every field and show errors next to it.
- Allow password managers and show or hide of the password.
- Offer a clear link for help or recovery.

### When to use

- Sign in, sign out, password reset and change, locked-out and invitation pages.

### How to use

- Extend it: `{% extends "orca/layouts/auth.html" %}`, then fill only the blocks you need.
- With Django's `LoginView`, `template_name="orca/layouts/auth.html"` works as is: it renders `form` with `orca_field`.
- Override `form_extra` for 'Keep me signed in' and the reset link, `footer` for help text, `submit_label` for the button.

Extend: `{% extends "orca/layouts/auth.html" %}`

Blocks: `title`, `title_suffix`, `head`, `theme_bootstrap`, `extra_head`, `body_class`, `skip_link`, `body`, `modal`, `scripts`, `extra_scripts`, `content`, `brand`, `page_title`, `page_subtitle`, `messages`, `form_extra`, `submit_label`, `footer`

### Context it reads

- `form`: any Django form (fields are rendered in order).
- `title`, `subtitle`, `submit_label`, `form_action`.

#### Example: Child template

```django
{% extends "orca/layouts/auth.html" %}
{% block form_extra %}
  <div class="orca-login__row">
    <label class="orca-check"><input type="checkbox" name="remember"><span class="orca-check__box"></span>Keep me signed in</label>
    <a class="orca-link orca-small" href="#">Forgot your password?</a>
  </div>
{% endblock %}
{% block footer %}
  <p class="orca-login__foot">No account? Ask your administrator.</p>
{% endblock %}
```

### Server code

What your views, forms, URLs or settings provide for this element.

#### URLs

```python
# accounts/urls.py — Django's auth views with the ORCA layout
from django.contrib.auth import views as auth_views
from django.urls import path

urlpatterns = [
    path("login/", auth_views.LoginView.as_view(
        template_name="orca/layouts/auth.html",
        extra_context={"title": "Sign in", "subtitle": "Use your work email.", "submit_label": "Sign in"},
    ), name="login"),
    path("password-reset/", auth_views.PasswordResetView.as_view(
        template_name="orca/layouts/auth.html",
        extra_context={"title": "Reset your password", "submit_label": "Send the reset link"},
    ), name="password_reset"),
]
```

**Classes:** `.orca-auth`, `.orca-auth-page`

**Principles applied:** Hick's law: fewer, clearer choices mean faster decisions; Practical UI C08: Choose and adapt the brand colour deliberately; Practical UI R01: Keep the main form flow in one column

**ORCA guide items covered:** Auth layout

---

## Email layout

`id: email-layout` · level: page templates · source: ORCA

The frame of every transactional email: brand bar, title, paragraphs, one action with its link printed, and footer, with inline colours.

Built from: `email-frame`

Composition: The frame of every transactional email: brand bar, title, paragraphs, one action with its link printed, and footer, with inline colours. Email layout is a page template composed of 1 component: Email frame. Select a component to open its own composition.

```mermaid
classDiagram
  direction LR
  class n0["Email layout"] {
    <<page template>>
  }
  class n1["Email frame"] {
    <<complex component>>
  }
  n0 *-- "1" n1
```

### General description

The shared structure of automatic emails such as receipts and password resets: a brand bar, a heading, short text, one main button and a footer.

#### Use cases

- Sending order confirmations and receipts.
- Sending password reset and verification emails.
- Sending alerts and notices from an app.

#### When not to use it

- Newsletters and campaigns with rich design: use a marketing email tool.
- Messages that need an immediate response: consider an in-app notice or text message.

#### Best practices

- Use simple table layouts and inline styles for email apps.
- Include a plain-text version.
- Print the button's link so it works if the button fails.
- Say why the reader got the email.

### When to use

- Every email the project sends.

### How to use

- Extend it: `{% extends "orca/email/base.html" %}`, then fill only the blocks you need.
- Fill `content` (or pass `paragraphs`), set `action_url` and `action_label`, and use `footer` to say why the reader got the email.
- Send it with `render_to_string` as the HTML alternative of an `EmailMultiAlternatives`; always add the plain-text body.

Extend: `{% extends "orca/email/base.html" %}`

Blocks: `title`, `preheader`, `brand`, `heading`, `content`, `action`, `footer`

### Context it reads

- `title`, `preheader`, `paragraphs`, `action_url`, `action_label`, `footer`, `lang`.

#### Example: Child template

```django
{% extends "orca/email/base.html" %}
{% block footer %}
  {{ footer }}
  <a href="#">Email settings</a>
{% endblock %}
```

### Server code

What your views, forms, URLs or settings provide for this element.

#### Sending the email

```python
# videos/notifications.py
from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string
from django.utils.html import strip_tags


def send_offline_alert(video, recipients):
    context = {
        "title": f"{video} is offline",
        "preheader": f"No video since {video.last_seen:%H:%M}",
        "paragraphs": [f"{video} has sent nothing since {video.last_seen:%H:%M} today.",
                       "Check the network connection; playback restarts on its own."],
        "action_url": f"https://example.com{video.get_absolute_url()}",
        "action_label": "Open the video",
        "footer": "You get this email because you are on the alert list.",
    }
    html = render_to_string("orca/email/base.html", context)   # colours are inlined: no CSS needed
    message = EmailMultiAlternatives(context["title"], strip_tags(html), to=recipients)
    message.attach_alternative(html, "text/html")
    message.send()
```

**Principles applied:** Postel's law: accept varied input, output reliable and accessible UI; Jakob's law: work the way products people already know work; Practical UI W05: Order explanations as an inverted pyramid

**ORCA guide items covered:** Email layout

---

## Error layouts

`id: error-layouts` · level: page templates · source: ORCA

403, 404 and 500 pages: logo, illustration, error code, a plain explanation and a next step.

Built from: `base-layout`, `error-message`

Composition: 403, 404 and 500 pages: logo, illustration, error code, a plain explanation and a next step. Error layouts is a page template composed of 2 components: Base layout and Error message. Select a component to open its own composition.

```mermaid
classDiagram
  direction LR
  class n0["Error layouts"] {
    <<page template>>
  }
  class n1["Base layout"] {
    <<page template>>
  }
  class n2["Error message"] {
    <<simple component>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
```

### General description

Pages shown when something goes wrong, such as page not found or a server error. They explain what happened and offer a way forward.

#### Use cases

- Showing a page not found message.
- Telling people they lack permission to open a page.
- Handling server failures with a calm message.

#### When not to use it

- Mistakes in a form: show messages next to the fields instead.
- Short problems on a part of a page: use an inline message.

#### Best practices

- Explain what happened in plain words.
- Offer a clear next step such as home or search.
- Avoid blame and technical jargon.
- Keep the page light so it loads even when systems fail.

### When to use

- Your project's `templates/403.html`, `404.html` and `500.html`.

### How to use

- Extend it: `{% extends "orca/layouts/error.html" %}`, then fill only the blocks you need.
- Create `templates/404.html` containing `{% extends "orca/errors/404.html" %}`; the same for 403 and 500.
- The 500 page renders without a request context: it uses no template tags that need one.
- Override `error_text` and `error_actions` to link your support or status page.

Extend: `{% extends "orca/layouts/error.html" %}`

Blocks: `title`, `title_suffix`, `head`, `theme_bootstrap`, `extra_head`, `body_class`, `skip_link`, `body`, `modal`, `scripts`, `extra_scripts`, `brand`, `illustration`, `error_code`, `page_title`, `error_text`, `error_actions`

#### Example: Child template

```django
{% extends "orca/errors/404.html" %}
```

**Classes:** `.orca-error-layout`, `.orca-error-layout__body`, `.orca-error-layout__code`, `.orca-error-page`

**Principles applied:** Peak–end rule: people judge an experience by its peak and its end; Practical UI W15: Help people recover from errors; Practical UI W01: Make every word useful

**ORCA guide items covered:** Error layouts (403, 404, 500)

---

## Homepage template

`id: homepage-template` · level: page templates · source: ORCA

The page after sign-in: a greeting, a stat grid, a main column for what changed and an aside of shortcuts.

Built from: `app-shell`, `split-layout`, `stat-grid`, `vertical-stack`, `activity-entry`

Composition: The page after sign-in: a greeting, a stat grid, a main column for what changed and an aside of shortcuts. Homepage template is a page template composed of 5 components: App shell, Split (main + aside), Stat grid, Vertical stack and Activity entry. Select a component to open its own composition.

```mermaid
classDiagram
  direction LR
  class n0["Homepage template"] {
    <<page template>>
  }
  class n1["App shell"] {
    <<page template>>
  }
  class n2["Split (main + aside)"] {
    <<simple component>>
  }
  class n3["Stat grid"] {
    <<simple component>>
  }
  class n4["Vertical stack"] {
    <<simple component>>
  }
  class n5["Activity entry"] {
    <<simple component>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
  n0 *-- "1" n3
  n0 *-- "1" n4
  n0 *-- "1" n5
```

### General description

The first page people see after signing in to an app, summarising key numbers, recent activity and shortcuts to common tasks.

#### Use cases

- Giving a quick status overview of an account or project.
- Linking to the tasks people do most.
- Showing recent changes since the last visit.

#### When not to use it

- Marketing landing pages for visitors: use a public site layout.
- Detailed analysis: use a dedicated report or dashboard page.

#### Best practices

- Answer what needs attention first.
- Show only a few key figures.
- Offer shortcuts to frequent tasks.
- Handle new accounts with no data using a helpful empty state.

### When to use

- The start page of an application.

### How to use

- Extend it: `{% extends "orca/layouts/home.html" %}`, then fill only the blocks you need.
- Pass `stats` (label, value, icon, foot, url) and `shortcuts` (label, url, icon); fill `home_main` with recent activity or tasks.

Extend: `{% extends "orca/layouts/home.html" %}`

Blocks: `title`, `title_suffix`, `head`, `theme_bootstrap`, `extra_head`, `body_class`, `skip_link`, `body`, `modal`, `scripts`, `extra_scripts`, `top_bar`, `brand`, `top_nav`, `top_bar_end`, `sidebar`, `sidebar_nav`, `sidebar_extra`, `page_content`, `page_head`, `breadcrumbs`, `page_title`, `page_subtitle`, `page_actions`, `messages`, `content`, `footer`, `home_stats`, `home_main`, `home_aside`

### Context it reads

- `title`: the page title (also the browser tab, followed by the brand name).
- `subtitle`: one sentence under the title.
- `breadcrumbs`: a list of `(label, url)`; the current page comes last with an empty url.
- `nav`: sidebar sections, each `{"label": …, "items": [{"label", "url", "icon", "count", "current"}]}`.
- `user`: the top bar shows the user chip when signed in.
- `messages`: Django messages appear under the page head automatically.
- `stats`, `shortcuts`.

#### Example: Child template

```django
{% extends "orca/layouts/home.html" %}
{% block page_subtitle %}
  <p class="orca-page-subtitle">Here is what changed since yesterday.</p>
{% endblock %}
{% block home_main %}
  <section class="orca-panel" aria-labelledby="h-recent">
    <h2 class="orca-panel-title" id="h-recent">Recent activity</h2>
    <div class="orca-vstack orca-vstack--tight">
      {% for i in "123" %}
        <div class="orca-activity">
          <span class="orca-avatar orca-avatar--s" aria-hidden="true">PN</span>
          <div class="orca-activity__head"><strong>Person name</strong> changed Record name {{ i }}<time class="orca-activity__time">{{ i }} h ago</time></div>
        </div>
      {% endfor %}
    </div>
  </section>
{% endblock %}
```

### Server code

What your views, forms, URLs or settings provide for this element.

#### View

```python
# videos/views.py
from django.views.generic import TemplateView


class Home(TemplateView):
    template_name = "orca/layouts/home.html"

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        user = self.request.user
        ctx["title"] = f"Good morning, {user.first_name}"
        ctx["stats"] = [
            {"label": "Views today", "value": f"{views_today():,}", "icon": "show", "url": "/reports/"},
            {"label": "Videos", "value": Video.objects.count(), "icon": "play", "foot": "3 processing"},
        ]
        ctx["shortcuts"] = [{"label": "Add a video", "url": "/videos/new/", "icon": "plus"},
                            {"label": "Open reports", "url": "/reports/", "icon": "statistics"}]
        return ctx
```

**Principles applied:** Peak–end rule: people judge an experience by its peak and its end; Fitts's law: big, close, well-spaced targets are faster and safer; Practical UI L03: Establish an order of importance

**ORCA guide items covered:** Homepage template

---

## Feed skeleton

`id: feed-skeleton` · level: page templates · source: ORCA

A centred column of posts, with skeleton posts while more load and an empty state when there are none.

Built from: `app-shell`, `photo-post`, `loading-placeholder`, `no-results`

Composition: A centred column of posts, with skeleton posts while more load and an empty state when there are none. Feed skeleton is a page template composed of 4 components: App shell, Photo post, Loading placeholder and No results. Select a component to open its own composition.

```mermaid
classDiagram
  direction LR
  class n0["Feed skeleton"] {
    <<page template>>
  }
  class n1["App shell"] {
    <<page template>>
  }
  class n2["Photo post"] {
    <<simple component>>
  }
  class n3["Loading placeholder"] {
    <<simple component>>
  }
  class n4["No results"] {
    <<simple component>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
  n0 *-- "1" n3
  n0 *-- "1" n4
```

### General description

A scrolling column of posts or updates that shows grey placeholder shapes while more content loads, and a message when there is nothing yet.

#### Use cases

- Showing social posts, photo feeds or timelines.
- Loading more items as people scroll.
- Telling people when a feed is empty.

#### When not to use it

- Data that people compare in rows and columns: use a table.
- Content that people need to jump around in: use pages with navigation.

#### Best practices

- Match the placeholder shape to the real post.
- Keep the column at a readable width.
- Avoid layout jumps when real content arrives.
- Provide a way to reach the footer or load more with the keyboard.

### When to use

- Photo feeds, update feeds and timelines.

### How to use

- Extend it: `{% extends "orca/layouts/feed.html" %}`, then fill only the blocks you need.
- Pass `posts` (author, when, image, alt, text); set `loading` before the first page or `has_more` to show skeleton posts at the end.
- Load the next page with htmx on the skeleton (`hx-trigger="revealed"`) and replace it.

Extend: `{% extends "orca/layouts/feed.html" %}`

Blocks: `title`, `title_suffix`, `head`, `theme_bootstrap`, `extra_head`, `body_class`, `skip_link`, `body`, `modal`, `scripts`, `extra_scripts`, `top_bar`, `brand`, `top_nav`, `top_bar_end`, `sidebar`, `sidebar_nav`, `sidebar_extra`, `page_content`, `page_head`, `breadcrumbs`, `page_title`, `page_subtitle`, `page_actions`, `messages`, `content`, `footer`, `feed_compose`, `feed`, `feed_loading`

### Context it reads

- `title`: the page title (also the browser tab, followed by the brand name).
- `subtitle`: one sentence under the title.
- `breadcrumbs`: a list of `(label, url)`; the current page comes last with an empty url.
- `nav`: sidebar sections, each `{"label": …, "items": [{"label", "url", "icon", "count", "current"}]}`.
- `user`: the top bar shows the user chip when signed in.
- `messages`: Django messages appear under the page head automatically.
- `posts`, `loading`, `has_more`, `empty_title`, `empty_text`.

#### Example: Child template

```django
{% extends "orca/layouts/feed.html" %}
{% block page_head %}
{% endblock %}
```

### Server code

What your views, forms, URLs or settings provide for this element.

#### View

```python
# videos/views.py
from django.views.generic import TemplateView


class Feed(TemplateView):
    template_name = "orca/layouts/feed.html"

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        posts = Post.objects.select_related("author").order_by("-created_at")[:20]
        ctx["posts"] = [{"author": p.author.get_full_name(), "when": p.created_at, "text": p.text,
                         "image": p.image.url if p.image else "", "alt": p.image_alt} for p in posts]
        ctx.update(title="Feed", has_more=Post.objects.count() > 20,
                   empty_title="No posts yet", empty_text="Share the first clip with your team.")
        return ctx
```

**Classes:** `.orca-feed`, `.orca-feed__skeleton`

**Principles applied:** Doherty threshold: respond within 400 ms; show progress for anything slower; Practical UI T09: Limit reading measure; Aesthetic–usability effect: consistent, careful visuals earn trust

**ORCA guide items covered:** Feed skeleton

---

## Person-block grid

`id: person-block-grid` · level: page templates · source: ORCA

A grid of people cards: avatar, name, role and a contact action.

Built from: `app-shell`, `card-grid-layout`, `person-block`

Composition: A grid of people cards: avatar, name, role and a contact action. Person-block grid is a page template composed of 3 components: App shell, Card grid and Person block. Select a component to open its own composition.

```mermaid
classDiagram
  direction LR
  class n0["Person-block grid"] {
    <<page template>>
  }
  class n1["App shell"] {
    <<page template>>
  }
  class n2["Card grid"] {
    <<simple component>>
  }
  class n3["Person block"] {
    <<simple component>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
  n0 *-- "1" n3
```

### General description

A grid of cards, one per person, showing a photo or initials, a name, a role and a way to get in touch.

#### Use cases

- Showing a team or staff page.
- Listing members of a project or group.
- Building a contact directory.

#### When not to use it

- Comparing people by several details: use a table.
- Long lists that people need to search or sort: use a searchable list.

#### Best practices

- Use the same card layout for everyone.
- Show a name and role next to each photo.
- Use initials when there is no photo.
- Make contact links clear and large enough to tap.

### When to use

- Team pages, members of a site or project, directories.

### How to use

- Extend it: `{% extends "orca/layouts/people.html" %}`, then fill only the blocks you need.
- Pass `people` (name, role, url, email). Use a table instead to compare people on several attributes.

Extend: `{% extends "orca/layouts/people.html" %}`

Blocks: `title`, `title_suffix`, `head`, `theme_bootstrap`, `extra_head`, `body_class`, `skip_link`, `body`, `modal`, `scripts`, `extra_scripts`, `top_bar`, `brand`, `top_nav`, `top_bar_end`, `sidebar`, `sidebar_nav`, `sidebar_extra`, `page_content`, `page_head`, `breadcrumbs`, `page_title`, `page_subtitle`, `page_actions`, `messages`, `content`, `footer`, `people`

### Context it reads

- `title`: the page title (also the browser tab, followed by the brand name).
- `subtitle`: one sentence under the title.
- `breadcrumbs`: a list of `(label, url)`; the current page comes last with an empty url.
- `nav`: sidebar sections, each `{"label": …, "items": [{"label", "url", "icon", "count", "current"}]}`.
- `user`: the top bar shows the user chip when signed in.
- `messages`: Django messages appear under the page head automatically.
- `people`, `empty_title`.

#### Example: Child template

```django
{% extends "orca/layouts/people.html" %}
{% block page_actions %}
  <a class="orca-button orca-button--primary" href="#">Invite people</a>
{% endblock %}
```

### Server code

What your views, forms, URLs or settings provide for this element.

#### View

```python
# people/views.py
from django.contrib.auth import get_user_model
from django.views.generic import TemplateView


class Team(TemplateView):
    template_name = "orca/layouts/people.html"

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        users = get_user_model().objects.filter(is_active=True).order_by("first_name")
        ctx["people"] = [{"name": u.get_full_name(), "role": u.profile.role, "email": u.email,
                          "url": f"/people/{u.pk}/"} for u in users]
        ctx.update(title="Team", empty_title="No one here yet")
        return ctx
```

**Classes:** `.orca-person-grid`

**Principles applied:** Practical UI L11: Align the layout with a responsive grid; Jakob's law: work the way products people already know work; Miller's law: chunk information so working memory is not overloaded

**ORCA guide items covered:** Person-block grid

---

## Marketing page layout

`id: marketing-layout` · level: page templates · source: ORCA

The public site frame: site header with navigation and actions, full-width sections, and a footer with link columns.

Built from: `base-layout`, `site-header`, `footer`, `marketing-hero`, `feature-grid`

Composition: The public site frame: site header with navigation and actions, full-width sections, and a footer with link columns. Marketing page layout is a page template composed of 5 components: Base layout, Header, Footer, Marketing hero and Feature grid. Select a component to open its own composition.

```mermaid
classDiagram
  direction LR
  class n0["Marketing page layout"] {
    <<page template>>
  }
  class n1["Base layout"] {
    <<page template>>
  }
  class n2["Header"] {
    <<simple component>>
  }
  class n3["Footer"] {
    <<simple component>>
  }
  class n4["Marketing hero"] {
    <<simple component>>
  }
  class n5["Feature grid"] {
    <<simple component>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
  n0 *-- "1" n3
  n0 *-- "1" n4
  n0 *-- "1" n5
```

### General description

The frame of public pages that promote a product or service: a header with links and a call to action, wide sections and a footer with link columns.

#### Use cases

- Building landing, product and pricing pages.
- Telling a story in full-width sections.
- Guiding visitors to sign up or contact sales.

#### When not to use it

- Signed-in application screens: use an app layout.
- Long reading content: use an article or documentation layout.

#### Best practices

- Offer one clear main call to action per screen.
- Keep the header simple and familiar.
- Use generous spacing and short sections.
- Put key links and legal information in the footer.

### When to use

- Landing, product, pricing and other public pages.

### How to use

- Extend it: `{% extends "orca/layouts/marketing.html" %}`, then fill only the blocks you need.
- Fill `content` with marketing sections (hero, feature grid, story, factoid); wrap non-full-width sections in `.orca-container`.
- Pass `site_nav` and `footer_cols`; put sign-in and the main call to action in `header_actions`.

Extend: `{% extends "orca/layouts/marketing.html" %}`

Blocks: `title`, `title_suffix`, `head`, `theme_bootstrap`, `extra_head`, `body_class`, `skip_link`, `body`, `modal`, `scripts`, `extra_scripts`, `top_bar`, `brand`, `header_actions`, `content`, `footer`, `legal`

### Context it reads

- `site_nav` (label, url, current), `footer_cols` (title, links).
- `title`.

#### Example: Child template

```django
{% extends "orca/layouts/marketing.html" %}
{% load orca static %}
{% block header_actions %}
  <a class="orca-button orca-button--ghost" href="#">Sign in</a>
  <a class="orca-button orca-button--brand" href="#">Main action</a>
{% endblock %}
{% block content %}
  <section class="orca-marketing-hero">
    <div class="orca-hero">
      <div class="orca-hero__text">
        <p class="orca-card-kicker">Kicker</p>
        <h1 class="orca-hero__title">Headline: the benefit in under ten words.</h1>
        <p class="orca-hero__lead">Lead: one or two sentences that explain the headline.</p>
        <div class="orca-row">
          <a class="orca-button orca-button--brand" href="#">Main action</a>
          <a class="orca-button" href="#">Second action</a>
        </div>
      </div>
      <div class="orca-hero__media">
        <img src="{% static "orca/img/sample-street.svg" %}" alt="Product picture">
      </div>
    </div>
  </section>
  <div class="orca-container">
    <ul class="orca-feature-grid">
      {% for i in "123" %}
        <li class="orca-feature">
          {% icon "success" size="l" %}
          <h2 class="orca-feature__title">Feature title</h2>
          <p class="orca-feature__text">One sentence about the feature and its benefit.</p>
        </li>
      {% endfor %}
    </ul>
  </div>
{% endblock %}
```

### Server code

What your views, forms, URLs or settings provide for this element.

#### View

```python
# site/views.py
from django.views.generic import TemplateView


class Pricing(TemplateView):
    template_name = "site/pricing.html"   # {% extends "orca/layouts/marketing.html" %}
    extra_context = {
        "title": "Pricing",
        "site_nav": [{"label": "Product", "url": "/"}, {"label": "Pricing", "url": "/pricing/", "current": True},
                     {"label": "Docs", "url": "/docs/"}],
        "footer_cols": [{"title": "Product", "links": [{"label": "Features", "url": "/"}, {"label": "Pricing", "url": "/pricing/"}]},
                        {"title": "Help", "links": [{"label": "Documentation", "url": "/docs/"}]}],
    }
```

**Classes:** `.orca-marketing-main`, `.orca-marketing-page`, `.orca-container`

**Principles applied:** Jakob's law: work the way products people already know work; Aesthetic–usability effect: consistent, careful visuals earn trust; Von Restorff effect: the one thing that differs is noticed; use emphasis sparingly

**ORCA guide items covered:** Marketing page layout; Marketing landing page

---

## Blog page layout

`id: blog-layout` · level: page templates · source: ORCA

A long-form reading page: breadcrumbs, title, introduction, version and last update, sections in a measured reading column, and an "On this page" column on the right.

Built from: `app-shell`, `table-of-contents`, `card-kicker`, `date-label`, `paragraph`

Composition: A long-form reading page: breadcrumbs, title, introduction, version and last update, sections in a measured reading column, and an "On this page" column on the right. Blog page layout is a page template composed of 5 components: App shell, Table of contents, Card kicker, Date label and Paragraph. Select a component to open its own composition.

```mermaid
classDiagram
  direction LR
  class n0["Blog page layout"] {
    <<page template>>
  }
  class n1["App shell"] {
    <<page template>>
  }
  class n2["Table of contents"] {
    <<simple component>>
  }
  class n3["Card kicker"] {
    <<primitive>>
  }
  class n4["Date label"] {
    <<primitive>>
  }
  class n5["Paragraph"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
  n0 *-- "1" n3
  n0 *-- "1" n4
  n0 *-- "1" n5
```

### General description

A page designed for reading long text, with a title, an introduction, sections in a comfortable column and a contents list to jump between them.

#### Use cases

- Articles, guides and release notes.
- Case studies and policies.
- Any page that is mostly sections of text.

#### When not to use it

- Short pages of mostly interface: use a standard page layout.
- Data-heavy pages: use a dashboard or table layout.

#### Best practices

- Keep lines to about 60 to 75 characters.
- Open with a short summary.
- Use clear headings that match the contents list.
- Show the publish or update date.

### When to use

- Articles, guides, documentation, release notes, case studies and policies: any page of mostly text sections.

### How to use

- Extend it: `{% extends "orca/layouts/blog.html" %}`, then fill only the blocks you need.
- Pass `title`, `subtitle` (the introduction: one or two sentences), `version` and `updated` (a date); optional `kicker`, `author`, `reading_time` (minutes), `breadcrumbs`.
- Fill `blog_body` with sections: each `<section>` has an `h2.orca-section-title` with an `id`. The contents column is built from those `h2` headings, or pass `toc` (`[{"id", "label"}]`) to write it yourself.
- Indexes, tables and galleries that need the full width: add `{% block blog_modifier %} orca-blog--wide{% endblock %}`; the head keeps its reading width.
- The page has the app shell's top bar and sidebar (`nav`, or your own `sidebar` block). The Docs page layout adds a documentation sidebar.

Extend: `{% extends "orca/layouts/blog.html" %}`

Blocks: `title`, `title_suffix`, `head`, `theme_bootstrap`, `extra_head`, `body_class`, `skip_link`, `body`, `modal`, `scripts`, `extra_scripts`, `top_bar`, `brand`, `top_nav`, `top_bar_end`, `sidebar`, `sidebar_nav`, `sidebar_extra`, `messages`, `blog_modifier`, `breadcrumbs`, `blog_kicker`, `page_title`, `page_subtitle`, `blog_meta`, `page_actions`, `blog_body`, `blog_footer`, `blog_aside`, `blog_toc`, `content`, `footer`

### Context it reads

- `title`, `subtitle` (introduction), `kicker`, `breadcrumbs`.
- `version`, `updated` (a date), `author`, `reading_time`: shown as the meta line when present.
- `toc`: optional contents `[{"id", "label"}]`; without it the `h2` headings of the body are listed.

#### Example: Child template

```django
{% extends "orca/layouts/blog.html" %}
{% block blog_body %}
  <section class="orca-vstack orca-vstack--tight" aria-labelledby="section-one">
    <h2 class="orca-section-title" id="section-one">Section one</h2>
    <p class="orca-p">Body text of the page. Keep paragraphs short and lead with what the reader needs; the column stays about 70 characters wide, however large the window.</p>
    <p class="orca-p">More body text, with <code class="orca-code">inline code</code> and a <a class="orca-link" href="#">link to another page</a>.</p>
  </section>
  <section class="orca-vstack orca-vstack--tight" aria-labelledby="section-two">
    <h2 class="orca-section-title" id="section-two">Section two</h2>
    <p class="orca-p">Each section starts with an <code class="orca-code">h2</code> that has an <code class="orca-code">id</code>, so the contents column can link to it.</p>
    <div class="orca-code-block">
      <div class="orca-code-block__head">
        <span>Shell</span>
      </div>
      <pre><code>pip install example</code></pre>
    </div>
  </section>
  <section class="orca-vstack orca-vstack--tight" aria-labelledby="section-three">
    <h2 class="orca-section-title" id="section-three">Section three</h2>
    <p class="orca-p">Close with what to do next.</p>
  </section>
{% endblock %}
```

### Server code

What your views, forms, URLs or settings provide for this element.

#### View

```python
# blog/views.py
from datetime import date

from django.views.generic import TemplateView


class PostDetail(TemplateView):
    template_name = "blog/post.html"   # {% extends "orca/layouts/blog.html" %}, sections in {% block blog_body %}

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx.update(title="How we count visitors", kicker="Case study",
                   subtitle="Two sentences that say what this page covers and who it is for.",
                   version="1.2.0", updated=date(2026, 11, 6), author="Person name", reading_time=4,
                   breadcrumbs=[("Blog", "/blog/"), ("How we count visitors", "")])
        return ctx
```

**Classes:** `.orca-blog`, `.orca-blog--wide`, `.orca-blog__article`, `.orca-blog__head`, `.orca-blog__intro`, `.orca-blog__meta`, `.orca-blog__body`, `.orca-blog__aside`, `.orca-blog-page`

**Principles applied:** Practical UI W05: Order explanations as an inverted pyramid; Practical UI T09: Limit reading measure; Miller's law: chunk information so working memory is not overloaded; Jakob's law: work the way products people already know work

**ORCA guide items covered:** Blog page layout; Blog page

---

## Docs page layout

`id: docs-layout` · level: page templates · source: ORCA

The Blog page with a documentation sidebar: a filter and a page tree on the left, the reading column and "On this page" on the right.

Built from: `blog-layout`, `docs-sidebar`

Composition: The Blog page with a documentation sidebar: a filter and a page tree on the left, the reading column and "On this page" on the right. Docs page layout is a page template composed of 2 components: Blog page layout and Docs sidebar tree. Select a component to open its own composition.

```mermaid
classDiagram
  direction LR
  class n0["Docs page layout"] {
    <<page template>>
  }
  class n1["Blog page layout"] {
    <<page template>>
  }
  class n2["Docs sidebar tree"] {
    <<complex component>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
```

### General description

A page layout for documentation, with a navigation tree on the left, the article in the middle and a list of sections on the right.

#### Use cases

- Product documentation and help centres.
- Internal handbooks and wikis.
- API or developer guides.

#### When not to use it

- Marketing pages: use a public site layout.
- A single short article: a simple reading layout is enough.

#### Best practices

- Group pages in clear, named sections.
- Provide search or a filter for navigation.
- Highlight the current page in the tree.
- Show versions and last updated dates.

### When to use

- Product documentation, help centres, internal handbooks.

### How to use

- Extend it: `{% extends "orca/layouts/docs.html" %}`, then fill only the blocks you need.
- Pass `docs_nav` (sections with `label`, `icon`, `open` and `items`: label, url, current), `title`, `subtitle`, `version`, `updated` and `breadcrumbs`; fill `blog_body`.
- First-level sections lead with an `icon` and end with a small chevron that shows open or closed.
- This documentation site uses the same structure with the sidebar pattern.

Extend: `{% extends "orca/layouts/docs.html" %}`

Blocks: `title`, `title_suffix`, `head`, `theme_bootstrap`, `extra_head`, `body_class`, `skip_link`, `body`, `modal`, `scripts`, `extra_scripts`, `top_bar`, `brand`, `top_nav`, `top_bar_end`, `sidebar`, `sidebar_nav`, `sidebar_extra`, `messages`, `blog_modifier`, `breadcrumbs`, `blog_kicker`, `page_title`, `page_subtitle`, `blog_meta`, `page_actions`, `blog_body`, `blog_footer`, `blog_aside`, `blog_toc`, `content`, `footer`

### Context it reads

- `docs_nav`, `title`, `subtitle`, `version`, `updated`, `breadcrumbs`.

#### Example: Child template

```django
{% extends "orca/layouts/docs.html" %}
{% block blog_body %}
  <section class="orca-vstack orca-vstack--tight" aria-labelledby="s-one">
    <h2 class="orca-section-title" id="s-one">Section heading</h2>
    <p class="orca-p">Body text of the page. Keep paragraphs short and lead with what the reader needs.</p>
    <p class="orca-p">More body text, with <code class="orca-code">inline code</code> and a <a class="orca-link" href="#">link to another page</a>.</p>
  </section>
  <section class="orca-vstack orca-vstack--tight" aria-labelledby="s-two">
    <h2 class="orca-section-title" id="s-two">Another section</h2>
    <div class="orca-code-block">
      <div class="orca-code-block__head">
        <span>Shell</span>
      </div>
      <pre><code>pip install example</code></pre>
    </div>
  </section>
{% endblock %}
```

### Server code

What your views, forms, URLs or settings provide for this element.

#### View

```python
# docs/views.py
from datetime import date

from django.views.generic import TemplateView


class DocsPage(TemplateView):
    template_name = "docs/page.html"   # {% extends "orca/layouts/docs.html" %}, sections in {% block blog_body %}

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        here = self.request.path
        sections = {"Get started": ("book", [("Installation", "/docs/install/"), ("Usage", "/docs/usage/")]),
                    "Guides": ("repository", [("Uploads", "/docs/uploads/"), ("Sharing", "/docs/sharing/")])}
        ctx["docs_nav"] = [{"label": label, "icon": icon, "open": any(url == here for _, url in items),
                            "items": [{"label": t, "url": url, "current": url == here} for t, url in items]}
                           for label, (icon, items) in sections.items()]
        ctx.update(title="Uploads", subtitle="Add videos one by one or in bulk.", version="1.2.0", updated=date(2026, 11, 6),
                   breadcrumbs=[("Docs", "/docs/"), ("Uploads", "")])
        return ctx
```

**Classes:** `.orca-docs-sidebar`, `.orca-docs-page`, `.orca-blog`

**Principles applied:** Miller's law: chunk information so working memory is not overloaded; Hick's law: fewer, clearer choices mean faster decisions; Practical UI T09: Limit reading measure; Practical UI W05: Order explanations as an inverted pyramid

**ORCA guide items covered:** Docs page layout; Docs page

---
