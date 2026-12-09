# Scheduling and events

Editors for availability, working hours, recurrence, exceptions and time off, the resource scheduler and the event editor.

## Schedule row

`id: schedule-row` · level: complex components · source: ORCA

One line of a weekly schedule: day, start time, end time and a remove button.

Built from: `select`, `time-input`, `remove-row-button`

```mermaid
graph LR
  n0[["Schedule row<br/>complex component"]]
  n1("Select (native)<br/>primitive")
  n2("Time input<br/>primitive")
  n3[["Remove-row button<br/>complex component"]]
  n4("Icon button<br/>primitive")
  n0 --> n1
  n0 --> n2
  n0 --> n3
  n3 --> n4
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

**Classes:** `.orca-schedule`, `.orca-schedule-row`, `.orca-schedule-row__sep`, `.orca-schedule-row--invalid`, `.orca-schedule-row__msg`

**Principles applied:** Tesler's law: move unavoidable complexity from the user to the system; Jakob's law: work the way products people already know work; Postel's law: accept varied input, output reliable and accessible UI

**ORCA guide items covered:** Schedule row (day, start, end)

---

## Add-row button

`id: add-row-button` · level: complex components · source: ORCA

A ghost button that adds a row to a repeating group and focuses it.

Built from: `button`, `icon`

```mermaid
graph LR
  n0[["Add-row button<br/>complex component"]]
  n1("Button<br/>primitive")
  n2("Icon<br/>primitive")
  n0 --> n1
  n0 --> n2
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

**Principles applied:** Practical UI R02: Ask only for useful, necessary information; Fitts's law: big, close, well-spaced targets are faster and safer; Practical UI B10: Name the action clearly

**ORCA guide items covered:** Add-row button

---

## Remove-row button

`id: remove-row-button` · level: complex components · source: ORCA

An icon button that removes its row; named after the row and announced when used.

Built from: `icon-button`

```mermaid
graph LR
  n0[["Remove-row button<br/>complex component"]]
  n1("Icon button<br/>primitive")
  n0 --> n1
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

**Principles applied:** Doherty threshold: respond within 400 ms; show progress for anything slower; Hick's law: fewer, clearer choices mean faster decisions

**ORCA guide items covered:** Remove-row button

---

## Exception entry

`id: exception-entry` · level: complex components · source: ORCA

A one-day override of the usual schedule: date, new hours or Closed, and the reason.

Built from: `date-badge`, `badge`, `row-actions`

```mermaid
graph LR
  n0[["Exception entry<br/>complex component"]]
  n1["Date badge<br/>simple component"]
  n2("Month name<br/>primitive")
  n3("Day number<br/>primitive")
  n4("Weekday name<br/>primitive")
  n5("Badge<br/>primitive")
  n6[["Row actions<br/>complex component"]]
  n7("Icon button<br/>primitive")
  n8[["Dropdown menu<br/>complex component"]]
  n9("Button<br/>primitive")
  n10["Dropdown item<br/>simple component"]
  n11("Icon<br/>primitive")
  n12("Keyboard key<br/>primitive")
  n0 --> n1
  n1 --> n2
  n1 --> n3
  n1 --> n4
  n0 --> n5
  n0 --> n6
  n6 --> n7
  n6 --> n8
  n8 --> n9
  n8 --> n10
  n10 --> n11
  n10 --> n12
```

### General description

An exception entry records a single day that differs from the usual schedule, such as a holiday closure or special opening hours, with the reason.

#### Use cases

- Marking public holidays as closed.
- Setting special hours for an event day.
- Listing maintenance days.

#### When not to use it

- Do not use it for regular weekly changes; edit the weekly schedule.
- Do not use it for long absences; use a date range.

#### Best practices

- Show the date clearly.
- Give the reason in plain words.
- Sort entries by date.
- Let people edit or remove an entry.

### When to use

- Holidays, special openings, maintenance days.

### How to use

- `<div class="orca-exception">` with a date badge, `.orca-exception__body` (hours or 'Closed' badge + `.orca-exception__meta` reason) and row actions.

#### Example: Exceptions

```django
<div style="max-width: 30rem">
  <div class="orca-exception">
    <time class="orca-date-badge" datetime="2026-11-11">
      <span class="orca-date-badge__month">Nov</span>
      <span class="orca-date-badge__day">11</span>
      <span class="orca-date-badge__weekday">Wed</span>
    </time>
    <div class="orca-exception__body">
      <span>
        <span class="orca-badge orca-badge--grey">Closed</span>
      </span>
      <span class="orca-exception__meta">Armistice Day</span>
    </div>
    <button class="orca-icon-button orca-icon-button--sm" type="button" aria-label="Edit 11 November">
      {% icon "edit" %}
    </button>
  </div>
  <div class="orca-exception">
    <time class="orca-date-badge" datetime="2026-12-24">
      <span class="orca-date-badge__month">Dec</span>
      <span class="orca-date-badge__day">24</span>
      <span class="orca-date-badge__weekday">Thu</span>
    </time>
    <div class="orca-exception__body">
      <span class="orca-num">08:00–14:00</span>
      <span class="orca-exception__meta">Christmas Eve, short day</span>
    </div>
    <button class="orca-icon-button orca-icon-button--sm" type="button" aria-label="Edit 24 December">
      {% icon "edit" %}
    </button>
  </div>
