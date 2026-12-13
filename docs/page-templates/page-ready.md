# Ready pages for your views

Complete pages for Django's class-based views: list, detail, form, confirm, parent and child records, and the user profile. Point your view at the template, pass your data, and the page renders.

## Generic list template

`id: generic-list` · level: page templates · source: ORCA

A ListView page: title and Add button, optional filter panel, and a records panel with a count and search header, a table that becomes cards on phones, pagination footer and empty states.

Built from: `app-shell`, `list-header`, `data-table`, `filter-drawer`, `no-results`, `form-field`, `pagination`, `vertical-stack`

Composition: A ListView page: title and Add button, optional filter panel, and a records panel with a count and search header, a table that becomes cards on phones, pagination footer and empty states. Generic list template is a page template composed of 8 components: App shell, List header, Data table, Filter drawer, No results, Form field, Pagination and Vertical stack. Select a component to open its own composition.

```mermaid
classDiagram
  direction LR
  class n0["Generic list template"] {
    <<page template>>
  }
  class n1["App shell"] {
    <<page template>>
  }
  class n2["List header"] {
    <<simple component>>
  }
  class n3["Data table"] {
    <<complex component>>
  }
  class n4["Filter drawer"] {
    <<complex component>>
  }
  class n5["No results"] {
    <<simple component>>
  }
  class n6["Form field"] {
    <<simple component>>
  }
  class n7["Pagination"] {
    <<simple component>>
  }
  class n8["Vertical stack"] {
    <<simple component>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
  n0 *-- "1" n3
  n0 *-- "1" n4
  n0 *-- "1" n5
  n0 *-- "1" n6
  n0 *-- "1" n7
  n0 *-- "1" n8
```

### General description

A list page shows many records of one kind, with a title, search or filters, sortable rows and paging. It is the most common screen in business applications.

#### Use cases

- Browsing orders, customers or other records.
- Finding and opening a record.
- Adding a new record from the list.

#### When not to use it

- Comparing a few items in depth: use a detail or comparison view.
- Browsing visual items: a card grid may suit better.

#### Best practices

- Show the total count.
- Offer search and filters for long lists.
- Add paging for long lists.
- Show a helpful empty state and a no-results state.
- Make rows open the record.

### When to use

- Any ListView: records people find, compare and open.

### How to use

- Extend it: `{% extends "orca/generic/list.html" %}`, then fill only the blocks you need.
- Add `orca.mixins.OrcaPageMixin` to the view: it fills `title`, `model_name`, `model_name_plural`, `columns` (from `list_columns`), `fields` (from `detail_fields`), the URLs (from `*_url_name`), `cancel_url` and `breadcrumbs`.
- Set `template_name = "orca/generic/list.html"`, `list_columns` and `paginate_by`; filter the queryset on `request.GET["q"]` for the search box.
- Pass a `filter_form` (a GET form) for the filter panel; override `list` to replace the rows, `list_actions` to change the buttons.

Extend: `{% extends "orca/generic/list.html" %}`

Blocks: `title`, `title_suffix`, `head`, `theme_bootstrap`, `extra_head`, `body_class`, `skip_link`, `body`, `modal`, `scripts`, `extra_scripts`, `top_bar`, `brand`, `top_nav`, `top_bar_end`, `sidebar`, `sidebar_nav`, `sidebar_extra`, `page_content`, `page_head`, `breadcrumbs`, `page_title`, `page_subtitle`, `page_actions`, `messages`, `content`, `footer`, `list_actions`, `filter_panel`, `list_header`, `list`

### Context it reads

- `title`: the page title (also the browser tab, followed by the brand name).
- `subtitle`: one sentence under the title.
- `breadcrumbs`: a list of `(label, url)`; the current page comes last with an empty url.
- `nav`: sidebar sections, each `{"label": …, "items": [{"label", "url", "icon", "count", "current"}]}`.
- `user`: the top bar shows the user chip when signed in.
- `messages`: Django messages appear under the page head automatically.
- `object_list`, `page_obj`, `paginator` (from ListView).
- `columns`: `[{"label", "name", "numeric"}]`.
- `list_url` (the records list, used by detail pages and as a form fallback), `cancel_url` (a form's preferred return URL), `create_url`, `detail_url_name`, `update_url_name`, `delete_url_name` (URL names taking the object's pk).
- `filter_form`, `empty_title`, `empty_text`.

#### Example: Child template

```django
{% extends "orca/generic/list.html" %}
{% comment %}A ListView with OrcaPageMixin needs no blocks at all; this preview only adds a filter form (filter_form).{% endcomment %}
```

### Server code

What your views, forms, URLs or settings provide for this element.

#### Views

```python
# videos/views.py
from django.contrib import messages
from django.contrib.messages.views import SuccessMessageMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from orca.mixins import OrcaPageMixin

from .models import Video


class VideoPages(OrcaPageMixin):
    """What every video page shares: the model and the URL names the templates link to."""

    model = Video
    list_url_name, detail_url_name, create_url_name = "video-list", "video-detail", "video-create"
    update_url_name, delete_url_name = "video-update", "video-delete"


class VideoList(VideoPages, ListView):
    template_name = "orca/generic/list.html"
    paginate_by = 25
    list_columns = ["title", "album", "status", ("Views today", "views_today")]
    extra_context = {"empty_title": "No videos yet", "empty_text": "Add your first video to start your library."}


class VideoDetail(VideoPages, DetailView):
    template_name = "orca/generic/detail.html"
    detail_fields = ["title", "album", "status", "recorded_on", ("Length", "duration_text")]

    def get_title(self, obj=None):
        return str(obj)


class VideoCreate(VideoPages, SuccessMessageMixin, CreateView):
    template_name = "orca/generic/form.html"
    fields = ["title", "album", "recorded_on"]
    title = "New video"
    success_message = "Video “%(title)s” added."
    extra_context = {"submit_label": "Add video"}


class VideoUpdate(VideoPages, SuccessMessageMixin, UpdateView):
    template_name = "orca/generic/form.html"
    fields = ["title", "album", "recorded_on"]
    success_message = "Video “%(title)s” saved."
    extra_context = {"submit_label": "Save video"}

    def get_title(self, obj=None):
        return f"Edit {obj}"


class VideoDelete(VideoPages, DeleteView):
    template_name = "orca/generic/confirm_delete.html"
    success_url = reverse_lazy("video-list")
    # `blocked_by` (protected or restricted related objects) is filled by the mixin.
    extra_context = {"deleted": ["its chapters", "its share links"], "kept": ["the album"], "submit_label": "Delete video"}

    def get_title(self, obj=None):
        return f"Delete {obj}?"

    def form_valid(self, form):
        messages.success(self.request, f"Video “{self.object}” deleted.")
        return super().form_valid(form)
```

#### URLs

```python
# videos/urls.py
from django.urls import path

from . import views

urlpatterns = [
    path("videos/", views.VideoList.as_view(), name="video-list"),
    path("videos/new/", views.VideoCreate.as_view(), name="video-create"),
    path("videos/<int:pk>/", views.VideoDetail.as_view(), name="video-detail"),
    path("videos/<int:pk>/edit/", views.VideoUpdate.as_view(), name="video-update"),
    path("videos/<int:pk>/delete/", views.VideoDelete.as_view(), name="video-delete"),
]
```

#### Filters (optional)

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

**Classes:** `.orca-list-layout`

**Principles applied:** Jakob's law: work the way products people already know work; Tesler's law: move unavoidable complexity from the user to the system; Miller's law: chunk information so working memory is not overloaded; Practical UI L14: Reduce travel between related actions

**ORCA guide items covered:** Generic list template; List page

---

## Generic detail template

`id: generic-detail` · level: page templates · source: ORCA

A DetailView page in a panel: title, a back arrow, Edit and Delete actions, and the record's fields as a key–value list.

Built from: `app-shell`, `key-value-list`, `vertical-stack`, `paragraph`, `tabular-number`

Composition: A DetailView page in a panel: title, a back arrow, Edit and Delete actions, and the record's fields as a key–value list. Generic detail template is a page template composed of 5 components: App shell, Key/value list, Vertical stack, Paragraph and Tabular number. Select a component to open its own composition.

```mermaid
classDiagram
  direction LR
  class n0["Generic detail template"] {
    <<page template>>
  }
  class n1["App shell"] {
    <<page template>>
  }
  class n2["Key/value list"] {
    <<simple component>>
  }
  class n3["Vertical stack"] {
    <<simple component>>
  }
  class n4["Paragraph"] {
    <<primitive>>
  }
  class n5["Tabular number"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
  n0 *-- "1" n3
  n0 *-- "1" n4
  n0 *-- "1" n5
```

### General description

A detail page shows everything about one record as label and value pairs, with the actions that apply to it, such as edit or delete.

