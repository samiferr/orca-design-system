# Date, time and planning inputs

Date and time ranges that keep their order, the timezone selector, the mini calendar, and recurrence, reminder and period selectors.

## Date-range picker

`id: date-range-picker` · level: complex components · source: ORCA

Start and end dates with presets, always in order, and the length in days.

Built from: `date-input`, `preset-buttons`

Composition: Start and end dates with presets, always in order, and the length in days. Date-range picker is a complex component composed of 2 parts: Date input and Preset buttons. Preset buttons is itself composed of Tag. It is complex rather than simple because it needs orca.js (data-orca-range and data-orca-range-output). Altogether it comes down to 2 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Date-range picker"] {
    <<complex component>>
  }
  class n1["Date input"] {
    <<primitive>>
  }
  class n2["Preset buttons"] {
    <<simple component>>
  }
  class n3["Tag"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
  n2 *-- "1" n3
```

### General description

A control to choose a start and end date. Presets like Last 7 days make common periods quick, and the end stays after the start.

#### Use cases

- Report periods.
- Booking time off or travel dates.
- Filtering lists by date.

#### When not to use it

- A single day; use a date picker.
- Ranges of time within one day; use a time range input.

#### Best practices

- Offer common presets.
- Keep the end date on or after the start date.
- Show the length of the chosen range.
- Label the start and the end clearly.
- Say whether the end date is included.

### When to use

- Report periods, time off, exceptions, filters.

### How to use

- `<fieldset class="orca-inline-fields" data-orca-range>` with a legend, a From date field, a To date field and `<p class="orca-inline-fields__note" data-orca-range-output aria-live="polite">`.
- Presets go in a row above it (Today, This week, Last 7 days, This month).
- orca.js sets the end field's `min` to the start and moves the end when needed.

#### Example: Report period

```django
<fieldset class="orca-inline-fields" data-orca-range>
  <legend class="orca-label">Report period</legend>
  <div class="orca-field">
    <label class="orca-label" for="dr-a">From</label>
    <input class="orca-input" type="date" id="dr-a" value="2026-11-02">
  </div>
  <span class="orca-inline-fields__sep" aria-hidden="true">–</span>
  <div class="orca-field">
    <label class="orca-label" for="dr-b">To</label>
    <input class="orca-input" type="date" id="dr-b" value="2026-11-08">
  </div>
  <p class="orca-inline-fields__note" data-orca-range-output aria-live="polite">7 days</p>
</fieldset>
```

**Classes:** `.orca-inline-fields`, `.orca-inline-fields__note`

**Principles applied:** Hick's law: fewer, clearer choices mean faster decisions; Postel's law: accept varied input, output reliable and accessible UI; Doherty threshold: respond within 400 ms; show progress for anything slower

**ORCA guide items covered:** Date-range picker

---

## Time-range input (start and end)

`id: time-range-input` · level: complex components · source: ORCA

Start and end times with the duration, noting when it ends the next day.

Built from: `time-input`, `duration-label`

Composition: Start and end times with the duration, noting when it ends the next day. Time-range input (start and end) is a complex component composed of 2 primitives: Time input and Duration label. It is complex rather than simple because it needs orca.js (data-orca-range and data-orca-range-output).

```mermaid
classDiagram
  direction LR
  class n0["Time-range input (start and end)"] {
    <<complex component>>
  }
  class n1["Time input"] {
    <<primitive>>
  }
  class n2["Duration label"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
```

### General description

Two time fields for a start and an end, usually with the resulting length. It helps people set periods within a day, including overnight ones.

#### Use cases

- Opening hours.
- Work shifts.
- Booking windows.

#### When not to use it

- Periods across several days; use a date range picker.
- Only a length of time; use a duration picker.

#### Best practices

- Show the length that results.
- Say clearly when the end is the next day.
- Validate on the server as well.
- Label start and end clearly.
- Use steps that suit the task, such as 15 minutes.

### When to use

- Opening hours, shifts, booking windows.

### How to use

- `<fieldset class="orca-inline-fields" data-orca-range>` with Start and End time fields and an `orca-inline-fields__note` output.
- Also validate on the server; decide whether overnight ranges are allowed and say so.

#### Example: Shift

```django
<fieldset class="orca-inline-fields" data-orca-range>
  <legend class="orca-label">Shift</legend>
  <div class="orca-field">
    <label class="orca-label" for="trg-a">Start</label>
    <input class="orca-input" type="time" id="trg-a" value="22:00" step="900">
  </div>
  <span class="orca-inline-fields__sep" aria-hidden="true">–</span>
  <div class="orca-field">
    <label class="orca-label" for="trg-b">End</label>
    <input class="orca-input" type="time" id="trg-b" value="06:00" step="900">
  </div>
  <p class="orca-inline-fields__note" data-orca-range-output aria-live="polite">8 h, ends the next day</p>
</fieldset>
```

**Classes:** `.orca-inline-fields`

**Principles applied:** Doherty threshold: respond within 400 ms; show progress for anything slower; Postel's law: accept varied input, output reliable and accessible UI

**ORCA guide items covered:** Time-range input (start and end)

---

## Timezone selector

`id: timezone-selector` · level: complex components · source: Tangerine

A timezone select with a 'Use my timezone' button and the current offset.

Built from: `timezone-select`, `button`

Composition: A timezone select with a 'Use my timezone' button and the current offset. Timezone selector is a complex component composed of 2 primitives: Timezone select and Button. It is complex rather than simple because it needs orca.js (data-orca-detect-tz), the orca_timezone_options template tag to draw it from your data and server code.

```mermaid
classDiagram
  direction LR
  class n0["Timezone selector"] {
    <<complex component>>
  }
  class n1["Timezone select"] {
    <<primitive>>
  }
  class n2["Button"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
```

### General description

A control for choosing a time zone, often with a button to use the person's own. It prevents mix-ups when schedules cross regions.

#### Use cases

- Account or site settings.
- Scheduling events for people in other places.
- Reports that depend on local time.

#### When not to use it

- Sites where everything uses one fixed zone; just state the zone.
- Guessing the zone silently; let people confirm it.

#### Best practices

- Detect the person's zone and let them change it.
- Show the zone's current offset or local time.
- Make the list searchable and use readable place names.
- Store the zone by its standard name.

### When to use

- Site, video and profile settings.

### How to use

- `.orca-field` with label, help showing the current local time, a `.orca-row` with `<select class="orca-select">{% orca_timezone_options current %}</select>` and a ghost button `data-orca-detect-tz aria-controls="select-id"`.
- Store the IANA name.

#### Example: Site timezone

```django
<div class="orca-field" style="max-width: 30rem">
  <label class="orca-label" for="tzs">Site timezone</label>
  <p class="orca-help" id="tzs-help">Reports and schedules use this zone.</p>
  <div class="orca-row" style="flex-wrap: nowrap">
    <select class="orca-select" id="tzs" aria-describedby="tzs-help">
      {% orca_timezone_options "Europe/Paris" %}
    </select>
    <button class="orca-button orca-button--ghost" type="button" data-orca-detect-tz aria-controls="tzs">Use my timezone</button>
  </div>
</div>
```

### Server code

What your views, forms, URLs or settings provide for this element.

#### Form and middleware

```python
# accounts/forms.py — {% orca_field form.timezone %} with the "Use my time zone" button
import zoneinfo

from django import forms


class TimezoneForm(forms.Form):
    timezone = forms.ChoiceField(choices=[(z, z.replace("_", " ")) for z in sorted(zoneinfo.available_timezones())])


# accounts/middleware.py — add "accounts.middleware.TimezoneMiddleware" to MIDDLEWARE
from django.utils import timezone


class TimezoneMiddleware:
    """Show every date and time in the person's own time zone."""

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        name = request.session.get("timezone")
        if name:
            timezone.activate(zoneinfo.ZoneInfo(name))
        else:
            timezone.deactivate()
        return self.get_response(request)
```

**Classes:** `.orca-field`

**Principles applied:** Tesler's law: move unavoidable complexity from the user to the system; Postel's law: accept varied input, output reliable and accessible UI

**ORCA guide items covered:** Timezone selector

---

## Mini calendar

`id: mini-calendar` · level: complex components · source: Tangerine

A server-rendered month grid with today, selected, outside, weekend and holiday days.

Built from: `day-number`, `weekday-name`, `today-marker`, `selected-day-marker`, `outside-day-marker`, `weekend-marker`, `holiday-marker`, `event-dot`

Composition: A server-rendered month grid with today, selected, outside, weekend and holiday days. Mini calendar is a complex component composed of 8 primitives: Day number, Weekday name, Today marker, Selected-day marker, Out-of-month day marker, Weekend marker, Holiday marker and Event dot. It is complex rather than simple because it needs the orca_mini_calendar template tag to draw it from your data and server code.

```mermaid
classDiagram
  direction LR
  class n0["Mini calendar"] {
    <<complex component>>
  }
  class n1["Day number"] {
    <<primitive>>
  }
  class n2["Weekday name"] {
    <<primitive>>
  }
  class n3["Today marker"] {
    <<primitive>>
  }
  class n4["Selected-day marker"] {
    <<primitive>>
  }
  class n5["Out-of-month day marker"] {
    <<primitive>>
  }
  class n6["Weekend marker"] {
    <<primitive>>
  }
  class n7["Holiday marker"] {
    <<primitive>>
  }
  class n8["Event dot"] {
    <<primitive>>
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

A small month grid that shows dates in context. Days can be marked as today, selected, holidays or days with events.

#### Use cases

- Sidebars on calendar pages.
- Filtering a list by day.
- Showing which days have events.

#### When not to use it

- Picking a single date in a form; a date input is simpler.
- Detailed schedules with times; use a full calendar view.

#### Best practices

- Mark today and the selected day clearly, with more than colour.
- Name each day with its full date for screen readers.
- Start the week on the day people expect.
- Make day cells large enough to tap.

### When to use

- Calendar sidebars, date filters, marking days that have events.

### When not to use

- Picking one date in a form: use the simpler native date input.

### How to use

- `{% orca_mini_calendar month selected=day url="/events/?day={date}" nav_url="?month={month}" events=event_days holidays=holiday_map week_numbers=True %}`.
- Without `url`, days render as buttons with `data-date` for your own script.
- Each day is named by its full date plus any today, holiday or 'has events' note.

#### Example: November 2026

```django
{% orca_mini_calendar "2026-11-01" selected="2026-11-12" today="2026-11-06" url="#{date}" nav_url="#{month}" events="2026-11-04" week_numbers=True %}
```

### Server code

What your views, forms, URLs or settings provide for this element.

#### View

```python
# videos/views.py
from django.utils import timezone

month = chosen_month(self.request)   # see Month and year switcher
days_with_events = Event.objects.filter(starts_at__year=month.year, starts_at__month=month.month)
ctx.update(
    month=month,
    today=timezone.localdate(),
    event_days=sorted({e.starts_at.date().isoformat() for e in days_with_events}),
)
# Template: {% orca_mini_calendar month selected=day today=today url="/calendar/{date}/" events=event_days %}
```

**Classes:** `.orca-mini-calendar`, `.orca-mini-calendar__head`, `.orca-calendar`, `.orca-calendar__week`

**Principles applied:** Jakob's law: work the way products people already know work; Tesler's law: move unavoidable complexity from the user to the system; Practical UI C03: Communicate meaning beyond colour

**ORCA guide items covered:** Mini calendar

---

## Recurrence selector

`id: recurrence-selector` · level: complex components · source: ORCA

A repeat select with common rules and a Custom option that reveals interval, days and end.

Built from: `recurrence-select`, `weekday-toggle`, `number-input`, `radio`

Composition: A repeat select with common rules and a Custom option that reveals interval, days and end. Recurrence selector is a complex component composed of 4 primitives: Recurrence select, Weekday toggle, Number input and Radio. It is complex rather than simple because it needs orca.js (data-orca-reveal and data-orca-reveal-value).

```mermaid
classDiagram
  direction LR
  class n0["Recurrence selector"] {
    <<complex component>>
  }
  class n1["Recurrence select"] {
    <<primitive>>
  }
  class n2["Weekday toggle"] {
    <<primitive>>
  }
  class n3["Number input"] {
    <<primitive>>
  }
  class n4["Radio"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
  n0 *-- "1" n3
  n0 *-- "1" n4
```

### General description

A recurrence selector lets people set how an event repeats, with common choices like daily or weekly and a custom option for complex rules.

#### Use cases

- Repeating calendar events and tasks.
- Scheduling recurring reports or runs.
- Setting repeating billing or reminders.

#### When not to use it

- One-off events; do not show repeat options.
- Showing every custom field up front; reveal them only when needed.

#### Best practices

- Offer the most common rules first.
- Name options with the real day, such as 'Weekly on Thursday'.
- Summarize the custom rule in words.
- Let people choose when the repeat ends.

### When to use

- Repeating events, runs and reports.

### How to use

- `<select class="orca-select" data-orca-reveal="custom-id" data-orca-reveal-value="custom">` with recurrence options; a hidden `.orca-recurrence__custom` panel with: every N (number) + unit (select), weekday toggles, and ends (never, on date, after N times) as a radio group.
- Name options with the real day from the start date ('Weekly on Thursday') and summarise the custom rule in words below.

#### Example: Recurrence

```django
<div class="orca-field" style="max-width: 30rem">
  <label class="orca-label" for="rs-sel">Repeat</label>
  <select class="orca-select" id="rs-sel" data-orca-reveal="rs-custom" data-orca-reveal-value="custom">
    <option>Does not repeat</option>
    <option>Daily</option>
    <option>Every weekday (Monday to Friday)</option>
    <option>Weekly on Thursday</option>
    <option value="custom" selected>Custom…</option>
  </select>
  <div class="orca-recurrence__custom" id="rs-custom">
    <div class="orca-row">
      <label for="rs-n">Every</label>
      <input class="orca-input orca-input--w4" id="rs-n" type="number" min="1" value="2">
      <select class="orca-select" aria-label="Unit" style="width: auto">
        <option>days</option>
        <option selected>weeks</option>
        <option>months</option>
      </select>
    </div>
    <fieldset class="orca-weekday-toggles">
      <legend class="orca-label">On</legend>
      <label class="orca-weekday">
        <input type="checkbox" name="d" value="mon" checked>
        <span aria-hidden="true">M</span>
        <span class="orca-sr-only">Monday</span>
      </label>
      <label class="orca-weekday">
        <input type="checkbox" name="d" value="tue" checked>
        <span aria-hidden="true">T</span>
        <span class="orca-sr-only">Tuesday</span>
      </label>
      <label class="orca-weekday">
        <input type="checkbox" name="d" value="wed" checked>
        <span aria-hidden="true">W</span>
        <span class="orca-sr-only">Wednesday</span>
      </label>
      <label class="orca-weekday">
        <input type="checkbox" name="d" value="thu" checked>
        <span aria-hidden="true">T</span>
        <span class="orca-sr-only">Thursday</span>
      </label>
      <label class="orca-weekday">
        <input type="checkbox" name="d" value="fri" checked>
        <span aria-hidden="true">F</span>
        <span class="orca-sr-only">Friday</span>
      </label>
      <label class="orca-weekday">
        <input type="checkbox" name="d" value="sat">
        <span aria-hidden="true">S</span>
        <span class="orca-sr-only">Saturday</span>
      </label>
      <label class="orca-weekday">
        <input type="checkbox" name="d" value="sun">
        <span aria-hidden="true">S</span>
        <span class="orca-sr-only">Sunday</span>
      </label>
    </fieldset>
    <fieldset class="orca-choice-group">
      <legend class="orca-label">Ends</legend>
      <div class="orca-choice-group__items">
        <label class="orca-radio"><input type="radio" name="rs-end" checked><span class="orca-radio__dot"></span>Never</label>
        <label class="orca-radio"><input type="radio" name="rs-end"><span class="orca-radio__dot"></span>After 10 times</label>
      </div>
    </fieldset>
    <p class="orca-small orca-muted">Every 2 weeks on weekdays, no end date.</p>
  </div>
</div>
```

**Classes:** `.orca-recurrence__custom`

**Principles applied:** Hick's law: fewer, clearer choices mean faster decisions; Practical UI S04: Reveal secondary information when needed; Tesler's law: move unavoidable complexity from the user to the system

**ORCA guide items covered:** Recurrence selector

---

## Reminder selector

`id: reminder-selector` · level: complex components · source: ORCA

One or more reminder offsets, each removable, with an Add reminder button.

Built from: `reminder-select`, `add-row-button`, `remove-row-button`

Composition: One or more reminder offsets, each removable, with an Add reminder button. Reminder selector is a complex component composed of 3 parts: Reminder select, Add-row button and Remove-row button. Add-row button is itself composed of Button and Icon. Remove-row button is itself composed of Icon button. It is complex rather than simple because it needs orca.js (data-orca-add-row and 2 more), server code and the complex components Add-row button and Remove-row button. Altogether it comes down to 4 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Reminder selector"] {
    <<complex component>>
  }
  class n1["Reminder select"] {
    <<primitive>>
  }
  class n2["Add-row button"] {
    <<complex component>>
  }
  class n3["Button"] {
    <<primitive>>
  }
  class n4["Icon"] {
    <<primitive>>
  }
  class n5["Remove-row button"] {
    <<complex component>>
  }
  class n6["Icon button"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
  n2 *-- "1" n3
  n2 *-- "1" n4
  n0 *-- "1" n5
  n5 *-- "1" n6
```

### General description

A reminder selector lets people choose how long before an event or deadline they are notified, and add several reminders.

#### Use cases

- Setting alerts before events.
- Adding notifications to tasks and deadlines.
- Offering more than one reminder for one item.

#### When not to use it

- Requiring a reminder; make it optional.
- Free-typed times when standard offsets suffice.

#### Best practices

- Offer standard time offsets.
- Let people add and remove reminders.
- Default to the last choice.
- Cap the number of reminders.

### When to use

- Events, deadlines and tasks with notifications.

### How to use

- `<ul class="orca-reminders" id=…>` of `<li data-orca-row>` with a reminder select and a remove icon button; an add-row button with a `<template>`.
- Default to the user's last choice; at most five reminders.

#### Example: Reminders

```django
<p class="orca-label">Reminders</p>
<ul class="orca-reminders" id="rm-list">
  <li data-orca-row>
    <select class="orca-select" aria-label="Reminder 1">
      <option>At time of event</option>
      <option selected>15 minutes before</option>
      <option>1 hour before</option>
      <option>1 day before</option>
    </select>
    <button class="orca-icon-button" type="button" aria-label="Remove reminder 15 minutes before" data-orca-remove-row>
      {% icon "close" %}
    </button>
  </li>
</ul>
<template id="rm-tpl">
  <li data-orca-row>
    <select class="orca-select" aria-label="Reminder">
      <option>At time of event</option>
      <option>15 minutes before</option>
      <option selected>1 hour before</option>
      <option>1 day before</option>
    </select>
    <button class="orca-icon-button" type="button" aria-label="Remove reminder" data-orca-remove-row>
      {% icon "close" %}
    </button>
  </li>
</template>
<button class="orca-button orca-button--ghost" type="button" data-orca-add-row="rm-tpl" aria-controls="rm-list" style="margin-top: var(--orca-space-8)">
  {% icon "plus" %}
  Add reminder
</button>
```

### Server code

What your views, forms, URLs or settings provide for this element.

#### Formset

```python
# videos/forms.py
from django import forms

from .models import Reminder, Video

ReminderFormSet = forms.inlineformset_factory(
    Video, Reminder, fields=["minutes_before", "method"], extra=0, can_delete=True,
)


# videos/views.py
from django.shortcuts import get_object_or_404, redirect, render

from .forms import ReminderFormSet
from .models import Video


def edit_reminders(request, pk):
    video = get_object_or_404(Video, pk=pk)
    formset = ReminderFormSet(request.POST or None, instance=video, prefix="reminders")
    if request.method == "POST" and formset.is_valid():
        formset.save()
        return redirect("video-detail", pk=video.pk)
    # Template: {{ formset.management_form }}, one [data-orca-row] per form, and a <template id="reminder-row">
    # holding {{ formset.empty_form }} (its names contain __prefix__). The add-row button points at it with
    # data-orca-add-row="reminder-row" and data-orca-total="id_reminders-TOTAL_FORMS".
    return render(request, "videos/reminders.html", {"video": video, "formset": formset})
```

**Classes:** `.orca-reminders`

**Principles applied:** Hick's law: fewer, clearer choices mean faster decisions; Jakob's law: work the way products people already know work; Tesler's law: move unavoidable complexity from the user to the system

**ORCA guide items covered:** Reminder selector

---

## Period selector

`id: period-selector` · level: complex components · source: ORCA

A segmented choice of Today, This week, This month and Custom, revealing a date range for Custom.

Built from: `date-range-picker`, `date-label`

Composition: A segmented choice of Today, This week, This month and Custom, revealing a date range for Custom. Period selector is a complex component composed of 2 parts: Date-range picker and Date label. Date-range picker is itself composed of Date input and Preset buttons. It is complex rather than simple because it needs the complex component Date-range picker. Altogether it comes down to 3 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Period selector"] {
    <<complex component>>
  }
  class n1["Date-range picker"] {
    <<complex component>>
  }
  class n2["Date input"] {
    <<primitive>>
  }
  class n3["Preset buttons"] {
    <<simple component>>
  }
  class n4["Tag"] {
    <<primitive>>
  }
  class n5["Date label"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n1 *-- "1" n2
  n1 *-- "1" n3
  n3 *-- "1" n4
  n0 *-- "1" n5
```

### General description

A period selector lets people choose a time range for data, such as today, this week or a custom range.

#### Use cases

- Filtering reports and dashboards by time.
- Switching between common time windows.
- Choosing a custom date range.

#### When not to use it

- Picking one exact date; use a date picker.
- Long lists of periods; use a select.

#### Best practices

- Show the common periods as one visible set.
- Print the actual dates that result.
- Make the selected period obvious.
- Keep the custom option for exceptions.

### When to use

- Report and dashboard period filters.

### How to use

- Server-rendered links `<nav class="orca-segmented" aria-label="Period">` with `aria-current="page"`, or a radio fieldset.
- Custom shows a date-range picker; always print the resolved dates below ('2–8 November 2026').

#### Example: Period

```django
<div class="orca-stack" style="align-items: flex-start">
  <nav class="orca-segmented" aria-label="Period">
    <a class="orca-segmented__item" href="#">Today</a>
    <a class="orca-segmented__item" href="#" aria-current="page">This week</a>
    <a class="orca-segmented__item" href="#">This month</a>
    <a class="orca-segmented__item" href="#">Custom</a>
  </nav>
  <p class="orca-small orca-muted"><time datetime="2026-11-02">2</time>–<time datetime="2026-11-08">8 November 2026</time></p>
</div>
```

**Classes:** `.orca-segmented`, `.orca-segmented__item`

**Principles applied:** Hick's law: fewer, clearer choices mean faster decisions; Practical UI R11: Visible choices for small sets; Practical UI S04: Reveal secondary information when needed

**ORCA guide items covered:** Period selector

---