</div>
```

**Classes:** `.orca-exception`, `.orca-exception__body`, `.orca-exception__meta`

**Principles applied:** Peak–end rule: people judge an experience by its peak and its end; Practical UI S06: Make essential content visible or discoverable

**ORCA guide items covered:** Exception entry (date override)

---

## Overlap warning

`id: overlap-warning` · level: complex components · source: ORCA

An inline message under a schedule row that overlaps another row.

Built from: `error-text`, `schedule-row`

```mermaid
graph LR
  n0[["Overlap warning<br/>complex component"]]
  n1("Error text<br/>primitive")
  n2[["Schedule row<br/>complex component"]]
  n3("Select (native)<br/>primitive")
  n4("Time input<br/>primitive")
  n5[["Remove-row button<br/>complex component"]]
  n6("Icon button<br/>primitive")
  n0 --> n1
  n0 --> n2
  n2 --> n3
  n2 --> n4
  n2 --> n5
  n5 --> n6
```

### General description

An overlap warning is a short message next to a schedule row saying its times overlap another row, so the person can fix it right there.

#### Use cases

- Checking opening hours rows while editing.
- Catching overlapping shifts.
- Validating time ranges in forms.

#### When not to use it

- Do not wait until the form is submitted to report it.
- Do not use it for unrelated errors; use normal field messages.

#### Best practices

- Show it next to the row it affects.
- Name the other row it overlaps.
- Tell people how to fix it.
- Connect it to the fields for screen readers.

### When to use

- Schedule editors, as rows change (after leaving the field).

### How to use

- A `.orca-error` (or caution `.orca-help` with the warning icon when allowed) as `.orca-schedule-row__msg` inside the row: 'Overlaps Monday 08:00–12:00. Change the start or remove one row.'
- Link it with `aria-describedby` from both time inputs.

#### Example: Overlap

```django
<p class="orca-error">
  {% icon "error" %}
  <span>Overlaps Monday 08:00–12:00. Change the start or remove one of the rows.</span>
</p>
```

**Classes:** `.orca-schedule-row__msg`

**Principles applied:** Practical UI R21: Validate after leaving a field when context matters; Practical UI W15: Help people recover from errors

**ORCA guide items covered:** Overlap warning

---

## Weekly availability editor

`id: weekly-availability-editor` · level: complex components · source: ORCA

Each weekday with an open switch and one or more time spans, to set opening hours or availability.

Built from: `add-row-button`, `toggle-field`, `overlap-warning`

```mermaid
graph LR
  n0[["Weekly availability editor<br/>complex component"]]
  n1[["Add-row button<br/>complex component"]]
  n2("Button<br/>primitive")
  n3("Icon<br/>primitive")
  n4["Toggle field<br/>simple component"]
  n5("Checkbox<br/>primitive")
  n6("Switch<br/>primitive")
  n7("Help text<br/>primitive")
  n8("Error text<br/>primitive")
  n9[["Overlap warning<br/>complex component"]]
  n10[["Schedule row<br/>complex component"]]
  n11("Select (native)<br/>primitive")
  n12("Time input<br/>primitive")
  n13[["Remove-row button<br/>complex component"]]
  n14("Icon button<br/>primitive")
  n0 --> n1
  n1 --> n2
  n1 --> n3
  n0 --> n4
  n4 --> n5
  n4 --> n6
  n4 --> n7
  n4 --> n8
  n0 --> n9
  n9 --> n8
  n9 --> n10
  n10 --> n11
  n10 --> n12
  n10 --> n13
  n13 --> n14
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