#### Use cases

- Reading all fields of a record.
- Starting an edit or a delete.
- Checking a record before acting on it.

#### When not to use it

- Editing fields: use a form page.
- Browsing many records: use a list page.

#### Best practices

- Put the record's name in the title.
- Show label and value pairs in a steady order.
- Keep actions in the same place on every record.
- Show empty values clearly.

### When to use

- Any DetailView: one record with its properties.

### How to use

- Extend it: `{% extends "orca/generic/detail.html" %}`, then fill only the blocks you need.
- Add `orca.mixins.OrcaPageMixin` to the view: it fills `title`, `model_name`, `model_name_plural`, `columns` (from `list_columns`), `fields` (from `detail_fields`), the URLs (from `*_url_name`), `cancel_url` and `breadcrumbs`.
- Set `detail_fields`; add related lists or history in `detail_extra`, change the buttons in `detail_actions`.

Extend: `{% extends "orca/generic/detail.html" %}`

Blocks: `title`, `title_suffix`, `head`, `theme_bootstrap`, `extra_head`, `body_class`, `skip_link`, `body`, `modal`, `scripts`, `extra_scripts`, `top_bar`, `brand`, `top_nav`, `top_bar_end`, `sidebar`, `sidebar_nav`, `sidebar_extra`, `page_content`, `page_head`, `breadcrumbs`, `page_title`, `page_subtitle`, `page_actions`, `messages`, `content`, `footer`, `detail_actions`, `detail`, `detail_extra`

### Context it reads

- `title`: the page title (also the browser tab, followed by the brand name).
- `subtitle`: one sentence under the title.
- `breadcrumbs`: a list of `(label, url)`; the current page comes last with an empty url.
- `nav`: sidebar sections, each `{"label": …, "items": [{"label", "url", "icon", "count", "current"}]}`.
- `user`: the top bar shows the user chip when signed in.
- `messages`: Django messages appear under the page head automatically.
- `object`, `fields`, `update_url`, `delete_url`.
- `list_url` (the records list, used by detail pages and as a form fallback), `cancel_url` (a form's preferred return URL), `create_url`, `detail_url_name`, `update_url_name`, `delete_url_name` (URL names taking the object's pk).

#### Example: Child template

```django
{% extends "orca/generic/detail.html" %}
{% load orca %}
{% block detail_extra %}
  <section class="orca-panel" aria-labelledby="d-notes">
    <h2 class="orca-panel-title" id="d-notes">Related section</h2>
    <p class="orca-p orca-muted">Extra panels go in the detail_extra block.</p>
  </section>
{% endblock %}
```

### Server code

What your views, forms, URLs or settings provide for this element.

#### Views

```python
# videos/views.py
from django.contrib import messages
from django.contrib.messages.views import SuccessMessageMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from orca.mixins import OrcaPageMixin

from .models import Video


class VideoPages(OrcaPageMixin):
    """What every video page shares: the model and the URL names the templates link to."""

    model = Video
    list_url_name, detail_url_name, create_url_name = "video-list", "video-detail", "video-create"
    update_url_name, delete_url_name = "video-update", "video-delete"


class VideoList(VideoPages, ListView):
    template_name = "orca/generic/list.html"
    paginate_by = 25
    list_columns = ["title", "album", "status", ("Views today", "views_today")]
    extra_context = {"empty_title": "No videos yet", "empty_text": "Add your first video to start your library."}


class VideoDetail(VideoPages, DetailView):
    template_name = "orca/generic/detail.html"
    detail_fields = ["title", "album", "status", "recorded_on", ("Length", "duration_text")]

    def get_title(self, obj=None):
        return str(obj)


class VideoCreate(VideoPages, SuccessMessageMixin, CreateView):
    template_name = "orca/generic/form.html"
    fields = ["title", "album", "recorded_on"]
    title = "New video"
    success_message = "Video “%(title)s” added."
    extra_context = {"submit_label": "Add video"}


class VideoUpdate(VideoPages, SuccessMessageMixin, UpdateView):
    template_name = "orca/generic/form.html"
    fields = ["title", "album", "recorded_on"]
    success_message = "Video “%(title)s” saved."
    extra_context = {"submit_label": "Save video"}

    def get_title(self, obj=None):
        return f"Edit {obj}"


class VideoDelete(VideoPages, DeleteView):
    template_name = "orca/generic/confirm_delete.html"
    success_url = reverse_lazy("video-list")
    # `blocked_by` (protected or restricted related objects) is filled by the mixin.
    extra_context = {"deleted": ["its chapters", "its share links"], "kept": ["the album"], "submit_label": "Delete video"}

    def get_title(self, obj=None):
        return f"Delete {obj}?"

    def form_valid(self, form):
        messages.success(self.request, f"Video “{self.object}” deleted.")
        return super().form_valid(form)
```

#### URLs

```python
# videos/urls.py
from django.urls import path

from . import views

urlpatterns = [
    path("videos/", views.VideoList.as_view(), name="video-list"),
    path("videos/new/", views.VideoCreate.as_view(), name="video-create"),
    path("videos/<int:pk>/", views.VideoDetail.as_view(), name="video-detail"),
    path("videos/<int:pk>/edit/", views.VideoUpdate.as_view(), name="video-update"),
    path("videos/<int:pk>/delete/", views.VideoDelete.as_view(), name="video-delete"),
]
```

**Principles applied:** Practical UI L01: Group related information; Jakob's law: work the way products people already know work; Practical UI B08: Keep action order predictable

**ORCA guide items covered:** Generic detail template; Detail page

---

## User profile template

`id: profile-page` · level: page templates · source: ORCA

A person's profile page: name and role as the title, avatar and contact details at the side, and tabs for their details and recent activity. Edit profile sits in the page actions.

Built from: `app-shell`, `key-value-list`, `tab-bar`, `timeline-item`, `split-layout`, `vertical-stack`

Composition: A person's profile page: name and role as the title, avatar and contact details at the side, and tabs for their details and recent activity. Edit profile sits in the page actions. User profile template is a page template composed of 6 components: App shell, Key/value list, Tab bar, Timeline item, Split (main + aside) and Vertical stack. Select a component to open its own composition.

```mermaid
classDiagram
  direction LR
  class n0["User profile template"] {
    <<page template>>
  }
  class n1["App shell"] {
    <<page template>>
  }
  class n2["Key/value list"] {
    <<simple component>>
  }
  class n3["Tab bar"] {
    <<complex component>>
  }
  class n4["Timeline item"] {
    <<simple component>>
  }
  class n5["Split (main + aside)"] {
    <<simple component>>
  }
  class n6["Vertical stack"] {
    <<simple component>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
  n0 *-- "1" n3
  n0 *-- "1" n4
  n0 *-- "1" n5
  n0 *-- "1" n6
```

### General description

A profile page shows one person: their name, role and photo, how to reach them, their details and what they did recently.

#### Use cases

- Your own account page, where you check and edit your details.
- A colleague's or customer's page in a directory.
- Finding how to contact someone.

#### When not to use it

- Many settings: use a settings page with a form.
- Comparing several people: use a list or a people grid.

#### Best practices

- Put the person's name in the title.
- Keep contact details together and easy to find.
- Show missing details as Not set, not as a blank.
- Show activity newest first, with a time on each entry.

### When to use

- The signed-in user's own profile (My account).
- A colleague's or customer's page in a people directory.

### When not to use

- Settings with many options: use the settings panel and a form page instead of growing the profile.

### How to use

- Extend it: `{% extends "orca/generic/profile.html" %}`, then fill only the blocks you need.
- Point a `DetailView` (or a `TemplateView` for the signed-in user) at the template and pass `profile`, `details` and `activity`.
- Add tabs with `extra_tabs` and `extra_panels`; replace the side panel with `profile_summary`, or a tab's content with `profile_details` or `profile_activity`.

Extend: `{% extends "orca/generic/profile.html" %}`

Blocks: `title`, `title_suffix`, `head`, `theme_bootstrap`, `extra_head`, `body_class`, `skip_link`, `body`, `modal`, `scripts`, `extra_scripts`, `top_bar`, `brand`, `top_nav`, `top_bar_end`, `sidebar`, `sidebar_nav`, `sidebar_extra`, `page_content`, `page_head`, `breadcrumbs`, `page_title`, `page_subtitle`, `page_actions`, `messages`, `content`, `footer`, `profile_actions`, `profile_summary`, `profile_tabs`, `profile_details`, `profile_activity`, `extra_tabs`, `extra_panels`, `profile_extra`

### Context it reads

