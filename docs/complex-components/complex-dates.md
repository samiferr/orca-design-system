# Date, time and planning inputs

Date and time ranges that keep their order, the timezone selector, the mini calendar, and recurrence, reminder and period selectors.

## Date-range picker

`id: date-range-picker` · level: complex components · source: ORCA

Start and end dates with presets, always in order, and the length in days.

Built from: `date-input`, `form-field`

Composition: Start and end dates with presets, always in order, and the length in days. Date-range picker is a complex component composed of 2 parts: Date input and Form field. Date input and Form field come one or more times (1..*). Form field is itself composed of Label, Required marker, Help text, Error text, Text input and 3 more. It is complex rather than simple because it needs orca.js (data-orca-range and data-orca-range-output). Altogether it comes down to 9 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Date-range picker"] {
    <<complex component>>
  }
  class n1["Date input"] {
    <<primitive>>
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
  n0 *-- "1..*" n1
  n0 *-- "1..*" n2
  n2 *-- "1" n3
  n2 *-- "0..1" n4
  n2 *-- "0..1" n5
  n2 *-- "0..1" n6
  n2 *-- "0..1" n7
  n2 *-- "0..1" n8
  n2 *-- "0..1" n9
  n2 *-- "0..1" n10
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

**Classes:** `.orca-inline-fields`, `.orca-inline-fields__sep`, `.orca-inline-fields__note`

**Tokens:** `--orca-space-8`, `--orca-space-16`, `--orca-type-detail`, `--orca-space-4`, `--orca-control-md`, `--orca-text-muted`

**Principles applied:** Hick's law: fewer, clearer choices mean faster decisions; Postel's law: accept varied input, output reliable and accessible UI; Doherty threshold: respond within 400 ms; show progress for anything slower

**ORCA guide items covered:** Date-range picker

---

## Time-range input (start and end)

`id: time-range-input` · level: complex components · source: ORCA

Start and end times with the duration, noting when it ends the next day.

Built from: `time-input`, `duration-label`, `form-field`

Composition: Start and end times with the duration, noting when it ends the next day. Time-range input (start and end) is a complex component composed of 3 parts: Time input, Duration label and Form field. Time input and Form field come one or more times (1..*); every other part is there exactly once (1). Form field is itself composed of Label, Required marker, Help text, Error text, Text input and 3 more. It is complex rather than simple because it needs orca.js (data-orca-range and data-orca-range-output). Altogether it comes down to 10 distinct primitives.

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
  n0 *-- "1..*" n1
  n0 *-- "1" n2
  n0 *-- "1..*" n3
  n3 *-- "1" n4
  n3 *-- "0..1" n5
  n3 *-- "0..1" n6
  n3 *-- "0..1" n7
  n3 *-- "0..1" n8
  n3 *-- "0..1" n9
  n3 *-- "0..1" n10
  n3 *-- "0..1" n11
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
  <p class="orca-inline-fields__note orca-duration-label" data-orca-range-output aria-live="polite">8 h, ends the next day</p>
</fieldset>
```

**Classes:** `.orca-inline-fields`, `.orca-inline-fields__sep`, `.orca-inline-fields__note`

**Tokens:** `--orca-space-8`, `--orca-space-16`, `--orca-type-detail`, `--orca-space-4`, `--orca-control-md`, `--orca-text-muted`

**Principles applied:** Doherty threshold: respond within 400 ms; show progress for anything slower; Postel's law: accept varied input, output reliable and accessible UI

**ORCA guide items covered:** Time-range input (start and end)

---

## Timezone selector

`id: timezone-selector` · level: complex components · source: Tangerine

A timezone select with a 'Use my timezone' button and the current offset.

Built from: `form-field`, `timezone-select`, `button`

Composition: A timezone select with a 'Use my timezone' button and the current offset. Timezone selector is a complex component composed of 3 parts: Form field, Timezone select and Button. Form field is itself composed of Label, Required marker, Help text, Error text, Text input and 3 more. It is complex rather than simple because it needs orca.js (data-orca-detect-tz), the orca_field and orca_timezone_options template tags to draw it from your data and server code. Altogether it comes down to 10 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Timezone selector"] {
    <<complex component>>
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
  class n10["Timezone select"] {
    <<primitive>>
  }
  class n11["Button"] {
    <<primitive>>
  }
  n0 *-- "1" n1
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
  <div class="orca-help" id="tzs-help">Reports and schedules use this zone.</div>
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

**Tokens:** `--orca-space-2`, `--orca-space-4`, `--orca-space-16`

**APIs:** `{% orca_field %}` — Renders bound Django fields with labels, help text, errors, ARIA wiring, and ORCA control classes.; `{% orca_timezone_options selected='' %}` — <option> elements for every IANA timezone, grouped by region, the selected one marked.

**Principles applied:** Tesler's law: move unavoidable complexity from the user to the system; Postel's law: accept varied input, output reliable and accessible UI

**ORCA guide items covered:** Timezone selector

---

## Mini calendar

`id: mini-calendar` · level: complex components · source: Tangerine

A server-rendered month grid with today, selected, outside, weekend and holiday days.

Built from: `weekday-name`, `today-marker`, `selected-day-marker`, `outside-day-marker`, `weekend-marker`, `holiday-marker`, `event-dot`, `icon`, `icon-button`, `month-name`

Composition: A server-rendered month grid with today, selected, outside, weekend and holiday days. Mini calendar is a complex component composed of 10 primitives: Weekday name, Today marker, Selected-day marker, Out-of-month day marker, Weekend marker, Holiday marker, Event dot, Icon, Icon button and Month name. Selected-day marker, Holiday marker and Event dot are optional (0..1); Weekday name, Today marker, Out-of-month day marker and Weekend marker come one or more times (1..*); Icon and Icon button can appear any number of times, or not at all (0..*); every other part is there exactly once (1). It is complex rather than simple because it needs the orca_mini_calendar template tag to draw it from your data and server code.

```mermaid
classDiagram
  direction LR
  class n0["Mini calendar"] {
    <<complex component>>
  }
  class n1["Weekday name"] {
    <<primitive>>
  }
  class n2["Today marker"] {
    <<primitive>>
  }
  class n3["Selected-day marker"] {
    <<primitive>>
  }
  class n4["Out-of-month day marker"] {
    <<primitive>>
  }
  class n5["Weekend marker"] {
    <<primitive>>
  }
  class n6["Holiday marker"] {
    <<primitive>>
  }
  class n7["Event dot"] {
    <<primitive>>
  }
  class n8["Icon"] {
    <<primitive>>
  }
  class n9["Icon button"] {
    <<primitive>>
  }
  class n10["Month name"] {
    <<primitive>>
  }
  n0 *-- "1..*" n1
  n0 *-- "1..*" n2
  n0 *-- "0..1" n3
  n0 *-- "1..*" n4
  n0 *-- "1..*" n5
  n0 *-- "0..1" n6
  n0 *-- "0..1" n7
  n0 *-- "0..*" n8
  n0 *-- "0..*" n9
  n0 *-- "1" n10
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
{% orca_mini_calendar "2026-11-01" selected="2026-11-12" today="2026-11-06" url="#{date}" nav_url="#{month}" events="2026-11-04" holidays=sample.holidays week_numbers=True %}
```

#### Example: December 2026, no holidays

```django
{% orca_mini_calendar "2026-12-01" today="2026-11-06" url="#{date}" %}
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

**Tokens:** `--orca-space-8`, `--orca-space-12`, `--orca-bg-panel`, `--orca-type-detail`, `--orca-space-4`, `--orca-type-label`, `--orca-text-muted`

**APIs:** `{% orca_mini_calendar month=None selected=None today=None url='' nav_url='' events=() holidays=None week_numbers=False %}` — A month grid in the locale's first weekday. url/nav_url patterns use {date} and {month}.

**Principles applied:** Jakob's law: work the way products people already know work; Tesler's law: move unavoidable complexity from the user to the system; Practical UI C03: Communicate meaning beyond colour

**ORCA guide items covered:** Mini calendar

---

## Recurrence selector

`id: recurrence-selector` · level: complex components · source: ORCA

A repeat select with common rules and a Custom option that reveals interval, days and end.

Built from: `recurrence-select`, `weekday-toggle`, `choice-group`, `muted-text`, `small-text`, `sr-only`, `form-field`

Composition: A repeat select with common rules and a Custom option that reveals interval, days and end. Recurrence selector is a complex component composed of 7 parts: Recurrence select, Weekday toggle, Choice group, Muted text, Small text, Screen-reader-only text and Form field. Recurrence select and Screen-reader-only text come one or more times (1..*); every other part is there exactly once (1). Choice group is itself composed of Radio, Checkbox, Label and Help text. Form field is itself composed of Label, Required marker, Help text, Error text, Text input and 3 more. Label and Help text are used by more than one part, so each is drawn once, with a composition from each part that owns one. It is complex rather than simple because it needs orca.js (data-orca-reveal and data-orca-reveal-value). Altogether it comes down to 15 distinct primitives.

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
  class n3["Choice group"] {
    <<simple component>>
  }
  class n4["Radio"] {
    <<primitive>>
  }
  class n5["Checkbox"] {
    <<primitive>>
  }
  class n6["Label"] {
    <<primitive>>
  }
  class n7["Help text"] {
    <<primitive>>
  }
  class n8["Muted text"] {
    <<primitive>>
  }
  class n9["Small text"] {
    <<primitive>>
  }
  class n10["Screen-reader-only text"] {
    <<primitive>>
  }
  class n11["Form field"] {
    <<simple component>>
  }
  class n12["Required marker"] {
    <<primitive>>
  }
  class n13["Error text"] {
    <<primitive>>
  }
  class n14["Text input"] {
    <<primitive>>
  }
  class n15["Select (native)"] {
    <<primitive>>
  }
  class n16["Textarea"] {
    <<primitive>>
  }
  class n17["Icon"] {
    <<primitive>>
  }
  n0 *-- "1..*" n1
  n0 *-- "1" n2
  n0 *-- "1" n3
  n3 *-- "0..*" n4
  n3 *-- "0..*" n5
  n3 *-- "1" n6
  n3 *-- "0..1" n7
  n0 *-- "1" n8
  n0 *-- "1" n9
  n0 *-- "1..*" n10
  n0 *-- "1" n11
  n11 *-- "1" n6
  n11 *-- "0..1" n12
  n11 *-- "0..1" n7
  n11 *-- "0..1" n13
  n11 *-- "0..1" n14
  n11 *-- "0..1" n15
  n11 *-- "0..1" n16
  n11 *-- "0..1" n17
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

**Tokens:** `--orca-space-16`, `--orca-space-12`, `--orca-bg-alt`

**Principles applied:** Hick's law: fewer, clearer choices mean faster decisions; Practical UI S04: Reveal secondary information when needed; Tesler's law: move unavoidable complexity from the user to the system

**ORCA guide items covered:** Recurrence selector

---

## Reminder selector

`id: reminder-selector` · level: complex components · source: ORCA

One or more reminder offsets, each removable, with an Add reminder button.

Built from: `reminder-select`, `add-row-button`, `remove-row-button`

Composition: One or more reminder offsets, each removable, with an Add reminder button. Reminder selector is a complex component composed of 3 parts: Reminder select, Add-row button and Remove-row button. Add-row button is itself composed of Button and Icon. Remove-row button is itself composed of Icon button and Icon. Icon is used by more than one part, so it is drawn once, with a composition from each part that owns it. It is complex rather than simple because it needs orca.js (data-orca-add-row and 3 more), server code and the complex components Add-row button and Remove-row button. Altogether it comes down to 4 distinct primitives.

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
  n5 *-- "1" n4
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

**Tokens:** `--orca-space-8`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Hick's law: fewer, clearer choices mean faster decisions; Jakob's law: work the way products people already know work; Tesler's law: move unavoidable complexity from the user to the system

**ORCA guide items covered:** Reminder selector

---
