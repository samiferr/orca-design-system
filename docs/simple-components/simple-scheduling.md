# Scheduling and events

Booking slots, availability legends, conflict warnings, time-off entries, shift and appointment pickers and event summaries.

## Availability legend

`id: availability-legend` · level: simple components · source: ORCA

The key to the availability marks: free, busy, tentative, not working.

Built from: `availability-color`

Composition: The key to the availability marks: free, busy, tentative, not working. Availability legend is a simple component composed of 1 primitive: Availability colour (free, busy, tentative). Availability colour (free, busy, tentative) comes one or more times (1..*). It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Availability legend"] {
    <<simple component>>
  }
  class n1["Availability colour (free, busy, tentative)"] {
    <<primitive>>
  }
  n0 *-- "1..*" n1
```

### General description

An availability legend is a small key that explains the marks used in a calendar or booking grid, such as free, busy and unavailable.

#### Use cases

- Explaining colours and patterns in a scheduler.
- Helping people read booking grids.
- Explaining resource availability rows.

#### When not to use it

- Skip it when marks are labelled directly with words.
- Do not rely on colour alone; use text or shapes as well.

#### Best practices

- Place it near the grid it explains.
- Use the same marks as the grid.
- Pair colour with a word or pattern.
- Keep the list short.

### When to use

- Above schedulers, booking grids and resource rows.

### How to use

- `<ul class="orca-legend">` of availability marks: `<li><span class="orca-avail orca-avail--free">Free</span></li>` etc.

#### Example: Legend

```django
<ul class="orca-legend">
  <li>
    <span class="orca-avail orca-avail--free">Free</span>
  </li>
  <li>
    <span class="orca-avail orca-avail--busy">Busy</span>
  </li>
  <li>
    <span class="orca-avail orca-avail--tentative">Tentative</span>
  </li>
  <li>
    <span class="orca-avail orca-avail--off">Not working</span>
  </li>
</ul>
```

**Classes:** `.orca-legend`

**Tokens:** `--orca-space-8`, `--orca-space-24`, `--orca-type-detail`

**Principles applied:** Practical UI C03: Communicate meaning beyond colour

**ORCA guide items covered:** Availability legend

---

## Exception entry

`id: exception-entry` · level: simple components · source: ORCA

A one-day override of the usual schedule: date, new hours or Closed, and the reason.

Built from: `date-badge`, `badge`, `icon`, `icon-button`

Composition: A one-day override of the usual schedule: date, new hours or Closed, and the reason. Exception entry is a simple component composed of 4 parts: Date badge, Badge, Icon and Icon button. Badge is optional (0..1); every other part is there exactly once (1). Date badge is itself composed of Month name and Day number. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 5 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Exception entry"] {
    <<simple component>>
  }
  class n1["Date badge"] {
    <<simple component>>
  }
  class n2["Month name"] {
    <<primitive>>
  }
  class n3["Day number"] {
    <<primitive>>
  }
  class n4["Badge"] {
    <<primitive>>
  }
  class n5["Icon"] {
    <<primitive>>
  }
  class n6["Icon button"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n1 *-- "1" n2
  n1 *-- "1" n3
  n0 *-- "0..1" n4
  n0 *-- "1" n5
  n0 *-- "1" n6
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
      <span class="orca-date-badge__month orca-month-name">Nov</span>
      <span class="orca-date-badge__day orca-day-number">11</span>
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
      <span class="orca-date-badge__month orca-month-name">Dec</span>
      <span class="orca-date-badge__day orca-day-number">24</span>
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

**Tokens:** `--orca-space-8`, `--orca-space-16`, `--orca-hairline`, `--orca-border-weak`, `--orca-type-detail`, `--orca-text-muted`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Peak–end rule: people judge an experience by its peak and its end; Practical UI S06: Make essential content visible or discoverable

**ORCA guide items covered:** Exception entry (date override)

---

## Time-off entry

`id: time-off-entry` · level: simple components · source: ORCA

A person's absence: who, dates, type and approval status.

Built from: `avatar`, `date-label`, `status-chip`

Composition: A person's absence: who, dates, type and approval status. Time-off entry is a simple component composed of 3 parts: Avatar, Date label and Status chip (planned, in progress, done, overdue). Date label comes one or more times (1..*); every other part is there exactly once (1). Status chip (planned, in progress, done, overdue) is itself composed of Chip. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 3 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Time-off entry"] {
    <<simple component>>
  }
  class n1["Avatar"] {
    <<primitive>>
  }
  class n2["Date label"] {
    <<primitive>>
  }
  class n3["Status chip (planned, in progress, done, overdue)"] {
    <<simple component>>
  }
  class n4["Chip"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1..*" n2
  n0 *-- "1" n3
  n3 *-- "1" n4
```

### General description

A time-off entry is a row describing a person's absence: who is away, on which dates, for what reason and whether it is approved.

#### Use cases

- Listing holiday requests for a team.
- Showing who is away on a team calendar.
- Reviewing requests waiting for approval.

#### When not to use it

- Do not use it for a single-day opening change; use an exception.
- Do not use it for tasks or meetings; use calendar events.

#### Best practices

- Show name, dates and length together.
- Show the status in words, not colour alone.
- Format dates the way people read them.
- Sort by start date.

### When to use

- Time-off lists, team calendars, roster sidebars.

### How to use

- `<div class="orca-time-off">` with an avatar, `.orca-time-off__body` (name + dates and length in `__meta`) and a status chip.

#### Example: Time off

```django
<div style="max-width: 32rem">
  <div class="orca-time-off">
    <span class="orca-avatar orca-avatar--s" aria-hidden="true">GH</span>
    <div class="orca-time-off__body">
      <span>Grace Hopper · Holiday</span>
      <span class="orca-time-off__meta"><time class="orca-date" datetime="2026-11-16">16</time>–<time class="orca-date" datetime="2026-11-20">20 November</time> · 5 days</span>
    </div>
    <span class="orca-chip orca-chip--done">Approved</span>
  </div>
  <div class="orca-time-off">
    <span class="orca-avatar orca-avatar--s" aria-hidden="true">AT</span>
    <div class="orca-time-off__body">
      <span>Alan Turing · Training</span>
      <span class="orca-time-off__meta"><time class="orca-date" datetime="2026-11-23">23 November</time> · 1 day</span>
    </div>
    <span class="orca-chip orca-chip--planned">Requested</span>
  </div>
</div>
```

