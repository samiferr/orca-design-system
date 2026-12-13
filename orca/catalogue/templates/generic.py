"""Level 4: generic CRUD and parent-child templates that work with Django's class-based views."""

from ..registry import add
from . import Template
from .layouts import APP_BLOCKS, APP_CONTEXT, C, extend

MIXIN = ("Add `orca.mixins.OrcaPageMixin` to the view: it fills `title`, `model_name`, `model_name_plural`, `columns` "
         "(from `list_columns`), `fields` (from `detail_fields`), the URLs (from `*_url_name`), `cancel_url` and `breadcrumbs`.")
URLS = "`list_url` (the records list, used by detail pages and as a form fallback), `cancel_url` (a form's preferred return URL), `create_url`, `detail_url_name`, `update_url_name`, `delete_url_name` (URL names taking the object's pk)."
PARENT_CONTEXT = APP_CONTEXT + [
    "`parent`: the parent object (its title heads every tab).",
    "`parent_tabs`: `[{\"label\", \"url\", \"count\", \"current\"}]`, Overview first.",
    "`parent_stats`: optional `[{\"label\", \"value\"}]` shown above the tabs; `parent_update_url`.",
    "`list_url`: the list to return to from a detail or form page.",
]
PARENT_BLOCKS = APP_BLOCKS + ["parent_summary", "parent_tabs", "detail_actions", "child_content"]


def generic(eid, name, template, summary, why, when, how, laws, uses, guide, blocks, context, avoid=(), classes=(), a11y=()):
    add(Template(eid, name, C, summary, why=why, when=list(when), avoid=list(avoid), how=[extend(template)] + list(how),
                 laws=list(laws), uses=list(uses), guide=list(guide), template=template, preview=eid, blocks=list(blocks),
                 context=list(context), classes=list(classes), a11y=list(a11y), source="ORCA"))


generic("generic-list", "Generic list template", "orca/generic/list.html",
        "A ListView page: title and Add button, optional filter panel, and a records panel with a count and search header, "
        "a table that becomes cards on phones, pagination footer and empty states.",
        "Most screens of a business application are lists; one template that is always right (sortable header, row actions, empty and no-match states, "
        "phone cards) removes repeated decisions and keeps every list familiar (Jakob's law, Tesler's law).",
        ["Any ListView: records people find, compare and open."],
        [MIXIN, "Set `template_name = \"orca/generic/list.html\"`, `list_columns` and `paginate_by`; filter the queryset on `request.GET[\"q\"]` for the search box.",
         "Pass a `filter_form` (a GET form) for the filter panel; override `list` to replace the rows, `list_actions` to change the buttons."],
        ["jakob", "tesler", "miller", "L14"], ["app-shell", "list-header", "data-table", "filter-drawer", "no-results", "form-field", "pagination", "vertical-stack"],
        ["Generic list template", "List page"], APP_BLOCKS + ["list_actions", "filter_panel", "list_header", "list"],
        APP_CONTEXT + ["`object_list`, `page_obj`, `paginator` (from ListView).", "`columns`: `[{\"label\", \"name\", \"numeric\"}]`.", URLS,
                       "`filter_form`, `empty_title`, `empty_text`."],
        classes=[".orca-list-layout"])

generic("generic-detail", "Generic detail template", "orca/generic/detail.html",
        "A DetailView page in a panel: title, a back arrow, Edit and Delete actions, and the record's fields as a key–value list.",
        "Details read top to bottom as label and value pairs (Practical UI L01); Edit and Delete in the same place on every record make them findable without searching (Jakob's law).",
        ["Any DetailView: one record with its properties."],
        [MIXIN, "Set `detail_fields`; add related lists or history in `detail_extra`, change the buttons in `detail_actions`."],
        ["L01", "jakob", "B08"], ["app-shell", "key-value-list", "vertical-stack", "paragraph", "tabular-number"],
        ["Generic detail template", "Detail page"], APP_BLOCKS + ["detail_actions", "detail", "detail_extra"],
        APP_CONTEXT + ["`object`, `fields`, `update_url`, `delete_url`.", URLS])