- `title`: the page title (also the browser tab, followed by the brand name).
- `subtitle`: one sentence under the title.
- `breadcrumbs`: a list of `(label, url)`; the current page comes last with an empty url.
- `nav`: sidebar sections, each `{"label": …, "items": [{"label", "url", "icon", "count", "current"}]}`.
- `user`: the top bar shows the user chip when signed in.
- `messages`: Django messages appear under the page head automatically.
- `profile`: `{"name", "role", "email", "avatar_url"}` (any object with those attributes works, a user model included).
- `contact`: `[{"label", "value"}]` shown under the avatar (phone, location, time zone).
- `details`: `[{"label", "value"}]` for the Details tab; an empty value shows *Not set*.
- `activity`: `[{"text", "when", "datetime", "detail"}]`, newest first.
- `update_url`: shows Edit profile.

#### Example: Child template

```django
{% extends "orca/generic/profile.html" %}
```

### Server code

What your views, forms, URLs or settings provide for this element.

#### Views

```python
# accounts/views.py
from django.contrib.auth import get_user_model
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse
from django.utils.formats import date_format
from django.views.generic import DetailView, TemplateView


def profile_context(person, can_edit=False):
    """What orca/generic/profile.html shows, from a user and their related records."""
    extra = getattr(person, "profile", None)   # your own one-to-one model, if you have one
    return {
        "profile": {"name": person.get_full_name() or person.get_username(), "email": person.email,
                    "role": getattr(extra, "job_title", ""), "avatar_url": getattr(extra, "avatar_url", "")},
        "contact": [{"label": "Phone", "value": getattr(extra, "phone", "")},
                    {"label": "Time zone", "value": getattr(extra, "time_zone", "")}],
        "details": [{"label": "Username", "value": person.get_username()},
                    {"label": "Joined", "value": date_format(person.date_joined, "j M Y")},
                    {"label": "Last sign-in", "value": person.last_login and date_format(person.last_login, "j M Y, H:i")}],
        "activity": [{"text": str(entry), "when": date_format(entry.created, "j M, H:i"), "datetime": entry.created.isoformat()}
                     for entry in person.activity.order_by("-created")[:20]] if hasattr(person, "activity") else [],
        "update_url": reverse("account-edit") if can_edit else "",
    }


class MyProfile(LoginRequiredMixin, TemplateView):
    template_name = "orca/generic/profile.html"

    def get_context_data(self, **kwargs):
        return super().get_context_data(**kwargs, **profile_context(self.request.user, can_edit=True),
                                        breadcrumbs=[("My account", "")])


class PersonProfile(LoginRequiredMixin, DetailView):
    template_name = "orca/generic/profile.html"
    model = get_user_model()
    context_object_name = "person"

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx.update(profile_context(self.object), breadcrumbs=[("People", reverse("people")), (str(self.object), "")])
        return ctx
```

#### URLs

```python
# accounts/urls.py
from django.urls import path

from . import views

urlpatterns = [
    path("account/", views.MyProfile.as_view(), name="account"),
    path("people/<int:pk>/", views.PersonProfile.as_view(), name="person"),
]
```

**Principles applied:** Practical UI L01: Group related information; Jakob's law: work the way products people already know work; Miller's law: chunk information so working memory is not overloaded; Von Restorff effect: the one thing that differs is noticed; use emphasis sparingly

---

## Generic form template

`id: generic-form` · level: page templates · source: ORCA

A CreateView or UpdateView page in a panel: one column of ORCA fields with an error summary, Save, Cancel and a back arrow.

Built from: `app-shell`, `panel`, `narrow-form`, `checkbox`, `form-actions`

Composition: A CreateView or UpdateView page in a panel: one column of ORCA fields with an error summary, Save, Cancel and a back arrow. Generic form template is a page template composed of 5 components: App shell, Panel, Narrow form, Checkbox and Form actions. Select a component to open its own composition.

```mermaid
classDiagram
  direction LR
  class n0["Generic form template"] {
    <<page template>>
  }
  class n1["App shell"] {
    <<page template>>
  }
  class n2["Panel"] {
    <<simple component>>
  }
  class n3["Narrow form"] {
    <<simple component>>
  }
  class n4["Checkbox"] {
    <<primitive>>
  }
  class n5["Form actions"] {
    <<simple component>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
  n0 *-- "1" n3
  n0 *-- "1" n4
  n0 *-- "1" n5
```

### General description

A form page is a page whose main job is one form to create or edit a record, with save and cancel actions.

#### Use cases

- Creating a new record.
- Editing an existing record.
- Collecting a few inputs on a page of their own.

#### When not to use it

- Very short edits: edit in place or in a dialog.
- Long, many-step processes: use a step-by-step flow.

#### Best practices

- Use one column of fields.
- Put clear labels above fields.
- Show an error summary and inline errors.
- Make Save the clear main action and add Cancel.

### When to use

- Any CreateView or UpdateView; any page whose main job is one form.

### How to use

- Extend it: `{% extends "orca/generic/form.html" %}`, then fill only the blocks you need.
- Add `orca.mixins.OrcaPageMixin` to the view: it fills `title`, `model_name`, `model_name_plural`, `columns` (from `list_columns`), `fields` (from `detail_fields`), the URLs (from `*_url_name`), `cancel_url` and `breadcrumbs`.
- Help text on the model or form field shows under the label. Use `form_fields` to group fields in sections.

Extend: `{% extends "orca/generic/form.html" %}`

Blocks: `title`, `title_suffix`, `head`, `theme_bootstrap`, `extra_head`, `body_class`, `skip_link`, `body`, `modal`, `scripts`, `extra_scripts`, `top_bar`, `brand`, `top_nav`, `top_bar_end`, `sidebar`, `sidebar_nav`, `sidebar_extra`, `page_content`, `page_head`, `breadcrumbs`, `page_title`, `page_subtitle`, `page_actions`, `messages`, `content`, `footer`, `form_fields`, `form_actions`

### Context it reads

- `title`: the page title (also the browser tab, followed by the brand name).
- `subtitle`: one sentence under the title.
- `breadcrumbs`: a list of `(label, url)`; the current page comes last with an empty url.
- `nav`: sidebar sections, each `{"label": …, "items": [{"label", "url", "icon", "count", "current"}]}`.
- `user`: the top bar shows the user chip when signed in.
- `messages`: Django messages appear under the page head automatically.
- `form`, `object` (when editing), `submit_label`.
- `list_url` (the records list, used by detail pages and as a form fallback), `cancel_url` (a form's preferred return URL), `create_url`, `detail_url_name`, `update_url_name`, `delete_url_name` (URL names taking the object's pk).

#### Example: Child template

```django
{% extends "orca/generic/form.html" %}
```

### Server code

What your views, forms, URLs or settings provide for this element.

#### Views

```python
# videos/views.py
from django.contrib import messages
from django.contrib.messages.views import SuccessMessageMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from orca.mixins import OrcaPageMixin

from .models import Video


class VideoPages(OrcaPageMixin):
    """What every video page shares: the model and the URL names the templates link to."""

    model = Video
    list_url_name, detail_url_name, create_url_name = "video-list", "video-detail", "video-create"
    update_url_name, delete_url_name = "video-update", "video-delete"


class VideoList(VideoPages, ListView):
    template_name = "orca/generic/list.html"
    paginate_by = 25
    list_columns = ["title", "album", "status", ("Views today", "views_today")]
    extra_context = {"empty_title": "No videos yet", "empty_text": "Add your first video to start your library."}


class VideoDetail(VideoPages, DetailView):
    template_name = "orca/generic/detail.html"
    detail_fields = ["title", "album", "status", "recorded_on", ("Length", "duration_text")]

    def get_title(self, obj=None):
        return str(obj)


class VideoCreate(VideoPages, SuccessMessageMixin, CreateView):
    template_name = "orca/generic/form.html"
    fields = ["title", "album", "recorded_on"]
    title = "New video"
    success_message = "Video “%(title)s” added."
    extra_context = {"submit_label": "Add video"}


class VideoUpdate(VideoPages, SuccessMessageMixin, UpdateView):
    template_name = "orca/generic/form.html"
    fields = ["title", "album", "recorded_on"]
    success_message = "Video “%(title)s” saved."
    extra_context = {"submit_label": "Save video"}

    def get_title(self, obj=None):
        return f"Edit {obj}"


class VideoDelete(VideoPages, DeleteView):
    template_name = "orca/generic/confirm_delete.html"
    success_url = reverse_lazy("video-list")
    # `blocked_by` (protected or restricted related objects) is filled by the mixin.
    extra_context = {"deleted": ["its chapters", "its share links"], "kept": ["the album"], "submit_label": "Delete video"}

    def get_title(self, obj=None):
        return f"Delete {obj}?"

    def form_valid(self, form):
        messages.success(self.request, f"Video “{self.object}” deleted.")
        return super().form_valid(form)
```

#### URLs