**Classes:** `.orca-time-off`, `.orca-time-off__body`, `.orca-time-off__meta`

**Tokens:** `--orca-space-8`, `--orca-space-16`, `--orca-hairline`, `--orca-border-weak`, `--orca-type-detail`, `--orca-text-muted`

**Principles applied:** Miller's law: chunk information so working memory is not overloaded; Practical UI C03: Communicate meaning beyond colour

**ORCA guide items covered:** Time-off entry

---

## Booking slot

`id: booking-slot` · level: simple components · source: ORCA

A bookable time as a large button: free, limited ('2 left'), full or chosen.

Built from: `time-label`

Composition: A bookable time as a large button: free, limited ('2 left'), full or chosen. Booking slot is a simple component composed of 1 primitive: Time label. It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Booking slot"] {
    <<simple component>>
  }
  class n1["Time label"] {
    <<primitive>>
  }
  n0 *-- "1" n1
```

### General description

A booking slot is a button showing one time someone can book, with its state: free, limited, full or chosen.

#### Use cases

- Choosing an appointment time.
- Booking a table, room or class.
- Showing which times are still open.

#### When not to use it

- Avoid it for picking a date far ahead; use a calendar.
- Avoid it when times are free-form; use a time field.

#### Best practices

- Show all times for a day at once.
- Show full slots as unavailable rather than hiding them.
- Make buttons big enough to tap.
- Show the chosen slot clearly.

### When to use

- Appointment and booking flows.

### How to use

- `<ul class="orca-booking-slots">` of `<li><button class="orca-booking-slot" type="button" aria-pressed="false">09:30<span class="orca-booking-slot__note">2 left</span></button></li>`.
- Full slots: `disabled` with 'Full' in the note; limited: `--limited`. The chosen slot `aria-pressed="true"`. Group by morning and afternoon.

#### Example: Slots

```django
<ul class="orca-booking-slots" style="max-width: 32rem">
  <li>
    <button class="orca-booking-slot" type="button" aria-pressed="false">
      <span class="orca-time">09:00</span>
      <span class="orca-booking-slot__note">Free</span>
    </button>
  </li>
  <li>
    <button class="orca-booking-slot" type="button" aria-pressed="true">
      <span class="orca-time">09:30</span>
      <span class="orca-booking-slot__note">Your choice</span>
    </button>
  </li>
  <li>
    <button class="orca-booking-slot orca-booking-slot--limited" type="button" aria-pressed="false">
      <span class="orca-time">10:00</span>
      <span class="orca-booking-slot__note">2 left</span>
    </button>
  </li>
  <li>
    <button class="orca-booking-slot" type="button" disabled>
      <span class="orca-time">10:30</span>
      <span class="orca-booking-slot__note">Full</span>
    </button>
  </li>
</ul>
```

**Classes:** `.orca-booking-slots`, `.orca-booking-slot`, `.orca-booking-slot__note`, `.orca-booking-slot--limited`

**Tokens:** `--orca-space-8`, `--orca-control-lg`, `--orca-space-4`, `--orca-border-width`, `--orca-border-strong`, `--orca-bg`, `--orca-text`, `--orca-type-body`, `--orca-bg-hover`, `--orca-accent`, `--orca-weight-strong`, `--orca-text-muted`, `--orca-bg-alt`, `--orca-font-sans`

**Principles applied:** Hick's law: fewer, clearer choices mean faster decisions; Practical UI C03: Communicate meaning beyond colour; Fitts's law: big, close, well-spaced targets are faster and safer

**ORCA guide items covered:** Booking slot

---

## Conflict warning

`id: conflict-warning` · level: simple components · source: ORCA

A caution message naming what the plan conflicts with and how to fix it.

Built from: `callout`, `button`

Composition: A caution message naming what the plan conflicts with and how to fix it. Conflict warning is a simple component composed of 2 parts: Callout (info, success, warning, danger) and Button. Button comes one or more times (1..*); every other part is there exactly once (1). Callout (info, success, warning, danger) is itself composed of Icon. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 2 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Conflict warning"] {
    <<simple component>>
  }
  class n1["Callout (info, success, warning, danger)"] {
    <<simple component>>
  }
  class n2["Icon"] {
    <<primitive>>
  }
  class n3["Button"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n1 *-- "1" n2
  n0 *-- "1..*" n3
```

### General description

A conflict warning is a message that tells someone their plan clashes with something else, such as a double booking, and how to fix it.

#### Use cases

- Warning about a double-booked person or room.
- Flagging a shift that overlaps another.
- Alerting someone about a clash before saving.

#### When not to use it

- Do not use it for ordinary errors; use field error messages.
- Do not show it if there is no real clash.

#### Best practices

- Say exactly what clashes.
- Link to the other item.
- Offer clear ways to fix it.
- Allow saving anyway only when it is safe.

### When to use

- Saving an event, shift or run that clashes with another one.

### How to use

- A caution callout: the title names the conflict ('Grace Hopper is on holiday that day'), the body links the other item, actions offer fixes ('Pick another person', 'Save anyway').
- Use caution when saving is still allowed; negative when it is blocked.

#### Example: Conflict

```django
<div class="orca-callout orca-callout--caution" role="status">
  {% icon "warning" %}
  <p class="orca-callout__title">Grace Hopper is on holiday on 18 November</p>
  <div class="orca-callout__body">
    <p class="orca-p">See <a class="orca-link" href="#">time off, 16–20 November</a>.</p>
    <div class="orca-row">
      <button class="orca-button orca-button--dense" type="button">Pick another person</button>
      <button class="orca-button orca-button--link" type="button">Save anyway</button>
    </div>
  </div>
</div>
```

**Classes:** `.orca-callout--caution`

**Tokens:** `--orca-caution-bg`, `--orca-caution`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Peak–end rule: people judge an experience by its peak and its end; Practical UI W15: Help people recover from errors

**ORCA guide items covered:** Conflict warning

---

## Overlap warning

`id: overlap-warning` · level: simple components · source: ORCA

An inline message under a schedule row that overlaps another row.

Built from: `error-text`, `icon`

