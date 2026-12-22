# Forms

Fields with their labels, help and errors, groups of choices, form sections, the sign-in card and form actions. They post as plain HTML forms; {% orca_field %} writes them from a Django form.

## Form field

`id: form-field` · level: simple components · source: ORCA

One control with its label, requirement marker, help and error, linked together. For text inputs and selects.

Built from: `label`, `required-marker`, `help-text`, `error-text`, `text-input`, `select`, `textarea`, `icon`

Composition: One control with its label, requirement marker, help and error, linked together. For text inputs and selects. Form field is a simple component composed of 8 primitives: Label, Required marker, Help text, Error text, Text input, Select (native), Textarea and Icon. Required marker, Help text, Error text and 4 more are optional (0..1); every other part is there exactly once (1). It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Form field"] {
    <<simple component>>
  }
  class n1["Label"] {
    <<primitive>>
  }
  class n2["Required marker"] {
    <<primitive>>
  }
  class n3["Help text"] {
    <<primitive>>
  }
  class n4["Error text"] {
    <<primitive>>
  }
  class n5["Text input"] {
    <<primitive>>
  }
  class n6["Select (native)"] {
    <<primitive>>
  }
  class n7["Textarea"] {
    <<primitive>>
  }
  class n8["Icon"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "0..1" n2
  n0 *-- "0..1" n3
  n0 *-- "0..1" n4
  n0 *-- "0..1" n5
  n0 *-- "0..1" n6
  n0 *-- "0..1" n7
  n0 *-- "0..1" n8
```

### General description

A form field pairs one input with its label, hint and error message. It is the basic unit people fill in to give information.

#### Use cases

- Collecting a name, email address or number in a sign-up or settings form.
- Picking one option from a dropdown inside a form.
- Entering longer text, such as a message or description.

#### When not to use it

- For a single yes or no choice, use a checkbox or switch instead.
- For a short list of options, use radio buttons so all choices stay visible.

#### Best practices

- Put a visible label above every input; never rely on placeholder text alone.
- Show the hint before the input and the error next to it.
- Say what is wrong and how to fix it in error messages.
- Mark optional fields rather than required ones when most fields are required.
- Use the right input type so phones show a suitable keyboard.

### When to use

- Any single-value field: text, number, email, date, select, textarea.

### When not to use

- One on/off option: use the toggle field.
- Choices from a short list: use a choice group.

### How to use

- Django forms: `{% orca_field form.name %}`. Options: `width="w8"` (input width), `label="…"`, `help_text="…"`, `hide_label=True` (search only).
- Manual markup: `<div class="orca-field">` with `orca-label`, `orca-help` (id), `orca-error` (id) and the control with `aria-describedby="error-id help-id"` and `aria-invalid` when invalid.
- `required=False` adds “(optional)” automatically; required fields show a red `*`.
- Stack fields in `.orca-fields` (24px apart) so each label sits nearer its own control than the field above.
- Django date, time and date-time widgets render as native pickers with ISO values.

### Accessibility

- List the error id first in `aria-describedby` so it is read before the hint.

#### Example: Text and select fields

```django
<div class="orca-fields" style="max-width: 24rem">
  <div class="orca-field">
    <label class="orca-label" for="ff-name">Video name <span class="orca-required" aria-hidden="true">*</span></label>
    <div class="orca-help" id="ff-name-help">Shown on dashboards and in alert emails.</div>
    <input class="orca-input" id="ff-name" name="name" value="Entrance A" required aria-describedby="ff-name-help">
  </div>
  <div class="orca-field">
    <label class="orca-label" for="ff-notes">Notes <span class="orca-optional">(optional)</span></label>
    <textarea class="orca-textarea" id="ff-notes" name="notes" rows="3"></textarea>
  </div>
  <div class="orca-field">
    <label class="orca-label" for="ff-site">Site <span class="orca-optional">(optional)</span></label>
    <select class="orca-select" id="ff-site" name="site">
      <option value="">No site</option>
      <option>North building</option>
      <option>Warehouse</option>
    </select>
  </div>
</div>
```

#### Example: Invalid field

```django
<div class="orca-field" style="max-width: 24rem">
  <label class="orca-label" for="ff-port">Port</label>
  <div class="orca-help" id="ff-port-help">Usually 554 for HTTPS.</div>
  <p class="orca-error" id="ff-port-error">
    {% icon "error" %}
    <span>Enter a port between 1 and 65535.</span>
  </p>
  <input class="orca-input orca-input--w8" id="ff-port" name="port" value="70000" inputmode="numeric" aria-invalid="true" aria-describedby="ff-port-error ff-port-help">
</div>
```

#### Example: With Django

```django
<pre class="orca-code" style="display: block; white-space: pre-wrap">{% templatetag openblock %} orca_field form.name {% templatetag closeblock %}
{% templatetag openblock %} orca_field form.port width="w8" {% templatetag closeblock %}</pre>
```

### Server code

What your views, forms, URLs or settings provide for this element.

#### Form and view

```python
# videos/forms.py
from django import forms

from .models import Video


class VideoForm(forms.ModelForm):
    class Meta:
        model = Video
        fields = ["title", "album", "published", "recorded_on"]
        help_texts = {"title": "Shown under the player and in search."}


# videos/views.py
from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from .forms import VideoForm
from .models import Video


def edit_video(request, pk):
    video = get_object_or_404(Video, pk=pk)
    form = VideoForm(request.POST or None, instance=video)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, f"Video “{video}” saved.")
        return redirect("video-detail", pk=video.pk)
    # Template: {% orca_form_errors form %} then {% orca_field form.title %} for each field.
    return render(request, "videos/edit.html", {"form": form, "video": video})
```

**Classes:** `.orca-field`, `.orca-fields`

**Tokens:** `--orca-space-2`, `--orca-space-4`, `--orca-space-16`, `--orca-space-24`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.; `{% orca_field %}` — Renders bound Django fields with labels, help text, errors, ARIA wiring, and ORCA control classes.

**Principles applied:** Practical UI R08: Put essential help before the input; Practical UI R09: Persistent labels, not placeholders; Practical UI R10: Keep labels close to their inputs; Practical UI R20: Submit-time validation with an error summary; Tesler's law: move unavoidable complexity from the user to the system; Postel's law: accept varied input, output reliable and accessible UI

**Related:** `toggle-field`, `choice-group`, `form-actions`

**ORCA guide items covered:** Form field (text); Form field (select)

---

## Toggle field

`id: toggle-field` · level: simple components · source: ORCA

One checkbox or switch with its label, description and error.

Built from: `checkbox`, `switch`, `help-text`, `error-text`

Composition: One checkbox or switch with its label, description and error. Toggle field is a simple component composed of 4 primitives: Checkbox, Switch, Help text and Error text. Checkbox, Switch, Help text and Error text are optional (0..1). It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Toggle field"] {
    <<simple component>>
  }
  class n1["Checkbox"] {
    <<primitive>>
  }
  class n2["Switch"] {
    <<primitive>>
  }
  class n3["Help text"] {
    <<primitive>>
  }
  class n4["Error text"] {
    <<primitive>>
  }
  n0 *-- "0..1" n1
  n0 *-- "0..1" n2
  n0 *-- "0..1" n3
  n0 *-- "0..1" n4
```

### General description

A single checkbox or switch with its label and description. It lets people turn one option on or off.

#### Use cases

- Agreeing to terms or opting in to emails.
- Turning a feature on or off in settings.
- Marking one yes or no answer inside a longer form.

#### When not to use it

- For picking one answer from several, use radio buttons instead.
- For a choice that needs a Save button, use a checkbox rather than an instant switch.

#### Best practices

- Word the label as the result of turning it on, in positive terms.
- Use a switch only when the change takes effect immediately.
- Make the whole label clickable, not just the small box.
- Keep descriptions short and place them under the label.
- Show an error next to the control if a required box is left unticked.

### When to use

- Checkbox: an option saved with the form ('Email me a daily report').
- Switch: a setting that applies at once ('Video enabled').

### When not to use

- Negative labels ('Do not send emails').
- A switch inside a form that has a Save button.

### How to use

- Django: `{% orca_field form.daily_report %}` (checkbox) or `{% orca_field form.enabled switch=True %}`.
- Markup: `.orca-field` containing an `orca-check` (description in `.orca-check__desc`) or an `orca-switch` followed by `.orca-help`.
- Errors go above the control (for example a required agreement).

#### Example: Checkbox and switch