**Principles applied:** Tesler's law: move unavoidable complexity from the user to the system; Practical UI R21: Validate after leaving a field when context matters; Practical UI L09: Set spacing by relationship

**ORCA guide items covered:** Weekly availability editor

---

## Working-hours editor

`id: working-hours-editor` · level: complex components · source: ORCA

A compact editor for regular hours: working days, one start and end time, a break and the timezone.

Built from: `weekday-selector`, `time-range-input`, `timezone-selector`, `form-stack`

```mermaid
graph LR
  n0[["Working-hours editor<br/>complex component"]]
  n1["Weekday selector<br/>simple component"]
  n2("Weekday toggle<br/>primitive")
  n3("Tag<br/>primitive")
  n4[["Time-range input (start and end)<br/>complex component"]]
  n5("Time input<br/>primitive")
  n6("Duration label<br/>primitive")
  n7[["Timezone selector<br/>complex component"]]
  n8("Timezone select<br/>primitive")
  n9("Button<br/>primitive")
  n10["Form stack<br/>simple component"]
  n11["Form field<br/>simple component"]
  n12("Label<br/>primitive")
  n13("Required marker<br/>primitive")
  n14("Help text<br/>primitive")
  n15("Error text<br/>primitive")
  n16("Text input<br/>primitive")
  n17("Select (native)<br/>primitive")
  n18("Textarea<br/>primitive")
  n19("Colour input<br/>primitive")
  n20["Form actions<br/>simple component"]
  n0 --> n1
  n1 --> n2
  n1 --> n3
  n0 --> n4
  n4 --> n5
  n4 --> n6
  n0 --> n7
  n7 --> n8
  n7 --> n9
  n0 --> n10
  n10 --> n11
  n11 --> n12
  n11 --> n13
  n11 --> n14
  n11 --> n15
  n11 --> n16
  n11 --> n17
  n11 --> n18
  n11 --> n19
  n10 --> n20
  n20 --> n9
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
  </fieldset>
  <div class="orca-field">
    <label class="orca-label" for="wh-tz">Timezone</label>
    <select class="orca-select" id="wh-tz">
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

**Principles applied:** Hick's law: fewer, clearer choices mean faster decisions; Tesler's law: move unavoidable complexity from the user to the system

**ORCA guide items covered:** Working-hours editor

---

## Recurrence editor

`id: recurrence-editor` · level: complex components · source: ORCA

Repeat rules for an event or task: frequency, interval, days, end and a plain-language summary.

Built from: `recurrence-selector`, `weekday-selector`, `choice-group`, `date-picker`

```mermaid
graph LR
  n0[["Recurrence editor<br/>complex component"]]
  n1[["Recurrence selector<br/>complex component"]]
  n2("Recurrence select<br/>primitive")
  n3("Weekday toggle<br/>primitive")
  n4("Number input<br/>primitive")
  n5("Radio<br/>primitive")
  n6["Weekday selector<br/>simple component"]
  n7("Tag<br/>primitive")
  n8["Choice group<br/>simple component"]
  n9("Checkbox<br/>primitive")
  n10("Label<br/>primitive")
  n11["Date picker<br/>simple component"]
  n12("Date input<br/>primitive")
  n13("Help text<br/>primitive")
  n0 --> n1
  n1 --> n2
  n1 --> n3
  n1 --> n4
  n1 --> n5
  n0 --> n6
  n6 --> n3
  n6 --> n7
  n0 --> n8
  n8 --> n5
  n8 --> n9
  n8 --> n10
  n0 --> n11
  n11 --> n12
  n11 --> n7
  n11 --> n13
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

**Principles applied:** Hick's law: fewer, clearer choices mean faster decisions; Practical UI R22: Live feedback only when it helps; Tesler's law: move unavoidable complexity from the user to the system

**ORCA guide items covered:** Recurrence editor

---

## Exception and holiday editor

`id: exception-editor` · level: complex components · source: ORCA

A list of dates that differ from regular hours (closed or short days), with a form to add one.

Built from: `exception-entry`, `date-picker`, `time-range-input`, `toggle-field`, `panel`

