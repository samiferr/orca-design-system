# Date and time inputs

Native date, time and duration inputs, and the period, granularity and calendar-view selectors around them.

## Date picker

`id: date-picker` · level: simple components · source: ORCA

A native date input with shortcut buttons for common dates.

Built from: `form-field`, `date-input`, `tag`

Composition: A native date input with shortcut buttons for common dates. Date picker is a simple component composed of 3 parts: Form field, Date input and Tag. Tag comes one or more times (1..*); every other part is there exactly once (1). Form field is itself composed of Label, Required marker, Help text, Error text, Text input and 3 more. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 10 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Date picker"] {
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
  class n10["Date input"] {
    <<primitive>>
  }
  class n11["Tag"] {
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
  n0 *-- "1..*" n11
```

### General description

A field for choosing a date, usually through the browser's calendar or typing. Shortcuts can speed up the most common choices.

#### Use cases

- Due dates, start dates and report dates.
- Booking or scheduling a single day.
- Filtering by a date.

#### When not to use it

- Birthdates and other dates far in the past; use separate day, month and year fields.
- Choosing a period; use a date range picker.

#### Best practices

- Use the native date input where possible.
- Label the field and state the allowed range.
- Offer shortcuts like Today and Tomorrow.
- Allow typing as well as picking.
- Show the date format people should use.

### When to use

- One date near today, such as a report, due or start date.

### When not to use

- Distant past dates people know by heart: use the split date input.

### How to use

- `.orca-field` with label, help and `<input class="orca-input" type="date">`, then `.orca-shortcuts` of tags `<button class="orca-tag" type="button" aria-pressed="false" data-orca-set-date="0" aria-controls="input-id">Today</button>` (+1 Tomorrow, +7 In a week).
- Set `min`/`max` and say the allowed range in the help text.
- Django: `{% orca_field form.due %}` renders a DateField as a native date input.

#### Example: Due date

```django
<div class="orca-field" style="max-width: 20rem">
  <label class="orca-label" for="dp-1">Due date</label>
  <div class="orca-help" id="dp-1-help">Any day from today to 31 December 2026.</div>
  <input class="orca-input" type="date" id="dp-1" name="due" min="2026-11-06" max="2026-12-31" aria-describedby="dp-1-help">
  <div class="orca-shortcuts" role="group" aria-label="Quick dates">
    <button class="orca-tag" type="button" aria-pressed="false" data-orca-set-date="0" aria-controls="dp-1">Today</button>
    <button class="orca-tag" type="button" aria-pressed="false" data-orca-set-date="1" aria-controls="dp-1">Tomorrow</button>
    <button class="orca-tag" type="button" aria-pressed="false" data-orca-set-date="7" aria-controls="dp-1">In a week</button>
  </div>
</div>
```

### Server code

What your views, forms, URLs or settings provide for this element.

#### Form

```python
# videos/forms.py
from django import forms


class PublishForm(forms.Form):
    # orca_field renders a DateField as a native <input type="date"> with its label and help.
    publish_on = forms.DateField(label="Publish on", help_text="The video goes live at 08:00 that day.")
```

**Classes:** `.orca-field`, `.orca-shortcuts`

**Tokens:** `--orca-space-2`, `--orca-space-4`, `--orca-space-16`, `--orca-space-8`

**APIs:** `{% orca_field %}` — Renders bound Django fields with labels, help text, errors, ARIA wiring, and ORCA control classes.

**Principles applied:** Jakob's law: work the way products people already know work; Tesler's law: move unavoidable complexity from the user to the system; Fitts's law: big, close, well-spaced targets are faster and safer

**Related:** `mini-calendar`, `date-range-picker`

**ORCA guide items covered:** Date picker

---

## Time picker

`id: time-picker` · level: simple components · source: ORCA

A labelled native time input with a step and its timezone.

Built from: `form-field`, `time-input`, `timezone-label`

Composition: A labelled native time input with a step and its timezone. Time picker is a simple component composed of 3 parts: Form field, Time input and Timezone label. Form field is itself composed of Label, Required marker, Help text, Error text, Text input and 3 more. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 10 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Time picker"] {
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
  class n10["Time input"] {
    <<primitive>>
  }
  class n11["Timezone label"] {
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

A field for choosing a time of day. It follows the person's 12 or 24 hour habit and often moves in set steps.

#### Use cases

- Start times and reminders.
- Opening hours.
- Scheduling appointments.

#### When not to use it

- Lengths of time such as 90 minutes; use a duration picker.
- Both a date and a time; use a date and time picker.

#### Best practices

- Use the native time input.
- Use steps such as 15 minutes when exact minutes do not matter.
- Show the time zone when it could be unclear.
- Label the field clearly.

### When to use

- Start times, reminder times, opening hours.

### How to use

- `.orca-field` > label + `.orca-row` containing `<input class="orca-input" type="time" step="900">` and a timezone label.
- Leave out the timezone label when all times on the page use the reader's zone.

#### Example: Opening time

```django
<div class="orca-field" style="max-width: 20rem">
  <label class="orca-label" for="tp-1">Opens at</label>
  <div class="orca-row">
    <input class="orca-input" type="time" id="tp-1" value="08:30" step="900" style="max-width: 9rem">
    <abbr class="orca-tz" title="Europe/Paris (UTC+01:00)">CET</abbr>
  </div>
</div>
```

**Classes:** `.orca-field`

**Tokens:** `--orca-space-2`, `--orca-space-4`, `--orca-space-16`

**Principles applied:** Postel's law: accept varied input, output reliable and accessible UI; Jakob's law: work the way products people already know work

**ORCA guide items covered:** Time picker

---

## Date-time picker

`id: datetime-picker` · level: simple components · source: ORCA

A date field and a time field in one group, with the timezone.

Built from: `date-input`, `time-input`, `timezone-label`, `form-field`

Composition: A date field and a time field in one group, with the timezone. Date-time picker is a simple component composed of 4 parts: Date input, Time input, Timezone label and Form field. Form field comes one or more times (1..*); every other part is there exactly once (1). Form field is itself composed of Label, Required marker, Help text, Error text, Text input and 3 more. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 11 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Date-time picker"] {
    <<simple component>>
  }
  class n1["Date input"] {
    <<primitive>>
  }
  class n2["Time input"] {
    <<primitive>>
  }
  class n3["Timezone label"] {
    <<primitive>>
  }
  class n4["Form field"] {
    <<simple component>>
  }
  class n5["Label"] {
    <<primitive>>
  }
  class n6["Required marker"] {
    <<primitive>>
  }
  class n7["Help text"] {
    <<primitive>>
  }
  class n8["Error text"] {
    <<primitive>>
  }
  class n9["Text input"] {
    <<primitive>>
  }
  class n10["Select (native)"] {
    <<primitive>>
  }
  class n11["Textarea"] {
    <<primitive>>
  }
  class n12["Icon"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
  n0 *-- "1" n3
  n0 *-- "1..*" n4
  n4 *-- "1" n5
  n4 *-- "0..1" n6
  n4 *-- "0..1" n7
  n4 *-- "0..1" n8
  n4 *-- "0..1" n9
  n4 *-- "0..1" n10
  n4 *-- "0..1" n11
  n4 *-- "0..1" n12
```

### General description

A pair of fields for a date and a time, together describing one moment. Keeping them separate makes each easy to fill in and correct.

#### Use cases

- When a task starts or access expires.
- Scheduling a message or publication.
- Setting a deadline with a time.

#### When not to use it

- Date only; use a date picker.
- A start and an end; use a date range picker.

#### Best practices

- Group the date and time under one label.
- Show the time zone.
- Store the moment in a standard form such as UTC.
- Check that the moment is allowed, for example not in the past.

### When to use

- A single moment, such as when a run starts or access expires.

### How to use

- `<fieldset class="orca-inline-fields">` with a legend, a date field and a time field (`.orca-field`), and a timezone label (`.orca-inline-fields__sep`).
- Combine on the server in the site's timezone; store UTC.

#### Example: Run start

```django
<fieldset class="orca-inline-fields">
  <legend class="orca-label">Start the run</legend>
  <div class="orca-field">
    <label class="orca-label" for="dtp-d">Date</label>
    <input class="orca-input" type="date" id="dtp-d" value="2026-11-07">
  </div>
  <div class="orca-field">
    <label class="orca-label" for="dtp-t">Time</label>
    <input class="orca-input" type="time" id="dtp-t" value="07:00" step="900">
  </div>
  <abbr class="orca-tz orca-inline-fields__sep" title="Europe/Paris">CET</abbr>
</fieldset>
```

**Classes:** `.orca-inline-fields`, `.orca-inline-fields__sep`

**Tokens:** `--orca-space-8`, `--orca-space-16`, `--orca-type-detail`, `--orca-space-4`, `--orca-control-md`, `--orca-text-muted`

**Principles applied:** Postel's law: accept varied input, output reliable and accessible UI; Tesler's law: move unavoidable complexity from the user to the system

**ORCA guide items covered:** Date-time picker

---

## Duration picker

`id: duration-picker` · level: simple components · source: ORCA

Hours and minutes fields with quick choices for common durations.

Built from: `duration-input`, `tag`

Composition: Hours and minutes fields with quick choices for common durations. Duration picker is a simple component composed of 2 primitives: Duration input and Tag. Tag comes one or more times (1..*); every other part is there exactly once (1). It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Duration picker"] {
    <<simple component>>
  }
  class n1["Duration input"] {
    <<primitive>>
  }
  class n2["Tag"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1..*" n2
```

### General description

A control for entering a length of time, such as hours and minutes. Quick choices cover usual lengths while fields allow exact values.

#### Use cases

- Meeting lengths.
- Timeouts and retention periods.
- Reminder offsets.

#### When not to use it

- A specific time of day; use a time picker.
- A start and end; use a time range input.

#### Best practices

- Show units next to each field.
- Offer common lengths as quick buttons.
- Accept values like 90 minutes and tidy them up.
- Set sensible minimum and maximum limits.

### When to use

- Meeting lengths, retention, timeouts, reminder offsets.

### How to use

- `.orca-field` containing a duration input (two parts with addons) and `.orca-shortcuts` tags (15 min, 30 min, 1 h).
- Shortcuts set both parts by script or server round-trip; normalise minutes over 59 on the server.

#### Example: Meeting length

```django
<div class="orca-field">
  <fieldset class="orca-duration" style="border: 0; padding: 0; margin: 0">
    <legend class="orca-label">Length</legend>
    <span class="orca-duration__part">
      <input class="orca-input" type="number" min="0" value="0" aria-label="Hours">
      <span class="orca-addon">h</span>
    </span>
    <span class="orca-duration__part">
      <input class="orca-input" type="number" min="0" step="5" value="30" aria-label="Minutes">
      <span class="orca-addon">min</span>
    </span>
  </fieldset>
  <div class="orca-shortcuts" role="group" aria-label="Common lengths">
    <button class="orca-tag" type="button" aria-pressed="false">15 min</button>
    <button class="orca-tag" type="button" aria-pressed="true">30 min</button>
    <button class="orca-tag" type="button" aria-pressed="false">1 h</button>
  </div>
</div>
```

**Classes:** `.orca-shortcuts`

**Tokens:** `--orca-space-4`, `--orca-space-8`

**Principles applied:** Hick's law: fewer, clearer choices mean faster decisions; Postel's law: accept varied input, output reliable and accessible UI; Practical UI R13: Steppers for small numeric changes

**ORCA guide items covered:** Duration picker

---

## Month and year switcher

`id: month-year-switcher` · level: simple components · source: ORCA

Previous and next buttons around a month select and a year select.

Built from: `icon-button`, `select`, `icon`

Composition: Previous and next buttons around a month select and a year select. Month and year switcher is a simple component composed of 3 primitives: Icon button, Select (native) and Icon. Icon button, Select (native) and Icon come one or more times (1..*). It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Month and year switcher"] {
    <<simple component>>
  }
  class n1["Icon button"] {
    <<primitive>>
  }
  class n2["Select (native)"] {
    <<primitive>>
  }
  class n3["Icon"] {
    <<primitive>>
  }
  n0 *-- "1..*" n1
  n0 *-- "1..*" n2
  n0 *-- "1..*" n3
```

### General description

Buttons and selects for moving a calendar or report between months and years. Arrows handle small steps and the selects allow big jumps.

#### Use cases

- Calendar headers.
- Monthly reports.
- Browsing archives by month.

#### When not to use it

- Picking one date to submit; use a date picker.
- Browsing only a few days; use simple next and previous links.

#### Best practices

- Name the previous and next buttons with the month they lead to.
- Show the current month and year clearly.
- Limit years to a useful range.
- Let people return to today quickly.

### When to use

- Calendars and reports browsed by month, especially far from today.

### How to use

- `<div class="orca-month-switcher" role="group" aria-label="Month">` with a previous icon button, a month select, a year select and a next icon button.
- Server-rendered: a GET form with `data-orca-autosubmit` on the selects and links for the arrows.

#### Example: Switcher

```django
<form class="orca-month-switcher" role="group" aria-label="Month" onsubmit="return false">
  <a class="orca-icon-button" href="#" aria-label="Previous month, October 2026">
    {% icon "chevron-left" %}
  </a>
  <select class="orca-select orca-select--dense" aria-label="Month">
    <option>October</option>
    <option selected>November</option>
    <option>December</option>
  </select>
  <select class="orca-select orca-select--dense" aria-label="Year">
    <option>2025</option>
    <option selected>2026</option>
    <option>2027</option>
  </select>
  <a class="orca-icon-button" href="#" aria-label="Next month, December 2026">
    {% icon "chevron-right" %}
  </a>
</form>
```

### Server code

What your views, forms, URLs or settings provide for this element.

#### View

```python
# videos/views.py — the switcher submits ?month=2026-11 on change
import datetime as dt

from django.utils import timezone


def chosen_month(request):
    value = request.GET.get("month", "")
    try:
        return dt.date.fromisoformat(value + "-01")
    except ValueError:
        return timezone.localdate().replace(day=1)
```

**Classes:** `.orca-month-switcher`

**Tokens:** `--orca-space-4`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Fitts's law: big, close, well-spaced targets are faster and safer; Hick's law: fewer, clearer choices mean faster decisions

**ORCA guide items covered:** Month and year switcher

---

## Weekday selector

`id: weekday-selector` · level: simple components · source: ORCA

Seven weekday toggles with presets for weekdays, every day and clear.

Built from: `weekday-toggle`, `tag`

Composition: Seven weekday toggles with presets for weekdays, every day and clear. Weekday selector is a simple component composed of 2 primitives: Weekday toggle and Tag. Tag comes one or more times (1..*); every other part is there exactly once (1). It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Weekday selector"] {
    <<simple component>>
  }
  class n1["Weekday toggle"] {
    <<primitive>>
  }
  class n2["Tag"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1..*" n2
```

### General description

A weekday selector lets people pick one or more days of the week, usually with seven toggles and shortcuts for common sets.

#### Use cases

- Choosing which days an event repeats.
- Setting opening days or shift patterns.
- Picking days for a schedule or report.

#### When not to use it

- Choosing a single date; use a date picker.
- Picking one day only; use a select or radio group.

#### Best practices

- Offer presets such as weekdays and every day.
- Start the week on the local first day.
- Give each day a full accessible name.
- Show clearly which days are selected.

### When to use

- Repeat on days, opening days, shift patterns.

### How to use

- `.orca-field` with a weekday-toggle fieldset (id) and `.orca-presets` of tags with `data-orca-weekdays="mon,tue,wed,thu,fri"` and `aria-controls` pointing at the fieldset.
- Start on the locale's first weekday.

#### Example: Days

```django
<div class="orca-field">
  <fieldset class="orca-weekday-toggles" id="ws-days">
    <legend class="orca-label">Open on</legend>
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
  <div class="orca-presets" role="group" aria-label="Day presets" style="margin-top: var(--orca-space-8)">
    <button class="orca-tag" type="button" aria-pressed="true" data-orca-weekdays="mon,tue,wed,thu,fri" aria-controls="ws-days">Weekdays</button>
    <button class="orca-tag" type="button" aria-pressed="false" data-orca-weekdays="mon,tue,wed,thu,fri,sat,sun" aria-controls="ws-days">Every day</button>
    <button class="orca-tag" type="button" aria-pressed="false" data-orca-weekdays="" aria-controls="ws-days">Clear</button>
  </div>
</div>
```

**Classes:** `.orca-presets`

**Tokens:** `--orca-space-4`

**Principles applied:** Hick's law: fewer, clearer choices mean faster decisions; Tesler's law: move unavoidable complexity from the user to the system

**ORCA guide items covered:** Weekday selector

---

## Period selector

`id: period-selector` · level: simple components · source: ORCA

A segmented choice of Today, This week, This month and Custom, revealing a date range for Custom.

Built from: `segmented-control`, `date-label`

Composition: A segmented choice of Today, This week, This month and Custom, revealing a date range for Custom. Period selector is a simple component composed of 2 primitives: Segmented control and Date label. Date label comes one or more times (1..*); every other part is there exactly once (1). It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Period selector"] {
    <<simple component>>
  }
  class n1["Segmented control"] {
    <<primitive>>
  }
  class n2["Date label"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1..*" n2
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
  <p class="orca-small orca-muted"><time class="orca-date" datetime="2026-11-02">2</time>–<time class="orca-date" datetime="2026-11-08">8 November 2026</time></p>
</div>
```

**Classes:** `.orca-segmented`, `.orca-segmented__item`

**Tokens:** `--orca-space-8`, `--orca-control-md`, `--orca-space-16`, `--orca-border-width`, `--orca-border-weak`, `--orca-text`, `--orca-type-body`, `--orca-bg-hover`, `--orca-accent`, `--orca-bg`, `--orca-weight-strong`, `--orca-focus-width`, `--orca-focus`, `--orca-control-lg`

**Principles applied:** Hick's law: fewer, clearer choices mean faster decisions; Practical UI R11: Visible choices for small sets; Practical UI S04: Reveal secondary information when needed

**ORCA guide items covered:** Period selector

---

## Granularity selector

`id: granularity-selector` · level: simple components · source: Tangerine

A segmented choice of how data is grouped: hour, day, week or month.

Built from: `segmented-control`, `sr-only`

Composition: A segmented choice of how data is grouped: hour, day, week or month. Granularity selector is a simple component composed of 2 primitives: Segmented control and Screen-reader-only text. It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Granularity selector"] {
    <<simple component>>
  }
  class n1["Segmented control"] {
    <<primitive>>
  }
  class n2["Screen-reader-only text"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
```

### General description

A granularity selector lets people choose how time-based data is grouped, such as by hour, day, week or month.

#### Use cases

- Changing the time grouping of a chart.
- Summarizing a report by week or month.
- Zooming between detail and overview.

#### When not to use it

- Data with no time dimension; do not offer it.
- Offering groupings that would give unreadable results.

#### Best practices

- Place it next to the chart it changes.
- Disable choices that make no sense for the period.
- Explain why a choice is unavailable.
- Choose a sensible default.

### When to use

- Charts and reports with time on one axis.

### How to use

- `<fieldset class="orca-segmented orca-segmented--dense">` with a hidden legend and radios (Hour, Day, Week, Month); disable options that give too many or too few points and say why in a tooltip or help text.
- Keep it next to the chart it changes.

#### Example: Granularity

```django
<fieldset class="orca-segmented orca-segmented--dense">
  <legend class="orca-sr-only">Group by</legend>
  <label class="orca-segmented__item"><input type="radio" name="gr" value="hour">Hour</label>
  <label class="orca-segmented__item"><input type="radio" name="gr" value="day" checked>Day</label>
  <label class="orca-segmented__item"><input type="radio" name="gr" value="week">Week</label>
  <label class="orca-segmented__item"><input type="radio" name="gr" value="month">Month</label>
</fieldset>
```

**Classes:** `.orca-segmented`, `.orca-segmented--dense`

**Tokens:** `--orca-control-dense`, `--orca-space-12`

**Principles applied:** Tesler's law: move unavoidable complexity from the user to the system; Practical UI L14: Reduce travel between related actions; Practical UI B07: Explain necessary disabled states

**ORCA guide items covered:** Granularity selector

---

## Calendar view switcher

`id: calendar-view-switcher` · level: simple components · source: ORCA

Day, Week, Month and Agenda views as a segmented control.

Built from: `segmented-control`

Composition: Day, Week, Month and Agenda views as a segmented control. Calendar view switcher is a simple component composed of 1 primitive: Segmented control. It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Calendar view switcher"] {
    <<simple component>>
  }
  class n1["Segmented control"] {
    <<primitive>>
  }
  n0 *-- "1" n1
```

### General description

A calendar view switcher lets people change how a calendar displays time, such as day, week, month or agenda.

#### Use cases

- Switching between detailed and overview views of a calendar.
- Viewing a list of upcoming events.
- Adapting to different screen sizes.

#### When not to use it

- Switching between unrelated pages; use tabs or navigation.
- Offering unusual views people do not expect.

#### Best practices

- Keep the selected date when switching views.
- Use the standard view names.
- Mark the current view clearly.
- Use the agenda view by default on phones.

### When to use

- Calendar headers.

### How to use

- `<nav class="orca-segmented orca-segmented--dense" aria-label="View">` of links with `aria-current="page"` on the current view; keep the selected date when switching.
- On phones default to Agenda; Week becomes 3 days.

#### Example: Views

```django
<nav class="orca-segmented orca-segmented--dense" aria-label="Calendar view">
  <a class="orca-segmented__item" href="#">Day</a>
  <a class="orca-segmented__item" href="#" aria-current="page">Week</a>
  <a class="orca-segmented__item" href="#">Month</a>
  <a class="orca-segmented__item" href="#">Agenda</a>
</nav>
```

**Classes:** `.orca-segmented`

**Principles applied:** Jakob's law: work the way products people already know work; Fitts's law: big, close, well-spaced targets are faster and safer

**ORCA guide items covered:** Calendar view switcher (day, week, month, agenda)

---

## Preset buttons

`id: preset-buttons` · level: simple components · source: ORCA

A row of one-tap choices (Today, Weekdays, This week, Next 7 days) that fill a more detailed control.

Built from: `tag`

Composition: A row of one-tap choices (Today, Weekdays, This week, Next 7 days) that fill a more detailed control. Preset buttons is a simple component composed of 1 primitive: Tag. Tag comes one or more times (1..*). It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Preset buttons"] {
    <<simple component>>
  }
  class n1["Tag"] {
    <<primitive>>
  }
  n0 *-- "1..*" n1