```django
<div class="orca-fields">
  <div class="orca-field">
    <label class="orca-check">
      <input type="checkbox" name="daily" checked>
      <span class="orca-check__box"></span>
      <span class="orca-check__text">Email me a daily report<span class="orca-check__desc">Sent at 07:00 with yesterday's counts.</span></span>
    </label>
  </div>
  <div class="orca-field">
    <label class="orca-switch">
      <input type="checkbox" role="switch" checked aria-describedby="tf-help">
      <span class="orca-switch__track"></span>
      <span>Video enabled</span>
    </label>
    <div class="orca-help" id="tf-help">Turning it off stops counting immediately.</div>
  </div>
  <div class="orca-field">
    <label class="orca-check">
      <input type="checkbox" name="terms" aria-invalid="true" aria-describedby="tf-err">
      <span class="orca-check__box"></span>
      <span class="orca-check__text">I accept the terms of use</span>
    </label>
    <p class="orca-error" id="tf-err">Accept the terms of use to continue.</p>
  </div>
</div>
```

### Server code

What your views, forms, URLs or settings provide for this element.

#### Form

```python
# videos/forms.py
from django import forms


class NotificationForm(forms.Form):
    # A checkbox saved with the form: {% orca_field form.weekly_report %}
    weekly_report = forms.BooleanField(label="Send me the weekly report", required=False,
                                       help_text="Every Monday at 07:00.")
    # A setting applied at once: {% orca_field form.autoplay switch=True %} in a form with data-orca-autosubmit,
    # whose view saves it and redirects back.
    autoplay = forms.BooleanField(label="Play videos automatically", required=False)
```

**Classes:** `.orca-field`

**Tokens:** `--orca-space-2`, `--orca-space-4`, `--orca-space-16`

**APIs:** `{% orca_field %}` — Renders bound Django fields with labels, help text, errors, ARIA wiring, and ORCA control classes.

**Principles applied:** Practical UI R14: Checkbox or switch according to timing; Practical UI R15: Phrase binary labels positively; Fitts's law: big, close, well-spaced targets are faster and safer

**Related:** `form-field`

**ORCA guide items covered:** Form field (checkbox); Form field (switch)

---

## Choice group

`id: choice-group` · level: simple components · source: ORCA

Radios (one answer) or checkboxes (several answers) in a fieldset with a legend, hint and error.

Built from: `radio`, `checkbox`, `label`, `help-text`

Composition: Radios (one answer) or checkboxes (several answers) in a fieldset with a legend, hint and error. Choice group is a simple component composed of 4 primitives: Radio, Checkbox, Label and Help text. Help text is optional (0..1); Radio and Checkbox can appear any number of times, or not at all (0..*); every other part is there exactly once (1). It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Choice group"] {
    <<simple component>>
  }
  class n1["Radio"] {
    <<primitive>>
  }
  class n2["Checkbox"] {
    <<primitive>>
  }
  class n3["Label"] {
    <<primitive>>
  }
  class n4["Help text"] {
    <<primitive>>
  }
  n0 *-- "0..*" n1
  n0 *-- "0..*" n2
  n0 *-- "1" n3
  n0 *-- "0..1" n4
```

### General description

A set of radio buttons or checkboxes under one question. Radios allow one answer; checkboxes allow several.

#### Use cases

- Choosing a plan, delivery method or frequency from a few options.
- Selecting several interests or notification channels.
- Answering a survey question with a short list of answers.

#### When not to use it

- For a long list of options, use a dropdown or searchable picker instead.
- For one on or off setting, use a single checkbox or switch.

#### Best practices

- Wrap the options in a fieldset with a legend that states the question.
- Keep the list short, usually 2 to 7 options for radios.
- Order options in a logical way, not at random.
- Pre-select a safe default only when most people would choose it.
- Show an error message for the whole group, not each option.

### When to use

- Radios: 2 to about 7 mutually exclusive answers.
- Checkboxes: any number of answers from a short list.

### When not to use

- More than about 10 options: use a select, multi-picker or combobox.

### How to use

- Django: `{% orca_field form.interval %}` for RadioSelect and CheckboxSelectMultiple widgets; `horizontal=True` for 2–3 short options.
- Markup: `<fieldset class="orca-choice-group">`, `<legend class="orca-label">`, then `.orca-choice-group__items` with radios or checkboxes.
- Order options logically (frequency, size, time); mark one as recommended in its label only if it truly is.

### Accessibility

- Put `aria-describedby` and `aria-invalid` on the fieldset.

#### Example: Radio group and checkbox group

```django
<div class="orca-fields">
  <fieldset class="orca-choice-group">
    <legend class="orca-label">Snapshot interval</legend>
    <div class="orca-choice-group__items">
      <label class="orca-radio"><input type="radio" name="cg-i" value="1"><span class="orca-radio__dot"></span>Every minute</label>
      <label class="orca-radio"><input type="radio" name="cg-i" value="5" checked><span class="orca-radio__dot"></span>Every 5 minutes (recommended)</label>
      <label class="orca-radio"><input type="radio" name="cg-i" value="15"><span class="orca-radio__dot"></span>Every 15 minutes</label>
    </div>
  </fieldset>
  <fieldset class="orca-choice-group orca-choice-group--horizontal" aria-describedby="cg-help">
    <legend class="orca-label">Send alerts by</legend>
    <div class="orca-help" id="cg-help">Choose at least one.</div>
    <div class="orca-choice-group__items">
      <label class="orca-check"><input type="checkbox" name="cg-c" checked><span class="orca-check__box"></span>Email</label>
      <label class="orca-check"><input type="checkbox" name="cg-c"><span class="orca-check__box"></span>Text message</label>
    </div>
  </fieldset>
</div>
```

### Server code

What your views, forms, URLs or settings provide for this element.

#### Form

```python
# videos/forms.py
from django import forms


class ExportForm(forms.Form):
    # One answer: radios. {% orca_field form.format %} renders the fieldset, legend and options.
    format = forms.ChoiceField(choices=[("mp4", "MP4"), ("webm", "WebM"), ("gif", "Animated GIF")],
                               widget=forms.RadioSelect, initial="mp4")
    # Several answers: checkboxes.
    include = forms.MultipleChoiceField(choices=[("captions", "Captions"), ("chapters", "Chapters")],
                                        widget=forms.CheckboxSelectMultiple, required=False)
```

**Classes:** `.orca-choice-group`, `.orca-choice-group__items`, `.orca-choice-group--horizontal`

**Tokens:** `--orca-space-8`, `--orca-negative`, `--orca-space-24`

**APIs:** `{% orca_field %}` — Renders bound Django fields with labels, help text, errors, ARIA wiring, and ORCA control classes.

**Principles applied:** Practical UI R11: Visible choices for small sets; Practical UI R01: Keep the main form flow in one column; Hick's law: fewer, clearer choices mean faster decisions; Postel's law: accept varied input, output reliable and accessible UI

**ORCA guide items covered:** Form field (radio group); Form field (checkbox group)

---

## Search field

`id: search-field` · level: simple components · source: ORCA

A labelled search input with magnifier, clear button and a live result count.

Built from: `search-input`, `icon`, `text-input`

Composition: A labelled search input with magnifier, clear button and a live result count. Search field is a simple component composed of 3 primitives: Search input, Icon and Text input. Icon comes one or more times (1..*); every other part is there exactly once (1). It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Search field"] {
    <<simple component>>
  }
  class n1["Search input"] {
    <<primitive>>
  }
  class n2["Icon"] {
    <<primitive>>
  }
  class n3["Text input"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1..*" n2
  n0 *-- "1" n3
```

### General description

A text box for typing a few words to narrow down what is already on the page, with a clear button and a result count.

#### Use cases

- Filtering a table, list or menu as the person types.
- Finding one item in a long settings or help list.
- Narrowing results on a page without reloading it.

#### When not to use it

- For searching a whole site or large collection, use a full search form with a button.
- For a short list of 5 or fewer items, no search is needed.

#### Best practices

- Label the field clearly, even when the label is visually hidden.
- Show the number of results and update it as people type.
- Provide a clear button to reset the filter in one click.
- Wait a moment after typing stops before filtering heavy lists.
- Show a helpful message when nothing matches.

### When to use

- Filtering a list, table or menu already on the page.

### When not to use

- Searching the whole application: use the search bar.

### How to use

- `.orca-search-field` > `.orca-search` (icon, `input type=search`, clear button with `data-orca-clear`) + `<p class="orca-search-field__count" role="status">`.
- Filter as people type after a short pause (≈300 ms), or on submit for server searches.
- For a static list, add `data-orca-filter-list="list-id"` and `data-orca-status="count-id"` to the input.