```mermaid
graph LR
  n0[["Exception and holiday editor<br/>complex component"]]
  n1[["Exception entry<br/>complex component"]]
  n2["Date badge<br/>simple component"]
  n3("Month name<br/>primitive")
  n4("Day number<br/>primitive")
  n5("Weekday name<br/>primitive")
  n6("Badge<br/>primitive")
  n7[["Row actions<br/>complex component"]]
  n8("Icon button<br/>primitive")
  n9[["Dropdown menu<br/>complex component"]]
  n10("Button<br/>primitive")
  n11["Dropdown item<br/>simple component"]
  n12("Icon<br/>primitive")
  n13("Keyboard key<br/>primitive")
  n14["Date picker<br/>simple component"]
  n15("Date input<br/>primitive")
  n16("Tag<br/>primitive")
  n17("Help text<br/>primitive")
  n18[["Time-range input (start and end)<br/>complex component"]]
  n19("Time input<br/>primitive")
  n20("Duration label<br/>primitive")
  n21["Toggle field<br/>simple component"]
  n22("Checkbox<br/>primitive")
  n23("Switch<br/>primitive")
  n24("Error text<br/>primitive")
  n25["Panel<br/>simple component"]
  n26["Panel header<br/>simple component"]
  n27("Panel title<br/>primitive")
  n0 --> n1
  n1 --> n2
  n2 --> n3
  n2 --> n4
  n2 --> n5
  n1 --> n6
  n1 --> n7
  n7 --> n8
  n7 --> n9
  n9 --> n10
  n9 --> n11
  n11 --> n12
  n11 --> n13
  n0 --> n14
  n14 --> n15
  n14 --> n16
  n14 --> n17
  n0 --> n18
  n18 --> n19
  n18 --> n20
  n0 --> n21
  n21 --> n22
  n21 --> n23
  n21 --> n17
  n21 --> n24
  n0 --> n25
  n25 --> n26
  n26 --> n27
  n26 --> n10
```

### General description

A list of dates that break from the usual schedule, such as holidays, closures or short days, with a way to add another.

#### Use cases

- Listing public holidays and closing days.
- Setting special opening hours for an event or season.
- Recording planned absences of a person or place.

#### When not to use it

- Changing the regular weekly pattern: edit the regular hours instead.
- Recurring changes: use a repeat rule.

#### Best practices

- Sort by date and hide past entries by default.
- Show the date prominently and the reason beside it.
- Offer to import public holidays for the user's country.
- Let people edit or remove an entry in one step.

### When to use

- Public holidays, closures, special opening hours for a site or person.

### How to use

- A panel of exception entries sorted by date (past ones behind 'Show past'), then an add form: date, 'Closed all day' switch or time range, and a reason.
- Offer 'Import public holidays' for the site's country.

#### Example: Exceptions

```django
<section class="orca-panel" style="max-width: 32rem" aria-labelledby="ex-t">
  <div class="orca-panel-header">
    <div class="orca-panel-header__text">
      <h2 class="orca-panel-title" id="ex-t">Exceptions</h2>
    </div>
    <div class="orca-panel-header__actions">
      <button class="orca-button orca-button--dense" type="button">Import public holidays</button>
    </div>
  </div>
  <div class="orca-exception">
    <time class="orca-date-badge" datetime="2026-11-11">
      <span class="orca-date-badge__month">Nov</span>
      <span class="orca-date-badge__day">11</span>
      <span class="orca-date-badge__weekday">Wed</span>
    </time>
    <div class="orca-exception__body">
      <span>
        <span class="orca-badge orca-badge--grey">Closed</span>
      </span>
      <span class="orca-exception__meta">Armistice Day</span>
    </div>
    <button class="orca-icon-button orca-icon-button--sm" type="button" aria-label="Edit 11 November">
      {% icon "edit" %}
    </button>
  </div>
  <div class="orca-exception">
    <time class="orca-date-badge" datetime="2026-12-24">
      <span class="orca-date-badge__month">Dec</span>
      <span class="orca-date-badge__day">24</span>
      <span class="orca-date-badge__weekday">Thu</span>
    </time>
    <div class="orca-exception__body">
      <span class="orca-num">08:00–14:00</span>
      <span class="orca-exception__meta">Christmas Eve, short day</span>
    </div>
    <button class="orca-icon-button orca-icon-button--sm" type="button" aria-label="Edit 24 December">
      {% icon "edit" %}
    </button>
  </div>
  <button class="orca-button orca-button--ghost" type="button" style="align-self: flex-start">
    {% icon "plus" %}
    Add exception
  </button>
</section>
```

**Classes:** `.orca-exception`

**Principles applied:** Tesler's law: move unavoidable complexity from the user to the system; Practical UI L09: Set spacing by relationship