```

### General description

Preset buttons are a row of one-tap shortcuts that fill in a more detailed control with common values.

#### Use cases

- Choosing common date ranges.
- Choosing common sets of days.
- Filling in typical durations.

#### When not to use it

- Replacing a detailed control entirely; keep it for exceptions.
- Long lists of presets; use a select.

#### Best practices

- Offer only a few presets.
- Name them by outcome.
- Show which preset matches the current value.
- Keep the detailed control available.

### When to use

- Next to date ranges, weekday toggles and durations.

### How to use

- `<div class="orca-presets" role="group" aria-label=…>` of `<button class="orca-tag" type="button" aria-pressed>`; the preset that matches the current value is pressed.
- Four presets at most; name them by outcome.

#### Example: Presets

```django
<div class="orca-presets" role="group" aria-label="Quick periods">
  <button class="orca-tag" type="button" aria-pressed="false">Today</button>
  <button class="orca-tag" type="button" aria-pressed="false">Weekdays</button>
  <button class="orca-tag" type="button" aria-pressed="true">This week</button>
  <button class="orca-tag" type="button" aria-pressed="false">Next 7 days</button>
</div>
```

**Classes:** `.orca-presets`

**Tokens:** `--orca-space-4`

**Principles applied:** Hick's law: fewer, clearer choices mean faster decisions; Practical UI S08: Simplify decisions: remove, group, stage, recommend

**ORCA guide items covered:** Preset buttons (Today, Weekdays, This week, Next 7 days)

---

## Calendar navigation

`id: calendar-navigation` · level: simple components · source: ORCA

Previous, Today and Next buttons with the visible period's label.

Built from: `icon-button`, `button`, `planning-icons`

Composition: Previous, Today and Next buttons with the visible period's label. Calendar navigation is a simple component composed of 3 primitives: Icon button, Button and Planning icons. Icon button and Planning icons come one or more times (1..*); every other part is there exactly once (1). It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Calendar navigation"] {
    <<simple component>>
  }
  class n1["Icon button"] {
    <<primitive>>
  }
  class n2["Button"] {
    <<primitive>>
  }
  class n3["Planning icons"] {
    <<primitive>>
  }
  n0 *-- "1..*" n1
  n0 *-- "1" n2
  n0 *-- "1..*" n3
```