#### Example: Filtering a list

```django
<div class="orca-search-field" style="max-width: 20rem">
  <div class="orca-search">
    {% icon "search" %}
    <input class="orca-input" type="search" placeholder=" " aria-label="Filter videos" data-orca-filter-list="sf-list" data-orca-status="sf-count">
    <button class="orca-search__clear" type="button" aria-label="Clear filter" data-orca-clear>
      {% icon "close" %}
    </button>
  </div>
  <p class="orca-search-field__count" id="sf-count" role="status">4 shown</p>
</div>
<ul id="sf-list" class="orca-list" style="max-width: 20rem">
  <li>
    <span class="orca-list-item">Entrance A</span>
  </li>
  <li>
    <span class="orca-list-item">Entrance B</span>
  </li>
  <li>
    <span class="orca-list-item">Loading dock</span>
  </li>
  <li>
    <span class="orca-list-item">Car park</span>
  </li>
</ul>
```

**Classes:** `.orca-search-field`, `.orca-search-field__count`

**Tokens:** `--orca-space-4`, `--orca-type-detail`, `--orca-text-muted`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Doherty threshold: respond within 400 ms; show progress for anything slower; Jakob's law: work the way products people already know work; Postel's law: accept varied input, output reliable and accessible UI

**Related:** `search-bar`

**ORCA guide items covered:** Search field (icon + input + clear)

---

## Search bar

`id: search-bar` · level: simple components · source: ORCA

A search form: optional scope select, search field and a Search button.

Built from: `search-input`, `select`, `button`, `icon`, `text-input`

Composition: A search form: optional scope select, search field and a Search button. Search bar is a simple component composed of 5 primitives: Search input, Select (native), Button, Icon and Text input. Icon comes one or more times (1..*); every other part is there exactly once (1). It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Search bar"] {
    <<simple component>>
  }
  class n1["Search input"] {
    <<primitive>>
  }
  class n2["Select (native)"] {
    <<primitive>>
  }
  class n3["Button"] {
    <<primitive>>
  }
  class n4["Icon"] {
    <<primitive>>
  }
  class n5["Text input"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
  n0 *-- "1" n3
  n0 *-- "1..*" n4
  n0 *-- "1" n5
```

### General description

A search form with a text box and a button, sometimes with a menu to limit the search area. People submit it to see results.

#### Use cases

- Searching a whole website, shop or knowledge base.
- Finding records in a large database or archive.
- Searching within one category chosen from a menu.

#### When not to use it

- To narrow a list already on screen, use an instant filter field instead.
- For a few items, browsing or a menu is quicker than searching.

#### Best practices

- Place it where people expect it, usually the top of the page.
- Support the Enter key as well as the button.
- Keep the typed query visible on the results page.
- Put the query in the web address so results can be shared.
- Offer help when there are no results, such as spelling tips.

### When to use

- Searching the application or a large collection on the server.

### How to use

- `<form class="orca-search-bar" role="search" method="get">` with an optional `.orca-select` scope, an `.orca-search` and `<button class="orca-button" type="submit">Search</button>`.
- Keep the query in the field after submit and in the URL (`?q=`) so results can be shared.

#### Example: Search bar

```django
<form class="orca-search-bar" role="search" method="get" style="max-width: 40rem" onsubmit="return false">
  <select class="orca-select" name="scope" aria-label="Search in">
    <option>All</option>
    <option>Videos</option>
    <option>Events</option>
  </select>
  <div class="orca-search">
    {% icon "search" %}
    <input class="orca-input" type="search" name="q" placeholder="Search" aria-label="Search" value="entrance">
    <button class="orca-search__clear" type="button" aria-label="Clear search" data-orca-clear>
      {% icon "close" %}
    </button>
  </div>
  <button class="orca-button" type="submit">Search</button>
</form>
```

**Classes:** `.orca-search-bar`

**Tokens:** `--orca-space-8`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Postel's law: accept varied input, output reliable and accessible UI; Hick's law: fewer, clearer choices mean faster decisions; Jakob's law: work the way products people already know work

**ORCA guide items covered:** Search form; Search bar

---

## Table toolbar

`id: table-toolbar` · level: simple components · source: ORCA

The row above a table: search, filters and view options on the left, actions on the right, and a bulk-action bar when rows are selected.

Built from: `search-input`, `button`, `count-badge`, `icon`, `text-input`

Composition: The row above a table: search, filters and view options on the left, actions on the right, and a bulk-action bar when rows are selected. Table toolbar is a simple component composed of 5 primitives: Search input, Button, Count badge, Icon and Text input. Search input, Count badge and Text input are optional (0..1); Button comes one or more times (1..*); Icon can appear any number of times, or not at all (0..*). It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Table toolbar"] {
    <<simple component>>
  }
  class n1["Search input"] {
    <<primitive>>
  }
  class n2["Button"] {
    <<primitive>>
  }
  class n3["Count badge"] {
    <<primitive>>
  }
  class n4["Icon"] {
    <<primitive>>
  }
  class n5["Text input"] {
    <<primitive>>
  }
  n0 *-- "0..1" n1
  n0 *-- "1..*" n2
  n0 *-- "0..1" n3
  n0 *-- "0..*" n4
  n0 *-- "0..1" n5
```

### General description

A row of controls above a table or list that holds search, filters, view options and actions, plus bulk actions for selected rows.

#### Use cases

- Searching and filtering a large data table.
- Applying one action to many selected rows at once.
- Exporting or adding records from a list page.

#### When not to use it

- For short lists with no actions, a toolbar adds clutter; leave it out.
- For actions on a single row, use a row menu instead.

#### Best practices

- Group controls by purpose: finding on the left, acting on the right.
- Show the number of selected rows next to the bulk actions.
- Hide actions that do not apply to the current selection.
- Keep the toolbar in one row on wide screens and wrap it cleanly on small ones.
- Give the toolbar a label so screen readers can announce it.

### When to use

- Above tables and card lists that span more than one page.

### How to use

- `<div class="orca-toolbar" role="toolbar" aria-label="Videos">`: search field, filter button, `.orca-toolbar__spacer`, then actions.
- When rows are selected, show `.orca-toolbar__selection` with the count and the bulk actions; hide the normal actions.
- Use dense controls (`--dense`) on desktop; they grow to 44px on touch.

#### Example: Toolbar and selection bar

```django
<div class="orca-stack" style="gap: var(--orca-space-8)">
  <div class="orca-toolbar" role="toolbar" aria-label="Videos">
    <div class="orca-search">
      {% icon "search" %}
      <input class="orca-input orca-input--dense" type="search" placeholder="Filter videos" aria-label="Filter videos">
    </div>
    <button class="orca-button orca-button--dense" type="button" aria-expanded="false">
      {% icon "filter" %}
      Filters
      <span class="orca-count orca-count--accent">2</span>
    </button>
    <span class="orca-toolbar__spacer"></span>
    <button class="orca-button orca-button--dense" type="button">
      {% icon "upload" %}
      Export
    </button>
    <a class="orca-button orca-button--primary orca-button--dense" href="#">
      {% icon "plus" %}
      Add video
    </a>
  </div>
  <div class="orca-toolbar__selection" role="region" aria-label="Selection">
    <strong>3 selected</strong>
    <button class="orca-button orca-button--dense" type="button">Disable</button>
    <button class="orca-button orca-button--dense" type="button">Move to site</button>
    <button class="orca-button orca-button--link" type="button">Clear selection</button>
  </div>
</div>
```

#### Example: Selection bar only

```django
<div class="orca-toolbar__selection" role="region" aria-label="Selection">
  <strong>1 selected</strong>
  <button class="orca-button orca-button--dense" type="button">Disable</button>
  <button class="orca-button orca-button--link" type="button">Clear selection</button>
</div>
```

**Classes:** `.orca-toolbar`, `.orca-toolbar__spacer`, `.orca-toolbar__selection`

**Tokens:** `--orca-space-8`, `--orca-control-md`, `--orca-space-4`, `--orca-info-bg`, `--orca-weight-strong`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Practical UI L14: Reduce travel between related actions; Miller's law: chunk information so working memory is not overloaded; Hick's law: fewer, clearer choices mean faster decisions

**Related:** `filter-button`

**ORCA guide items covered:** Table toolbar

---

## Input group

`id: input-group` · level: simple components · source: ORCA

An input joined to addons (unit, prefix) or a button that acts on it.

Built from: `input-addon`, `text-input`, `button`

Composition: An input joined to addons (unit, prefix) or a button that acts on it. Input group is a simple component composed of 3 primitives: Input addon (prefix, suffix), Text input and Button. Button is optional (0..1); every other part is there exactly once (1). It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Input group"] {
    <<simple component>>
  }
  class n1["Input addon (prefix, suffix)"] {
    <<primitive>>
  }
  class n2["Text input"] {
    <<primitive>>
  }
  class n3["Button"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
  n0 *-- "0..1" n3
```

### General description

A text input joined to a fixed piece of text or a button, such as a unit, a currency sign or an action like Copy.

#### Use cases

- Entering an amount next to a currency or a unit like days or kg.
- Typing a web address with a fixed prefix.
- Adding a Copy or Test button right beside a value.

#### When not to use it

- For several unrelated actions, use separate buttons outside the field.
- For plain values with no unit, a normal input is enough.

#### Best practices

- Show the unit or prefix beside the value so people do not guess.
- Keep the attached text short.
- Link the addon to the input so screen readers read both.
- Use a button only for an action that directly relates to the input.
- Make sure the group stays readable on narrow screens.

### When to use

- Values with a fixed unit or prefix; a field with one related action (Test, Copy, Generate).

### How to use

- `.orca-input-group` containing `.orca-addon` spans, the input, and optionally a `.orca-button` at the end.
- Reference the unit addon from the input with `aria-describedby`.

#### Example: Unit and action

```django
<div class="orca-fields" style="max-width: 28rem">
  <div class="orca-field">
    <label class="orca-label" for="ig-a">Retention</label>
    <div class="orca-input-group" style="max-width: 12rem">
      <input class="orca-input" id="ig-a" type="number" value="30" aria-describedby="ig-a-u">
      <span class="orca-addon" id="ig-a-u">days</span>
    </div>
  </div>
  <div class="orca-field">
    <label class="orca-label" for="ig-b">Video address</label>
    <div class="orca-input-group">
      <span class="orca-addon">https://</span>
      <input class="orca-input" id="ig-b" value="media.example.com/v/4821">
      <button class="orca-button" type="button">Test</button>
    </div>
  </div>
</div>
```

**Classes:** `.orca-input-group`, `.orca-addon`

**Tokens:** `--orca-border-width`, `--orca-control-md`, `--orca-space-4`, `--orca-space-12`, `--orca-bg-alt`, `--orca-text-muted`, `--orca-type-body`, `--orca-control-lg`

**Principles applied:** Postel's law: accept varied input, output reliable and accessible UI; Practical UI L14: Reduce travel between related actions

**ORCA guide items covered:** Input group (addon + input)

---

## Auto-suggest input

`id: auto-suggest` · level: simple components · source: ORCA

A free-text input with browser suggestions from a datalist.

Built from: `text-input`

Composition: A free-text input with browser suggestions from a datalist. Auto-suggest input is a simple component composed of 1 primitive: Text input. It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Auto-suggest input"] {
    <<simple component>>
  }
  class n1["Text input"] {
    <<primitive>>
  }
  n0 *-- "1" n1
```

### General description

A free text box that offers common answers from a list while still allowing anything to be typed.

#### Use cases

- Entering a tag, department or location where many answers repeat.
- Speeding up typing of common values without limiting them.
- Entering a job title or company name.

#### When not to use it

- When the answer must be from a fixed list, use a combobox or select.
- For answers that are always different, plain input is simpler.

#### Best practices

- Put the most common suggestions first.
- Keep the list reasonably short.
- Do not block answers that are not in the list.
- Still label the field clearly.
- Check typed values on the server, just as for any input.

### When to use

- Free text where most answers repeat: a tag, a mounting location, a department.

### When not to use

- Answers that must match a list: use the combobox.

### How to use

- `<input class="orca-input" list="dl-id">` + `<datalist id="dl-id"><option value="…"></datalist>`.
- Put the most used suggestions first; keep the list under about 20.

#### Example: Mounting location

```django
<div class="orca-field" style="max-width: 20rem">
  <label class="orca-label" for="as-in">Mounting location</label>
  <input class="orca-input" id="as-in" list="as-dl" autocomplete="off">
  <datalist id="as-dl">
    <option value="Above the door"></option>
    <option value="Ceiling, centre"></option>
    <option value="Wall, facing in"></option>
  </datalist>
</div>
```

**Classes:** `.orca-input`

**Tokens:** `--orca-control-md`, `--orca-space-16`, `--orca-bg-input`, `--orca-text`, `--orca-radius-none`, `--orca-type-body`, `--orca-duration-fast`, `--orca-ease-out`, `--orca-text-muted`, `--orca-bg-hover`, `--orca-focus-width`, `--orca-focus`, `--orca-negative-bg`, `--orca-negative-bg-hover`, `--orca-negative`, `--orca-opacity-disabled`, `--orca-text-readonly`, `--orca-hairline`, `--orca-border`, `--orca-control-lg`

**Principles applied:** Tesler's law: move unavoidable complexity from the user to the system; Postel's law: accept varied input, output reliable and accessible UI

**ORCA guide items covered:** Auto-suggest input

---

## Rating input

`id: rating-input` · level: simple components · source: ORCA

One to five stars as a radio group, with the chosen value in words.

Built from: `icon`, `label`, `sr-only`

Composition: One to five stars as a radio group, with the chosen value in words. Rating input is a simple component composed of 3 primitives: Icon, Label and Screen-reader-only text. Icon and Screen-reader-only text come one or more times (1..*); every other part is there exactly once (1). It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Rating input"] {
    <<simple component>>
  }
  class n1["Icon"] {
    <<primitive>>
  }
  class n2["Label"] {
    <<primitive>>
  }
  class n3["Screen-reader-only text"] {
    <<primitive>>
  }
  n0 *-- "1..*" n1
  n0 *-- "1" n2
  n0 *-- "1..*" n3