```python
# videos/urls.py
from django.urls import path

from . import views

urlpatterns = [
    path("videos/", views.VideoList.as_view(), name="video-list"),
    path("videos/new/", views.VideoCreate.as_view(), name="video-create"),
    path("videos/<int:pk>/", views.VideoDetail.as_view(), name="video-detail"),
    path("videos/<int:pk>/edit/", views.VideoUpdate.as_view(), name="video-update"),
    path("videos/<int:pk>/delete/", views.VideoDelete.as_view(), name="video-delete"),
]
```

**Principles applied:** Practical UI R01: Keep the main form flow in one column; Practical UI W15: Help people recover from errors; Practical UI R09: Persistent labels, not placeholders

**ORCA guide items covered:** Generic form template; Form page

---

## Generic confirm (delete) template

`id: generic-confirm-delete` · level: page templates · source: ORCA

A DeleteView confirmation: what will be deleted, what is kept, a danger button and Cancel; or, if other records still use it, why it cannot be deleted yet.

Built from: `app-shell`, `confirm-action-panel`, `delete-blocked-notice`, `narrow-form`

Composition: A DeleteView confirmation: what will be deleted, what is kept, a danger button and Cancel; or, if other records still use it, why it cannot be deleted yet. Generic confirm (delete) template is a page template composed of 4 components: App shell, Confirm action panel, Delete-blocked notice and Narrow form. Confirm action panel and Delete-blocked notice are optional (0..1); every other part is there exactly once (1). Select a component to open its own composition.

```mermaid
classDiagram
  direction LR
  class n0["Generic confirm (delete) template"] {
    <<page template>>
  }
  class n1["App shell"] {
    <<page template>>
  }
  class n2["Confirm action panel"] {
    <<simple component>>
  }
  class n3["Delete-blocked notice"] {
    <<simple component>>
  }
  class n4["Narrow form"] {
    <<simple component>>
  }
  n0 *-- "1" n1
  n0 *-- "0..1" n2
  n0 *-- "0..1" n3
  n0 *-- "1" n4
```

### General description

A delete confirmation page asks people to confirm before a record is removed. It says what will be lost, or why it cannot be deleted.

#### Use cases

- Confirming permanent removal.
- Explaining what else will be removed.
- Explaining that related records block deletion.

#### When not to use it

- Deletes that can be undone: allow undo instead of asking first.
- Minor, low-cost actions: do not add confirmation.

#### Best practices

- Name the record being deleted.
- List what will be lost.
- Label the button with the action, such as 'Delete order'.
- Make Cancel easy to find.

### When to use

- Any DeleteView; any page confirming a destructive action.

### How to use

- Extend it: `{% extends "orca/generic/confirm_delete.html" %}`, then fill only the blocks you need.
- Add `orca.mixins.OrcaPageMixin` to the view: it fills `title`, `model_name`, `model_name_plural`, `columns` (from `list_columns`), `fields` (from `detail_fields`), the URLs (from `*_url_name`), `cancel_url` and `breadcrumbs`. On a DeleteView it also fills `blocked_by` from protected and restricted foreign keys.
- Pass `deleted` (a list) and `kept` (a sentence); `confirm_text` adds a required 'I understand' checkbox for severe deletes.

Extend: `{% extends "orca/generic/confirm_delete.html" %}`

Blocks: `title`, `title_suffix`, `head`, `theme_bootstrap`, `extra_head`, `body_class`, `skip_link`, `body`, `modal`, `scripts`, `extra_scripts`, `top_bar`, `brand`, `top_nav`, `top_bar_end`, `sidebar`, `sidebar_nav`, `sidebar_extra`, `page_content`, `page_head`, `breadcrumbs`, `page_title`, `page_subtitle`, `page_actions`, `messages`, `content`, `footer`, `consequences`, `blocked_actions`

### Context it reads

- `title`: the page title (also the browser tab, followed by the brand name).
- `subtitle`: one sentence under the title.
- `breadcrumbs`: a list of `(label, url)`; the current page comes last with an empty url.
- `nav`: sidebar sections, each `{"label": …, "items": [{"label", "url", "icon", "count", "current"}]}`.
- `user`: the top bar shows the user chip when signed in.
- `messages`: Django messages appear under the page head automatically.
- `object`, `deleted`, `kept`, `confirm_text`, `blocked_by`, `submit_label`, `cancel_url`.

#### Example: Child template

```django
{% extends "orca/generic/confirm_delete.html" %}
```

### Server code

What your views, forms, URLs or settings provide for this element.

#### Views

```python
# videos/views.py
from django.contrib import messages
from django.contrib.messages.views import SuccessMessageMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from orca.mixins import OrcaPageMixin

from .models import Video


class VideoPages(OrcaPageMixin):
    """What every video page shares: the model and the URL names the templates link to."""

    model = Video
    list_url_name, detail_url_name, create_url_name = "video-list", "video-detail", "video-create"
    update_url_name, delete_url_name = "video-update", "video-delete"


class VideoList(VideoPages, ListView):
    template_name = "orca/generic/list.html"
    paginate_by = 25
    list_columns = ["title", "album", "status", ("Views today", "views_today")]
    extra_context = {"empty_title": "No videos yet", "empty_text": "Add your first video to start your library."}


class VideoDetail(VideoPages, DetailView):
    template_name = "orca/generic/detail.html"
    detail_fields = ["title", "album", "status", "recorded_on", ("Length", "duration_text")]

    def get_title(self, obj=None):
        return str(obj)


class VideoCreate(VideoPages, SuccessMessageMixin, CreateView):
    template_name = "orca/generic/form.html"
    fields = ["title", "album", "recorded_on"]
    title = "New video"
    success_message = "Video “%(title)s” added."
    extra_context = {"submit_label": "Add video"}


class VideoUpdate(VideoPages, SuccessMessageMixin, UpdateView):
    template_name = "orca/generic/form.html"
    fields = ["title", "album", "recorded_on"]
    success_message = "Video “%(title)s” saved."
    extra_context = {"submit_label": "Save video"}

    def get_title(self, obj=None):
        return f"Edit {obj}"


class VideoDelete(VideoPages, DeleteView):
    template_name = "orca/generic/confirm_delete.html"
    success_url = reverse_lazy("video-list")
    # `blocked_by` (protected or restricted related objects) is filled by the mixin.
    extra_context = {"deleted": ["its chapters", "its share links"], "kept": ["the album"], "submit_label": "Delete video"}

    def get_title(self, obj=None):
        return f"Delete {obj}?"

    def form_valid(self, form):
        messages.success(self.request, f"Video “{self.object}” deleted.")
        return super().form_valid(form)
```

#### URLs

```python
# videos/urls.py
from django.urls import path

from . import views

urlpatterns = [
    path("videos/", views.VideoList.as_view(), name="video-list"),
    path("videos/new/", views.VideoCreate.as_view(), name="video-create"),
    path("videos/<int:pk>/", views.VideoDetail.as_view(), name="video-detail"),
    path("videos/<int:pk>/edit/", views.VideoUpdate.as_view(), name="video-update"),
    path("videos/<int:pk>/delete/", views.VideoDelete.as_view(), name="video-delete"),
]
```

**Principles applied:** Practical UI B13: Scale friction to the consequence; Practical UI W15: Help people recover from errors; Practical UI B10: Name the action clearly

**ORCA guide items covered:** Generic confirm (delete) template; Confirm page

---

## Generic confirm-action template

`id: generic-confirm-action` · level: page templates · source: ORCA

A confirmation page for a consequential action other than delete: archive, send, disable, run.

Built from: `app-shell`, `confirm-action-panel`, `narrow-form`

Composition: A confirmation page for a consequential action other than delete: archive, send, disable, run. Generic confirm-action template is a page template composed of 3 components: App shell, Confirm action panel and Narrow form. Select a component to open its own composition.

```mermaid
classDiagram
  direction LR
  class n0["Generic confirm-action template"] {
    <<page template>>
  }
  class n1["App shell"] {
    <<page template>>
  }
  class n2["Confirm action panel"] {
    <<simple component>>
  }
  class n3["Narrow form"] {
    <<simple component>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
  n0 *-- "1" n3
```

### General description

A confirm-action page asks for a second look before a consequential action that is not a delete, such as sending to everyone or disabling something.

#### Use cases

- Sending a message to many people.
- Disabling or archiving a site or account.
- Starting a long or costly run.

#### When not to use it

- Harmless, easily undone actions: just do them.
- Deleting: use the delete confirmation.

#### Best practices

- Ask a clear question.
- List the consequences.
- Name the button with the action's verb.
- Use a danger style only when something is lost.

### When to use

- Actions with wide effects that need a second look: send to everyone, disable a site, start a long run.

### How to use

- Extend it: `{% extends "orca/generic/confirm_action.html" %}`, then fill only the blocks you need.
- Pass `title` (a question), `text`, `items` and `submit_label` (the verb); set `danger=True` only when something is lost.
- Add a `form` for an optional reason or choice.