generic("profile-page", "User profile template", "orca/generic/profile.html",
        "A person's profile page: name and role as the title, avatar and contact details at the side, "
        "and tabs for their details and recent activity. Edit profile sits in the page actions.",
        "People look for a person's contact details first, so they stand apart from the longer details (Practical UI L01, Von Restorff effect); "
        "tabs keep details and activity on one page without a long scroll (Miller's law), and the same layout for every person makes profiles familiar (Jakob's law).",
        ["The signed-in user's own profile (My account).", "A colleague's or customer's page in a people directory."],
        ["Point a `DetailView` (or a `TemplateView` for the signed-in user) at the template and pass `profile`, `details` and `activity`.",
         "Add tabs with `extra_tabs` and `extra_panels`; replace the side panel with `profile_summary`, or a tab's content with `profile_details` or `profile_activity`."],
        ["L01", "jakob", "miller", "restorff"], ["app-shell", "key-value-list", "tab-bar", "timeline-item", "split-layout", "vertical-stack"],
        [],
        APP_BLOCKS + ["profile_actions", "profile_summary", "profile_tabs", "profile_details", "profile_activity", "extra_tabs", "extra_panels", "profile_extra"],
        APP_CONTEXT + ["`profile`: `{\"name\", \"role\", \"email\", \"avatar_url\"}` (any object with those attributes works, a user model included).",
                       "`contact`: `[{\"label\", \"value\"}]` shown under the avatar (phone, location, time zone).",
                       "`details`: `[{\"label\", \"value\"}]` for the Details tab; an empty value shows *Not set*.",
                       "`activity`: `[{\"text\", \"when\", \"datetime\", \"detail\"}]`, newest first.", "`update_url`: shows Edit profile."],
        avoid=["Settings with many options: use the settings panel and a form page instead of growing the profile."])

generic("generic-form", "Generic form template", "orca/generic/form.html",
        "A CreateView or UpdateView page in a panel: one column of ORCA fields with an error summary, Save, Cancel and a back arrow.",
        "One column is the fastest form to fill (Practical UI R01); the error summary and inline errors from `orca_form_errors` and `orca_field` "
        "make every form recover the same way (W15).",
        ["Any CreateView or UpdateView; any page whose main job is one form."],
        [MIXIN, "Help text on the model or form field shows under the label. Use `form_fields` to group fields in sections."],
        ["R01", "W15", "R09"], ["app-shell", "panel", "narrow-form", "checkbox", "form-actions"],
        ["Generic form template", "Form page"], APP_BLOCKS + ["form_fields", "form_actions"],
        APP_CONTEXT + ["`form`, `object` (when editing), `submit_label`.", URLS])

generic("generic-confirm-delete", "Generic confirm (delete) template", "orca/generic/confirm_delete.html",
        "A DeleteView confirmation: what will be deleted, what is kept, a danger button and Cancel; "
        "or, if other records still use it, why it cannot be deleted yet.",
        "Deleting is the most costly mistake, so friction scales with it (Practical UI B13): consequences in words, the danger button named after the action. "
        "When related records protect it, saying which ones turns a dead end into a task (W15).",
        ["Any DeleteView; any page confirming a destructive action."],
        [MIXIN + " On a DeleteView it also fills `blocked_by` from protected and restricted foreign keys.",
         "Pass `deleted` (a list) and `kept` (a sentence); `confirm_text` adds a required 'I understand' checkbox for severe deletes."],
        ["B13", "W15", "B10"], ["app-shell", "confirm-action-panel", "delete-blocked-notice", "narrow-form"],
        ["Generic confirm (delete) template", "Confirm page"], APP_BLOCKS + ["consequences", "blocked_actions"],
        APP_CONTEXT + ["`object`, `deleted`, `kept`, `confirm_text`, `blocked_by`, `submit_label`, `cancel_url`."])

generic("generic-confirm-action", "Generic confirm-action template", "orca/generic/confirm_action.html",
        "A confirmation page for a consequential action other than delete: archive, send, disable, run.",
        "A separate page with the consequences listed gives people a moment to check (Practical UI B13) without the alarm of a danger colour when nothing is lost.",
        ["Actions with wide effects that need a second look: send to everyone, disable a site, start a long run."],
        ["Pass `title` (a question), `text`, `items` and `submit_label` (the verb); set `danger=True` only when something is lost.",
         "Add a `form` for an optional reason or choice."],
        ["B13", "B10", "W04"], ["app-shell", "confirm-action-panel", "narrow-form"],
        ["Generic confirm-action template"], APP_BLOCKS + ["consequences"],
        APP_CONTEXT + ["`title`, `text`, `items`, `form`, `danger`, `submit_label`, `cancel_url`."])