```

### General description

A row of stars people select to give a score, usually from 1 to 5. It is a quick way to collect an opinion.

#### Use cases

- Rating a product, service or support conversation.
- Collecting quick feedback after a task.
- Letting people review a purchase or place.

#### When not to use it

- For detailed feedback, add a text box; stars alone say little.
- For measuring likelihood to recommend, use a 0 to 10 scale instead.

#### Best practices

- Show the chosen value in words, such as 4 of 5.
- Label each star so screen readers read the number.
- Make stars large enough to tap easily.
- Let people change their rating before submitting.
- Make clear what the lowest and highest ratings mean.

### When to use

- Feedback and review forms.

### How to use

- `<fieldset class="orca-rating-wrap">` with a legend and `.orca-rating`, which lists radios from 5 down to 1 (CSS reverses them), each followed by a label with a star icon and hidden text '4 stars'.
- Show the value in words in `.orca-rating__value`.

#### Example: Rating

```django
<fieldset class="orca-rating-wrap">
  <legend class="orca-label">How easy was the setup?</legend>
  <div class="orca-rating">
    {% for n in "54321" %}
      <input type="radio" name="rate" id="rate-{{ n }}" value="{{ n }}"{% if n == "4" %} checked{% endif %}>
      <label for="rate-{{ n }}">
        {% icon "star" %}
        <span class="orca-sr-only">
          {{ n }}
          star
          {% if n != "1" %}
            s
          {% endif %}
        </span>
      </label>
    {% endfor %}
  </div>
  <span class="orca-rating__value">4 of 5</span>
</fieldset>
```

**Classes:** `.orca-rating`, `.orca-rating-wrap`, `.orca-rating__value`

**Tokens:** `--orca-control-md`, `--orca-border-strong`, `--orca-icon-l`, `--orca-caution`, `--orca-focus-width`, `--orca-focus`, `--orca-control-lg`, `--orca-space-4`, `--orca-type-detail`, `--orca-text-muted`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Jakob's law: work the way products people already know work; Practical UI C03: Communicate meaning beyond colour

**ORCA guide items covered:** Rating input

---

## Split date input

`id: split-date` · level: simple components · source: ORCA

Day, month and year as three labelled numeric fields.

Built from: `text-input`, `label`, `help-text`

Composition: Day, month and year as three labelled numeric fields. Split date input is a simple component composed of 3 primitives: Text input, Label and Help text. Text input and Label come one or more times (1..*); every other part is there exactly once (1). It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Split date input"] {
    <<simple component>>
  }
  class n1["Text input"] {
    <<primitive>>
  }
  class n2["Label"] {
    <<primitive>>
  }
  class n3["Help text"] {
    <<primitive>>
  }
  n0 *-- "1..*" n1
  n0 *-- "1..*" n2
  n0 *-- "1" n3
```