Composition: An inline message under a schedule row that overlaps another row. Overlap warning is a simple component composed of 2 primitives: Error text and Icon. It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Overlap warning"] {
    <<simple component>>
  }
  class n1["Error text"] {
    <<primitive>>
  }
  class n2["Icon"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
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
<p class="orca-error orca-schedule-row__msg">
  {% icon "error" %}
  <span>Overlaps Monday 08:00–12:00. Change the start or remove one of the rows.</span>
</p>
```

**Classes:** `.orca-schedule-row__msg`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Practical UI R21: Validate after leaving a field when context matters; Practical UI W15: Help people recover from errors

**ORCA guide items covered:** Overlap warning

---

## Working-hours label

`id: working-hours-label` · level: simple components · source: ORCA

'Open now, closes at 18:00' or 'Closed, opens Monday 08:00', with a status dot.

Built from: `status-dot`, `time-label`

Composition: 'Open now, closes at 18:00' or 'Closed, opens Monday 08:00', with a status dot. Working-hours label is a simple component composed of 2 primitives: Status dot and Time label. It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Working-hours label"] {
    <<simple component>>
  }
  class n1["Status dot"] {
    <<primitive>>
  }
  class n2["Time label"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
```

### General description

A working-hours label is a short line saying whether a place is open right now and when that next changes, often with a small status dot.

#### Use cases

- Showing if a shop or support desk is open.
- Telling visitors when to call.
- Showing availability on a contact page.

#### When not to use it

- Do not use it when hours are only approximate; list the hours instead.
- Do not show it without handling holidays and time zones.

#### Best practices

- Use words as well as a coloured dot.
- Show the next change, such as closes at 18:00.
- Use the place's own time zone.
- Keep it up to date.

### When to use

- Site headers, booking pages, contact blocks.

### How to use

- `<span class="orca-working-hours">` with a status dot, `.orca-working-hours__state` ('Open') and the next change ('closes at 18:00').
- Compute in the site's timezone; mention it when it differs from the reader's.

#### Example: Open and closed

```django
<div class="orca-stack">
  <span class="orca-working-hours"><span class="orca-dot orca-dot--positive"></span><span class="orca-working-hours__state">Open</span>closes at <time class="orca-time" datetime="18:00">18:00</time></span>
  <span class="orca-working-hours"><span class="orca-dot"></span><span class="orca-working-hours__state">Closed</span>opens Monday at <time class="orca-time" datetime="08:00">08:00</time></span>
</div>
```

**Classes:** `.orca-working-hours`, `.orca-working-hours__state`

**Tokens:** `--orca-space-8`, `--orca-weight-strong`

**Principles applied:** Tesler's law: move unavoidable complexity from the user to the system; Practical UI C03: Communicate meaning beyond colour

**ORCA guide items covered:** Working-hours label

---

## Exception and holiday editor

`id: exception-editor` · level: simple components · source: ORCA

A list of dates that differ from regular hours (closed or short days), with a form to add one.

Built from: `exception-entry`, `panel`

Composition: A list of dates that differ from regular hours (closed or short days), with a form to add one. Exception and holiday editor is a simple component composed of 2 simple components: Exception entry and Panel. Exception entry comes one or more times (1..*); every other part is there exactly once (1). Exception entry is itself composed of Date badge, Badge, Icon and Icon button. Panel is itself composed of Panel header. Icon is used by more than one part, so it is drawn once, with a composition from each part that owns it. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 7 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Exception and holiday editor"] {
    <<simple component>>
  }
  class n1["Exception entry"] {
    <<simple component>>
  }
  class n2["Date badge"] {
    <<simple component>>
  }
  class n3["Month name"] {
    <<primitive>>
  }
  class n4["Day number"] {
    <<primitive>>
  }
  class n5["Badge"] {
    <<primitive>>
  }
  class n6["Icon"] {
    <<primitive>>
  }
  class n7["Icon button"] {
    <<primitive>>
  }
  class n8["Panel"] {
    <<simple component>>
  }
  class n9["Panel header"] {
    <<simple component>>
  }
  class n10["Panel title"] {
    <<primitive>>
  }
  class n11["Button"] {
    <<primitive>>
  }
  n0 *-- "1..*" n1
  n1 *-- "1" n2
  n2 *-- "1" n3
  n2 *-- "1" n4
  n1 *-- "0..1" n5
  n1 *-- "1" n6
  n1 *-- "1" n7
  n0 *-- "1" n8
  n8 *-- "1" n9
  n9 *-- "1" n10
  n9 *-- "0..*" n11
  n9 *-- "0..1" n6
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
      <span class="orca-date-badge__month orca-month-name">Nov</span>
      <span class="orca-date-badge__day orca-day-number">11</span>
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
      <span class="orca-date-badge__month orca-month-name">Dec</span>
      <span class="orca-date-badge__day orca-day-number">24</span>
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

**Tokens:** `--orca-space-8`, `--orca-space-16`, `--orca-hairline`, `--orca-border-weak`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Tesler's law: move unavoidable complexity from the user to the system; Practical UI L09: Set spacing by relationship

**ORCA guide items covered:** Exception and holiday editor

---

## Shift planner

`id: shift-planner` · level: simple components · source: ORCA

A roster table of people by day, with shifts in each cell, weekly totals and over-hours highlighted.

Built from: `icon`, `overdue-marker`, `sr-only`, `small-text`