generic("parent-base", "Parent base template", "orca/generic/parent_base.html",
        "The frame shared by a parent record's pages: title and actions, optional summary stats, and tabs for the overview and each child list.",
        "Keeping the parent's header and tabs fixed while the tab content changes tells people where they are and what else the record holds (Practical UI L05, Jakob's law).",
        ["Records that own other records: a site and its videos, a project and its tasks."],
        ["Extend it for each tab and fill `child_content`; mark the current tab in `parent_tabs`.",
         "Each tab has its own URL and view, so it can be linked, bookmarked and refreshed."],
        ["L05", "jakob", "miller"], ["app-shell", "parent-child-tabs"],
        ["Parent base template"], PARENT_BLOCKS, PARENT_CONTEXT, classes=[".orca-parent__panel"])

generic("parent-detail", "Parent detail template", "orca/generic/parent_detail.html",
        "The parent's Overview tab in a panel: a back arrow, parent heading, tabs, and its fields as a key–value list.",
        "The overview answers 'what is this record' before any child list (Practical UI W04), so the first tab is always the parent itself.",
        ["The first tab of a parent record."],
        ["Pass `fields` (or use OrcaPageMixin's `detail_fields`); add panels in `overview_extra`."],
        ["W04", "L01"], ["parent-base", "key-value-list", "vertical-stack", "tabular-number"],
        ["Parent detail template (tabbed)", "Parent detail page (overview + child tabs)"], PARENT_BLOCKS + ["overview", "overview_extra"],
        PARENT_CONTEXT + ["`fields`."])

generic("parent-child-list", "Parent-child list template", "orca/generic/child_list.html",
        "A child list inside a parent tab: a panel with a header containing the count and 'Add … to parent', the table, pagination footer and an empty state naming the parent.",
        "Naming the parent in the add button and the empty state ('No videos for North building') removes any doubt about where a new record goes (Practical UI W04, B10).",
        ["Each child tab of a parent record. The four parent-child templates (list, detail, form, confirm) make up its pages."],
        [MIXIN, "Filter the queryset by the parent from the URL; pass `parent` and `parent_tabs` with this tab current."],
        ["W04", "B10", "jakob"], ["parent-base", "child-list-tab", "pagination", "vertical-stack", "data-table"],
        ["Parent-child list template", "Parent-child pages (list, detail, form, confirm)"], PARENT_BLOCKS + ["list_header", "list_actions", "list"],
        PARENT_CONTEXT + ["`object_list`, `page_obj`, `columns`.", URLS])

generic("parent-child-detail", "Parent-child detail template", "orca/generic/child_detail.html",
        "One child record inside its parent's tab: a panel with a back arrow, the record title, Edit and Delete, and its fields.",
        "The back link and the parent's header keep the path home visible (Jakob's law); the child's own actions sit next to its title (Practical UI L14).",
        ["Opening a child record without leaving its parent."],
        [MIXIN, "Pass `list_url` for the back link; `detail` overrides the field list."],
        ["jakob", "L14"], ["parent-base", "panel", "key-value-list", "tabular-number"],
        ["Parent-child detail template"], PARENT_BLOCKS + ["detail_actions", "detail"], PARENT_CONTEXT + ["`object`, `fields`, `update_url`, `delete_url`."])

generic("parent-child-form", "Parent-child form template", "orca/generic/child_form.html",
        "Create or edit a child inside its parent's tab, in a panel with a back arrow and a heading that names the parent.",
        "A form that says 'Add video to North building' cannot be misread (Practical UI W04), and the parent's tabs stay one click away.",
        ["Adding and editing child records."],
        [MIXIN, "Set the parent on the new object in `form_valid` (do not show the parent as a field)."],
        ["W04", "R01", "R02"], ["parent-base", "panel", "checkbox", "narrow-form", "form-actions"],
        ["Parent-child form template"], PARENT_BLOCKS + ["form_fields"], PARENT_CONTEXT + ["`form`, `object`, `model_name`, `cancel_url`."])

generic("parent-child-confirm", "Parent-child confirm template", "orca/generic/child_confirm.html",
        "Confirm removing a child from its parent, or explain what blocks it.",
        "The question names both records ('Remove Gate 1 from Warehouse?') so the consequence is clear (Practical UI B13, W04).",
        ["Deleting a child record from inside its parent."],
        [MIXIN, "Pass `deleted` to list what goes with it; `blocked_by` is filled by the mixin on a DeleteView."],
        ["B13", "W04"], ["parent-base", "confirm-action-panel", "delete-blocked-notice", "narrow-form"],
        ["Parent-child confirm template"], PARENT_BLOCKS + ["consequences"], PARENT_CONTEXT + ["`object`, `deleted`, `blocked_by`, `submit_label`, `cancel_url`."])