### General description

Three separate boxes for day, month and year. People type a date they already know instead of picking it in a calendar.

#### Use cases

- Entering a birth date.
- Entering a document date such as an expiry or issue date.
- Any date far in the past or future.

#### When not to use it

- For dates near today, such as a booking, use a calendar date picker.
- For relative dates like next week, offer shortcuts or a picker.

#### Best practices

- Label each box clearly as Day, Month and Year.
- Give an example, such as 27 3 2024.
- Order the boxes the way the reader's region writes dates.
- Use numeric keypads on phones.
- Show one error for the whole date, not three.

### When to use

- Dates people know, far in the past or future: birth date, licence expiry, contract start.

### When not to use

- Dates chosen relative to today: use the date picker.

### How to use

- `<fieldset class="orca-split-date">` with legend, hint ('For example, 27 3 2024'), then `.orca-split-date__parts` with three `.orca-split-date__part` (label + `inputmode="numeric"` input); the year part adds `--year`.
- Order the parts as the locale writes dates; validate the whole date on the server and give one error for the group.

#### Example: Licence expiry

```django
<fieldset class="orca-split-date" aria-describedby="sd-help">
  <legend class="orca-label">Licence expiry date</legend>
  <div class="orca-help" id="sd-help">For example, 27 3 2027</div>
  <div class="orca-split-date__parts">
    <div class="orca-split-date__part">
      <label class="orca-label" for="sd-d">Day</label>
      <input class="orca-input" id="sd-d" inputmode="numeric" maxlength="2">
    </div>
    <div class="orca-split-date__part">
      <label class="orca-label" for="sd-m">Month</label>
      <input class="orca-input" id="sd-m" inputmode="numeric" maxlength="2">
    </div>
    <div class="orca-split-date__part orca-split-date__part--year">
      <label class="orca-label" for="sd-y">Year</label>
      <input class="orca-input" id="sd-y" inputmode="numeric" maxlength="4">
    </div>
  </div>
</fieldset>
```

**Classes:** `.orca-split-date`, `.orca-split-date__parts`, `.orca-split-date__part`, `.orca-split-date__part--year`

**Tokens:** `--orca-space-16`, `--orca-type-detail`, `--orca-space-4`

**Principles applied:** Postel's law: accept varied input, output reliable and accessible UI; Practical UI R06: Match input width to the expected answer

**ORCA guide items covered:** Split date input (day, month, year)

---

## File input field

`id: file-field` · level: simple components · source: ORCA

A labelled drop zone around a native file input that lists chosen files.

Built from: `help-text`, `icon`