**ORCA guide items covered:** Exception and holiday editor

---

## Time-off editor

`id: time-off-editor` · level: complex components · source: ORCA

A time-off request form (type, dates, half days, note) beside the person's balance and existing requests.

Built from: `date-range-picker`, `time-off-entry`, `form-stack`

```mermaid
graph LR
  n0[["Time-off editor<br/>complex component"]]
  n1[["Date-range picker<br/>complex component"]]
  n2("Date input<br/>primitive")
  n3["Preset buttons<br/>simple component"]
  n4("Tag<br/>primitive")
  n5["Time-off entry<br/>simple component"]
  n6("Avatar<br/>primitive")
  n7("Date label<br/>primitive")
  n8["Status chip (planned, in progress, done, overdue)<br/>simple component"]
  n9("Badge<br/>primitive")
  n10["Form stack<br/>simple component"]
  n11["Form field<br/>simple component"]
  n12("Label<br/>primitive")
  n13("Required marker<br/>primitive")
  n14("Help text<br/>primitive")
  n15("Error text<br/>primitive")
  n16("Text input<br/>primitive")
  n17("Select (native)<br/>primitive")
  n18("Textarea<br/>primitive")
  n19("Colour input<br/>primitive")
  n20["Form actions<br/>simple component"]
  n21("Button<br/>primitive")
  n0 --> n1
  n1 --> n2
  n1 --> n3
  n3 --> n4
  n0 --> n5
  n5 --> n6
  n5 --> n7
  n5 --> n8
  n8 --> n9
  n0 --> n10
  n10 --> n11
  n11 --> n12
  n11 --> n13
  n11 --> n14
  n11 --> n15
  n11 --> n16
  n11 --> n17
  n11 --> n18
  n11 --> n19
  n10 --> n20
  n20 --> n21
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
      <span class="orca-time-off__meta">2–6 October · 5 days</span>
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

**Principles applied:** Practical UI R22: Live feedback only when it helps; Peak–end rule: people judge an experience by its peak and its end

**ORCA guide items covered:** Time-off editor

---

## Resource scheduler

`id: resource-scheduler` · level: complex components · source: ORCA

Resources (people, rooms, videos) as rows on a time scale, with bookings as bars.

Built from: `event-card`, `resource-row`, `availability-legend`

```mermaid
graph LR
  n0[["Resource scheduler<br/>complex component"]]
  n1["Event card<br/>simple component"]
  n2("Event bar<br/>primitive")
  n3("Time label<br/>primitive")
  n4["Resource row<br/>simple component"]
  n5("Avatar<br/>primitive")
  n6("Availability colour (free, busy, tentative)<br/>primitive")
  n7["Availability legend<br/>simple component"]
  n8["Legend item<br/>simple component"]
  n9("Swatch<br/>primitive")
  n10("Dot (chart marker)<br/>primitive")
  n0 --> n1
  n1 --> n2
  n1 --> n3
  n0 --> n4
  n4 --> n5
  n4 --> n6
  n0 --> n7
  n7 --> n6
  n7 --> n8
  n8 --> n9
  n8 --> n10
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

**Principles applied:** Practical UI L01: Group related information; Practical UI L09: Set spacing by relationship

**ORCA guide items covered:** Resource scheduler (resources by time)

---

## Event editor

`id: event-editor` · level: complex components · source: ORCA

The full event form: title, date and time (or all day), repeat, place, people, reminders, calendar and notes.

Built from: `form-stack`, `datetime-picker`, `recurrence-selector`, `reminder-selector`, `multi-picker`, `conflict-warning`