Composition: A roster table of people by day, with shifts in each cell, weekly totals and over-hours highlighted. Shift planner is a simple component composed of 4 primitives: Icon, Overdue marker, Screen-reader-only text and Small text. It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Shift planner"] {
    <<simple component>>
  }
  class n1["Icon"] {
    <<primitive>>
  }
  class n2["Overdue marker"] {
    <<primitive>>
  }
  class n3["Screen-reader-only text"] {
    <<primitive>>
  }
  class n4["Small text"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
  n0 *-- "1" n3
  n0 *-- "1" n4
```

### General description

A table of people against days showing each person's shifts, with totals per week. It lets managers see coverage and workload together.

#### Use cases

- Planning weekly staff rotas.
- Setting on-call schedules.
- Checking people's hours against their contracts.

#### When not to use it

- Booking rooms or equipment by the hour: use a resource timeline.
- Tracking hours already worked: use a timesheet.

#### Best practices

- Show totals next to contract hours and flag overtime in words and colour.
- Mark weekends and days off clearly.
- Distinguish shift types by label as well as colour.
- Confirm before publishing the roster to staff.

### When to use

- Weekly staff rotas, on-call schedules.

### How to use

- `<table class="orca-roster">`: people as row headers, days as column headers (weekends `is-weekend`), each cell holding `.orca-shift` blocks (`--orca-event` colours the shift type), and a `.orca-roster__total` column; mark over-hours cells `is-over` and say it in text.
- Edit a cell in a drawer or popover; publish the roster as one action with a confirmation.

#### Example: Week 46

```django
<div class="orca-table-wrap">
  <table class="orca-roster">
    <caption class="orca-sr-only">Roster, week of 9 November</caption>
    <thead>
      <tr>
        <th scope="col">Person</th>
        <th scope="col">Mon 9</th>
        <th scope="col">Tue 10</th>
        <th scope="col">Wed 11</th>
        <th scope="col">Thu 12</th>
        <th scope="col">Fri 13</th>
        <th scope="col" class="is-weekend">Sat 14</th>
        <th scope="col" class="orca-roster__total">Hours</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <th scope="row">Ada Lovelace</th>
        <td>
          <span class="orca-shift" style="--orca-event: var(--orca-chart-1)">08–16<span class="orca-small">Early</span></span>
        </td>
        <td>
          <span class="orca-shift" style="--orca-event: var(--orca-chart-1)">08–16</span>
        </td>
        <td></td>
        <td>
          <span class="orca-shift" style="--orca-event: var(--orca-chart-3)">12–20</span>
        </td>
        <td>
          <span class="orca-shift" style="--orca-event: var(--orca-chart-3)">12–20</span>
        </td>
        <td class="is-weekend"></td>
        <td class="orca-roster__total">32 / 40</td>
      </tr>
      <tr>
        <th scope="row">Grace Hopper</th>
        <td>
          <span class="orca-shift" style="--orca-event: var(--orca-chart-3)">12–21</span>
        </td>
        <td>
          <span class="orca-shift" style="--orca-event: var(--orca-chart-3)">12–21</span>
        </td>
        <td>
          <span class="orca-shift" style="--orca-event: var(--orca-chart-3)">12–21</span>
        </td>
        <td>
          <span class="orca-shift" style="--orca-event: var(--orca-chart-3)">12–21</span>
        </td>
        <td>
          <span class="orca-shift" style="--orca-event: var(--orca-chart-1)">08–16</span>
        </td>
        <td class="is-weekend is-over">
          <span class="orca-shift" style="--orca-event: var(--orca-chart-5)">10–14</span>
        </td>
        <td class="orca-roster__total">
          <span class="orca-overdue">
            {% icon "error" %}
            48 / 40
          </span>
        </td>
      </tr>
    </tbody>
  </table>
</div>
```

**Classes:** `.orca-roster`, `.orca-shift`, `.orca-roster__total`

**Tokens:** `--orca-type-detail`, `--orca-space-4`, `--orca-hairline`, `--orca-border-weak`, `--orca-type-label`, `--orca-text-muted`, `--orca-space-8`, `--orca-weekend-bg`, `--orca-border-width`, `--orca-negative`, `--orca-bar`, `--orca-accent`, `--orca-bg`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.; `--orca-event` — Sets an event's raw chart color; it defaults to the ORCA accent color.

**Principles applied:** Practical UI L01: Group related information; Von Restorff effect: the one thing that differs is noticed; use emphasis sparingly

**ORCA guide items covered:** Shift planner (roster)

---

## Booking slot picker

`id: booking-slot-picker` · level: simple components · source: ORCA

A date strip and the free slots on the chosen date, grouped by part of day.

Built from: `booking-slot`, `muted-text`, `small-text`, `button`

Composition: A date strip and the free slots on the chosen date, grouped by part of day. Booking slot picker is a simple component composed of 4 parts: Booking slot, Muted text, Small text and Button. Booking slot comes one or more times (1..*); every other part is there exactly once (1). Booking slot is itself composed of Time label. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 4 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Booking slot picker"] {
    <<simple component>>
  }
  class n1["Booking slot"] {
    <<simple component>>
  }
  class n2["Time label"] {
    <<primitive>>
  }
  class n3["Muted text"] {
    <<primitive>>
  }
  class n4["Small text"] {
    <<primitive>>
  }
  class n5["Button"] {
    <<primitive>>
  }
  n0 *-- "1..*" n1
  n1 *-- "1" n2
  n0 *-- "1" n3
  n0 *-- "1" n4
  n0 *-- "1" n5
```

### General description

A way for visitors to choose a date, then pick from the free time slots on that day. Slots have a fixed length and are often grouped by morning and afternoon.

#### Use cases

- Booking a call, visit or demo.
- Reserving a time at a clinic, salon or service desk.
- Scheduling a delivery or collection.

#### When not to use it

- Choosing a date range such as a stay: use a date range picker.
- Bookings that depend on service or staff: use a stepped booking flow.

#### Best practices

- Show only times that can be booked, or show full ones as disabled with a reason.
- Display the slot length and timezone near the slots.
- Group times by part of day to shorten scanning.
- Summarise the chosen time before the final confirm.

### When to use

- Visitors booking a fixed-length visit, call or calibration slot.

### How to use

- `<div class="orca-booking">`: `<ul class="orca-date-strip">` of day buttons (`aria-pressed`, disabled when full), then groups with `.orca-booking__group` headings and booking slots.
- Show the duration and timezone above the slots; confirm the choice in a summary before booking.

#### Example: Book a 30-minute call

```django
<div class="orca-booking">
  <p class="orca-small orca-muted">30 minutes · Paris time</p>
  <ul class="orca-date-strip" aria-label="Day">
    <li>
      <button type="button" aria-pressed="false">Mon<strong>9</strong></button>
    </li>
    <li>
      <button type="button" aria-pressed="true">Tue<strong>10</strong></button>
    </li>
    <li>
      <button type="button" disabled>Wed<strong>11</strong>Full</button>
    </li>
    <li>
      <button type="button" aria-pressed="false">Thu<strong>12</strong></button>
    </li>
    <li>
      <button type="button" aria-pressed="false">Fri<strong>13</strong></button>
    </li>
  </ul>
  <div>
    <h3 class="orca-booking__group">Morning</h3>
    <ul class="orca-booking-slots">
      <li>
        <button class="orca-booking-slot" type="button" aria-pressed="false">
          <span class="orca-time">09:00</span>
        </button>
      </li>
      <li>
        <button class="orca-booking-slot" type="button" aria-pressed="true">
          <span class="orca-time">09:30</span>
        </button>
      </li>
      <li>
        <button class="orca-booking-slot" type="button" disabled>
          <span class="orca-time">10:00</span>
          <span class="orca-booking-slot__note">Booked</span>
        </button>
      </li>
    </ul>
  </div>
  <div>
    <h3 class="orca-booking__group">Afternoon</h3>
    <ul class="orca-booking-slots">
      <li>
        <button class="orca-booking-slot" type="button" aria-pressed="false">
          <span class="orca-time">14:00</span>
        </button>
      </li>
      <li>
        <button class="orca-booking-slot orca-booking-slot--limited" type="button" aria-pressed="false">
          <span class="orca-time">15:30</span>
          <span class="orca-booking-slot__note">Last one</span>
        </button>
      </li>
    </ul>
  </div>
  <div class="orca-row">
    <button class="orca-button orca-button--primary" type="button">Book Tuesday 10 November, 09:30</button>
  </div>
</div>
```

**Classes:** `.orca-booking`, `.orca-date-strip`, `.orca-booking__group`

**Tokens:** `--orca-space-16`, `--orca-space-4`, `--orca-space-8`, `--orca-border-width`, `--orca-border-strong`, `--orca-bg`, `--orca-text`, `--orca-type-detail`, `--orca-type-title`, `--orca-accent`, `--orca-text-muted`, `--orca-type-label`

**Principles applied:** Practical UI R22: Live feedback only when it helps; Practical UI L09: Set spacing by relationship; Hick's law: fewer, clearer choices mean faster decisions

**ORCA guide items covered:** Booking slot picker

---

## Appointment picker

`id: appointment-picker` · level: simple components · source: ORCA

Booking in steps: service and person, then date and time, then confirm, with a running summary.

Built from: `steps`, `choice-group`, `button`, `form-field`

Composition: Booking in steps: service and person, then date and time, then confirm, with a running summary. Appointment picker is a simple component composed of 4 parts: Steps, Choice group, Button and Form field. Steps is itself composed of Step marker and Screen-reader-only text. Choice group is itself composed of Radio, Checkbox, Label and Help text. Form field is itself composed of Label, Required marker, Help text, Error text, Text input and 3 more. Label and Help text are used by more than one part, so each is drawn once, with a composition from each part that owns one. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 13 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Appointment picker"] {
    <<simple component>>
  }
  class n1["Steps"] {
    <<simple component>>
  }
  class n2["Step marker"] {
    <<primitive>>
  }
  class n3["Screen-reader-only text"] {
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
  class n9["Button"] {
    <<primitive>>
  }
  class n10["Form field"] {
    <<simple component>>
  }
  class n11["Required marker"] {
    <<primitive>>
  }
  class n12["Error text"] {
    <<primitive>>
  }
  class n13["Text input"] {
    <<primitive>>
  }
  class n14["Select (native)"] {
    <<primitive>>
  }
  class n15["Textarea"] {
    <<primitive>>
  }
  class n16["Icon"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n1 *-- "1..*" n2
  n1 *-- "1" n3
  n0 *-- "1" n4
  n4 *-- "0..*" n5
  n4 *-- "0..*" n6
  n4 *-- "1" n7
  n4 *-- "0..1" n8
  n0 *-- "1" n9
  n0 *-- "1" n10
  n10 *-- "1" n7
  n10 *-- "0..1" n11
  n10 *-- "0..1" n8
  n10 *-- "0..1" n12
  n10 *-- "0..1" n13
  n10 *-- "0..1" n14
  n10 *-- "0..1" n15
  n10 *-- "0..1" n16
```

### General description

A step-by-step booking flow: choose a service and person, then a date and time, then confirm. A running summary keeps earlier choices visible.

#### Use cases

- Booking appointments where the service sets the length.
- Choosing a specific staff member or location.
- Reserving a time with a deposit or contact details.

#### When not to use it

- One service and one person: a simple slot picker is enough.
- Booking a long stay or date range: use a date range picker.

#### Best practices

- Keep each step to one decision.
- Show duration and price with each service.
- Hold the chosen slot briefly and say how long.
- Let people go back and change a choice without losing others.

### When to use

- Bookings that depend on a service type, duration or staff member.

### When not to use

- Single service, single person: the booking slot picker alone is enough.

### How to use

- Steps at the top; step 1 radio cards for the service (with duration and price), optional person picker; step 2 the booking slot picker; step 3 contact details and a summary with 'Change' links.
- Hold the chosen slot for a few minutes and say so ('Held for you until 10:52').

#### Example: Step 1 of 3

```django
<div class="orca-booking">
  <ol class="orca-steps">
    <li class="orca-steps__item" aria-current="step">
      <span class="orca-step-marker orca-step-marker--current" aria-hidden="true"></span>
      <span class="orca-steps__title">Service<span class="orca-sr-only">, current step</span></span>
    </li>
    <li class="orca-steps__item">
      <span class="orca-step-marker" aria-hidden="true"></span>
      <span class="orca-steps__title">Time</span>
    </li>
    <li class="orca-steps__item">
      <span class="orca-step-marker" aria-hidden="true"></span>
      <span class="orca-steps__title">Confirm</span>
    </li>
  </ol>
  <fieldset class="orca-choice-group">
    <legend class="orca-label">What do you need?</legend>
    <div class="orca-choice-group__items">
      <label class="orca-radio"><input type="radio" name="ap-s" checked><span class="orca-radio__dot"></span>Video calibration, 30 min</label>
      <label class="orca-radio"><input type="radio" name="ap-s"><span class="orca-radio__dot"></span>New site survey, 1 h</label>
    </div>
  </fieldset>
  <div class="orca-field">
    <label class="orca-label" for="ap-p">With</label>
    <select class="orca-select" id="ap-p">
      <option>Anyone available</option>
      <option>Ada Lovelace</option>
      <option>Alan Turing</option>
    </select>
  </div>
  <div class="orca-row">
    <button class="orca-button orca-button--primary" type="button">Choose a time</button>
  </div>
</div>
```

**Classes:** `.orca-booking`

**Tokens:** `--orca-space-16`

**Principles applied:** Hick's law: fewer, clearer choices mean faster decisions; Peak–end rule: people judge an experience by its peak and its end

**ORCA guide items covered:** Appointment picker

---

## Conflict resolver

`id: conflict-resolver` · level: simple components · source: ORCA

Shows two clashing bookings side by side, with what conflicts and clear choices to resolve it.

Built from: `conflict-warning`, `event-card`, `paragraph`, `radio`

Composition: Shows two clashing bookings side by side, with what conflicts and clear choices to resolve it. Conflict resolver is a simple component composed of 4 parts: Conflict warning, Event card, Paragraph and Radio. Event card and Radio come one or more times (1..*); every other part is there exactly once (1). Conflict warning is itself composed of Callout (info, success, warning, danger) and Button. Event card is itself composed of Time label and Icon. Icon is used by more than one part, so it is drawn once, with a composition from each part that owns it. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 5 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Conflict resolver"] {
    <<simple component>>
  }
  class n1["Conflict warning"] {
    <<simple component>>
  }
  class n2["Callout (info, success, warning, danger)"] {
    <<simple component>>
  }
  class n3["Icon"] {
    <<primitive>>
  }
  class n4["Button"] {
    <<primitive>>
  }
  class n5["Event card"] {
    <<simple component>>
  }
  class n6["Time label"] {
    <<primitive>>
  }
  class n7["Paragraph"] {
    <<primitive>>
  }
  class n8["Radio"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n1 *-- "1" n2
  n2 *-- "1" n3
  n1 *-- "1..*" n4
  n0 *-- "1..*" n5
  n5 *-- "0..*" n6
  n5 *-- "0..1" n3
  n0 *-- "1" n7
  n0 *-- "1..*" n8
```

### General description

A view that shows two bookings that overlap, side by side, and gives clear options to fix it such as moving or keeping both.

#### Use cases

- Saving an event that overlaps another.
- Importing a calendar or schedule with clashes.
- Handling double-booked rooms or people.

#### When not to use it

- Simple warnings that need no decision: use an inline message.
- Preventing clashes altogether: hide or disable unavailable times.

#### Best practices

- Explain exactly what clashes and when.
- Show both items so they can be compared.
- Offer concrete actions, including a suggested free time.
- Say what will change before the person confirms.

### When to use

- Saving an event that overlaps another for the same person or room; importing schedules.

### How to use

- `<div class="orca-conflict">` with a caution callout naming the conflict, `.orca-conflict__pair` of two `label.orca-conflict__option` (radio + event card) to choose which to keep, a 'Keep both' option, and the actions.
- Suggest the nearest free time for the moved item.

#### Example: Clash

```django
<div class="orca-conflict" style="max-width: 40rem">
  <div class="orca-callout orca-callout--caution" role="status">
    {% icon "warning" %}
    <p class="orca-callout__title">Ada Lovelace has two things at 10:30 on Friday</p>
    <div class="orca-callout__body">
      <p class="orca-p">Choose which to keep at that time. The other moves to 11:30, her next free slot.</p>
    </div>
  </div>
  <div class="orca-conflict__pair">
    <label class="orca-conflict__option">
      <span class="orca-radio"><input type="radio" name="cf" checked><span class="orca-radio__dot"></span>Keep the audit</span>
      <span class="orca-event-card" style="--orca-event: var(--orca-chart-2)">
        <span class="orca-event-card__title">Audit</span>
        <span class="orca-event-card__meta">10:00–11:30 · North building</span>
      </span>
    </label>
    <label class="orca-conflict__option">
      <span class="orca-radio"><input type="radio" name="cf"><span class="orca-radio__dot"></span>Keep the call</span>
      <span class="orca-event-card" style="--orca-event: var(--orca-chart-3)">
        <span class="orca-event-card__title">Supplier call</span>
        <span class="orca-event-card__meta">10:30–11:00</span>
      </span>
    </label>
  </div>
  <div class="orca-row">
    <button class="orca-button orca-button--primary" type="button">Move the other to 11:30</button>
    <button class="orca-button" type="button">Keep both</button>
  </div>
</div>
```

**Classes:** `.orca-conflict`, `.orca-conflict__pair`, `.orca-conflict__option`

**Tokens:** `--orca-space-16`, `--orca-space-8`, `--orca-border-width`, `--orca-border`, `--orca-accent`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Practical UI L09: Set spacing by relationship; Hick's law: fewer, clearer choices mean faster decisions; Peak–end rule: people judge an experience by its peak and its end

**ORCA guide items covered:** Conflict resolver

---

## Event detail popover

`id: event-popover` · level: simple components · source: ORCA

A small card over the calendar when an event is clicked, showing title, time, place, people and quick actions.

Built from: `event-chip`, `icon-button`, `icon`, `button`, `button-size`

Composition: A small card over the calendar when an event is clicked, showing title, time, place, people and quick actions. Event detail popover is a simple component composed of 5 parts: Event chip, Icon button, Icon, Button and Button sizes. Icon, Button and Button sizes come one or more times (1..*); every other part is there exactly once (1). Event chip is itself composed of Event dot and Time label. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 6 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Event detail popover"] {
    <<simple component>>
  }
  class n1["Event chip"] {
    <<simple component>>
  }
  class n2["Event dot"] {
    <<primitive>>
  }
  class n3["Time label"] {
    <<primitive>>
  }
  class n4["Icon button"] {
    <<primitive>>
  }
  class n5["Icon"] {
    <<primitive>>
  }
  class n6["Button"] {
    <<primitive>>
  }
  class n7["Button sizes"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n1 *-- "1" n2
  n1 *-- "1" n3
  n0 *-- "1" n4
  n0 *-- "1..*" n5
  n0 *-- "1..*" n6
  n0 *-- "1..*" n7
```

### General description

A small card that opens over the calendar when someone clicks an event. It shows the main details without leaving the calendar.

#### Use cases

- Checking an event's time and place.
- Quick actions such as edit or delete.
- Calendar month, week and day views.

#### When not to use it

- Phones have little room; use a full detail page or bottom drawer.
- Long descriptions fit better in a detail panel.

#### Best practices

- Keep it short: title, time, place and people.
- Close it with Escape or a click outside.
- Offer a link to open the full event.
- Make sure keyboard users can open and close it.

### When to use

- Clicking an event in month, week or day views on wide screens.

### When not to use

- Phones: open the event detail panel as a page or bottom drawer instead.

### How to use

- A native popover: `<div class="orca-event-popover" id="…" popover>` opened by `<button popovertarget="…">` on the event; `--orca-event` colours its edge.
- Head with title and close button; body lines with icons (time, place, calendar); foot with Edit, Delete and 'Open'. Escape and outside click close it (built in).

#### Example: Popover

```django
<button class="orca-event-chip" type="button" popovertarget="ep-1" style="max-width: 12rem">
  <span class="orca-event-dot" style="--orca-event: var(--orca-chart-2)"></span>
  <span class="orca-event-chip__time orca-time">10:00</span>
  <span class="orca-event-chip__title">Audit</span>
</button>
<div class="orca-event-popover" id="ep-1" popover style="--orca-event: var(--orca-chart-2)">
  <div class="orca-event-popover__head">
    <h3 class="orca-event-popover__title">Audit</h3>
    <button class="orca-icon-button orca-icon-button--sm" type="button" popovertarget="ep-1" popovertargetaction="hide" aria-label="Close">
      {% icon "close" %}
    </button>
  </div>
  <div class="orca-event-popover__body">
    <span>
      {% icon "clock" size="xs" %}
      Friday 6 November, 10:00–11:30
    </span>
    <span>
      {% icon "location" size="xs" %}
      North building
    </span>
    <span>
      {% icon "user" size="xs" %}
      Ada Lovelace, Grace Hopper
    </span>
  </div>
  <div class="orca-event-popover__foot">
    <button class="orca-button orca-button--dense" type="button">Edit</button>
    <button class="orca-button orca-button--dense orca-button--ghost" type="button">Delete</button>
  </div>
</div>
```

**Classes:** `.orca-event-popover`, `.orca-event-popover__head`, `.orca-event-popover__title`, `.orca-event-popover__body`, `.orca-event-popover__foot`

**Tokens:** `--orca-border-width`, `--orca-border`, `--orca-bg-elevated`, `--orca-text`, `--orca-shadow-dragged`, `--orca-space-8`, `--orca-space-16`, `--orca-bar`, `--orca-accent`, `--orca-type-title`, `--orca-space-12`, `--orca-type-detail`, `--orca-hairline`, `--orca-border-weak`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.; `--orca-event` — Sets an event's raw chart color; it defaults to the ORCA accent color.

**Principles applied:** Doherty threshold: respond within 400 ms; show progress for anything slower; Jakob's law: work the way products people already know work; Practical UI L09: Set spacing by relationship

**ORCA guide items covered:** Event detail popover

---

## Event detail panel

`id: event-detail-panel` · level: simple components · source: ORCA

An event's full details in a panel or page: title, status, time, place, description, attendees and actions.

Built from: `key-value-list`, `badge`, `heading`, `paragraph`, `icon`, `button`

Composition: An event's full details in a panel or page: title, status, time, place, description, attendees and actions. Event detail panel is a simple component composed of 6 parts: Key/value list, Badge, Heading (h1–h6), Paragraph, Icon and Button. Button comes one or more times (1..*); every other part is there exactly once (1). Key/value list is itself composed of Muted text and Code text. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 7 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Event detail panel"] {
    <<simple component>>
  }
  class n1["Key/value list"] {
    <<simple component>>
  }
  class n2["Muted text"] {
    <<primitive>>
  }
  class n3["Code text"] {
    <<primitive>>
  }
  class n4["Badge"] {
    <<primitive>>
  }
  class n5["Heading (h1–h6)"] {
    <<primitive>>
  }
  class n6["Paragraph"] {
    <<primitive>>
  }
  class n7["Icon"] {
    <<primitive>>
  }
  class n8["Button"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n1 *-- "0..1" n2
  n1 *-- "0..1" n3
  n0 *-- "1" n4
  n0 *-- "1" n5
  n0 *-- "1" n6
  n0 *-- "1" n7
  n0 *-- "1..*" n8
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

**Tokens:** `--orca-space-16`, `--orca-bg-panel`, `--orca-bar`, `--orca-accent`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.; `--orca-event` — Sets an event's raw chart color; it defaults to the ORCA accent color.

**Principles applied:** Practical UI L01: Group related information; Practical UI F09: Keep visual and functional behaviour consistent

**ORCA guide items covered:** Event detail panel

---

## Quick-add event

`id: quick-add-event` · level: simple components · source: ORCA

One text field that creates an event from a sentence ('Audit Friday 10:00 at North building') and shows what it understood before saving.

Built from: `icon`, `label`, `text-link`, `text-input`, `button`

Composition: One text field that creates an event from a sentence ('Audit Friday 10:00 at North building') and shows what it understood before saving. Quick-add event is a simple component composed of 5 primitives: Icon, Label, Text link, Text input and Button. It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Quick-add event"] {
    <<simple component>>
  }
  class n1["Icon"] {
    <<primitive>>
  }
  class n2["Label"] {
    <<primitive>>
  }
  class n3["Text link"] {
    <<primitive>>
  }
  class n4["Text input"] {
    <<primitive>>
  }
  class n5["Button"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
  n0 *-- "1" n3
  n0 *-- "1" n4
  n0 *-- "1" n5
```

### General description

A single text box where someone types a sentence like 'Lunch Friday 12:00' and the event is created. It shows what it understood before saving.

#### Use cases

- Adding simple events fast.
- The top of a calendar or task list.
- Command palettes.

#### When not to use it

- Events with many details need the full event editor.
- Choosing from fixed options is clearer in a form.

#### Best practices

- Show the parsed date, time and place before saving.
- Let people correct a wrong reading.
- Link to the full editor for more options.
- Give an example in the field.

### When to use

- Fast entry at the top of a calendar or task list; command palettes.

### How to use

- `<form class="orca-quick-add">` with `.orca-quick-add__row` (input + Add button) and `.orca-quick-add__preview` (aria-live) showing the parsed result; parse on the server and return the preview with htmx.
- Link to the full editor for anything more.

#### Example: Quick add

```django
<form class="orca-quick-add" onsubmit="return false">
  <label class="orca-label" for="qa-i">Add an event</label>
  <div class="orca-quick-add__row">
    <input class="orca-input" id="qa-i" value="Audit Friday 10:00 at North building" aria-describedby="qa-p">
    <button class="orca-button orca-button--primary" type="submit">Add</button>
  </div>
  <p class="orca-quick-add__preview" id="qa-p" aria-live="polite">
    {% icon "calendar" size="xs" %}
    Audit · Friday 6 November, 10:00–11:00 · North building
    <a class="orca-link" href="#">More options</a>
  </p>
</form>
```

**Classes:** `.orca-quick-add`, `.orca-quick-add__row`, `.orca-quick-add__preview`

**Tokens:** `--orca-space-8`, `--orca-type-detail`, `--orca-text-muted`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Tesler's law: move unavoidable complexity from the user to the system; Practical UI R22: Live feedback only when it helps

**ORCA guide items covered:** Quick-add event

---

## Reminder manager

`id: reminder-manager` · level: simple components · source: ORCA

The list of upcoming reminders with Snooze and Done, and the defaults for new events.

Built from: `reminder-item`

Composition: The list of upcoming reminders with Snooze and Done, and the defaults for new events. Reminder manager is a simple component composed of 1 simple component: Reminder item. Reminder item is itself composed of Planning icons, Button and Relative time label. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 3 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Reminder manager"] {
    <<simple component>>
  }
  class n1["Reminder item"] {
    <<simple component>>
  }
  class n2["Planning icons"] {
    <<primitive>>
  }
  class n3["Button"] {
    <<primitive>>
  }
  class n4["Relative time label"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n1 *-- "1" n2
  n1 *-- "1..*" n3
  n1 *-- "1" n4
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
      <span class="orca-plan-row__meta">
        <time class="orca-relative-time" datetime="2026-11-06T09:15">Starts in 15 minutes</time>
      </span>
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
      <span class="orca-plan-row__meta">
        <time class="orca-relative-time" datetime="2026-11-07T09:00">Saturday, 09:00</time>
      </span>
    </span>
    <span class="orca-row">
      <button class="orca-button orca-button--sm" type="button">Snooze</button>
      <button class="orca-button orca-button--sm" type="button">Done</button>
    </span>
  </div>
</div>
```

**Classes:** `.orca-plan-row`

**Tokens:** `--orca-space-4`, `--orca-space-12`, `--orca-space-8`, `--orca-hairline`, `--orca-border-weak`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Fitts's law: big, close, well-spaced targets are faster and safer; Von Restorff effect: the one thing that differs is noticed; use emphasis sparingly; Practical UI L03: Establish an order of importance

**ORCA guide items covered:** Reminder manager

---

## Attendee list

`id: attendee-list` · level: simple components · source: ORCA

Invitees with their answers, a summary count and controls to add or remove people.

Built from: `muted-text`, `small-text`, `icon`, `avatar`

Composition: Invitees with their answers, a summary count and controls to add or remove people. Attendee list is a simple component composed of 4 primitives: Muted text, Small text, Icon and Avatar. Icon and Avatar come one or more times (1..*); every other part is there exactly once (1). It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Attendee list"] {
    <<simple component>>
  }
  class n1["Muted text"] {
    <<primitive>>
  }
  class n2["Small text"] {
    <<primitive>>
  }
  class n3["Icon"] {
    <<primitive>>
  }
  class n4["Avatar"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
  n0 *-- "1..*" n3
  n0 *-- "1..*" n4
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

**Classes:** `.orca-attendees`, `.orca-attendee`, `.orca-attendee__resp`, `.orca-attendee__resp--yes`, `.orca-attendee__resp--no`, `.orca-attendee__resp--maybe`, `.orca-attendee__resp--waiting`, `.orca-attendees__summary`

**Tokens:** `--orca-space-12`, `--orca-space-8`, `--orca-hairline`, `--orca-border-weak`, `--orca-space-4`, `--orca-type-detail`, `--orca-positive`, `--orca-negative`, `--orca-text-muted`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Practical UI W05: Order explanations as an inverted pyramid; Practical UI C03: Communicate meaning beyond colour

**ORCA guide items covered:** Attendee list

---

## Invitation response bar

`id: invitation-response-bar` · level: simple components · source: ORCA

A bar on an invitation asking 'Going?' with Yes, Maybe and No buttons, showing the current answer.

Built from: `segmented-control`

Composition: A bar on an invitation asking 'Going?' with Yes, Maybe and No buttons, showing the current answer. Invitation response bar is a simple component composed of 1 primitive: Segmented control. It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Invitation response bar"] {
    <<simple component>>
  }
  class n1["Segmented control"] {
    <<primitive>>
  }
  n0 *-- "1" n1
```

### General description

A bar on an invitation with buttons for answering, usually Yes, Maybe and No. It shows the person's current answer and lets them change it.

#### Use cases

- Answering an event invitation.
- Event detail views and popovers.
- Pages opened from an invitation email.

#### When not to use it

- Events with no invitees need no response.
- Detailed replies need a form with a note.

#### Best practices

- Answer in one click.
- Show the current answer clearly.
- Let people change their answer later.
- Offer a note only after answering.

### When to use

- On an event the viewer is invited to: detail panel, popover, invitation email landing page.

### How to use

- `<div class="orca-rsvp">` with `.orca-rsvp__question` and a segmented group of three buttons using `aria-pressed`; post the answer and update the attendee list.
- Offer 'Add a note' only after answering.

#### Example: Going?

```django
<div class="orca-rsvp" style="max-width: 32rem">
  <span class="orca-rsvp__question">Going?</span>
  <div class="orca-segmented orca-segmented--dense" role="group" aria-label="Your answer">
    <button class="orca-segmented__item" type="button" aria-pressed="true">Yes</button>
    <button class="orca-segmented__item" type="button" aria-pressed="false">Maybe</button>
    <button class="orca-segmented__item" type="button" aria-pressed="false">No</button>
  </div>
</div>
```

**Classes:** `.orca-rsvp`, `.orca-rsvp__question`

**Tokens:** `--orca-space-8`, `--orca-space-16`, `--orca-space-12`, `--orca-bg-alt`, `--orca-type-body-strong`

**Principles applied:** Fitts's law: big, close, well-spaced targets are faster and safer; Practical UI B03: One primary action

**ORCA guide items covered:** Invitation response bar

---