Composition: A labelled drop zone around a native file input that lists chosen files. File input field is a simple component composed of 2 primitives: Help text and Icon. It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["File input field"] {
    <<simple component>>
  }
  class n1["Help text"] {
    <<primitive>>
  }
  class n2["Icon"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
```

### General description

An area where people choose or drag files to upload. It lists the chosen files and states what is allowed.

#### Use cases

- Uploading documents, photos or a profile picture.
- Importing data from a spreadsheet file.
- Attaching files to a message or request.

#### When not to use it

- For tiny text, ask people to type it rather than upload a file.
- For many large files, use a dedicated uploader with progress and retry.

#### Best practices

- State accepted file types and the size limit before upload.
- Let people click or drag and drop.
- Show the chosen file names so they can be checked.
- Show progress for large uploads.
- Check file type and size again on the server.

### When to use

- Uploading documents, images or imports.

### How to use

- `.orca-field` with label and help (accepted types, size limit), then `<div class="orca-dropzone">` containing the icon, a title, a hint and the `<input type="file">` (it covers the zone).
- Add `data-orca-file-list="list-id"` to list chosen files in `.orca-file-list`.
- Check type and size again on the server; show upload progress with progress-bar-with-counts.

#### Example: Drop zone

```django
<div class="orca-field" style="max-width: 28rem">
  <label class="orca-label" for="fz">Floor plan</label>
  <div class="orca-help" id="fz-help">PNG or JPG, up to 10 MB.</div>
  <div class="orca-dropzone">
    {% icon "upload" size="l" %}
    <span class="orca-dropzone__title">Drop a file here or choose one</span>
    <span class="orca-dropzone__hint">One file</span>
    <input type="file" id="fz" accept="image/png,image/jpeg" aria-describedby="fz-help" data-orca-file-list="fz-list">
  </div>
  <ul class="orca-file-list" id="fz-list" aria-live="polite"></ul>
</div>
```

### Server code

What your views, forms, URLs or settings provide for this element.

#### Form and view

```python
# videos/forms.py
from django import forms


class UploadForm(forms.Form):
    file = forms.FileField(label="Video file", help_text="MP4 or WebM, up to 2 GB.")


# videos/views.py
from django.shortcuts import redirect, render


def upload(request):
    # The form needs enctype="multipart/form-data" and the files come in request.FILES.
    form = UploadForm(request.POST or None, request.FILES or None)
    if request.method == "POST" and form.is_valid():
        handle_upload(form.cleaned_data["file"])
        return redirect("video-list")
    return render(request, "videos/upload.html", {"form": form})
```

**Classes:** `.orca-dropzone`, `.orca-dropzone__title`, `.orca-dropzone__hint`, `.orca-file-list`

**Tokens:** `--orca-space-8`, `--orca-space-24`, `--orca-space-16`, `--orca-border-width`, `--orca-border-strong`, `--orca-bg-alt`, `--orca-info-bg`, `--orca-accent`, `--orca-focus-width`, `--orca-focus`, `--orca-type-body-strong`, `--orca-type-detail`, `--orca-text-muted`, `--orca-space-4`, `--orca-hairline`, `--orca-border-weak`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Fitts's law: big, close, well-spaced targets are faster and safer; Peak–end rule: people judge an experience by its peak and its end; Practical UI R08: Put essential help before the input

**ORCA guide items covered:** File input field

---

## Form alert

`id: form-alert` · level: simple components · source: ORCA

A message at the top of a form for errors that belong to no single field.

Built from: `callout`

Composition: A message at the top of a form for errors that belong to no single field. Form alert is a simple component composed of 1 simple component: Callout (info, success, warning, danger). Callout (info, success, warning, danger) is itself composed of Icon. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 1 distinct primitive.

```mermaid
classDiagram
  direction LR
  class n0["Form alert"] {
    <<simple component>>
  }
  class n1["Callout (info, success, warning, danger)"] {
    <<simple component>>
  }
  class n2["Icon"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n1 *-- "1" n2
```

### General description

A message at the top of a form that reports a problem not tied to one field, such as a conflict or permission error.

#### Use cases

- Showing that a save failed because of a server problem.
- Warning that chosen dates clash with another record.
- Explaining that the person lacks permission to submit.

#### When not to use it

- For a problem with one field, show the error next to that field.
- For good news or neutral tips, use an info or success message.

#### Best practices

- Place it above the fields so it is seen first.
- Say what went wrong and what to do next.
- Use an error icon as well as colour.
- Announce it to screen readers when it appears.
- Add a summary with links when several fields are invalid.

### When to use

- Non-field errors after submit; conflicts with other records; permission problems.

### How to use

- Django: `{% orca_form_errors form %}` renders non-field errors as a callout and, with two or more invalid fields, a linked error summary.
- Markup: `<div class="orca-callout orca-callout--negative" role="alert">` with the error icon, a title that states the problem and a body that says what to do.

#### Example: Non-field error

```django
<div class="orca-callout orca-callout--negative" role="alert">
  {% icon "error" %}
  <p class="orca-callout__title">This run overlaps “Morning check”</p>
  <p class="orca-callout__body">Choose a start after 10:00 or stop the other run first.</p>
</div>
```

### Server code

What your views, forms, URLs or settings provide for this element.

#### Form-wide errors

```python
# videos/forms.py
from django import forms


class ShareForm(forms.Form):
    email = forms.EmailField()
    expires_on = forms.DateField(required=False)

    def clean(self):
        data = super().clean()
        if not data.get("email", "").endswith("@example.com"):
            # Errors not tied to one field show in the alert: {% orca_form_errors form %}
            raise forms.ValidationError("Videos can only be shared inside your organisation.")
        return data
```

**Classes:** `.orca-callout`, `.orca-callout--negative`

**Tokens:** `--orca-space-4`, `--orca-space-12`, `--orca-space-16`, `--orca-info-bg`, `--orca-text`, `--orca-info`, `--orca-negative-bg`, `--orca-negative`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.; `{% orca_form_errors %}` — Renders non-field errors and, when needed, a linked summary of invalid form fields.

**Principles applied:** Practical UI W15: Help people recover from errors; Peak–end rule: people judge an experience by its peak and its end; Practical UI R20: Submit-time validation with an error summary

**ORCA guide items covered:** Form alert (non-field errors)

---

## Error list

`id: error-list` · level: simple components · source: ORCA

An error summary at the top of a form, linking to each invalid field.

Built from: `callout`

Composition: An error summary at the top of a form, linking to each invalid field. Error list is a simple component composed of 1 simple component: Callout (info, success, warning, danger). Callout (info, success, warning, danger) is itself composed of Icon. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 1 distinct primitive.

```mermaid
classDiagram
  direction LR
  class n0["Error list"] {
    <<simple component>>
  }
  class n1["Callout (info, success, warning, danger)"] {
    <<simple component>>
  }
  class n2["Icon"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n1 *-- "1" n2
```

### General description

A summary at the top of a form that lists every problem and links to each field. It gives people one place to start fixing things.

#### Use cases

- Showing several problems after a failed submit.
- Reporting an error that applies to the whole form.
- Helping screen reader users find all the problems.

#### When not to use it

- A single field error; show a message beside the field.
- Warnings or tips that do not block submitting; use inline messages.

#### Best practices

- State the number of problems in the title.
- Make each item a link to its field.
- Move focus to the summary after a failed submit.
- Repeat each message beside its field.

### When to use

- After a failed submit with two or more invalid fields, or a form-wide error.

### How to use

- Render above the form: `<div class="orca-callout orca-callout--negative" role="alert" tabindex="-1">` with the error icon, a `.orca-callout__title` with the count ('2 fields need attention') and a `.orca-callout__body` holding a `<ul>` of links to `#field-id`.
- Move focus to it after the failed submit.
- Repeat each message at its field (error-text).

### Accessibility

- `role="alert"` announces it; `tabindex="-1"` lets code move focus to it.

#### Example: Error summary

```django
<div class="orca-callout orca-callout--negative" role="alert" tabindex="-1">
  {% icon "error" %}
  <p class="orca-callout__title">2 fields need attention</p>
  <div class="orca-callout__body">
    <ul>
      <li>
        <a href="#video-url2">Enter a video address that starts with https://</a>
      </li>
      <li>
        <a href="#image-name">Enter an image name</a>
      </li>
    </ul>
  </div>
</div>
```

**Classes:** `.orca-callout`, `.orca-callout--negative`

**Tokens:** `--orca-space-4`, `--orca-space-12`, `--orca-space-16`, `--orca-info-bg`, `--orca-text`, `--orca-info`, `--orca-negative-bg`, `--orca-negative`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Practical UI R20: Submit-time validation with an error summary; Practical UI W15: Help people recover from errors; Peak–end rule: people judge an experience by its peak and its end

**Related:** `error-text`, `form-alert`

**ORCA guide items covered:** Error list

---

## Form actions

`id: form-actions` · level: simple components · source: ORCA

The row of buttons that ends a form: the primary action first, then the alternatives.

Built from: `button`

Composition: The row of buttons that ends a form: the primary action first, then the alternatives. Form actions is a simple component composed of 1 primitive: Button. Button comes one or more times (1..*). It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Form actions"] {
    <<simple component>>
  }
  class n1["Button"] {
    <<primitive>>
  }
  n0 *-- "1..*" n1
```

### General description

The row of buttons at the end of a form, with the main action first and others such as Cancel after it.

#### Use cases

- Saving or submitting a form.
- Offering Cancel next to Save in a dialog.
- Placing a Delete action away from the main buttons.

#### When not to use it

- Do not scatter several equal buttons through the form; keep actions together at the end.
- For actions that apply instantly, such as switches, no button row is needed.

#### Best practices

- Make one primary action stand out, labelled with a verb.
- Place buttons directly after the last field.
- Put destructive actions apart and ask to confirm.
- Keep the Cancel option easy to reach.
- Stack buttons full width on small screens.

### When to use

- The end of every form, dialog form and settings section with a Save.

### How to use

- `<div class="orca-form-actions">` after the last field: primary button first, then Cancel (default or link).
- A destructive action (Delete) goes to the far end in `.orca-form-actions__end`, styled default or outline-danger, and asks for confirmation.
- Long forms: `--sticky` pins the actions to the bottom of the viewport. On phones the buttons stack full width.

#### Example: Save, cancel and delete

```django
<div class="orca-form-actions">
  <button class="orca-button orca-button--primary" type="submit">Save video</button>
  <a class="orca-button" href="#">Cancel</a>
  <span class="orca-form-actions__end">
    <button class="orca-button orca-button--outline-danger" type="button" data-orca-dialog-open="fa-confirm">Delete video</button>
  </span>
</div>
<dialog class="orca-dialog" id="fa-confirm" aria-labelledby="fa-confirm-t">
  <form method="dialog">
    <div class="orca-dialog__header">
      <h2 class="orca-dialog-title" id="fa-confirm-t">Delete Entrance A?</h2>
    </div>
    <div class="orca-dialog__body">
      <p class="orca-p">Its counts are kept. Its zones and alert rules are deleted.</p>
    </div>
    <div class="orca-dialog__footer">
      <button class="orca-button orca-button--danger" type="submit" value="delete">Delete video</button>
      <button class="orca-button" type="submit" value="cancel" autofocus>Cancel</button>
    </div>
  </form>
</dialog>
```

**Classes:** `.orca-form-actions`, `.orca-form-actions__end`, `.orca-form-actions--sticky`

**Tokens:** `--orca-space-8`, `--orca-layer-sticky`, `--orca-space-12`, `--orca-bg`, `--orca-hairline`, `--orca-border`

**Principles applied:** Fitts's law: big, close, well-spaced targets are faster and safer; Practical UI B03: One primary action; Practical UI B08: Keep action order predictable; Practical UI B13: Scale friction to the consequence

**ORCA guide items covered:** Form actions

---

## Row selection

`id: row-select` · level: simple components · source: ORCA

A checkbox per table row and a select-all checkbox in the header.

Built from: `checkbox`

Composition: A checkbox per table row and a select-all checkbox in the header. Row selection is a simple component composed of 1 primitive: Checkbox. It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Row selection"] {
    <<simple component>>
  }
  class n1["Checkbox"] {
    <<primitive>>
  }
  n0 *-- "1" n1
```

### General description

Checkboxes at the start of table rows, with one at the top to select all. People pick several records and then act on them together.

#### Use cases

- Bulk delete, archive or export from a table.
- Moving or assigning many items at once.
- Comparing chosen rows.

#### When not to use it

- Tables where only a single action per row is needed; use row buttons.
- Choosing just one row from a few; use radio buttons.

#### Best practices

- Name each checkbox after its row for screen readers.
- Show how many rows are selected.
- Show the available bulk actions as soon as something is selected.
- Make select all clear about what it covers, such as this page or all results.

### When to use

- Tables that offer bulk actions.

### How to use

- Header: `<th scope="col" class="orca-table__select"><label class="orca-check"><input type="checkbox" aria-label="Select all videos"><span class="orca-check__box"></span></label></th>`; one per row named after the row.
- Selecting rows shows the count and the bulk actions in the table toolbar.

### Accessibility

- Each checkbox is named after its row ('Select Entrance A').

#### Example: Select cells

```django
<table class="orca-table">
  <thead>
    <tr>
      <th scope="col" class="orca-table__select">
        <label class="orca-check">
          <input type="checkbox" aria-label="Select all videos">
          <span class="orca-check__box"></span>
        </label>
      </th>
      <th scope="col">Video</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td class="orca-table__select">
        <label class="orca-check">
          <input type="checkbox" checked aria-label="Select Harbour at dusk">
          <span class="orca-check__box"></span>
        </label>
      </td>
      <td>Harbour at dusk</td>
    </tr>
  </tbody>
</table>
```

**Classes:** `.orca-table__select`

**Principles applied:** Practical UI F03: Reduce the total effort of a task; Jakob's law: work the way products people already know work; Practical UI R14: Checkbox or switch according to timing

**Related:** `data-table`, `table-toolbar`

---

## Formatting toolbar

`id: formatting-toolbar` · level: simple components · source: ORCA

A row of toggle icon buttons for bold, italic, lists and links above a text area.

Built from: `icon-button`, `divider`, `icon`

Composition: A row of toggle icon buttons for bold, italic, lists and links above a text area. Formatting toolbar is a simple component composed of 3 primitives: Icon button, Divider and Icon. Icon button comes one or more times (1..*); every other part is there exactly once (1). It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Formatting toolbar"] {
    <<simple component>>
  }
  class n1["Icon button"] {
    <<primitive>>
  }
  class n2["Divider"] {
    <<primitive>>
  }
  class n3["Icon"] {
    <<primitive>>
  }
  n0 *-- "1..*" n1
  n0 *-- "1" n2
  n0 *-- "1" n3
```

### General description

A row of small buttons for formatting text, such as bold, italic, lists and links. It sits above a text area that supports rich text.

#### Use cases

- Writing comments or descriptions with formatting.
- Editing articles or emails.
- Rich notes fields.

#### When not to use it

- Plain text fields; leave the toolbar out.
- Very long documents needing many options; use a full editor with menus.

#### Best practices

- Use familiar icons with text names for assistive technology.
- Show which formats are on.
- Support keyboard shortcuts such as Ctrl+B.
- Group related buttons and keep the set small.

### When to use

- Above a rich text field.

### How to use

- `<div class="orca-richtext__toolbar" role="toolbar" aria-label="Formatting">` with dense icon buttons using `aria-pressed`, groups separated by a vertical divider.

### Accessibility

- Arrow keys move between buttons; each has an accessible name.

#### Example: Toolbar

```django
<div class="orca-richtext__toolbar" role="toolbar" aria-label="Formatting" style="max-width: 20rem">
  <button class="orca-icon-button orca-icon-button--dense" type="button" aria-pressed="true" aria-label="Bold">
    <b>B</b>
  </button>
  <button class="orca-icon-button orca-icon-button--dense" type="button" aria-pressed="false" aria-label="Italic">
    <i>I</i>
  </button>
  <span class="orca-divider orca-divider--vertical" role="separator"></span>
  <button class="orca-icon-button orca-icon-button--dense" type="button" aria-pressed="false" aria-label="Bulleted list">
    {% icon "list" %}
  </button>
</div>
```

**Classes:** `.orca-richtext__toolbar`

**Tokens:** `--orca-space-4`, `--orca-hairline`, `--orca-border-weak`, `--orca-bg-alt`, `--orca-bg-active`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Jakob's law: work the way products people already know work; Practical UI F10: Specify every interaction state

**Related:** `rich-text-editor`

---

## Applied filters

`id: applied-filters` · level: simple components · source: ORCA

Active filters as removable tags, with Clear all and the result count.

Built from: `tag`, `link-action`, `icon`, `button`, `muted-text`, `small-text`

Composition: Active filters as removable tags, with Clear all and the result count. Applied filters is a simple component composed of 6 primitives: Tag, Link (tertiary action), Icon, Button, Muted text and Small text. Muted text and Small text come one or more times (1..*); every other part is there exactly once (1). It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Applied filters"] {
    <<simple component>>
  }
  class n1["Tag"] {
    <<primitive>>
  }
  class n2["Link (tertiary action)"] {
    <<primitive>>
  }
  class n3["Icon"] {
    <<primitive>>
  }
  class n4["Button"] {
    <<primitive>>
  }
  class n5["Muted text"] {
    <<primitive>>
  }
  class n6["Small text"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
  n0 *-- "1" n3
  n0 *-- "1" n4
  n0 *-- "1..*" n5
  n0 *-- "1..*" n6
```

### General description

A row showing which filters are currently active, each as a tag that can be removed. It also gives a way to clear them all and the number of results.

#### Use cases

- Above search results or lists that have been filtered.
- Product listings with several filters.
- Empty results, to show what caused them.

#### When not to use it

- When no filter is active; show nothing.
- Choosing filters; use a filter panel or menu for that.

#### Best practices

- Show every active filter, never hide any.
- Let people remove one filter with one click.
- Offer Clear all when more than one is active.
- Show the result count and update it right away.

### When to use

- Above results while a filter is applied; inside a no-results state.

### How to use

- `<div class="orca-filter-bar__applied"><span class="orca-small orca-muted">Filtered by</span>` then one removable tag per filter, a 'Clear all' link button and the count in `role="status"`.

### Accessibility

- Each remove button names the filter it removes.

#### Example: Applied filters

```django
<div class="orca-filter-bar__applied">
  <span class="orca-small orca-muted">Filtered by</span>
  <span class="orca-tag">
    <span class="orca-tag__text">Type: Video</span>
    <button class="orca-tag__remove" type="button" aria-label="Remove filter Type: Video">
      {% icon "close" %}
    </button>
  </span>
  <button class="orca-button orca-button--link" type="button">Clear all</button>
  <span class="orca-small orca-muted" role="status">14 videos</span>
</div>
```

**Classes:** `.orca-filter-bar__applied`

**Tokens:** `--orca-space-4`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Practical UI S06: Make essential content visible or discoverable; Postel's law: accept varied input, output reliable and accessible UI; Doherty threshold: respond within 400 ms; show progress for anything slower

**Related:** `filter-bar`, `no-results`

---

## Form section

`id: form-section` · level: simple components · source: Tangerine

A titled group of related fields with a short explanation beside them.

Built from: `form-field`, `section-title`, `input-addon`, `paragraph`

Composition: A titled group of related fields with a short explanation beside them. Form section is a simple component composed of 4 parts: Form field, Section title, Input addon (prefix, suffix) and Paragraph. Form field comes one or more times (1..*); every other part is there exactly once (1). Form field is itself composed of Label, Required marker, Help text, Error text, Text input and 3 more. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 11 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Form section"] {
    <<simple component>>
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
  class n10["Section title"] {
    <<primitive>>
  }
  class n11["Input addon (prefix, suffix)"] {
    <<primitive>>
  }
  class n12["Paragraph"] {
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
```

### General description

A group of related fields under a heading, with a short note about what the group is for.

#### Use cases

- Splitting a long settings page into topics.
- Grouping billing, contact and account details separately.
- Making a long form feel shorter.

#### When not to use it

- For a short form with a handful of fields, headings only add clutter.
- For steps that must happen in order, use a multi-step form.

#### Best practices

- Give each section a clear, descriptive heading.
- Group only fields that belong together.
- Add a one-sentence description when the purpose is unclear.
- Keep the order logical, with the most important sections first.
- Use proper heading levels so screen readers can navigate.

### When to use

- Settings pages and long single-page forms.

### How to use

- `<section class="orca-form-section">` with `.orca-form-section__intro` (section title + one-sentence description) and `.orca-form-section__fields` (form fields).
- The intro sits beside the fields from 1036px and above them below.

#### Example: Section

```django
<section class="orca-form-section" aria-labelledby="fs-t">
  <div class="orca-form-section__intro">
    <h2 class="orca-section-title" id="fs-t">Counting</h2>
    <p class="orca-p">How often thumbnails are taken and how long videos are kept.</p>
  </div>
  <div class="orca-form-section__fields">
    <div class="orca-field">
      <label class="orca-label" for="fs-int">Snapshot interval</label>
      <div class="orca-input-group" style="max-width: 12rem">
        <input class="orca-input" id="fs-int" type="number" value="5" aria-describedby="fs-int-u">
        <span class="orca-addon" id="fs-int-u">minutes</span>
      </div>
    </div>
    <div class="orca-field">
      <label class="orca-label" for="fs-ret">Keep counts for</label>
      <select class="orca-select" id="fs-ret" style="max-width: 16rem">
        <option>1 year</option>
        <option selected>2 years</option>
      </select>
    </div>
  </div>
</section>
```

**Classes:** `.orca-form-section`, `.orca-form-section__intro`, `.orca-form-section__fields`

**Tokens:** `--orca-space-16`, `--orca-space-40`, `--orca-space-24`, `--orca-hairline`, `--orca-border`, `--orca-space-4`, `--orca-type-title`, `--orca-type-detail`, `--orca-text-muted`

**Principles applied:** Practical UI R17: Group fields under headings; Miller's law: chunk information so working memory is not overloaded; Tesler's law: move unavoidable complexity from the user to the system

**ORCA guide items covered:** Form section

---

## Form stack

`id: form-stack` · level: simple components · source: Tangerine

Fields in one column (the default), or two columns for short, closely related fields.

Built from: `form-field`

Composition: Fields in one column (the default), or two columns for short, closely related fields. Form stack is a simple component composed of 1 simple component: Form field. Form field comes one or more times (1..*). Form field is itself composed of Label, Required marker, Help text, Error text, Text input and 3 more. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 8 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Form stack"] {
    <<simple component>>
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
  n0 *-- "1..*" n1
  n1 *-- "1" n2
  n1 *-- "0..1" n3
  n1 *-- "0..1" n4
  n1 *-- "0..1" n5
  n1 *-- "0..1" n6
  n1 *-- "0..1" n7
  n1 *-- "0..1" n8
  n1 *-- "0..1" n9
```

### General description

A layout that arranges form fields in one column, or in two columns when fields are short and closely related.

#### Use cases

- Laying out almost any form in one clear column.
- Placing start and end values side by side.
- Fitting many short fields into a compact admin form.

#### When not to use it

- Do not use many columns for long forms; people skip fields and lose their place.
- For unrelated fields, keep one column.

#### Best practices

- Prefer one column for a single reading path.
- Use two columns only for short, related pairs.
- Keep consistent spacing between fields.
- Limit the line width so inputs are not stretched too wide.
- Fall back to one column on phones.

### When to use

- One column: almost every form.
- Two columns (compact): dense admin forms with many short fields.

### How to use

- `<div class="orca-form-stack">` of fields (24px apart, max 36rem).
- Compact: `orca-form-stack--two`; a field that needs the full width gets `.orca-span-2`. On phones it falls back to one column.

#### Example: One column and two columns

```django
<div class="orca-stack" style="gap: var(--orca-space-32)">
  <div class="orca-form-stack">
    <div class="orca-field">
      <label class="orca-label" for="fst-1">Video name</label>
      <input class="orca-input" id="fst-1">
    </div>
    <div class="orca-field">
      <label class="orca-label" for="fst-2">Stream address</label>
      <input class="orca-input" id="fst-2">
    </div>
  </div>
  <div class="orca-form-stack orca-form-stack--two">
    <div class="orca-field">
      <label class="orca-label" for="fst-3">Host</label>
      <input class="orca-input" id="fst-3">
    </div>
    <div class="orca-field">
      <label class="orca-label" for="fst-4">Port</label>
      <input class="orca-input orca-input--w8" id="fst-4" inputmode="numeric">
    </div>
    <div class="orca-field orca-span-2">
      <label class="orca-label" for="fst-5">Notes <span class="orca-optional">(optional)</span></label>
      <textarea class="orca-textarea" id="fst-5" rows="2"></textarea>
    </div>
  </div>
</div>
```

**Classes:** `.orca-form-stack`, `.orca-form-stack--two`, `.orca-span-2`

**Tokens:** `--orca-space-24`, `--orca-space-16`

**Principles applied:** Practical UI R01: Keep the main form flow in one column; Practical UI R10: Keep labels close to their inputs; Miller's law: chunk information so working memory is not overloaded

**ORCA guide items covered:** Form stack (one column); Form stack (compact, two columns)

---

## Login card

`id: login-card` · level: simple components · source: Tangerine

The sign-in form: logo, title, email, password, remember me, sign-in button and recovery link.

Built from: `logo-link`, `form-field`, `form-alert`, `small-text`, `text-link`, `button`, `button-size`, `checkbox`

Composition: The sign-in form: logo, title, email, password, remember me, sign-in button and recovery link. Login card is a simple component composed of 8 parts: Logo link, Form field, Form alert, Small text, Text link, Button, Button sizes and Checkbox. Form field comes one or more times (1..*); every other part is there exactly once (1). Logo link is itself composed of Logo. Form field is itself composed of Label, Required marker, Help text, Error text, Text input and 3 more. Form alert is itself composed of Callout (info, success, warning, danger). Icon is used by more than one part, so it is drawn once, with a composition from each part that owns it. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 14 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Login card"] {
    <<simple component>>
  }
  class n1["Logo link"] {
    <<simple component>>
  }
  class n2["Logo"] {
    <<primitive>>
  }
  class n3["Form field"] {
    <<simple component>>
  }
  class n4["Label"] {
    <<primitive>>
  }
  class n5["Required marker"] {
    <<primitive>>
  }
  class n6["Help text"] {
    <<primitive>>
  }
  class n7["Error text"] {
    <<primitive>>
  }
  class n8["Text input"] {
    <<primitive>>
  }
  class n9["Select (native)"] {
    <<primitive>>
  }
  class n10["Textarea"] {
    <<primitive>>
  }
  class n11["Icon"] {
    <<primitive>>
  }
  class n12["Form alert"] {
    <<simple component>>
  }
  class n13["Callout (info, success, warning, danger)"] {
    <<simple component>>
  }
  class n14["Small text"] {
    <<primitive>>
  }
  class n15["Text link"] {
    <<primitive>>
  }
  class n16["Button"] {
    <<primitive>>
  }
  class n17["Button sizes"] {
    <<primitive>>
  }
  class n18["Checkbox"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n1 *-- "1" n2
  n0 *-- "1..*" n3
  n3 *-- "1" n4
  n3 *-- "0..1" n5
  n3 *-- "0..1" n6
  n3 *-- "0..1" n7
  n3 *-- "0..1" n8
  n3 *-- "0..1" n9
  n3 *-- "0..1" n10
  n3 *-- "0..1" n11
  n0 *-- "1" n12
  n12 *-- "1" n13
  n13 *-- "1" n11
  n0 *-- "1" n14
  n0 *-- "1" n15
  n0 *-- "1" n16
  n0 *-- "1" n17
  n0 *-- "1" n18
```

### General description

The sign-in form: a small panel with logo, email, password, a remember option, a sign-in button and a link to recover access.

#### Use cases

- Signing people in to an account or application.
- Starting a session in an admin area.
- Requesting access to a private site.

#### When not to use it

- For one-click access to a public site, avoid forcing a login.
- For sign-up, use a registration form with more fields.

#### Best practices

- Keep it short: only ask for what is needed to sign in.
- Allow browsers and password managers to fill in the fields.
- Use a general error message that does not say which field was wrong.
- Offer a clear password reset link.
- Let people show the password they typed.

### When to use

- Sign-in pages (with the auth layout).

### How to use

- `<form class="orca-login" method="post">` with the logo, `h1.orca-login__title`, a form alert for failures, email (`autocomplete="username"`) and password (`autocomplete="current-password"`) fields, `.orca-login__row` (remember me + 'Forgot your password?'), a full-width primary button and `.orca-login__foot`.
- Error: 'Email or password is incorrect. Check both, or reset your password.'

#### Example: Sign in

```django
<form class="orca-login" method="post" action="#" onsubmit="return false">
  <div class="orca-login__head">
    {% orca_logo href="" %}
    <h1 class="orca-login__title">Sign in</h1>
  </div>
  <div class="orca-callout orca-callout--negative" role="alert">
    {% icon "error" %}
    <p class="orca-callout__title">Email or password is incorrect</p>
    <p class="orca-callout__body">Check both, or reset your password.</p>
  </div>
  <div class="orca-field">
    <label class="orca-label" for="lg-email">Email</label>
    <input class="orca-input" id="lg-email" type="email" autocomplete="username" value="ada@acme.com">
  </div>
  <div class="orca-field">
    <label class="orca-label" for="lg-pw">Password</label>
    <input class="orca-input" id="lg-pw" type="password" autocomplete="current-password">
  </div>
  <div class="orca-login__row">
    <label class="orca-check"><input type="checkbox"><span class="orca-check__box"></span>Keep me signed in</label>
    <a class="orca-link orca-small" href="#">Forgot your password?</a>
  </div>
  <button class="orca-button orca-button--primary orca-button--block" type="submit">Sign in</button>
  <p class="orca-login__foot">No account? Ask your administrator.</p>
</form>
```

**Classes:** `.orca-login`, `.orca-login__head`, `.orca-login__title`, `.orca-login__row`, `.orca-login__foot`

**Tokens:** `--orca-space-16`, `--orca-space-32`, `--orca-space-24`, `--orca-bg-panel`, `--orca-space-8`, `--orca-type-h3`, `--orca-type-detail`, `--orca-text-muted`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.; `{% orca_logo %}` — Renders the configured brand logo or wordmark; href and size control link behavior and large presentation.

**Principles applied:** Jakob's law: work the way products people already know work; Postel's law: accept varied input, output reliable and accessible UI; Practical UI W15: Help people recover from errors

**ORCA guide items covered:** Login card

---