```mermaid
graph LR
  n0[["Event editor<br/>complex component"]]
  n1["Form stack<br/>simple component"]
  n2["Form field<br/>simple component"]
  n3("Label<br/>primitive")
  n4("Required marker<br/>primitive")
  n5("Help text<br/>primitive")
  n6("Error text<br/>primitive")
  n7("Text input<br/>primitive")
  n8("Select (native)<br/>primitive")
  n9("Textarea<br/>primitive")
  n10("Colour input<br/>primitive")
  n11["Form actions<br/>simple component"]
  n12("Button<br/>primitive")
  n13["Date-time picker<br/>simple component"]
  n14("Date input<br/>primitive")
  n15("Time input<br/>primitive")
  n16("Timezone label<br/>primitive")
  n17[["Recurrence selector<br/>complex component"]]
  n18("Recurrence select<br/>primitive")
  n19("Weekday toggle<br/>primitive")
  n20("Number input<br/>primitive")
  n21("Radio<br/>primitive")
  n22[["Reminder selector<br/>complex component"]]
  n23("Reminder select<br/>primitive")
  n24[["Add-row button<br/>complex component"]]
  n25("Icon<br/>primitive")
  n26[["Remove-row button<br/>complex component"]]
  n27("Icon button<br/>primitive")
  n28[["Multi-picker<br/>complex component"]]
  n29("Checkbox<br/>primitive")
  n30("Search input<br/>primitive")
  n31("Tag<br/>primitive")
  n32["Conflict warning<br/>simple component"]
  n33["Callout (info, success, warning, danger)<br/>simple component"]
  n34("Status icon<br/>primitive")
  n0 --> n1
  n1 --> n2
  n2 --> n3
  n2 --> n4
  n2 --> n5
  n2 --> n6
  n2 --> n7
  n2 --> n8
  n2 --> n9
  n2 --> n10
  n1 --> n11
  n11 --> n12
  n0 --> n13
  n13 --> n14
  n13 --> n15
  n13 --> n16
  n0 --> n17
  n17 --> n18
  n17 --> n19
  n17 --> n20
  n17 --> n21
  n0 --> n22
  n22 --> n23
  n22 --> n24
  n24 --> n12
  n24 --> n25
  n22 --> n26
  n26 --> n27
  n0 --> n28
  n28 --> n29
  n28 --> n30
  n28 --> n31
  n0 --> n32
  n32 --> n33
  n33 --> n34
  n32 --> n12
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
  <fieldset class="orca-inline-fields" data-orca-range>
    <legend class="orca-label">When</legend>
    <div class="orca-field">
      <label class="orca-label" for="ee-a">Starts</label>
      <input class="orca-input" type="datetime-local" id="ee-a" value="2026-11-06T10:00">
    </div>
    <span class="orca-inline-fields__sep" aria-hidden="true">–</span>
    <div class="orca-field">
      <label class="orca-label" for="ee-b">Ends</label>
      <input class="orca-input" type="datetime-local" id="ee-b" value="2026-11-06T11:30">
    </div>
    <p class="orca-inline-fields__note" data-orca-range-output aria-live="polite">1 h 30 min</p>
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

**Principles applied:** Practical UI F01: Design for a diverse audience; Practical UI F05: Build a design system with tokens and usage guidance; Tesler's law: move unavoidable complexity from the user to the system

**ORCA guide items covered:** Event editor

---

## Event detail panel

`id: event-detail-panel` · level: complex components · source: ORCA

An event's full details in a panel or page: title, status, time, place, description, attendees and actions.

Built from: `key-value-list`, `attendee-list`, `invitation-response-bar`, `record-actions`

```mermaid
graph LR
  n0[["Event detail panel<br/>complex component"]]
  n1["Key/value list<br/>simple component"]
  n2("Muted text<br/>primitive")
  n3[["Attendee list<br/>complex component"]]
  n4["List item<br/>simple component"]
  n5("Avatar<br/>primitive")
  n6("Thumbnail image<br/>primitive")
  n7("Icon<br/>primitive")
  n8[["Multi-picker<br/>complex component"]]
  n9("Checkbox<br/>primitive")
  n10("Search input<br/>primitive")
  n11("Tag<br/>primitive")
  n12[["Remove-row button<br/>complex component"]]
  n13("Icon button<br/>primitive")
  n14["Invitation response bar<br/>simple component"]
  n15["Button group<br/>simple component"]
  n16("Button<br/>primitive")
  n17["Choice group<br/>simple component"]
  n18("Radio<br/>primitive")
  n19("Label<br/>primitive")
  n20[["Record actions<br/>complex component"]]
  n21[["Dropdown menu<br/>complex component"]]
  n22["Dropdown item<br/>simple component"]
  n23("Keyboard key<br/>primitive")
  n0 --> n1
  n1 --> n2
  n0 --> n3
  n3 --> n4
  n4 --> n5
  n4 --> n6
  n4 --> n7
  n3 --> n8
  n8 --> n9
  n8 --> n10
  n8 --> n11
  n3 --> n12
  n12 --> n13
  n0 --> n14
  n14 --> n15
  n15 --> n16
  n14 --> n17
  n17 --> n18
  n17 --> n9
  n17 --> n19
  n0 --> n20
  n20 --> n13
  n20 --> n21
  n21 --> n16
  n21 --> n22
  n22 --> n7
  n22 --> n23
