# Scheduling and events

Booking slots, availability legends, conflict warnings, time-off entries, shift and appointment pickers and event summaries.

## Availability legend

`id: availability-legend` · level: simple components · source: ORCA

The key to the availability marks: free, busy, tentative, not working.

Built from: `availability-color`, `legend-item`

Composition: The key to the availability marks: free, busy, tentative, not working. Availability legend is a simple component composed of 2 parts: Availability colour (free, busy, tentative) and Legend item. Legend item is itself composed of Swatch and Dot (chart marker). It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 3 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Availability legend"] {
    <<simple component>>
  }
  class n1["Availability colour (free, busy, tentative)"] {
    <<primitive>>
  }
  class n2["Legend item"] {
    <<simple component>>
  }
  class n3["Swatch"] {
    <<primitive>>
  }
  class n4["Dot (chart marker)"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
  n2 *-- "1" n3
  n2 *-- "1" n4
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

**Principles applied:** Practical UI C03: Communicate meaning beyond colour

**ORCA guide items covered:** Availability legend

---

## Time-off entry

`id: time-off-entry` · level: simple components · source: ORCA

A person's absence: who, dates, type and approval status.

Built from: `avatar`, `date-label`, `status-chip`

Composition: A person's absence: who, dates, type and approval status. Time-off entry is a simple component composed of 3 parts: Avatar, Date label and Status chip (planned, in progress, done, overdue). Status chip (planned, in progress, done, overdue) is itself composed of Badge. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 3 distinct primitives.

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
  class n4["Badge"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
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
      <span class="orca-time-off__meta"><time datetime="2026-11-16">16</time>–<time datetime="2026-11-20">20 November</time> · 5 days</span>
    </div>
    <span class="orca-chip orca-chip--done">Approved</span>
  </div>
  <div class="orca-time-off">
    <span class="orca-avatar orca-avatar--s" aria-hidden="true">AT</span>
    <div class="orca-time-off__body">
      <span>Alan Turing · Training</span>
      <span class="orca-time-off__meta"><time datetime="2026-11-23">23 November</time> · 1 day</span>
    </div>
    <span class="orca-chip orca-chip--planned">Requested</span>
  </div>
</div>
```

**Classes:** `.orca-time-off`, `.orca-time-off__body`, `.orca-time-off__meta`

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
    <button class="orca-booking-slot" type="button" aria-pressed="false">09:00<span class="orca-booking-slot__note">Free</span></button>
  </li>
  <li>
    <button class="orca-booking-slot" type="button" aria-pressed="true">09:30<span class="orca-booking-slot__note">Your choice</span></button>
  </li>
  <li>
    <button class="orca-booking-slot orca-booking-slot--limited" type="button" aria-pressed="false">10:00<span class="orca-booking-slot__note">2 left</span></button>
  </li>
  <li>
    <button class="orca-booking-slot" type="button" disabled>10:30<span class="orca-booking-slot__note">Full</span></button>
  </li>
</ul>
```

**Classes:** `.orca-booking-slots`, `.orca-booking-slot`, `.orca-booking-slot__note`, `.orca-booking-slot--limited`

**Principles applied:** Hick's law: fewer, clearer choices mean faster decisions; Practical UI C03: Communicate meaning beyond colour; Fitts's law: big, close, well-spaced targets are faster and safer

**ORCA guide items covered:** Booking slot

---

## Conflict warning

`id: conflict-warning` · level: simple components · source: ORCA

A caution message naming what the plan conflicts with and how to fix it.

Built from: `callout`, `button`

Composition: A caution message naming what the plan conflicts with and how to fix it. Conflict warning is a simple component composed of 2 parts: Callout (info, success, warning, danger) and Button. Callout (info, success, warning, danger) is itself composed of Status icon. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 2 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Conflict warning"] {
    <<simple component>>
  }
  class n1["Callout (info, success, warning, danger)"] {
    <<simple component>>
  }
  class n2["Status icon"] {
    <<primitive>>
  }
  class n3["Button"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n1 *-- "1" n2
  n0 *-- "1" n3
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

**Principles applied:** Peak–end rule: people judge an experience by its peak and its end; Practical UI W15: Help people recover from errors

**ORCA guide items covered:** Conflict warning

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
  <span class="orca-working-hours"><span class="orca-dot orca-dot--positive"></span><span class="orca-working-hours__state">Open</span>closes at <time datetime="18:00">18:00</time></span>
  <span class="orca-working-hours"><span class="orca-dot"></span><span class="orca-working-hours__state">Closed</span>opens Monday at <time datetime="08:00">08:00</time></span>
</div>
```

**Classes:** `.orca-working-hours`, `.orca-working-hours__state`

**Principles applied:** Tesler's law: move unavoidable complexity from the user to the system; Practical UI C03: Communicate meaning beyond colour

**ORCA guide items covered:** Working-hours label

---

## Shift planner

`id: shift-planner` · level: simple components · source: ORCA

A roster table of people by day, with shifts in each cell, weekly totals and over-hours highlighted.

Built from: `resource-row`

Composition: A roster table of people by day, with shifts in each cell, weekly totals and over-hours highlighted. Shift planner is a simple component composed of 1 simple component: Resource row. Resource row is itself composed of Avatar and Availability colour (free, busy, tentative). It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 2 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Shift planner"] {
    <<simple component>>
  }
  class n1["Resource row"] {
    <<simple component>>
  }
  class n2["Avatar"] {
    <<primitive>>
  }
  class n3["Availability colour (free, busy, tentative)"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n1 *-- "1" n2
  n1 *-- "1" n3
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

**Principles applied:** Practical UI L01: Group related information; Von Restorff effect: the one thing that differs is noticed; use emphasis sparingly

**ORCA guide items covered:** Shift planner (roster)

---

## Booking slot picker

`id: booking-slot-picker` · level: simple components · source: ORCA

A date strip and the free slots on the chosen date, grouped by part of day.

Built from: `booking-slot`, `button-group`

Composition: A date strip and the free slots on the chosen date, grouped by part of day. Booking slot picker is a simple component composed of 2 simple components: Booking slot and Button group. Booking slot is itself composed of Time label. Button group is itself composed of Button. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 2 distinct primitives.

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
  class n3["Button group"] {
    <<simple component>>
  }
  class n4["Button"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n1 *-- "1" n2
  n0 *-- "1" n3
  n3 *-- "1" n4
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
        <button class="orca-booking-slot" type="button" aria-pressed="false">09:00</button>
      </li>
      <li>
        <button class="orca-booking-slot" type="button" aria-pressed="true">09:30</button>
      </li>
      <li>
        <button class="orca-booking-slot" type="button" disabled>10:00<span class="orca-booking-slot__note">Booked</span></button>
      </li>
    </ul>
  </div>
  <div>
    <h3 class="orca-booking__group">Afternoon</h3>
    <ul class="orca-booking-slots">
      <li>
        <button class="orca-booking-slot" type="button" aria-pressed="false">14:00</button>
      </li>
      <li>
        <button class="orca-booking-slot orca-booking-slot--limited" type="button" aria-pressed="false">15:30<span class="orca-booking-slot__note">Last one</span></button>
      </li>
    </ul>
  </div>
  <div class="orca-row">
    <button class="orca-button orca-button--primary" type="button">Book Tuesday 10 November, 09:30</button>
  </div>
</div>
```

**Classes:** `.orca-booking`, `.orca-date-strip`, `.orca-booking__group`

**Principles applied:** Practical UI R22: Live feedback only when it helps; Practical UI L09: Set spacing by relationship; Hick's law: fewer, clearer choices mean faster decisions

**ORCA guide items covered:** Booking slot picker

---

## Appointment picker

`id: appointment-picker` · level: simple components · source: ORCA

Booking in steps: service and person, then date and time, then confirm, with a running summary.

Built from: `steps`, `booking-slot`, `key-value-list`

Composition: Booking in steps: service and person, then date and time, then confirm, with a running summary. Appointment picker is a simple component composed of 3 simple components: Steps, Booking slot and Key/value list. Steps is itself composed of Step marker. Booking slot is itself composed of Time label. Key/value list is itself composed of Muted text. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 3 distinct primitives.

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
  class n3["Booking slot"] {
    <<simple component>>
  }
  class n4["Time label"] {
    <<primitive>>
  }
  class n5["Key/value list"] {
    <<simple component>>
  }
  class n6["Muted text"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n1 *-- "1" n2
  n0 *-- "1" n3
  n3 *-- "1" n4
  n0 *-- "1" n5
  n5 *-- "1" n6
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
      <span class="orca-steps__title">Service</span>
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

**Principles applied:** Hick's law: fewer, clearer choices mean faster decisions; Peak–end rule: people judge an experience by its peak and its end

**ORCA guide items covered:** Appointment picker

---

## Conflict resolver

`id: conflict-resolver` · level: simple components · source: ORCA

Shows two clashing bookings side by side, with what conflicts and clear choices to resolve it.

Built from: `conflict-warning`, `event-card`, `choice-group`

Composition: Shows two clashing bookings side by side, with what conflicts and clear choices to resolve it. Conflict resolver is a simple component composed of 3 simple components: Conflict warning, Event card and Choice group. Conflict warning is itself composed of Callout (info, success, warning, danger) and Button. Event card is itself composed of Event bar and Time label. Choice group is itself composed of Radio, Checkbox and Label. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 7 distinct primitives.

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
  class n3["Status icon"] {
    <<primitive>>
  }
  class n4["Button"] {
    <<primitive>>
  }
  class n5["Event card"] {
    <<simple component>>
  }
  class n6["Event bar"] {
    <<primitive>>
  }
  class n7["Time label"] {
    <<primitive>>
  }
  class n8["Choice group"] {
    <<simple component>>
  }
  class n9["Radio"] {
    <<primitive>>
  }
  class n10["Checkbox"] {
    <<primitive>>
  }
  class n11["Label"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n1 *-- "1" n2
  n2 *-- "1" n3
  n1 *-- "1" n4
  n0 *-- "1" n5
  n5 *-- "1" n6
  n5 *-- "1" n7
  n0 *-- "1" n8
  n8 *-- "1" n9
  n8 *-- "1" n10
  n8 *-- "1" n11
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

**Principles applied:** Practical UI L09: Set spacing by relationship; Hick's law: fewer, clearer choices mean faster decisions; Peak–end rule: people judge an experience by its peak and its end

**ORCA guide items covered:** Conflict resolver

---

## Event detail popover

`id: event-popover` · level: simple components · source: ORCA

A small card over the calendar when an event is clicked, showing title, time, place, people and quick actions.

Built from: `event-chip`, `panel-header`, `button-group`

Composition: A small card over the calendar when an event is clicked, showing title, time, place, people and quick actions. Event detail popover is a simple component composed of 3 simple components: Event chip, Panel header and Button group. Event chip is itself composed of Event dot and Time label. Panel header is itself composed of Panel title and Button. Button group is itself composed of Button. Button is used by more than one part, so it is drawn once, with a composition from each part that owns it. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 4 distinct primitives.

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
  class n4["Panel header"] {
    <<simple component>>
  }
  class n5["Panel title"] {
    <<primitive>>
  }
  class n6["Button"] {
    <<primitive>>
  }
  class n7["Button group"] {
    <<simple component>>
  }
  n0 *-- "1" n1
  n1 *-- "1" n2
  n1 *-- "1" n3
  n0 *-- "1" n4
  n4 *-- "1" n5
  n4 *-- "1" n6
  n0 *-- "1" n7
  n7 *-- "1" n6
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
  <span class="orca-event-chip__time">10:00</span>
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

**Principles applied:** Doherty threshold: respond within 400 ms; show progress for anything slower; Jakob's law: work the way products people already know work; Practical UI L09: Set spacing by relationship

**ORCA guide items covered:** Event detail popover

---

## Quick-add event

`id: quick-add-event` · level: simple components · source: ORCA

One text field that creates an event from a sentence ('Audit Friday 10:00 at North building') and shows what it understood before saving.

Built from: `input-group`

Composition: One text field that creates an event from a sentence ('Audit Friday 10:00 at North building') and shows what it understood before saving. Quick-add event is a simple component composed of 1 simple component: Input group. Input group is itself composed of Input addon (prefix, suffix), Text input and Button. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 3 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Quick-add event"] {
    <<simple component>>
  }
  class n1["Input group"] {
    <<simple component>>
  }
  class n2["Input addon (prefix, suffix)"] {
    <<primitive>>
  }
  class n3["Text input"] {
    <<primitive>>
  }
  class n4["Button"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n1 *-- "1" n2
  n1 *-- "1" n3
  n1 *-- "1" n4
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

**Principles applied:** Tesler's law: move unavoidable complexity from the user to the system; Practical UI R22: Live feedback only when it helps

**ORCA guide items covered:** Quick-add event

---

## Invitation response bar

`id: invitation-response-bar` · level: simple components · source: ORCA

A bar on an invitation asking 'Going?' with Yes, Maybe and No buttons, showing the current answer.

Built from: `button-group`, `choice-group`

Composition: A bar on an invitation asking 'Going?' with Yes, Maybe and No buttons, showing the current answer. Invitation response bar is a simple component composed of 2 simple components: Button group and Choice group. Button group is itself composed of Button. Choice group is itself composed of Radio, Checkbox and Label. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 4 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Invitation response bar"] {
    <<simple component>>
  }
  class n1["Button group"] {
    <<simple component>>
  }
  class n2["Button"] {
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
  n0 *-- "1" n1
  n1 *-- "1" n2
  n0 *-- "1" n3
  n3 *-- "1" n4
  n3 *-- "1" n5
  n3 *-- "1" n6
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

**Principles applied:** Fitts's law: big, close, well-spaced targets are faster and safer; Practical UI B03: One primary action

**ORCA guide items covered:** Invitation response bar

---