Extend: `{% extends "orca/generic/confirm_action.html" %}`

Blocks: `title`, `title_suffix`, `head`, `theme_bootstrap`, `extra_head`, `body_class`, `skip_link`, `body`, `modal`, `scripts`, `extra_scripts`, `top_bar`, `brand`, `top_nav`, `top_bar_end`, `sidebar`, `sidebar_nav`, `sidebar_extra`, `page_content`, `page_head`, `breadcrumbs`, `page_title`, `page_subtitle`, `page_actions`, `messages`, `content`, `footer`, `consequences`

### Context it reads

- `title`: the page title (also the browser tab, followed by the brand name).
- `subtitle`: one sentence under the title.
- `breadcrumbs`: a list of `(label, url)`; the current page comes last with an empty url.
- `nav`: sidebar sections, each `{"label": …, "items": [{"label", "url", "icon", "count", "current"}]}`.
- `user`: the top bar shows the user chip when signed in.
- `messages`: Django messages appear under the page head automatically.
- `title`, `text`, `items`, `form`, `danger`, `submit_label`, `cancel_url`.

#### Example: Child template

```django
{% extends "orca/generic/confirm_action.html" %}
```

### Server code

What your views, forms, URLs or settings provide for this element.

#### View

```python
# videos/views.py
from django import forms
from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect
from django.views.generic import FormView

from .models import Album


class ArchiveForm(forms.Form):
    reason = forms.CharField(required=False, label="Reason (optional)")


class ArchiveAlbum(FormView):
    template_name = "orca/generic/confirm_action.html"
    form_class = ArchiveForm

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        album = get_object_or_404(Album, pk=self.kwargs["pk"])
        ctx.update(title=f"Archive {album}?", text="Its videos stay available by link but leave the library.",
                   items=[str(v) for v in album.videos.all()[:10]], danger=False,
                   submit_label="Archive album", cancel_url=album.get_absolute_url())
        return ctx

    def form_valid(self, form):
        album = get_object_or_404(Album, pk=self.kwargs["pk"])
        album.archive(reason=form.cleaned_data["reason"])
        messages.success(self.request, f"Album “{album}” archived.")
        return redirect("album-list")
```

**Principles applied:** Practical UI B13: Scale friction to the consequence; Practical UI B10: Name the action clearly; Practical UI W04: Lead with the information people seek

**ORCA guide items covered:** Generic confirm-action template

---

## Parent base template

`id: parent-base` · level: page templates · source: ORCA

The frame shared by a parent record's pages: title and actions, optional summary stats, and tabs for the overview and each child list.

Built from: `app-shell`, `parent-child-tabs`

Composition: The frame shared by a parent record's pages: title and actions, optional summary stats, and tabs for the overview and each child list. Parent base template is a page template composed of 2 components: App shell and Parent record with child tabs. Select a component to open its own composition.

```mermaid
classDiagram
  direction LR
  class n0["Parent base template"] {
    <<page template>>
  }
  class n1["App shell"] {
    <<page template>>
  }
  class n2["Parent record with child tabs"] {
    <<simple component>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
```

### General description

A parent page is the shared frame for a record that owns other records. It keeps the record's title and tabs in place while the content changes.

#### Use cases

- Showing a project with its tasks and files.
- Showing a customer with orders and invoices.
- Keeping people oriented across related pages.

#### When not to use it

- Records with no related lists: use a single detail page.
- Unrelated pages: use normal navigation.

#### Best practices

- Keep the header and tabs identical on every tab.
- Mark the current tab.
- Give each tab its own address.
- Show key figures above the tabs.

### When to use

- Records that own other records: a site and its videos, a project and its tasks.

### How to use

- Extend it: `{% extends "orca/generic/parent_base.html" %}`, then fill only the blocks you need.
- Extend it for each tab and fill `child_content`; mark the current tab in `parent_tabs`.
- Each tab has its own URL and view, so it can be linked, bookmarked and refreshed.

Extend: `{% extends "orca/generic/parent_base.html" %}`

Blocks: `title`, `title_suffix`, `head`, `theme_bootstrap`, `extra_head`, `body_class`, `skip_link`, `body`, `modal`, `scripts`, `extra_scripts`, `top_bar`, `brand`, `top_nav`, `top_bar_end`, `sidebar`, `sidebar_nav`, `sidebar_extra`, `page_content`, `page_head`, `breadcrumbs`, `page_title`, `page_subtitle`, `page_actions`, `messages`, `content`, `footer`, `parent_summary`, `parent_tabs`, `detail_actions`, `child_content`

### Context it reads

- `title`: the page title (also the browser tab, followed by the brand name).
- `subtitle`: one sentence under the title.
- `breadcrumbs`: a list of `(label, url)`; the current page comes last with an empty url.
- `nav`: sidebar sections, each `{"label": …, "items": [{"label", "url", "icon", "count", "current"}]}`.
- `user`: the top bar shows the user chip when signed in.
- `messages`: Django messages appear under the page head automatically.
- `parent`: the parent object (its title heads every tab).
- `parent_tabs`: `[{"label", "url", "count", "current"}]`, Overview first.
- `parent_stats`: optional `[{"label", "value"}]` shown above the tabs; `parent_update_url`.
- `list_url`: the list to return to from a detail or form page.

#### Example: Child template

```django
{% extends "orca/generic/parent_base.html" %}
{% block child_content %}
  <div style="display: grid; place-items: center; min-height: 12rem; padding: var(--orca-space-24); border: 2px dashed var(--orca-border-strong); color: var(--orca-text-muted); font: var(--orca-type-body); text-align: center">
    <p style="margin: 0">Tab content: fill the <code>child_content</code> block.</p>
  </div>
{% endblock %}
```

### Server code

What your views, forms, URLs or settings provide for this element.

#### Parent mixin and views

```python
# videos/views.py
from django.shortcuts import get_object_or_404
from django.urls import reverse
from django.views.generic import DetailView, ListView

from orca.mixins import OrcaPageMixin

from .models import Album, Video


class AlbumTabs(OrcaPageMixin):
    """The parent (an album) and its tabs, for every page under /albums/<album_pk>/."""

    def get_parent(self):
        return get_object_or_404(Album, pk=self.kwargs["album_pk"])

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        album = ctx["parent"] = self.get_parent()
        here = self.request.path
        tabs = [("Overview", reverse("album-detail", args=[album.pk]), None),
                ("Videos", reverse("album-videos", args=[album.pk]), album.videos.count())]
        ctx["parent_tabs"] = [{"label": label, "url": url, "count": count, "current": here == url} for label, url, count in tabs]
        ctx["parent_stats"] = [{"label": "Videos", "value": album.videos.count(), "icon": "play"},
                               {"label": "Last change", "value": album.updated_at.strftime("%-d %b"), "icon": "history"}]
        ctx["parent_update_url"] = reverse("album-update", args=[album.pk])
        return ctx


class AlbumDetail(AlbumTabs, DetailView):
    model = Album
    pk_url_kwarg = "album_pk"
    template_name = "orca/generic/parent_detail.html"
    detail_fields = ["title", "owner", "created_at"]


class AlbumVideos(AlbumTabs, ListView):
    model = Video
    template_name = "orca/generic/child_list.html"
    paginate_by = 25
    list_columns = ["title", "status", "recorded_on"]
    detail_url_name, create_url_name = "video-detail", "album-video-create"

    def get_queryset(self):
        return super().get_queryset().filter(album_id=self.kwargs["album_pk"])
```

**Classes:** `.orca-parent__panel`

**Principles applied:** Practical UI L05: Use depth to support navigation and priority; Jakob's law: work the way products people already know work; Miller's law: chunk information so working memory is not overloaded

**ORCA guide items covered:** Parent base template

---

## Parent detail template

`id: parent-detail` · level: page templates · source: ORCA

The parent's Overview tab in a panel: a back arrow, parent heading, tabs, and its fields as a key–value list.

Built from: `parent-base`, `key-value-list`, `vertical-stack`, `tabular-number`

Composition: The parent's Overview tab in a panel: a back arrow, parent heading, tabs, and its fields as a key–value list. Parent detail template is a page template composed of 4 components: Parent base template, Key/value list, Vertical stack and Tabular number. Select a component to open its own composition.

```mermaid
classDiagram
  direction LR
  class n0["Parent detail template"] {
    <<page template>>
  }
  class n1["Parent base template"] {
    <<page template>>
  }
  class n2["Key/value list"] {
    <<simple component>>
  }
  class n3["Vertical stack"] {
    <<simple component>>
  }
  class n4["Tabular number"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
  n0 *-- "1" n3
  n0 *-- "1" n4
```

### General description

A parent overview tab shows the main facts about a record that owns other records, before its related lists.