```

### General description

A panel or page that shows everything about one event: title, time, place, notes, guests and actions. It has room for the full detail.

#### Use cases

- Opening an event on a phone.
- Showing an event from a notification or list.
- A side panel next to a calendar.

#### When not to use it

- A quick peek at details suits a popover.
- Editing needs the event editor.

#### Best practices

- Put time and place near the top.
- Show guests and their answers.
- Offer actions such as edit and duplicate.
- Show the response bar if the person is invited.

### When to use

- Opening an event on phones, from notifications or from lists; a drawer beside the calendar.

### How to use

- `<article class="orca-event-panel" style="--orca-event: …">` with the title, a key–value list (when, where, calendar, repeat), the description, the attendee list and the invitation response bar at the bottom.

#### Example: Audit

```django
<article class="orca-event-panel" style="--orca-event: var(--orca-chart-2)">
  <div class="orca-row" style="justify-content: space-between">
    <h2 class="orca-h3" style="margin: 0">Audit</h2>
    <span class="orca-badge orca-badge--subtle orca-badge--caution">Tentative</span>
  </div>
  <dl class="orca-kv">
    <div>
      <dt>When</dt>
      <dd>Friday 6 November, 10:00–11:30</dd>
    </div>
    <div>
      <dt>Where</dt>
      <dd>North building</dd>
    </div>
    <div>
      <dt>Calendar</dt>
      <dd>Installs and audits</dd>
    </div>
  </dl>
  <p class="orca-p">Yearly count audit with the landlord. Bring the October reports.</p>
  <div class="orca-row">
    <button class="orca-button" type="button">
      {% icon "edit" %}
      Edit
    </button>
    <button class="orca-button orca-button--ghost" type="button">Duplicate</button>
  </div>
</article>
```

**Classes:** `.orca-event-panel`

**Principles applied:** Practical UI L01: Group related information; Practical UI F09: Keep visual and functional behaviour consistent

**ORCA guide items covered:** Event detail panel

---

## Reminder manager

`id: reminder-manager` · level: complex components · source: ORCA

The list of upcoming reminders with Snooze and Done, and the defaults for new events.

Built from: `reminder-item`, `reminder-selector`

```mermaid
graph LR
  n0[["Reminder manager<br/>complex component"]]
  n1["Reminder item<br/>simple component"]
  n2("Planning icons<br/>primitive")
  n3("Button<br/>primitive")
  n4("Relative time label<br/>primitive")
  n5[["Reminder selector<br/>complex component"]]
  n6("Reminder select<br/>primitive")
  n7[["Add-row button<br/>complex component"]]
  n8("Icon<br/>primitive")
  n9[["Remove-row button<br/>complex component"]]
  n10("Icon button<br/>primitive")
  n0 --> n1
  n1 --> n2
  n1 --> n3
  n1 --> n4
  n0 --> n5
  n5 --> n6
  n5 --> n7
  n7 --> n3
  n7 --> n8
  n5 --> n9
  n9 --> n10
```

### General description

A list of upcoming reminders where people can snooze or mark them done, plus a place to set the defaults for new events.

#### Use cases

- A reminders page or panel.
- Notification settings for events.
- Acting on reminders when they fire.

#### When not to use it

- Reminders that need a message to the person belong in notifications.
- Tasks with due dates belong in a task list.

#### Best practices

- Make Snooze and Done one tap each.
- Group reminders by when they are due.
- Offer common snooze times.
- Show what each reminder is for and when.

### When to use

- A reminders page or panel; notification settings for events.

### How to use

- Groups ('Due now', 'Later today', 'Tomorrow') of reminder items; each has Snooze (with durations in a menu) and Done.
- Below, the default reminders for new events using the reminder selector.

#### Example: Reminders

```django
<div class="orca-stack" style="max-width: 34rem">
  <h3 class="orca-task-list__group">Due now</h3>
  <div class="orca-plan-row">
    {% icon "notifications" %}
    <span class="orca-plan-row__body">
      <span>Audit at North building</span>
      <span class="orca-plan-row__meta">Starts in 15 minutes</span>
    </span>
    <span class="orca-row">
      <button class="orca-button orca-button--sm" type="button">Snooze</button>
      <button class="orca-button orca-button--sm" type="button">Done</button>
    </span>
  </div>
  <h3 class="orca-task-list__group">Tomorrow</h3>
  <div class="orca-plan-row">
    {% icon "notifications" %}
    <span class="orca-plan-row__body">
      <span>Licence renewal</span>
      <span class="orca-plan-row__meta">Saturday, 09:00</span>
    </span>
    <span class="orca-row">
      <button class="orca-button orca-button--sm" type="button">Snooze</button>
      <button class="orca-button orca-button--sm" type="button">Done</button>
    </span>
  </div>
