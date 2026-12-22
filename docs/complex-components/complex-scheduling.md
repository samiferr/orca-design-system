# Scheduling and events

Editors for availability, working hours, recurrence, exceptions and time off, the resource scheduler and the event editor.

## Schedule row

`id: schedule-row` · level: complex components · source: ORCA

One line of a weekly schedule: day, start time, end time and a remove button.

Built from: `select`, `time-input`, `remove-row-button`, `error-text`

Composition: One line of a weekly schedule: day, start time, end time and a remove button. Schedule row is a complex component composed of 4 parts: Select (native), Time input, Remove-row button and Error text. Select (native) and Error text are optional (0..1); Time input comes one or more times (1..*); every other part is there exactly once (1). Remove-row button is itself composed of Icon button and Icon. It is complex rather than simple because it needs orca.js (data-orca-remove-row and data-orca-row) and the complex component Remove-row button. Altogether it comes down to 5 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Schedule row"] {
    <<complex component>>
  }
  class n1["Select (native)"] {
    <<primitive>>
  }
  class n2["Time input"] {
    <<primitive>>
  }
  class n3["Remove-row button"] {
    <<complex component>>
  }
  class n4["Icon button"] {
    <<primitive>>
  }
  class n5["Icon"] {
    <<primitive>>
  }
  class n6["Error text"] {
    <<primitive>>
  }
  n0 *-- "0..1" n1
  n0 *-- "1..*" n2
  n0 *-- "1" n3
  n3 *-- "1" n4
  n3 *-- "1" n5
  n0 *-- "0..1" n6
```

### General description

A schedule row is one line of a repeating timetable: a day plus a start and end time. Several rows together describe opening hours or working hours.

#### Use cases

- Setting opening hours for a shop or service.
- Defining working hours for staff.
- Setting recurring availability for bookings.

#### When not to use it

- Do not use it for one-off dates; use an exception or a date picker.
- Do not use it for a single time; use one time field.

#### Best practices

- Allow more than one row per day for split shifts.
- Use 24-hour times or label AM and PM.
- Check that end is after start.
- Label each field for screen readers.

### When to use

- Opening hours, working hours, capture schedules.

### How to use

- `<div class="orca-schedule-row" data-orca-row>` with a day select, start time, `.orca-schedule-row__sep` '–', end time and a remove-row button; rows live in `<div class="orca-schedule" id=…>`.
- Invalid rows get `--invalid` and a `.orca-schedule-row__msg` error (end before start, overlap).
- Django: one formset row per span; the add-row button clones the empty form.

#### Example: Opening hours

```django
<div class="orca-schedule" id="sr-list">
  <div class="orca-schedule-row" data-orca-row>
    <select class="orca-select" aria-label="Day">
      <option>Monday</option>
      <option>Tuesday</option>
      <option>Wednesday</option>
      <option>Thursday</option>
      <option>Friday</option>
      <option>Saturday</option>
      <option>Sunday</option>
    </select>
    <input class="orca-input" type="time" value="08:00" aria-label="Opens">
    <span class="orca-schedule-row__sep" aria-hidden="true">–</span>
    <input class="orca-input" type="time" value="12:00" aria-label="Closes">
    <button class="orca-icon-button" type="button" aria-label="Remove Monday 08:00 to 12:00" data-orca-remove-row>
      {% icon "delete" %}
    </button>
  </div>
  <div class="orca-schedule-row orca-schedule-row--invalid" data-orca-row>
    <select class="orca-select" aria-label="Day">
      <option>Monday</option>
      <option>Tuesday</option>
      <option>Wednesday</option>
      <option>Thursday</option>
      <option>Friday</option>
      <option>Saturday</option>
      <option>Sunday</option>
    </select>
    <input class="orca-input" type="time" value="13:00" aria-label="Opens" aria-invalid="true" aria-describedby="sr-err">
    <span class="orca-schedule-row__sep" aria-hidden="true">–</span>
    <input class="orca-input" type="time" value="12:30" aria-label="Closes" aria-invalid="true" aria-describedby="sr-err">
    <button class="orca-icon-button" type="button" aria-label="Remove Monday 13:00 to 12:30" data-orca-remove-row>
      {% icon "delete" %}
    </button>
    <p class="orca-error orca-schedule-row__msg" id="sr-err">
      {% icon "error" %}
      <span>Closing time must be after opening time.</span>
    </p>
  </div>
</div>
```

#### Example: Inside one day: no day select

```django
<div class="orca-schedule" id="sr-day">
  <div class="orca-schedule-row" data-orca-row>
    <input class="orca-input" type="time" value="08:00" aria-label="Monday span 1 opens">
    <span class="orca-schedule-row__sep" aria-hidden="true">–</span>
    <input class="orca-input" type="time" value="12:00" aria-label="Monday span 1 closes">
    <button class="orca-icon-button" type="button" aria-label="Remove Monday 08:00 to 12:00" data-orca-remove-row>
      {% icon "delete" %}
    </button>
  </div>