#### Use cases

- Showing the main details of a project, site or customer.
- Starting point before related lists.
- Adding summary panels.

#### When not to use it

- Long related lists: put them on their own tabs.
- Editing: use a form page.

#### Best practices

- Make Overview the first tab.
- Show label and value pairs.
- Keep it short.
- Link to the related lists.

### When to use

- The first tab of a parent record.

### How to use

- Extend it: `{% extends "orca/generic/parent_detail.html" %}`, then fill only the blocks you need.
- Pass `fields` (or use OrcaPageMixin's `detail_fields`); add panels in `overview_extra`.

Extend: `{% extends "orca/generic/parent_detail.html" %}`

Blocks: `title`, `title_suffix`, `head`, `theme_bootstrap`, `extra_head`, `body_class`, `skip_link`, `body`, `modal`, `scripts`, `extra_scripts`, `top_bar`, `brand`, `top_nav`, `top_bar_end`, `sidebar`, `sidebar_nav`, `sidebar_extra`, `page_content`, `page_head`, `breadcrumbs`, `page_title`, `page_subtitle`, `page_actions`, `messages`, `content`, `footer`, `parent_summary`, `parent_tabs`, `detail_actions`, `child_content`, `overview`, `overview_extra`

### Context it reads

- `title`: the page title (also the browser tab, followed by the brand name).
- `subtitle`: one sentence under the title.
- `breadcrumbs`: a list of `(label, url)`; the current page comes last with an empty url.
- `nav`: sidebar sections, each `{"label": …, "items": [{"label", "url", "icon", "count", "current"}]}`.
- `user`: the top bar shows the user chip when signed in.
- `messages`: Django messages appear under the page head automatically.
- `parent`: the parent object (its title heads every tab).
- `parent_tabs`: `[{"label", "url", "count", "current"}]`, Overview first.
- `parent_stats`: optional `[{"label", "value"}]` shown above the tabs; `parent_update_url`.
- `list_url`: the list to return to from a detail or form page.
- `fields`.

#### Example: Child template

```django
{% extends "orca/generic/parent_detail.html" %}
```

### Server code

What your views, forms, URLs or settings provide for this element.

#### Parent mixin and views

```python
# videos/views.py
from django.shortcuts import get_object_or_404
from django.urls import reverse
from django.views.generic import DetailView, ListView

from orca.mixins import OrcaPageMixin

from .models import Album, Video


class AlbumTabs(OrcaPageMixin):
    """The parent (an album) and its tabs, for every page under /albums/<album_pk>/."""

    def get_parent(self):
        return get_object_or_404(Album, pk=self.kwargs["album_pk"])

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        album = ctx["parent"] = self.get_parent()
        here = self.request.path
        tabs = [("Overview", reverse("album-detail", args=[album.pk]), None),
                ("Videos", reverse("album-videos", args=[album.pk]), album.videos.count())]
        ctx["parent_tabs"] = [{"label": label, "url": url, "count": count, "current": here == url} for label, url, count in tabs]
        ctx["parent_stats"] = [{"label": "Videos", "value": album.videos.count(), "icon": "play"},
                               {"label": "Last change", "value": album.updated_at.strftime("%-d %b"), "icon": "history"}]
        ctx["parent_update_url"] = reverse("album-update", args=[album.pk])
        return ctx


class AlbumDetail(AlbumTabs, DetailView):
    model = Album
    pk_url_kwarg = "album_pk"
    template_name = "orca/generic/parent_detail.html"
    detail_fields = ["title", "owner", "created_at"]


class AlbumVideos(AlbumTabs, ListView):
    model = Video
    template_name = "orca/generic/child_list.html"
    paginate_by = 25
    list_columns = ["title", "status", "recorded_on"]
    detail_url_name, create_url_name = "video-detail", "album-video-create"

    def get_queryset(self):
        return super().get_queryset().filter(album_id=self.kwargs["album_pk"])
```

**Principles applied:** Practical UI W04: Lead with the information people seek; Practical UI L01: Group related information

**ORCA guide items covered:** Parent detail template (tabbed); Parent detail page (overview + child tabs)

---

## Parent-child list template

`id: parent-child-list` · level: page templates · source: ORCA

A child list inside a parent tab: a panel with a header containing the count and 'Add … to parent', the table, pagination footer and an empty state naming the parent.

Built from: `parent-base`, `child-list-tab`, `pagination`, `vertical-stack`, `data-table`

Composition: A child list inside a parent tab: a panel with a header containing the count and 'Add … to parent', the table, pagination footer and an empty state naming the parent. Parent-child list template is a page template composed of 5 components: Parent base template, Child list tab, Pagination, Vertical stack and Data table. Select a component to open its own composition.

```mermaid
classDiagram
  direction LR
  class n0["Parent-child list template"] {
    <<page template>>
  }
  class n1["Parent base template"] {
    <<page template>>
  }
  class n2["Child list tab"] {
    <<simple component>>
  }
  class n3["Pagination"] {
    <<simple component>>
  }
  class n4["Vertical stack"] {
    <<simple component>>
  }
  class n5["Data table"] {
    <<complex component>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
  n0 *-- "1" n3
  n0 *-- "1" n4
  n0 *-- "1" n5
```

### General description

A child list tab shows the records that belong to a parent, such as the tasks of a project, with a count and an add action.

#### Use cases

- Listing items owned by one parent.
- Adding a new item to that parent.
- Showing how many related items exist.

#### When not to use it

- Listing records from many parents: use a normal list page.
- Single related item: show it on the overview.

#### Best practices

- Name the parent in the add button.
- Show a count.
- Name the parent in the empty state.
- Add paging for long lists.

### When to use

- Each child tab of a parent record. The four parent-child templates (list, detail, form, confirm) make up its pages.

### How to use

- Extend it: `{% extends "orca/generic/child_list.html" %}`, then fill only the blocks you need.
- Add `orca.mixins.OrcaPageMixin` to the view: it fills `title`, `model_name`, `model_name_plural`, `columns` (from `list_columns`), `fields` (from `detail_fields`), the URLs (from `*_url_name`), `cancel_url` and `breadcrumbs`.
- Filter the queryset by the parent from the URL; pass `parent` and `parent_tabs` with this tab current.

Extend: `{% extends "orca/generic/child_list.html" %}`

Blocks: `title`, `title_suffix`, `head`, `theme_bootstrap`, `extra_head`, `body_class`, `skip_link`, `body`, `modal`, `scripts`, `extra_scripts`, `top_bar`, `brand`, `top_nav`, `top_bar_end`, `sidebar`, `sidebar_nav`, `sidebar_extra`, `page_content`, `page_head`, `breadcrumbs`, `page_title`, `page_subtitle`, `page_actions`, `messages`, `content`, `footer`, `parent_summary`, `parent_tabs`, `detail_actions`, `child_content`, `list_header`, `list_actions`, `list`

### Context it reads

- `title`: the page title (also the browser tab, followed by the brand name).
- `subtitle`: one sentence under the title.
- `breadcrumbs`: a list of `(label, url)`; the current page comes last with an empty url.
- `nav`: sidebar sections, each `{"label": …, "items": [{"label", "url", "icon", "count", "current"}]}`.
- `user`: the top bar shows the user chip when signed in.
- `messages`: Django messages appear under the page head automatically.
- `parent`: the parent object (its title heads every tab).
- `parent_tabs`: `[{"label", "url", "count", "current"}]`, Overview first.
- `parent_stats`: optional `[{"label", "value"}]` shown above the tabs; `parent_update_url`.
- `list_url`: the list to return to from a detail or form page.
- `object_list`, `page_obj`, `columns`.
- `list_url` (the records list, used by detail pages and as a form fallback), `cancel_url` (a form's preferred return URL), `create_url`, `detail_url_name`, `update_url_name`, `delete_url_name` (URL names taking the object's pk).

#### Example: Child template

```django
{% extends "orca/generic/child_list.html" %}
```

### Server code

What your views, forms, URLs or settings provide for this element.

#### Parent mixin and views

```python
# videos/views.py
from django.shortcuts import get_object_or_404
from django.urls import reverse
from django.views.generic import DetailView, ListView

from orca.mixins import OrcaPageMixin

from .models import Album, Video


class AlbumTabs(OrcaPageMixin):
    """The parent (an album) and its tabs, for every page under /albums/<album_pk>/."""

    def get_parent(self):
        return get_object_or_404(Album, pk=self.kwargs["album_pk"])

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        album = ctx["parent"] = self.get_parent()
        here = self.request.path
        tabs = [("Overview", reverse("album-detail", args=[album.pk]), None),
                ("Videos", reverse("album-videos", args=[album.pk]), album.videos.count())]
        ctx["parent_tabs"] = [{"label": label, "url": url, "count": count, "current": here == url} for label, url, count in tabs]
        ctx["parent_stats"] = [{"label": "Videos", "value": album.videos.count(), "icon": "play"},
                               {"label": "Last change", "value": album.updated_at.strftime("%-d %b"), "icon": "history"}]
        ctx["parent_update_url"] = reverse("album-update", args=[album.pk])
        return ctx


class AlbumDetail(AlbumTabs, DetailView):
    model = Album
    pk_url_kwarg = "album_pk"
    template_name = "orca/generic/parent_detail.html"
    detail_fields = ["title", "owner", "created_at"]


class AlbumVideos(AlbumTabs, ListView):
    model = Video
    template_name = "orca/generic/child_list.html"
    paginate_by = 25
    list_columns = ["title", "status", "recorded_on"]
    detail_url_name, create_url_name = "video-detail", "album-video-create"

    def get_queryset(self):
        return super().get_queryset().filter(album_id=self.kwargs["album_pk"])
```

**Principles applied:** Practical UI W04: Lead with the information people seek; Practical UI B10: Name the action clearly; Jakob's law: work the way products people already know work

**ORCA guide items covered:** Parent-child list template; Parent-child pages (list, detail, form, confirm)

---

## Parent-child detail template

`id: parent-child-detail` · level: page templates · source: ORCA

One child record inside its parent's tab: a panel with a back arrow, the record title, Edit and Delete, and its fields.

Built from: `parent-base`, `panel`, `key-value-list`, `tabular-number`

Composition: One child record inside its parent's tab: a panel with a back arrow, the record title, Edit and Delete, and its fields. Parent-child detail template is a page template composed of 4 components: Parent base template, Panel, Key/value list and Tabular number. Select a component to open its own composition.

```mermaid
classDiagram
  direction LR
  class n0["Parent-child detail template"] {
    <<page template>>
  }
  class n1["Parent base template"] {
    <<page template>>
  }
  class n2["Panel"] {
    <<simple component>>
  }
  class n3["Key/value list"] {
    <<simple component>>
  }
  class n4["Tabular number"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
  n0 *-- "1" n3
  n0 *-- "1" n4
```

### General description

A child detail page shows one record that belongs to a parent, while keeping the parent's header and a way back to the list.

#### Use cases

- Reading a single task, invoice or video of a parent.
- Starting an edit or a delete.
- Moving back to the parent's list.

#### When not to use it

- Records that stand alone: use a normal detail page.
- Editing: use a form page.

#### Best practices

- Provide a back link to the list.
- Keep the parent's header visible.
- Place edit and delete beside the title.
- Use a steady field order.

### When to use

- Opening a child record without leaving its parent.

### How to use

- Extend it: `{% extends "orca/generic/child_detail.html" %}`, then fill only the blocks you need.
- Add `orca.mixins.OrcaPageMixin` to the view: it fills `title`, `model_name`, `model_name_plural`, `columns` (from `list_columns`), `fields` (from `detail_fields`), the URLs (from `*_url_name`), `cancel_url` and `breadcrumbs`.
- Pass `list_url` for the back link; `detail` overrides the field list.

Extend: `{% extends "orca/generic/child_detail.html" %}`

Blocks: `title`, `title_suffix`, `head`, `theme_bootstrap`, `extra_head`, `body_class`, `skip_link`, `body`, `modal`, `scripts`, `extra_scripts`, `top_bar`, `brand`, `top_nav`, `top_bar_end`, `sidebar`, `sidebar_nav`, `sidebar_extra`, `page_content`, `page_head`, `breadcrumbs`, `page_title`, `page_subtitle`, `page_actions`, `messages`, `content`, `footer`, `parent_summary`, `parent_tabs`, `detail_actions`, `child_content`, `detail_actions`, `detail`

### Context it reads

- `title`: the page title (also the browser tab, followed by the brand name).
- `subtitle`: one sentence under the title.
- `breadcrumbs`: a list of `(label, url)`; the current page comes last with an empty url.
- `nav`: sidebar sections, each `{"label": …, "items": [{"label", "url", "icon", "count", "current"}]}`.
- `user`: the top bar shows the user chip when signed in.
- `messages`: Django messages appear under the page head automatically.
- `parent`: the parent object (its title heads every tab).
- `parent_tabs`: `[{"label", "url", "count", "current"}]`, Overview first.
- `parent_stats`: optional `[{"label", "value"}]` shown above the tabs; `parent_update_url`.
- `list_url`: the list to return to from a detail or form page.
- `object`, `fields`, `update_url`, `delete_url`.

#### Example: Child template

```django
{% extends "orca/generic/child_detail.html" %}
```

### Server code

What your views, forms, URLs or settings provide for this element.

#### Parent mixin and views

```python
# videos/views.py
from django.shortcuts import get_object_or_404
from django.urls import reverse
from django.views.generic import DetailView, ListView

from orca.mixins import OrcaPageMixin

from .models import Album, Video


class AlbumTabs(OrcaPageMixin):
    """The parent (an album) and its tabs, for every page under /albums/<album_pk>/."""

    def get_parent(self):
        return get_object_or_404(Album, pk=self.kwargs["album_pk"])

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        album = ctx["parent"] = self.get_parent()
        here = self.request.path
        tabs = [("Overview", reverse("album-detail", args=[album.pk]), None),
                ("Videos", reverse("album-videos", args=[album.pk]), album.videos.count())]
        ctx["parent_tabs"] = [{"label": label, "url": url, "count": count, "current": here == url} for label, url, count in tabs]
        ctx["parent_stats"] = [{"label": "Videos", "value": album.videos.count(), "icon": "play"},
                               {"label": "Last change", "value": album.updated_at.strftime("%-d %b"), "icon": "history"}]
        ctx["parent_update_url"] = reverse("album-update", args=[album.pk])
        return ctx


class AlbumDetail(AlbumTabs, DetailView):
    model = Album
    pk_url_kwarg = "album_pk"
    template_name = "orca/generic/parent_detail.html"
    detail_fields = ["title", "owner", "created_at"]


class AlbumVideos(AlbumTabs, ListView):
    model = Video
    template_name = "orca/generic/child_list.html"
    paginate_by = 25
    list_columns = ["title", "status", "recorded_on"]
    detail_url_name, create_url_name = "video-detail", "album-video-create"

    def get_queryset(self):
        return super().get_queryset().filter(album_id=self.kwargs["album_pk"])
```

**Principles applied:** Jakob's law: work the way products people already know work; Practical UI L14: Reduce travel between related actions

**ORCA guide items covered:** Parent-child detail template

---

## Parent-child form template

`id: parent-child-form` · level: page templates · source: ORCA

Create or edit a child inside its parent's tab, in a panel with a back arrow and a heading that names the parent.

Built from: `parent-base`, `panel`, `checkbox`, `narrow-form`, `form-actions`

Composition: Create or edit a child inside its parent's tab, in a panel with a back arrow and a heading that names the parent. Parent-child form template is a page template composed of 5 components: Parent base template, Panel, Checkbox, Narrow form and Form actions. Select a component to open its own composition.

```mermaid
classDiagram
  direction LR
  class n0["Parent-child form template"] {
    <<page template>>
  }
  class n1["Parent base template"] {
    <<page template>>
  }
  class n2["Panel"] {
    <<simple component>>
  }
  class n3["Checkbox"] {
    <<primitive>>
  }
  class n4["Narrow form"] {
    <<simple component>>
  }
  class n5["Form actions"] {
    <<simple component>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
  n0 *-- "1" n3
  n0 *-- "1" n4
  n0 *-- "1" n5
```

### General description

A child form page creates or edits a record that belongs to a parent, with a heading that names the parent.

#### Use cases

- Adding a new item to a parent.
- Editing an item of a parent.
- Keeping context while entering data.

#### When not to use it

- Items that belong to no parent: use a normal form page.
- Tiny edits: edit in place.

#### Best practices

- Name the parent in the heading.
- Do not ask people to choose the parent again.
- Use one column of fields.
- Add Cancel back to the list.

### When to use

- Adding and editing child records.

### How to use

- Extend it: `{% extends "orca/generic/child_form.html" %}`, then fill only the blocks you need.
- Add `orca.mixins.OrcaPageMixin` to the view: it fills `title`, `model_name`, `model_name_plural`, `columns` (from `list_columns`), `fields` (from `detail_fields`), the URLs (from `*_url_name`), `cancel_url` and `breadcrumbs`.
- Set the parent on the new object in `form_valid` (do not show the parent as a field).

Extend: `{% extends "orca/generic/child_form.html" %}`

Blocks: `title`, `title_suffix`, `head`, `theme_bootstrap`, `extra_head`, `body_class`, `skip_link`, `body`, `modal`, `scripts`, `extra_scripts`, `top_bar`, `brand`, `top_nav`, `top_bar_end`, `sidebar`, `sidebar_nav`, `sidebar_extra`, `page_content`, `page_head`, `breadcrumbs`, `page_title`, `page_subtitle`, `page_actions`, `messages`, `content`, `footer`, `parent_summary`, `parent_tabs`, `detail_actions`, `child_content`, `form_fields`

### Context it reads

- `title`: the page title (also the browser tab, followed by the brand name).
- `subtitle`: one sentence under the title.
- `breadcrumbs`: a list of `(label, url)`; the current page comes last with an empty url.
- `nav`: sidebar sections, each `{"label": …, "items": [{"label", "url", "icon", "count", "current"}]}`.
- `user`: the top bar shows the user chip when signed in.
- `messages`: Django messages appear under the page head automatically.
- `parent`: the parent object (its title heads every tab).
- `parent_tabs`: `[{"label", "url", "count", "current"}]`, Overview first.
- `parent_stats`: optional `[{"label", "value"}]` shown above the tabs; `parent_update_url`.
- `list_url`: the list to return to from a detail or form page.
- `form`, `object`, `model_name`, `cancel_url`.

#### Example: Child template

```django
{% extends "orca/generic/child_form.html" %}
```

### Server code

What your views, forms, URLs or settings provide for this element.

#### Parent mixin and views

```python
# videos/views.py
from django.shortcuts import get_object_or_404
from django.urls import reverse
from django.views.generic import DetailView, ListView

from orca.mixins import OrcaPageMixin

from .models import Album, Video


class AlbumTabs(OrcaPageMixin):
    """The parent (an album) and its tabs, for every page under /albums/<album_pk>/."""

    def get_parent(self):
        return get_object_or_404(Album, pk=self.kwargs["album_pk"])

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        album = ctx["parent"] = self.get_parent()
        here = self.request.path
        tabs = [("Overview", reverse("album-detail", args=[album.pk]), None),
                ("Videos", reverse("album-videos", args=[album.pk]), album.videos.count())]
        ctx["parent_tabs"] = [{"label": label, "url": url, "count": count, "current": here == url} for label, url, count in tabs]
        ctx["parent_stats"] = [{"label": "Videos", "value": album.videos.count(), "icon": "play"},
                               {"label": "Last change", "value": album.updated_at.strftime("%-d %b"), "icon": "history"}]
        ctx["parent_update_url"] = reverse("album-update", args=[album.pk])
        return ctx


class AlbumDetail(AlbumTabs, DetailView):
    model = Album
    pk_url_kwarg = "album_pk"
    template_name = "orca/generic/parent_detail.html"
    detail_fields = ["title", "owner", "created_at"]


class AlbumVideos(AlbumTabs, ListView):
    model = Video
    template_name = "orca/generic/child_list.html"
    paginate_by = 25
    list_columns = ["title", "status", "recorded_on"]
    detail_url_name, create_url_name = "video-detail", "album-video-create"

    def get_queryset(self):
        return super().get_queryset().filter(album_id=self.kwargs["album_pk"])
```

**Principles applied:** Practical UI W04: Lead with the information people seek; Practical UI R01: Keep the main form flow in one column; Practical UI R02: Ask only for useful, necessary information

**ORCA guide items covered:** Parent-child form template

---

## Parent-child confirm template

`id: parent-child-confirm` · level: page templates · source: ORCA

Confirm removing a child from its parent, or explain what blocks it.

Built from: `parent-base`, `confirm-action-panel`, `delete-blocked-notice`, `narrow-form`

Composition: Confirm removing a child from its parent, or explain what blocks it. Parent-child confirm template is a page template composed of 4 components: Parent base template, Confirm action panel, Delete-blocked notice and Narrow form. Confirm action panel and Delete-blocked notice are optional (0..1); every other part is there exactly once (1). Select a component to open its own composition.

```mermaid
classDiagram
  direction LR
  class n0["Parent-child confirm template"] {
    <<page template>>
  }
  class n1["Parent base template"] {
    <<page template>>
  }
  class n2["Confirm action panel"] {
    <<simple component>>
  }
  class n3["Delete-blocked notice"] {
    <<simple component>>
  }
  class n4["Narrow form"] {
    <<simple component>>
  }
  n0 *-- "1" n1
  n0 *-- "0..1" n2
  n0 *-- "0..1" n3
  n0 *-- "1" n4
```

### General description

A child confirm page asks people to confirm removing a record from its parent, or explains why it cannot be removed.

#### Use cases

- Confirming removal of an item from a parent.
- Explaining what else will go with it.
- Explaining why removal is blocked.

#### When not to use it

- Actions that can be undone: offer undo instead.
- Deleting a whole parent: use a delete confirmation.

#### Best practices

- Name both the item and the parent.
- List the consequences.
- Name the button with the verb.
- Give a way to cancel.

### When to use

- Deleting a child record from inside its parent.

### How to use

- Extend it: `{% extends "orca/generic/child_confirm.html" %}`, then fill only the blocks you need.
- Add `orca.mixins.OrcaPageMixin` to the view: it fills `title`, `model_name`, `model_name_plural`, `columns` (from `list_columns`), `fields` (from `detail_fields`), the URLs (from `*_url_name`), `cancel_url` and `breadcrumbs`.
- Pass `deleted` to list what goes with it; `blocked_by` is filled by the mixin on a DeleteView.

Extend: `{% extends "orca/generic/child_confirm.html" %}`

Blocks: `title`, `title_suffix`, `head`, `theme_bootstrap`, `extra_head`, `body_class`, `skip_link`, `body`, `modal`, `scripts`, `extra_scripts`, `top_bar`, `brand`, `top_nav`, `top_bar_end`, `sidebar`, `sidebar_nav`, `sidebar_extra`, `page_content`, `page_head`, `breadcrumbs`, `page_title`, `page_subtitle`, `page_actions`, `messages`, `content`, `footer`, `parent_summary`, `parent_tabs`, `detail_actions`, `child_content`, `consequences`

### Context it reads

- `title`: the page title (also the browser tab, followed by the brand name).
- `subtitle`: one sentence under the title.
- `breadcrumbs`: a list of `(label, url)`; the current page comes last with an empty url.
- `nav`: sidebar sections, each `{"label": …, "items": [{"label", "url", "icon", "count", "current"}]}`.
- `user`: the top bar shows the user chip when signed in.
- `messages`: Django messages appear under the page head automatically.
- `parent`: the parent object (its title heads every tab).
- `parent_tabs`: `[{"label", "url", "count", "current"}]`, Overview first.
- `parent_stats`: optional `[{"label", "value"}]` shown above the tabs; `parent_update_url`.
- `list_url`: the list to return to from a detail or form page.
- `object`, `deleted`, `blocked_by`, `submit_label`, `cancel_url`.

#### Example: Child template

```django
{% extends "orca/generic/child_confirm.html" %}
```

### Server code

What your views, forms, URLs or settings provide for this element.

#### Parent mixin and views

```python
# videos/views.py
from django.shortcuts import get_object_or_404
from django.urls import reverse
from django.views.generic import DetailView, ListView

from orca.mixins import OrcaPageMixin

from .models import Album, Video


class AlbumTabs(OrcaPageMixin):
    """The parent (an album) and its tabs, for every page under /albums/<album_pk>/."""

    def get_parent(self):
        return get_object_or_404(Album, pk=self.kwargs["album_pk"])

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        album = ctx["parent"] = self.get_parent()
        here = self.request.path
        tabs = [("Overview", reverse("album-detail", args=[album.pk]), None),
                ("Videos", reverse("album-videos", args=[album.pk]), album.videos.count())]
        ctx["parent_tabs"] = [{"label": label, "url": url, "count": count, "current": here == url} for label, url, count in tabs]
        ctx["parent_stats"] = [{"label": "Videos", "value": album.videos.count(), "icon": "play"},
                               {"label": "Last change", "value": album.updated_at.strftime("%-d %b"), "icon": "history"}]
        ctx["parent_update_url"] = reverse("album-update", args=[album.pk])
        return ctx


class AlbumDetail(AlbumTabs, DetailView):
    model = Album
    pk_url_kwarg = "album_pk"
    template_name = "orca/generic/parent_detail.html"
    detail_fields = ["title", "owner", "created_at"]


class AlbumVideos(AlbumTabs, ListView):
    model = Video
    template_name = "orca/generic/child_list.html"
    paginate_by = 25
    list_columns = ["title", "status", "recorded_on"]
    detail_url_name, create_url_name = "video-detail", "album-video-create"

    def get_queryset(self):
        return super().get_queryset().filter(album_id=self.kwargs["album_pk"])
```

**Principles applied:** Practical UI B13: Scale friction to the consequence; Practical UI W04: Lead with the information people seek

**ORCA guide items covered:** Parent-child confirm template

---