### General description

Calendar navigation is a group of controls for moving to the previous or next period or jumping back to today, with a label for the period shown.

#### Use cases

- Moving through weeks or months in a calendar.
- Stepping through report periods.
- Returning to today quickly.

#### When not to use it

- Jumping far in time; add a date picker.
- Leaving out the visible period label.

#### Best practices

- Show the current period label.
- Name arrows by period, such as 'Previous week'.
- Disable Today when it is already visible.
- Announce label changes politely to screen readers.

### When to use

- Calendar headers, schedule and report headers that move by period.

### How to use

- `<div class="orca-cal-nav">` with an icon button (Previous week), a 'Today' button, an icon button (Next week), and `<h2 class="orca-cal-nav__label" aria-live="polite">`.
- Name the arrows with the period ('Previous week'); disable Today when today is visible.

#### Example: Navigation

```django
<div class="orca-cal-nav">
  <a class="orca-icon-button orca-icon-button--outlined" href="#" aria-label="Previous week">
    {% icon "chevron-left" %}
  </a>
  <a class="orca-button" href="#">Today</a>
  <a class="orca-icon-button orca-icon-button--outlined" href="#" aria-label="Next week">
    {% icon "chevron-right" %}
  </a>
  <h2 class="orca-cal-nav__label" aria-live="polite">2–8 November 2026</h2>
</div>
```

**Classes:** `.orca-cal-nav`, `.orca-cal-nav__label`

**Tokens:** `--orca-space-4`, `--orca-space-8`, `--orca-type-title`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Jakob's law: work the way products people already know work; Fitts's law: big, close, well-spaced targets are faster and safer

**ORCA guide items covered:** Calendar navigation (previous, today, next)

---