</div>
```

**Classes:** `.orca-schedule`, `.orca-schedule-row`, `.orca-schedule-row__sep`, `.orca-schedule-row--invalid`, `.orca-schedule-row__msg`

**Tokens:** `--orca-space-8`, `--orca-text-muted`, `--orca-negative-bg`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Tesler's law: move unavoidable complexity from the user to the system; Jakob's law: work the way products people already know work; Postel's law: accept varied input, output reliable and accessible UI

**ORCA guide items covered:** Schedule row (day, start, end)

---

## Add-row button

`id: add-row-button` · level: complex components · source: ORCA

A ghost button that adds a row to a repeating group and focuses it.

Built from: `button`, `icon`

Composition: A ghost button that adds a row to a repeating group and focuses it. Add-row button is a complex component composed of 2 primitives: Button and Icon. It is complex rather than simple because it needs orca.js (data-orca-add-row and 3 more) and server code.

```mermaid
classDiagram
  direction LR
  class n0["Add-row button"] {
    <<complex component>>
  }
  class n1["Button"] {
    <<primitive>>
  }
  class n2["Icon"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
```

### General description

An add-row button adds one more empty set of fields to a repeating group, such as another time slot or another phone number.

#### Use cases

- Adding a time span to a schedule.
- Adding another reminder, address or contact.
- Building lists of unknown length in a form.

#### When not to use it

- Avoid it when the number of rows is small and fixed; show them all.
- Avoid it for picking from known options; use checkboxes.

#### Best practices

- Label it with what it adds, such as Add hours.
- Place it right below the last row.
- Move focus to the new row.
- Hide or disable it at the limit and say why.

### When to use

- Schedules, reminders, properties, any repeating fields.

### How to use

- `<button class="orca-button orca-button--ghost" type="button" data-orca-add-row="template-id" aria-controls="list-id">{% icon "plus" %}Add hours</button>` below the rows.
- Name what it adds ('Add hours', 'Add reminder'); at the maximum number of rows, hide it and say the limit.

#### Example: Add row

```django
<div class="orca-schedule" id="ar-list">
  <div class="orca-schedule-row" data-orca-row>
    <select class="orca-select" aria-label="Day">
      <option>Monday</option>
      <option>Tuesday</option>
      <option>Wednesday</option>
      <option>Thursday</option>
      <option>Friday</option>
      <option>Saturday</option>
      <option>Sunday</option>
    </select>
    <input class="orca-input" type="time" value="08:00" aria-label="Opens">
    <span class="orca-schedule-row__sep" aria-hidden="true">–</span>
    <input class="orca-input" type="time" value="18:00" aria-label="Closes">
    <button class="orca-icon-button" type="button" aria-label="Remove row" data-orca-remove-row>
      {% icon "delete" %}
    </button>
  </div>
</div>
<template id="ar-tpl">
  <div class="orca-schedule-row" data-orca-row>
    <select class="orca-select" aria-label="Day">
      <option>Monday</option>
      <option>Tuesday</option>
      <option>Wednesday</option>
      <option>Thursday</option>
      <option>Friday</option>
      <option>Saturday</option>
      <option>Sunday</option>
    </select>
    <input class="orca-input" type="time" aria-label="Opens">
    <span class="orca-schedule-row__sep" aria-hidden="true">–</span>
    <input class="orca-input" type="time" aria-label="Closes">
    <button class="orca-icon-button" type="button" aria-label="Remove row" data-orca-remove-row>
      {% icon "delete" %}
    </button>
  </div>
</template>
<button class="orca-button orca-button--ghost" type="button" data-orca-add-row="ar-tpl" aria-controls="ar-list" style="margin-top: var(--orca-space-8)">
  {% icon "plus" %}
  Add hours
</button>
```

### Server code

What your views, forms, URLs or settings provide for this element.

#### Formset

```python
# videos/forms.py
from django import forms

from .models import Chapter, Video

ChapterFormSet = forms.inlineformset_factory(
    Video, Chapter, fields=["title", "starts_at"], extra=0, can_delete=True,
)


# videos/views.py
from django.shortcuts import get_object_or_404, redirect, render

from .forms import ChapterFormSet
from .models import Video


def edit_chapters(request, pk):
    video = get_object_or_404(Video, pk=pk)
    formset = ChapterFormSet(request.POST or None, instance=video, prefix="chapters")
    if request.method == "POST" and formset.is_valid():
        formset.save()
        return redirect("video-detail", pk=video.pk)
    # Template: {{ formset.management_form }}, one [data-orca-row] per form, and a <template id="chapter-row">
    # holding {{ formset.empty_form }} (its names contain __prefix__). The add-row button points at it with
    # data-orca-add-row="chapter-row" and data-orca-total="id_chapters-TOTAL_FORMS".
    return render(request, "videos/chapters.html", {"video": video, "formset": formset})
```

**Classes:** `.orca-button--ghost`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Practical UI R02: Ask only for useful, necessary information; Fitts's law: big, close, well-spaced targets are faster and safer; Practical UI B10: Name the action clearly

**ORCA guide items covered:** Add-row button

---

## Remove-row button

`id: remove-row-button` · level: complex components · source: ORCA

An icon button that removes its row; named after the row and announced when used.

Built from: `icon-button`, `icon`

Composition: An icon button that removes its row; named after the row and announced when used. Remove-row button is a complex component composed of 2 primitives: Icon button and Icon. It is complex rather than simple because it needs orca.js (data-orca-remove-row).

```mermaid
classDiagram
  direction LR
  class n0["Remove-row button"] {
    <<complex component>>
  }
  class n1["Icon button"] {
    <<primitive>>
  }
  class n2["Icon"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
```

### General description

A remove-row button deletes one row from a repeating group of fields. It is usually a small icon button at the end of the row.

#### Use cases

- Deleting a time span from a schedule.
- Removing an extra contact or reminder.
- Trimming any repeated set of fields.

#### When not to use it

- Do not use it for deleting important records; use a delete button with confirmation.
- Do not use it for the only required row.

#### Best practices

- Give it a name saying which row it removes.
- Move focus to a sensible place afterwards.
- Announce the removal to screen readers.
- Make it big enough to tap.

### When to use

- The end of every removable row.

### How to use

- `<button class="orca-icon-button" type="button" aria-label="Remove Monday 08:00 to 12:00" data-orca-remove-row>{% icon "delete" %}</button>`.
- With Django formsets, tick the row's `-DELETE` checkbox and hide the row instead of removing it.
- Focus moves to the next row; the removal is announced.

#### Example: Remove

```django
<button class="orca-icon-button" type="button" aria-label="Remove Monday 08:00 to 12:00" data-orca-remove-row>
  {% icon "delete" %}
</button>
```

**Classes:** `.orca-icon-button`

**Tokens:** `--orca-control-md`, `--orca-border-width`, `--orca-radius-none`, `--orca-icon`, `--orca-duration-snap`, `--orca-ease-in`, `--orca-bg-hover`, `--orca-bg-active`, `--orca-opacity-disabled`, `--orca-control-lg`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Doherty threshold: respond within 400 ms; show progress for anything slower; Hick's law: fewer, clearer choices mean faster decisions

**ORCA guide items covered:** Remove-row button

---

## Weekly availability editor

`id: weekly-availability-editor` · level: complex components · source: ORCA

Each weekday with an open switch and one or more time spans, to set opening hours or availability.

Built from: `add-row-button`, `text-input`, `schedule-row`, `switch`

Composition: Each weekday with an open switch and one or more time spans, to set opening hours or availability. Weekly availability editor is a complex component composed of 4 parts: Add-row button, Text input, Schedule row and Switch. Add-row button, Text input, Schedule row and Switch come one or more times (1..*). Add-row button is itself composed of Button and Icon. Schedule row is itself composed of Select (native), Time input, Remove-row button and Error text. Icon is used by more than one part, so it is drawn once, with a composition from each part that owns it. It is complex rather than simple because it needs orca.js (data-orca-add-row and 3 more), server code and the complex components Add-row button, Schedule row and Remove-row button. Altogether it comes down to 8 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Weekly availability editor"] {
    <<complex component>>
  }
  class n1["Add-row button"] {
    <<complex component>>
  }
  class n2["Button"] {
    <<primitive>>
  }
  class n3["Icon"] {
    <<primitive>>
  }
  class n4["Text input"] {
    <<primitive>>
  }
  class n5["Schedule row"] {
    <<complex component>>
  }
  class n6["Select (native)"] {
    <<primitive>>
  }
  class n7["Time input"] {
    <<primitive>>
  }
  class n8["Remove-row button"] {
    <<complex component>>
  }
  class n9["Icon button"] {
    <<primitive>>
  }
  class n10["Error text"] {
    <<primitive>>
  }
  class n11["Switch"] {
    <<primitive>>
  }
  n0 *-- "1..*" n1
  n1 *-- "1" n2
  n1 *-- "1" n3
  n0 *-- "1..*" n4
  n0 *-- "1..*" n5
  n5 *-- "0..1" n6
  n5 *-- "1..*" n7
  n5 *-- "1" n8
  n8 *-- "1" n9
  n8 *-- "1" n3
  n5 *-- "0..1" n10
  n0 *-- "1..*" n11
```

### General description

A form where each day of the week can be switched on or off and given one or more time ranges. It sets when a place is open or a person is available.

#### Use cases

- Setting a shop's opening hours.
- Letting staff or contractors set when they can work.
- Defining when a service accepts bookings.
- Setting a recording or maintenance schedule.

#### When not to use it

- Single dates such as holidays: use a separate list of exceptions.
- Hours that are the same every day: use a simpler start and end form.

#### Best practices

- Allow several time ranges per day for lunch breaks and split shifts.
- Show errors such as overlapping or reversed times on the row they affect.
- Show the timezone the hours apply to.
- Offer a shortcut to copy one day's hours to others.

### When to use

- Opening hours of a site, a person's availability, video recording schedules.

### When not to use

- One-off dates: use the exception and holiday editor.

### How to use

- `<div class="orca-week-editor">` with one `.orca-week-editor__day` per weekday: a switch and name, then `.orca-week-editor__spans` holding schedule rows and an 'Add hours' button.
- Offer 'Copy Monday to weekdays' when most days match. Validate on the server (end after start, no overlaps) and show the overlap warning on the row.
- Store spans as `(weekday, start, end)` in the site's timezone, and show it.

#### Example: Opening hours

```django
<div class="orca-week-editor" style="max-width: 40rem">
  <div class="orca-week-editor__day">
    <span class="orca-week-editor__name"><label class="orca-switch"><input type="checkbox" role="switch" checked aria-label="Open on Monday"><span class="orca-switch__track"></span></label> Monday</span>
    <div class="orca-week-editor__spans">
      <div class="orca-schedule" id="we-mon">
        <div class="orca-schedule-row" data-orca-row>
          <input class="orca-input" type="time" value="08:00" aria-label="Monday span 1 opens">
          <span class="orca-schedule-row__sep" aria-hidden="true">–</span>
          <input class="orca-input" type="time" value="12:00" aria-label="Monday span 1 closes">
          <button class="orca-icon-button" type="button" aria-label="Remove Monday 08:00 to 12:00" data-orca-remove-row>
            {% icon "delete" %}
          </button>
        </div>
        <div class="orca-schedule-row" data-orca-row>
          <input class="orca-input" type="time" value="13:00" aria-label="Monday span 2 opens">
          <span class="orca-schedule-row__sep" aria-hidden="true">–</span>
          <input class="orca-input" type="time" value="18:00" aria-label="Monday span 2 closes">
          <button class="orca-icon-button" type="button" aria-label="Remove Monday 13:00 to 18:00" data-orca-remove-row>
            {% icon "delete" %}
          </button>
        </div>
      </div>
      <button class="orca-button orca-button--ghost orca-button--dense" type="button" data-orca-add-row="we-tpl" aria-controls="we-mon">
        {% icon "plus" %}
        Add hours
      </button>
    </div>
  </div>
  <div class="orca-week-editor__day">
    <span class="orca-week-editor__name"><label class="orca-switch"><input type="checkbox" role="switch" checked aria-label="Open on Tuesday"><span class="orca-switch__track"></span></label> Tuesday</span>
    <div class="orca-week-editor__spans">
      <div class="orca-schedule" id="we-tue">
        <div class="orca-schedule-row" data-orca-row>
          <input class="orca-input" type="time" value="08:00" aria-label="Tuesday span 1 opens">
          <span class="orca-schedule-row__sep" aria-hidden="true">–</span>
          <input class="orca-input" type="time" value="12:00" aria-label="Tuesday span 1 closes">
          <button class="orca-icon-button" type="button" aria-label="Remove Tuesday 08:00 to 12:00" data-orca-remove-row>
            {% icon "delete" %}
          </button>
        </div>
        <div class="orca-schedule-row" data-orca-row>
          <input class="orca-input" type="time" value="13:00" aria-label="Tuesday span 2 opens">
          <span class="orca-schedule-row__sep" aria-hidden="true">–</span>
          <input class="orca-input" type="time" value="18:00" aria-label="Tuesday span 2 closes">
          <button class="orca-icon-button" type="button" aria-label="Remove Tuesday 13:00 to 18:00" data-orca-remove-row>
            {% icon "delete" %}
          </button>
        </div>
      </div>
      <button class="orca-button orca-button--ghost orca-button--dense" type="button" data-orca-add-row="we-tpl" aria-controls="we-tue">
        {% icon "plus" %}
        Add hours
      </button>
    </div>
  </div>
  <div class="orca-week-editor__day">
    <span class="orca-week-editor__name"><label class="orca-switch"><input type="checkbox" role="switch" checked aria-label="Open on Wednesday"><span class="orca-switch__track"></span></label> Wednesday</span>
    <div class="orca-week-editor__spans">
      <div class="orca-schedule" id="we-wed">
        <div class="orca-schedule-row" data-orca-row>
          <input class="orca-input" type="time" value="08:00" aria-label="Wednesday span 1 opens">
          <span class="orca-schedule-row__sep" aria-hidden="true">–</span>
          <input class="orca-input" type="time" value="12:00" aria-label="Wednesday span 1 closes">
          <button class="orca-icon-button" type="button" aria-label="Remove Wednesday 08:00 to 12:00" data-orca-remove-row>
            {% icon "delete" %}
          </button>
        </div>
        <div class="orca-schedule-row" data-orca-row>
          <input class="orca-input" type="time" value="13:00" aria-label="Wednesday span 2 opens">
          <span class="orca-schedule-row__sep" aria-hidden="true">–</span>
          <input class="orca-input" type="time" value="18:00" aria-label="Wednesday span 2 closes">
          <button class="orca-icon-button" type="button" aria-label="Remove Wednesday 13:00 to 18:00" data-orca-remove-row>
            {% icon "delete" %}
          </button>
        </div>
      </div>
      <button class="orca-button orca-button--ghost orca-button--dense" type="button" data-orca-add-row="we-tpl" aria-controls="we-wed">
        {% icon "plus" %}
        Add hours
      </button>
    </div>
  </div>
  <div class="orca-week-editor__day">
    <span class="orca-week-editor__name"><label class="orca-switch"><input type="checkbox" role="switch" checked aria-label="Open on Thursday"><span class="orca-switch__track"></span></label> Thursday</span>
    <div class="orca-week-editor__spans">
      <div class="orca-schedule" id="we-thu">
        <div class="orca-schedule-row" data-orca-row>
          <input class="orca-input" type="time" value="08:00" aria-label="Thursday span 1 opens">
          <span class="orca-schedule-row__sep" aria-hidden="true">–</span>
          <input class="orca-input" type="time" value="12:00" aria-label="Thursday span 1 closes">
          <button class="orca-icon-button" type="button" aria-label="Remove Thursday 08:00 to 12:00" data-orca-remove-row>
            {% icon "delete" %}
          </button>
        </div>
        <div class="orca-schedule-row" data-orca-row>
          <input class="orca-input" type="time" value="13:00" aria-label="Thursday span 2 opens">
          <span class="orca-schedule-row__sep" aria-hidden="true">–</span>
          <input class="orca-input" type="time" value="18:00" aria-label="Thursday span 2 closes">
          <button class="orca-icon-button" type="button" aria-label="Remove Thursday 13:00 to 18:00" data-orca-remove-row>
            {% icon "delete" %}
          </button>
        </div>
      </div>
      <button class="orca-button orca-button--ghost orca-button--dense" type="button" data-orca-add-row="we-tpl" aria-controls="we-thu">
        {% icon "plus" %}
        Add hours
      </button>
    </div>
  </div>
  <div class="orca-week-editor__day">
    <span class="orca-week-editor__name"><label class="orca-switch"><input type="checkbox" role="switch" checked aria-label="Open on Friday"><span class="orca-switch__track"></span></label> Friday</span>
    <div class="orca-week-editor__spans">
      <div class="orca-schedule" id="we-fri">
        <div class="orca-schedule-row" data-orca-row>
          <input class="orca-input" type="time" value="08:00" aria-label="Friday span 1 opens">
          <span class="orca-schedule-row__sep" aria-hidden="true">–</span>
          <input class="orca-input" type="time" value="12:00" aria-label="Friday span 1 closes">
          <button class="orca-icon-button" type="button" aria-label="Remove Friday 08:00 to 12:00" data-orca-remove-row>
            {% icon "delete" %}
          </button>
        </div>
        <div class="orca-schedule-row" data-orca-row>
          <input class="orca-input" type="time" value="13:00" aria-label="Friday span 2 opens">
          <span class="orca-schedule-row__sep" aria-hidden="true">–</span>
          <input class="orca-input" type="time" value="18:00" aria-label="Friday span 2 closes">
          <button class="orca-icon-button" type="button" aria-label="Remove Friday 13:00 to 18:00" data-orca-remove-row>
            {% icon "delete" %}
          </button>
        </div>
      </div>
      <button class="orca-button orca-button--ghost orca-button--dense" type="button" data-orca-add-row="we-tpl" aria-controls="we-fri">
        {% icon "plus" %}
        Add hours
      </button>
    </div>
  </div>
  <div class="orca-week-editor__day">
    <span class="orca-week-editor__name"><label class="orca-switch"><input type="checkbox" role="switch" checked aria-label="Open on Saturday"><span class="orca-switch__track"></span></label> Saturday</span>
    <div class="orca-week-editor__spans">
      <div class="orca-schedule" id="we-sat">
        <div class="orca-schedule-row" data-orca-row>
          <input class="orca-input" type="time" value="09:00" aria-label="Saturday span 1 opens">
          <span class="orca-schedule-row__sep" aria-hidden="true">–</span>
          <input class="orca-input" type="time" value="13:00" aria-label="Saturday span 1 closes">
          <button class="orca-icon-button" type="button" aria-label="Remove Saturday 09:00 to 13:00" data-orca-remove-row>
            {% icon "delete" %}
          </button>
        </div>
      </div>
      <button class="orca-button orca-button--ghost orca-button--dense" type="button" data-orca-add-row="we-tpl" aria-controls="we-sat">
        {% icon "plus" %}
        Add hours
      </button>
    </div>
  </div>
  <div class="orca-week-editor__day">
    <span class="orca-week-editor__name"><label class="orca-switch"><input type="checkbox" role="switch"  aria-label="Open on Sunday"><span class="orca-switch__track"></span></label> Sunday</span>
    <div class="orca-week-editor__spans">
      <div class="orca-schedule" id="we-sun">
        <span class="orca-week-editor__closed">Closed</span>
      </div>
    </div>
  </div>
</div>
<template id="we-tpl">
  <div class="orca-schedule-row" data-orca-row>
    <input class="orca-input" type="time" aria-label="Opens">
    <span class="orca-schedule-row__sep" aria-hidden="true">–</span>
    <input class="orca-input" type="time" aria-label="Closes">
    <button class="orca-icon-button" type="button" aria-label="Remove row" data-orca-remove-row>
      {% icon "delete" %}
    </button>
  </div>
</template>
```

### Server code

What your views, forms, URLs or settings provide for this element.

#### Formset

```python
# videos/forms.py
from django import forms

from .models import Availability, Video

AvailabilityFormSet = forms.inlineformset_factory(
    Video, Availability, fields=["weekday", "starts", "ends"], extra=0, can_delete=True,
)


# videos/views.py
from django.shortcuts import get_object_or_404, redirect, render

from .forms import AvailabilityFormSet
from .models import Video


def edit_availabilitys(request, pk):
    video = get_object_or_404(Video, pk=pk)
    formset = AvailabilityFormSet(request.POST or None, instance=video, prefix="availabilitys")
    if request.method == "POST" and formset.is_valid():
        formset.save()
        return redirect("video-detail", pk=video.pk)
    # Template: {{ formset.management_form }}, one [data-orca-row] per form, and a <template id="availability-row">
    # holding {{ formset.empty_form }} (its names contain __prefix__). The add-row button points at it with
    # data-orca-add-row="availability-row" and data-orca-total="id_availabilitys-TOTAL_FORMS".
    return render(request, "videos/availabilitys.html", {"video": video, "formset": formset})
```

**Classes:** `.orca-week-editor`, `.orca-week-editor__day`, `.orca-week-editor__name`, `.orca-week-editor__spans`, `.orca-week-editor__closed`

**Tokens:** `--orca-space-8`, `--orca-space-16`, `--orca-space-12`, `--orca-hairline`, `--orca-border-weak`, `--orca-control-md`, `--orca-type-body-strong`, `--orca-text-muted`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Tesler's law: move unavoidable complexity from the user to the system; Practical UI R21: Validate after leaving a field when context matters; Practical UI L09: Set spacing by relationship

**ORCA guide items covered:** Weekly availability editor

---

## Working-hours editor

`id: working-hours-editor` · level: complex components · source: ORCA

A compact editor for regular hours: working days, one start and end time, a break and the timezone.

Built from: `weekday-toggle`, `time-range-input`, `form-stack`, `muted-text`, `small-text`, `sr-only`, `text-link`, `form-actions`

Composition: A compact editor for regular hours: working days, one start and end time, a break and the timezone. Working-hours editor is a complex component composed of 8 parts: Weekday toggle, Time-range input (start and end), Form stack, Muted text, Small text, Screen-reader-only text, Text link and Form actions. Screen-reader-only text comes one or more times (1..*); every other part is there exactly once (1). Time-range input (start and end) is itself composed of Time input, Duration label and Form field. Form stack is itself composed of Form field. Form actions is itself composed of Button. Form field is used by more than one part, so it is drawn once, with a composition from each part that owns it. It is complex rather than simple because it needs orca.js (data-orca-range-output) and the complex component Time-range input (start and end). Altogether it comes down to 16 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Working-hours editor"] {
    <<complex component>>
  }
  class n1["Weekday toggle"] {
    <<primitive>>
  }
  class n2["Time-range input (start and end)"] {
    <<complex component>>
  }
  class n3["Time input"] {
    <<primitive>>
  }
  class n4["Duration label"] {
    <<primitive>>
  }
  class n5["Form field"] {
    <<simple component>>
  }
  class n6["Label"] {
    <<primitive>>
  }
  class n7["Required marker"] {
    <<primitive>>
  }
  class n8["Help text"] {
    <<primitive>>
  }
  class n9["Error text"] {
    <<primitive>>
  }
  class n10["Text input"] {
    <<primitive>>
  }
  class n11["Select (native)"] {
    <<primitive>>
  }
  class n12["Textarea"] {
    <<primitive>>
  }
  class n13["Icon"] {
    <<primitive>>
  }
  class n14["Form stack"] {
    <<simple component>>
  }
  class n15["Muted text"] {
    <<primitive>>
  }
  class n16["Small text"] {
    <<primitive>>
  }
  class n17["Screen-reader-only text"] {
    <<primitive>>
  }
  class n18["Text link"] {
    <<primitive>>
  }
  class n19["Form actions"] {
    <<simple component>>
  }
  class n20["Button"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
  n2 *-- "1..*" n3
  n2 *-- "1" n4
  n2 *-- "1..*" n5
  n5 *-- "1" n6
  n5 *-- "0..1" n7
  n5 *-- "0..1" n8
  n5 *-- "0..1" n9
  n5 *-- "0..1" n10
  n5 *-- "0..1" n11
  n5 *-- "0..1" n12
  n5 *-- "0..1" n13
  n0 *-- "1" n14
  n14 *-- "1..*" n5
  n0 *-- "1" n15
  n0 *-- "1" n16
  n0 *-- "1..*" n17
  n0 *-- "1" n18
  n0 *-- "1" n19
  n19 *-- "1..*" n20
```

### General description

A short form for regular working hours: which days, one start and end time, an optional break and a timezone. It suits hours that repeat every working day.

#### Use cases

- Setting a person's standard working week.
- Defining a team's core hours.
- Setting default hours for a new account or location.

#### When not to use it

- Hours that differ by day: use a day-by-day editor.
- One-off changes like holidays: use an exceptions list.

#### Best practices

- Preselect the most common days and times.
- Write the result out in words so people can check it.
- Always ask for or show the timezone.
- Link to a per-day option for unusual weeks.

### When to use

- Standard hours of a person or team, or any days that share the same hours.

### When not to use

- Hours that differ by day: use the weekly availability editor.

### How to use

- A form stack with the weekday selector, a time range input, an optional break range and the timezone selector, then a summary line ('Monday to Friday, 08:00–17:00, Paris time').
- Offer 'Different hours per day' as a link to the weekly editor.

#### Example: Working hours

```django
<form class="orca-form-stack" style="max-width: 30rem" onsubmit="return false">
  <fieldset class="orca-weekday-toggles">
    <legend class="orca-label">Working days</legend>
    {% for d in "MTWTFSS" %}
      <label class="orca-weekday">
        <input type="checkbox" {% if forloop.counter < 6 %}checked{% endif %}>
        <span aria-hidden="true">{{ d }}</span>
        <span class="orca-sr-only">
          {% cycle "Monday" "Tuesday" "Wednesday" "Thursday" "Friday" "Saturday" "Sunday" %}
        </span>
      </label>
    {% endfor %}
  </fieldset>
  <fieldset class="orca-inline-fields">
    <legend class="orca-label">Hours</legend>
    <div class="orca-field">
      <label class="orca-label" for="wh-a">Start</label>
      <input class="orca-input" type="time" id="wh-a" value="08:00">
    </div>
    <span class="orca-inline-fields__sep" aria-hidden="true">–</span>
    <div class="orca-field">
      <label class="orca-label" for="wh-b">End</label>
      <input class="orca-input" type="time" id="wh-b" value="17:00">
    </div>
    <p class="orca-inline-fields__note orca-duration-label" data-orca-range-output aria-live="polite">9 h</p>
  </fieldset>
  <div class="orca-field">
    <label class="orca-label" for="wh-tz">Timezone</label>
    <div class="orca-help" id="wh-tz-help">Hours are in this zone.</div>
    <select class="orca-select" id="wh-tz" aria-describedby="wh-tz-help">
      <option>Europe/Paris</option>
      <option>Europe/London</option>
    </select>
  </div>
  <p class="orca-small orca-muted">Monday to Friday, 08:00–17:00, Paris time. <a class="orca-link" href="#">Different hours per day</a></p>
  <div class="orca-form-actions">
    <button class="orca-button orca-button--primary" type="submit">Save hours</button>
  </div>
</form>
```

**Classes:** `.orca-form-stack`

**Tokens:** `--orca-space-24`

**Principles applied:** Hick's law: fewer, clearer choices mean faster decisions; Tesler's law: move unavoidable complexity from the user to the system

**ORCA guide items covered:** Working-hours editor

---

## Recurrence editor

`id: recurrence-editor` · level: complex components · source: ORCA

Repeat rules for an event or task: frequency, interval, days, end and a plain-language summary.

Built from: `recurrence-selector`

Composition: Repeat rules for an event or task: frequency, interval, days, end and a plain-language summary. Recurrence editor is a complex component composed of 1 complex component: Recurrence selector. Recurrence selector is itself composed of Recurrence select, Weekday toggle, Choice group, Muted text, Small text and 2 more. Label and Help text are used by more than one part, so each is drawn once, with a composition from each part that owns one. It is complex rather than simple because it needs orca.js (data-orca-reveal and data-orca-reveal-value) and the complex component Recurrence selector. Altogether it comes down to 15 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Recurrence editor"] {
    <<complex component>>
  }
  class n1["Recurrence selector"] {
    <<complex component>>
  }
  class n2["Recurrence select"] {
    <<primitive>>
  }
  class n3["Weekday toggle"] {
    <<primitive>>
  }
  class n4["Choice group"] {
    <<simple component>>
  }
  class n5["Radio"] {
    <<primitive>>
  }
  class n6["Checkbox"] {
    <<primitive>>
  }
  class n7["Label"] {
    <<primitive>>
  }
  class n8["Help text"] {
    <<primitive>>
  }
  class n9["Muted text"] {
    <<primitive>>
  }
  class n10["Small text"] {
    <<primitive>>
  }
  class n11["Screen-reader-only text"] {
    <<primitive>>
  }
  class n12["Form field"] {
    <<simple component>>
  }
  class n13["Required marker"] {
    <<primitive>>
  }
  class n14["Error text"] {
    <<primitive>>
  }
  class n15["Text input"] {
    <<primitive>>
  }
  class n16["Select (native)"] {
    <<primitive>>
  }
  class n17["Textarea"] {
    <<primitive>>
  }
  class n18["Icon"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n1 *-- "1..*" n2
  n1 *-- "1" n3
  n1 *-- "1" n4
  n4 *-- "0..*" n5
  n4 *-- "0..*" n6
  n4 *-- "1" n7
  n4 *-- "0..1" n8
  n1 *-- "1" n9
  n1 *-- "1" n10
  n1 *-- "1..*" n11
  n1 *-- "1" n12
  n12 *-- "1" n7
  n12 *-- "0..1" n13
  n12 *-- "0..1" n8
  n12 *-- "0..1" n14
  n12 *-- "0..1" n15
  n12 *-- "0..1" n16
  n12 *-- "0..1" n17
  n12 *-- "0..1" n18
```

### General description

A control for making an event, task or report repeat. People pick how often, on which days and when it stops, and see the rule in plain words.

#### Use cases

- Repeating meetings or appointments.
- Scheduling recurring tasks and reminders.
- Setting up reports that send on a schedule.
- Repeating payments or deadlines.

#### When not to use it

- Events that happen once: a plain date picker is enough.
- Irregular dates that follow no pattern: list the dates individually.

#### Best practices

- Offer common presets such as daily or weekly before a custom option.
- Summarise the rule in a sentence, for example 'Every 2 weeks on Monday'.
- Show the next few dates so mistakes are easy to spot.
- Always give a clear way to end the repeat.

### When to use

- Events, reminders, tasks and reports that repeat.

### How to use

- Start with the recurrence selector (presets plus Custom…). Custom reveals interval, weekdays (weekly), day-of-month or weekday-of-month (monthly) and the end (never, on a date, after N times).
- Store as an RFC 5545 RRULE; show the next three dates as a check.

#### Example: Repeat

```django
<div class="orca-field" style="max-width: 30rem">
  <label class="orca-label" for="re-sel">Repeat</label>
  <select class="orca-select" id="re-sel" data-orca-reveal="re-custom" data-orca-reveal-value="custom">
    <option>Does not repeat</option>
    <option>Daily</option>
    <option>Weekly on Friday</option>
    <option value="custom" selected>Custom…</option>
  </select>
  <div class="orca-recurrence__custom" id="re-custom">
    <div class="orca-row">
      <label for="re-n">Every</label>
      <input class="orca-input orca-input--w4" id="re-n" type="number" min="1" value="2">
      <select class="orca-select" aria-label="Unit" style="width: auto">
        <option>days</option>
        <option selected>weeks</option>
        <option>months</option>
      </select>
    </div>
    <fieldset class="orca-weekday-toggles">
      <legend class="orca-label">On</legend>
      {% for d in "MTWTFSS" %}
        <label class="orca-weekday">
          <input type="checkbox" {% if forloop.counter == 1 or forloop.counter == 4 %}checked{% endif %}>
          <span aria-hidden="true">{{ d }}</span>
          <span class="orca-sr-only">
            {% cycle "Monday" "Tuesday" "Wednesday" "Thursday" "Friday" "Saturday" "Sunday" %}
          </span>
        </label>
      {% endfor %}
    </fieldset>
    <fieldset class="orca-choice-group">
      <legend class="orca-label">Ends</legend>
      <div class="orca-choice-group__items">
        <label class="orca-radio"><input type="radio" name="re-end"><span class="orca-radio__dot"></span>Never</label>
        <label class="orca-radio"><input type="radio" name="re-end" checked><span class="orca-radio__dot"></span>After 10 times</label>
      </div>
    </fieldset>
    <p class="orca-small orca-muted" aria-live="polite">Every 2 weeks on Monday and Thursday, 10 times. Next: 9, 12 and 23 November.</p>
  </div>
</div>
```

**Classes:** `.orca-recurrence__custom`

**Tokens:** `--orca-space-16`, `--orca-space-12`, `--orca-bg-alt`

**Principles applied:** Hick's law: fewer, clearer choices mean faster decisions; Practical UI R22: Live feedback only when it helps; Tesler's law: move unavoidable complexity from the user to the system

**ORCA guide items covered:** Recurrence editor

---

## Time-off editor

`id: time-off-editor` · level: complex components · source: ORCA

A time-off request form (type, dates, half days, note) beside the person's balance and existing requests.

Built from: `date-range-picker`, `time-off-entry`, `form-stack`

Composition: A time-off request form (type, dates, half days, note) beside the person's balance and existing requests. Time-off editor is a complex component composed of 3 parts: Date-range picker, Time-off entry and Form stack. Date-range picker is itself composed of Date input and Form field. Time-off entry is itself composed of Avatar, Date label and Status chip (planned, in progress, done, overdue). Form stack is itself composed of Form field. Form field is used by more than one part, so it is drawn once, with a composition from each part that owns it. It is complex rather than simple because it needs orca.js (data-orca-range and data-orca-range-output), server code and the complex component Date-range picker. Altogether it comes down to 12 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Time-off editor"] {
    <<complex component>>
  }
  class n1["Date-range picker"] {
    <<complex component>>
  }
  class n2["Date input"] {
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
  class n12["Time-off entry"] {
    <<simple component>>
  }
  class n13["Avatar"] {
    <<primitive>>
  }
  class n14["Date label"] {
    <<primitive>>
  }
  class n15["Status chip (planned, in progress, done, overdue)"] {
    <<simple component>>
  }
  class n16["Chip"] {
    <<primitive>>
  }
  class n17["Form stack"] {
    <<simple component>>
  }
  n0 *-- "1" n1
  n1 *-- "1..*" n2
  n1 *-- "1..*" n3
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
  n12 *-- "1..*" n14
  n12 *-- "1" n15
  n15 *-- "1" n16
  n0 *-- "1" n17
  n17 *-- "1..*" n3
```

### General description

A form for requesting leave, shown with the person's remaining balance and their existing requests. It can also let managers approve or decline.

#### Use cases

- Requesting holiday, sick leave or training days.
- Managers approving or declining leave.
- Showing a person's leave history and balance.

#### When not to use it

- Rostering who works when: use a schedule or roster view.
- Recording hours worked: use a timesheet.

#### Best practices

- Show the remaining balance and how many days the request uses before sending.
- Support half days at the start and end.
- Show each request's status clearly, with a word and not only colour.
- Tell people what happens next after they send.

### When to use

- Holiday, sick leave and training requests; approving them.

### How to use

- A form stack: type (radio cards or select), date range picker, 'Half day' options for the first and last day, an optional note, and a live summary ('3 working days, 22 left').
- Below, time-off entries with status chips; managers get Approve and Decline on each.

#### Example: Request time off

```django
<div class="orca-stack" style="max-width: 32rem">
  <form class="orca-form-stack" onsubmit="return false">
    <div class="orca-field">
      <label class="orca-label" for="to-type">Type</label>
      <select class="orca-select" id="to-type">
        <option>Holiday</option>
        <option>Sick leave</option>
        <option>Training</option>
      </select>
    </div>
    <fieldset class="orca-inline-fields" data-orca-range>
      <legend class="orca-label">Dates</legend>
      <div class="orca-field">
        <label class="orca-label" for="to-a">From</label>
        <input class="orca-input" type="date" id="to-a" value="2026-11-16">
      </div>
      <span class="orca-inline-fields__sep" aria-hidden="true">–</span>
      <div class="orca-field">
        <label class="orca-label" for="to-b">To</label>
        <input class="orca-input" type="date" id="to-b" value="2026-11-18">
      </div>
      <p class="orca-inline-fields__note" data-orca-range-output aria-live="polite">3 days</p>
    </fieldset>
    <p class="orca-small">3 working days. <strong>22 days left</strong> after this request.</p>
    <div class="orca-form-actions">
      <button class="orca-button orca-button--primary" type="submit">Send request</button>
    </div>
  </form>
  <div class="orca-time-off">
    <span class="orca-avatar orca-avatar--s" aria-hidden="true">GH</span>
    <div class="orca-time-off__body">
      <span>Holiday</span>
      <span class="orca-time-off__meta"><time class="orca-date" datetime="2026-10-02">2–6 October</time> · 5 days</span>
    </div>
    <span class="orca-chip orca-chip--done">Approved</span>
  </div>
</div>
```

### Server code

What your views, forms, URLs or settings provide for this element.

#### Form

```python
# videos/forms.py
from django import forms


class PeriodForm(forms.Form):
    start = forms.DateField(label="From")
    end = forms.DateField(label="To")

    def clean(self):
        data = super().clean()
        if data.get("start") and data.get("end") and data["end"] < data["start"]:
            self.add_error("end", "Choose an end date on or after the start date.")
        return data


# videos/views.py
import datetime as dt

from django.utils import timezone


def period(request):
    """The chosen period from ?start=…&end=…, the last 7 days by default."""
    form = PeriodForm(request.GET or None)
    if form.is_valid():
        return form.cleaned_data["start"], form.cleaned_data["end"]
    today = timezone.localdate()
    return today - dt.timedelta(days=6), today
```

**Classes:** `.orca-time-off`

**Tokens:** `--orca-space-8`, `--orca-space-16`, `--orca-hairline`, `--orca-border-weak`

**Principles applied:** Practical UI R22: Live feedback only when it helps; Peak–end rule: people judge an experience by its peak and its end

**ORCA guide items covered:** Time-off editor

---

## Resource scheduler

`id: resource-scheduler` · level: complex components · source: ORCA

Resources (people, rooms, videos) as rows on a time scale, with bookings as bars.

Built from: `event-card`, `avatar`

Composition: Resources (people, rooms, videos) as rows on a time scale, with bookings as bars. Resource scheduler is a complex component composed of 2 parts: Event card and Avatar. Event card and Avatar come one or more times (1..*). Event card is itself composed of Time label and Icon. It is complex rather than simple because it needs the orca_scheduler template tag to draw it from your data and server code. Altogether it comes down to 3 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Resource scheduler"] {
    <<complex component>>
  }
  class n1["Event card"] {
    <<simple component>>
  }
  class n2["Time label"] {
    <<primitive>>
  }
  class n3["Icon"] {
    <<primitive>>
  }
  class n4["Avatar"] {
    <<primitive>>
  }
  n0 *-- "1..*" n1
  n1 *-- "0..*" n2
  n1 *-- "0..1" n3
  n0 *-- "1..*" n4
```

### General description

A timeline grid with one row per person, room or item and bookings shown as bars along a time scale. It shows who or what is free when.

#### Use cases

- Assigning staff, rooms or vehicles to jobs.
- Seeing a team's day at a glance.
- Spotting gaps and double bookings.

#### When not to use it

- A single person's calendar: use a standard calendar view.
- Long lists of events without a time dimension: use a table.

#### Best practices

- Keep resource names visible while scrolling sideways.
- Label bars with a short title and the time.
- Make the time scale and current time easy to read.
- Allow horizontal scrolling on small screens rather than squeezing the grid.

### When to use

- Assigning installers, rooms or vehicles; seeing a team's day.

### How to use

- From your data: `{% orca_scheduler resources start_hour=8 end_hour=18 %}` places every booking; resources are `[{"name", "bookings": [events]}]`.
- By hand: `<div class="orca-scheduler" style="--orca-cols: 10">`: a corner and `.orca-scheduler__scale` of hours, then per resource `.orca-scheduler__who` and `.orca-scheduler__lane` with event cards placed by `--orca-start` and `--orca-span` (percentages of the day).
- Compute the percentages in the view: `(start - day_start) / (day_end - day_start)`; wrap in `.orca-table-wrap` to scroll on phones.

#### Example: Installers, Friday

```django
<div class="orca-table-wrap">
  <div class="orca-scheduler" style="--orca-cols: 10">
    <div class="orca-scheduler__corner"></div>
    <div class="orca-scheduler__scale">
      {% for h in "89" %}
        <span>0{{ h }}</span>
      {% endfor %}
      {% for h in "01234567" %}
        <span>1{{ h }}</span>
      {% endfor %}
    </div>
    <div class="orca-scheduler__who"><span class="orca-avatar orca-avatar--s" aria-hidden="true">AL</span>Ada Lovelace</div>
    <div class="orca-scheduler__lane">
      <a class="orca-event-card" href="#" style="--orca-event: var(--orca-chart-2); --orca-start: 20%; --orca-span: 15%">
        <span class="orca-event-card__title">Audit</span>
        <span class="orca-event-card__meta">10:00–11:30</span>
      </a>
      <a class="orca-event-card" href="#" style="--orca-event: var(--orca-chart-1); --orca-start: 60%; --orca-span: 15%">
        <span class="orca-event-card__title">Training</span>
        <span class="orca-event-card__meta">14:00–15:30</span>
      </a>
    </div>
    <div class="orca-scheduler__who"><span class="orca-avatar orca-avatar--s" aria-hidden="true">AT</span>Alan Turing</div>
    <div class="orca-scheduler__lane">
      <a class="orca-event-card" href="#" style="--orca-event: var(--orca-chart-5); --orca-start: 0%; --orca-span: 40%">
        <span class="orca-event-card__title">Install, Gate 1</span>
        <span class="orca-event-card__meta">08:00–12:00</span>
      </a>
    </div>
    <div class="orca-scheduler__who"><span class="orca-avatar orca-avatar--s" aria-hidden="true">GH</span>Grace Hopper</div>
    <div class="orca-scheduler__lane">
      <span class="orca-event-card orca-event-card--tentative" style="--orca-event: var(--orca-chart-8); --orca-start: 0%; --orca-span: 100%">
        <span class="orca-event-card__title">On holiday</span>
      </span>
    </div>
  </div>
</div>
```

### Server code

What your views, forms, URLs or settings provide for this element.

#### View

```python
# bookings/views.py
import datetime as dt

from django.utils import timezone
from django.views.generic import TemplateView

from .models import Booking, Room


class Scheduler(TemplateView):
    template_name = "orca/layouts/scheduler.html"

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        today = timezone.localdate()
        day = dt.date.fromisoformat(self.request.GET.get("day", today.isoformat()))
        bookings = Booking.objects.filter(starts_at__date=day)
        # One row per resource; its bookings are events (title, start, end, status, url).
        ctx["resources"] = [{"name": room.name, "url": room.get_absolute_url(),
                             "bookings": [{"title": b.title, "start": b.starts_at, "end": b.ends_at, "status": b.status}
                                          for b in bookings if b.room_id == room.pk]}
                            for room in Room.objects.all()]
        ctx.update(title="Rooms", start_hour=8, end_hour=18, period_title=day.strftime("%A %-d %B"),
                   prev_url=f"?day={day - dt.timedelta(days=1)}", next_url=f"?day={day + dt.timedelta(days=1)}",
                   today_url=f"?day={today}")
        return ctx
```

**Classes:** `.orca-scheduler`, `.orca-scheduler__corner`, `.orca-scheduler__scale`, `.orca-scheduler__who`, `.orca-scheduler__lane`

**Tokens:** `--orca-hairline`, `--orca-border`, `--orca-space-8`, `--orca-border-weak`, `--orca-space-4`, `--orca-type-label`, `--orca-text-muted`, `--orca-gridline`

**APIs:** `{% orca_scheduler resources=() start_hour=8 end_hour=18 %}` — Resource scheduler: resources as rows, bookings as cards placed by time (see calendar_views.scheduler_context).; `--orca-cols` — Sets the number of columns in the component's grid; the CSS default applies when unset.; `--orca-start` — Sets an item's offset from the start of the timeline track, as a percentage.; `--orca-span` — Sets the portion of the timeline track occupied by an item, as a percentage.

**Principles applied:** Practical UI L01: Group related information; Practical UI L09: Set spacing by relationship

**ORCA guide items covered:** Resource scheduler (resources by time)

---

## Event editor

`id: event-editor` · level: complex components · source: ORCA

The full event form: title, date and time (or all day), repeat, place, people, reminders, calendar and notes.

Built from: `form-stack`, `datetime-picker`, `conflict-warning`, `switch`, `form-actions`

Composition: The full event form: title, date and time (or all day), repeat, place, people, reminders, calendar and notes. Event editor is a complex component composed of 5 parts: Form stack, Date-time picker, Conflict warning, Switch and Form actions. Form stack is itself composed of Form field. Date-time picker is itself composed of Date input, Time input, Timezone label and Form field. Conflict warning is itself composed of Callout (info, success, warning, danger) and Button. Form actions adds its own parts, shown in the diagram. Form field, Icon and Button are used by more than one part, so each is drawn once, with a composition from each part that owns one. It is complex rather than simple because it needs server code. Altogether it comes down to 13 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Event editor"] {
    <<complex component>>
  }
  class n1["Form stack"] {
    <<simple component>>
  }
  class n2["Form field"] {
    <<simple component>>
  }
  class n3["Label"] {
    <<primitive>>
  }
  class n4["Required marker"] {
    <<primitive>>
  }
  class n5["Help text"] {
    <<primitive>>
  }
  class n6["Error text"] {
    <<primitive>>
  }
  class n7["Text input"] {
    <<primitive>>
  }
  class n8["Select (native)"] {
    <<primitive>>
  }
  class n9["Textarea"] {
    <<primitive>>
  }
  class n10["Icon"] {
    <<primitive>>
  }
  class n11["Date-time picker"] {
    <<simple component>>
  }
  class n12["Date input"] {
    <<primitive>>
  }
  class n13["Time input"] {
    <<primitive>>
  }
  class n14["Timezone label"] {
    <<primitive>>
  }
  class n15["Conflict warning"] {
    <<simple component>>
  }
  class n16["Callout (info, success, warning, danger)"] {
    <<simple component>>
  }
  class n17["Button"] {
    <<primitive>>
  }
  class n18["Switch"] {
    <<primitive>>
  }
  class n19["Form actions"] {
    <<simple component>>
  }
  n0 *-- "1" n1
  n1 *-- "1..*" n2
  n2 *-- "1" n3
  n2 *-- "0..1" n4
  n2 *-- "0..1" n5
  n2 *-- "0..1" n6
  n2 *-- "0..1" n7
  n2 *-- "0..1" n8
  n2 *-- "0..1" n9
  n2 *-- "0..1" n10
  n0 *-- "1" n11
  n11 *-- "1" n12
  n11 *-- "1" n13
  n11 *-- "1" n14
  n11 *-- "1..*" n2
  n0 *-- "1" n15
  n15 *-- "1" n16
  n16 *-- "1" n10
  n15 *-- "1..*" n17
  n0 *-- "1" n18
  n0 *-- "1" n19
  n19 *-- "1..*" n17
```

### General description

A full form for creating or changing a calendar event, with title, date and time, repeat, place, people, reminders and notes.

#### Use cases

- Creating a new event with all details.
- Changing an event's time, place or guests.
- Setting repeats and reminders.

#### When not to use it

- Simple events can be created with a quick-add field.
- Just viewing an event only needs a detail view.

#### Best practices

- Put title and time first, and optional fields after.
- Use sensible defaults for time, length and reminder.
- Warn about conflicts without blocking save.
- Keep Delete apart from Save.
- Label every field.

### When to use

- Creating or editing an event in full, on its own page or in a drawer.

### How to use

- A form stack: title (autofocus), date-time range with an 'All day' switch, recurrence selector, location, attendees (multi picker), reminders, calendar (select with colour), notes.
- Warn about conflicts inline (conflict warning) without blocking save. Put 'Save' and 'Cancel' at the bottom, with 'Delete' apart from them.

#### Example: New event

```django
<form class="orca-form-stack" style="max-width: 32rem" onsubmit="return false">
  <div class="orca-field">
    <label class="orca-label" for="ee-t">Title</label>
    <input class="orca-input" id="ee-t" value="Audit">
  </div>
  <fieldset class="orca-inline-fields">
    <legend class="orca-label">Starts</legend>
    <div class="orca-field">
      <label class="orca-label" for="ee-d">Date</label>
      <input class="orca-input" type="date" id="ee-d" value="2026-11-06">
    </div>
    <div class="orca-field">
      <label class="orca-label" for="ee-h">Time</label>
      <input class="orca-input" type="time" id="ee-h" value="10:00" step="900">
    </div>
    <abbr class="orca-tz orca-inline-fields__sep" title="Europe/Paris">CET</abbr>
  </fieldset>
  <label class="orca-switch">
    <input type="checkbox" role="switch">
    <span class="orca-switch__track"></span>
    <span>All day</span>
  </label>
  <div class="orca-field">
    <label class="orca-label" for="ee-r">Repeat</label>
    <select class="orca-select" id="ee-r">
      <option>Does not repeat</option>
      <option>Weekly on Friday</option>
    </select>
  </div>
  <div class="orca-field">
    <label class="orca-label" for="ee-l">Location <span class="orca-optional">(optional)</span></label>
    <input class="orca-input" id="ee-l" value="North building">
  </div>
  <div class="orca-callout orca-callout--caution" role="status">
    {% icon "warning" %}
    <p class="orca-callout__title">Overlaps Supplier call, 10:30–11:00</p>
  </div>
  <div class="orca-form-actions">
    <button class="orca-button orca-button--primary" type="submit">Save event</button>
    <button class="orca-button" type="button">Cancel</button>
  </div>
</form>
```

### Server code

What your views, forms, URLs or settings provide for this element.

#### Form

```python
# events/forms.py
from django import forms

from .models import Event


class EventForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = ["title", "starts_at", "ends_at", "all_day", "place", "calendar", "notes"]
        widgets = {"starts_at": forms.DateTimeInput(attrs={"type": "datetime-local"}, format="%Y-%m-%dT%H:%M"),
                   "ends_at": forms.DateTimeInput(attrs={"type": "datetime-local"}, format="%Y-%m-%dT%H:%M")}

    def clean(self):
        data = super().clean()
        if data.get("starts_at") and data.get("ends_at") and data["ends_at"] <= data["starts_at"]:
            self.add_error("ends_at", "Choose an end after the start.")
        return data
```

**Classes:** `.orca-form-stack`

**Tokens:** `--orca-space-24`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Practical UI F01: Design for a diverse audience; Practical UI F05: Build a design system with tokens and usage guidance; Tesler's law: move unavoidable complexity from the user to the system

**ORCA guide items covered:** Event editor

---