</div>
```

**Classes:** `.orca-plan-row`

**Principles applied:** Fitts's law: big, close, well-spaced targets are faster and safer; Von Restorff effect: the one thing that differs is noticed; use emphasis sparingly; Practical UI L03: Establish an order of importance

**ORCA guide items covered:** Reminder manager

---

## Attendee list

`id: attendee-list` · level: complex components · source: ORCA

Invitees with their answers, a summary count and controls to add or remove people.

Built from: `list-item`, `multi-picker`, `remove-row-button`

```mermaid
graph LR
  n0[["Attendee list<br/>complex component"]]
  n1["List item<br/>simple component"]
  n2("Avatar<br/>primitive")
  n3("Thumbnail image<br/>primitive")
  n4("Icon<br/>primitive")
  n5[["Multi-picker<br/>complex component"]]
  n6("Checkbox<br/>primitive")
  n7("Search input<br/>primitive")
  n8("Tag<br/>primitive")
  n9[["Remove-row button<br/>complex component"]]
  n10("Icon button<br/>primitive")
  n0 --> n1
  n1 --> n2
  n1 --> n3
  n1 --> n4
  n0 --> n5
  n5 --> n6
  n5 --> n7
  n5 --> n8
  n0 --> n9
  n9 --> n10
```

### General description

A list of people invited to an event, with their answers and a count of how many are coming. Organisers use it to see who will attend.

#### Use cases

- Event details and editors.
- Checking who has replied.
- Adding or removing guests.

#### When not to use it

- Large groups are better summarised as counts.
- A single contact list is a general people list.

#### Best practices

- Put the summary count first.
- Show each answer as an icon and a word, not only colour.
- Mark the organiser.
- Let organisers add and remove guests easily.

### When to use

- Event editor and event detail panel.

### How to use

- `<p class="orca-attendees__summary">` then `<ul class="orca-attendees">` of `.orca-attendee`: avatar, name (and role 'Organiser'), and `.orca-attendee__resp--yes|no|maybe|waiting` with icon and text.
- In the editor, add people with a multi picker and remove with an icon button per row.

#### Example: Attendees

```django
<div style="max-width: 26rem">
  <p class="orca-attendees__summary">2 going, 1 maybe, 1 waiting</p>
  <ul class="orca-attendees">
    <li class="orca-attendee">
      <span class="orca-avatar orca-avatar--s" aria-hidden="true">AL</span>
      <span>Ada Lovelace <span class="orca-small orca-muted">Organiser</span></span>
      <span class="orca-attendee__resp orca-attendee__resp--yes">
        {% icon "success" size="xs" %}
        Going
      </span>
    </li>
    <li class="orca-attendee">
      <span class="orca-avatar orca-avatar--s" aria-hidden="true">GH</span>
      <span>Grace Hopper</span>
      <span class="orca-attendee__resp orca-attendee__resp--yes">
        {% icon "success" size="xs" %}
        Going
      </span>
    </li>
    <li class="orca-attendee">
      <span class="orca-avatar orca-avatar--s" aria-hidden="true">AT</span>
      <span>Alan Turing</span>
      <span class="orca-attendee__resp orca-attendee__resp--maybe">
        {% icon "help" size="xs" %}
        Maybe
      </span>
    </li>
    <li class="orca-attendee">
      <span class="orca-avatar orca-avatar--s" aria-hidden="true">KJ</span>
      <span>Katherine Johnson</span>
      <span class="orca-attendee__resp orca-attendee__resp--waiting">
        {% icon "hourglass" size="xs" %}
        Waiting
      </span>
    </li>
  </ul>
</div>
```

**Classes:** `.orca-attendees`, `.orca-attendee`, `.orca-attendee__resp`, `.orca-attendees__summary`

**Principles applied:** Practical UI W05: Order explanations as an inverted pyramid; Practical UI C03: Communicate meaning beyond colour

**ORCA guide items covered:** Attendee list

---
