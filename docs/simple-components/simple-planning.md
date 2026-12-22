# Planning

Tasks, milestones, deadlines, status and priority chips, plan cards, roadmaps, task lists and planning summaries.

## Task item

`id: task-item` · level: simple components · source: ORCA

A task row with a checkbox, a title, and chips for assignee, due date and priority.

Built from: `checkbox`, `assignee-chip`, `due-date-chip`, `priority-chip`

Composition: A task row with a checkbox, a title, and chips for assignee, due date and priority. Task item is a simple component composed of 4 parts: Checkbox, Assignee chip, Due-date chip and Priority chip. Due-date chip and Priority chip are optional (0..1); Assignee chip can appear any number of times, or not at all (0..*); every other part is there exactly once (1). Assignee chip is itself composed of Chip, Avatar and Icon. Due-date chip is itself composed of Chip, Planning icons and Date label. Priority chip is itself composed of Chip and Priority marker. Chip is used by more than one part, so it is drawn once, with a composition from each part that owns it. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 7 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Task item"] {
    <<simple component>>
  }
  class n1["Checkbox"] {
    <<primitive>>
  }
  class n2["Assignee chip"] {
    <<simple component>>
  }
  class n3["Chip"] {
    <<primitive>>
  }
  class n4["Avatar"] {
    <<primitive>>
  }
  class n5["Icon"] {
    <<primitive>>
  }
  class n6["Due-date chip"] {
    <<simple component>>
  }
  class n7["Planning icons"] {
    <<primitive>>
  }
  class n8["Date label"] {
    <<primitive>>
  }
  class n9["Priority chip"] {
    <<simple component>>
  }
  class n10["Priority marker"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "0..*" n2
  n2 *-- "1" n3
  n2 *-- "0..1" n4
  n2 *-- "0..1" n5
  n0 *-- "0..1" n6
  n6 *-- "1" n3
  n6 *-- "1" n7
  n6 *-- "1" n8
  n0 *-- "0..1" n9
  n9 *-- "1" n3
  n9 *-- "1" n10
```

### General description

A single to-do entry in a list, with a way to mark it done and a short description of what needs doing.

#### Use cases

- Personal and team to-do lists.
- Checklists for repeated processes such as onboarding or launches.
- Project follow-up lists with owners and dates.

#### When not to use it

- Complex work with many steps and dependencies: use a timeline or board instead.
- Plain notes with nothing to complete: use text.

#### Best practices

- Start the title with a verb so it reads as an action.
- Let people tick a task off with one click.
- Show owner and due date next to the title.
- Keep titles short enough to fit on one line.

### When to use

- Task lists, checklists, project and run follow-ups.

### How to use

- `<div class="orca-task">` with a checkbox labelled by the task title, `.orca-task__title`, `.orca-task__meta` chips and optional `.orca-task__end` actions.
- Done: `--done` strikes the title. Save at once and offer Undo in a toast.

#### Example: Tasks

```django
<div style="max-width: 36rem">
  <div class="orca-task">
    <label class="orca-check">
      <input type="checkbox" aria-label="Trim Entrance A video">
      <span class="orca-check__box"></span>
    </label>
    <span class="orca-task__title">Trim Entrance A video</span>
    <div class="orca-task__meta">
      <span class="orca-chip">
        <span class="orca-avatar orca-avatar--xs" aria-hidden="true">AL</span>
        <span class="orca-chip__text">Ada Lovelace</span>
      </span>
      <span class="orca-chip orca-chip--soon">
        {% icon "calendar" %}
        Due
        <time class="orca-date" datetime="2026-11-07">tomorrow</time>
      </span>
      <span class="orca-chip">
        <span class="orca-priority orca-priority--high"><span class="orca-priority__bars" aria-hidden="true"><i></i><i></i><i></i></span>High</span>
      </span>
    </div>
  </div>
  <div class="orca-task orca-task--done">
    <label class="orca-check">
      <input type="checkbox" checked aria-label="Draw zones for Gate 1">
      <span class="orca-check__box"></span>
    </label>
    <span class="orca-task__title">Draw zones for Gate 1</span>
    <div class="orca-task__meta">
      <span class="orca-chip orca-chip--done">Done</span>
    </div>
  </div>
  <div class="orca-task">
    <label class="orca-check">
      <input type="checkbox" aria-label="Check exposure at night">
      <span class="orca-check__box"></span>
    </label>
    <span class="orca-task__title">Check exposure at night</span>
    <div class="orca-task__meta">
      <span class="orca-chip">
        <span class="orca-avatar orca-avatar--xs" aria-hidden="true">GH</span>
        <span class="orca-chip__text">Grace Hopper</span>
      </span>
    </div>
  </div>
</div>
```

**Classes:** `.orca-task`, `.orca-task__title`, `.orca-task__meta`, `.orca-task__end`, `.orca-task--done`

**Tokens:** `--orca-space-4`, `--orca-space-12`, `--orca-space-8`, `--orca-hairline`, `--orca-border-weak`, `--orca-text-muted`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Fitts's law: big, close, well-spaced targets are faster and safer; Miller's law: chunk information so working memory is not overloaded; Doherty threshold: respond within 400 ms; show progress for anything slower

**ORCA guide items covered:** Task item

---

## Subtask item

`id: subtask-item` · level: simple components · source: ORCA

A smaller indented task under its parent, joined by a line.

Built from: `task-item`, `progress-chip`

Composition: A smaller indented task under its parent, joined by a line. Subtask item is a simple component composed of 2 simple components: Task item and Progress chip. Task item is itself composed of Checkbox, Assignee chip, Due-date chip and Priority chip. Progress chip is itself composed of Chip. Chip is used by more than one part, so it is drawn once, with a composition from each part that owns it. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 7 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Subtask item"] {
    <<simple component>>
  }
  class n1["Task item"] {
    <<simple component>>
  }
  class n2["Checkbox"] {
    <<primitive>>
  }
  class n3["Assignee chip"] {
    <<simple component>>
  }
  class n4["Chip"] {
    <<primitive>>
  }
  class n5["Avatar"] {
    <<primitive>>
  }
  class n6["Icon"] {
    <<primitive>>
  }
  class n7["Due-date chip"] {
    <<simple component>>
  }
  class n8["Planning icons"] {
    <<primitive>>
  }
  class n9["Date label"] {
    <<primitive>>
  }
  class n10["Priority chip"] {
    <<simple component>>
  }
  class n11["Priority marker"] {
    <<primitive>>
  }
  class n12["Progress chip"] {
    <<simple component>>
  }
  n0 *-- "1" n1
  n1 *-- "1" n2
  n1 *-- "0..*" n3
  n3 *-- "1" n4
  n3 *-- "0..1" n5
  n3 *-- "0..1" n6
  n1 *-- "0..1" n7
  n7 *-- "1" n4
  n7 *-- "1" n8
  n7 *-- "1" n9
  n1 *-- "0..1" n10
  n10 *-- "1" n4
  n10 *-- "1" n11
  n0 *-- "1" n12
  n12 *-- "1" n4
```

### General description

A smaller step that belongs to a larger task. It is usually shown indented beneath its parent.

#### Use cases

- Breaking a big task into steps that can be finished one at a time.
- Checklists inside a task, such as items to pack or review.
- Letting several people each own a part of one task.

#### When not to use it

- Steps that are really separate pieces of work: make them tasks of their own.
- Deep nesting: more than two levels gets hard to read.

#### Best practices

- Indent subtasks clearly under their parent.
- Show how many subtasks are done on the parent.
- Keep to one level of nesting.
- Complete the parent only when all steps are done, or say why not.

### When to use

- Breaking a task into steps.

### How to use

- `<div class="orca-task orca-task--sub">` after the parent; show the parent's progress in a progress chip ('2/5').

#### Example: Subtasks

```django
<div style="max-width: 36rem">
  <div class="orca-task">
    <label class="orca-check">
      <input type="checkbox" aria-label="Upload Gate 1 video">
      <span class="orca-check__box"></span>
    </label>
    <span class="orca-task__title">Upload Gate 1 video</span>
    <div class="orca-task__meta">
      <span class="orca-chip"><span class="orca-chip__bar" style="--orca-value: 50%"><span></span></span>1/2</span>
    </div>
  </div>
  <div class="orca-task orca-task--sub orca-task--done">
    <label class="orca-check">
      <input type="checkbox" checked aria-label="Mount bracket">
      <span class="orca-check__box"></span>
    </label>
    <span class="orca-task__title">Mount bracket</span>
  </div>
  <div class="orca-task orca-task--sub">
    <label class="orca-check">
      <input type="checkbox" aria-label="Connect to media server">
      <span class="orca-check__box"></span>
    </label>
    <span class="orca-task__title">Connect to media server</span>
  </div>
</div>
```

**Classes:** `.orca-task--sub`

**Tokens:** `--orca-space-24`, `--orca-space-16`, `--orca-hairline`, `--orca-border`, `--orca-type-detail`

**Principles applied:** Practical UI L01: Group related information; Miller's law: chunk information so working memory is not overloaded

**ORCA guide items covered:** Subtask item

---

## Milestone item

`id: milestone-item` · level: simple components · source: ORCA

A milestone row: diamond marker, name, date and state in words.

Built from: `milestone-marker`, `date-label`, `status-chip`

Composition: A milestone row: diamond marker, name, date and state in words. Milestone item is a simple component composed of 3 parts: Milestone marker, Date label and Status chip (planned, in progress, done, overdue). Status chip (planned, in progress, done, overdue) is itself composed of Chip. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 3 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Milestone item"] {
    <<simple component>>
  }
  class n1["Milestone marker"] {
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
  n0 *-- "1" n2
  n0 *-- "1" n3
  n3 *-- "1" n4
```

### General description

A marker for an important point in a plan, such as a launch or approval, shown with its name, date and state.

#### Use cases

- Roadmaps showing key dates.
- Project overviews that track big checkpoints.
- Reporting progress to people who do not need task detail.

#### When not to use it

- Everyday work that takes time: use a task.
- Hard external dates with legal or financial weight: use a deadline.

#### Best practices

- Name milestones as outcomes, such as 'Pilot live'.
- Show a clear date and a state in words.
- Keep the list short so each one matters.
- Mark missed milestones plainly, not only with colour.

### When to use

- Roadmaps, project overviews, milestone timelines.

### How to use

- `<div class="orca-plan-row">` with a milestone marker, `.orca-plan-row__body` (name + `__meta` date) and a status chip.

#### Example: Milestones

```django
<div style="max-width: 32rem">
  <div class="orca-plan-row">
    <span class="orca-milestone orca-milestone--done" aria-hidden="true"></span>
    <span class="orca-plan-row__body">
      <span>Pilot live</span>
      <span class="orca-plan-row__meta">
        <time class="orca-date" datetime="2026-03-03">3 March 2026</time>
      </span>
    </span>
    <span class="orca-chip orca-chip--done">Reached</span>
  </div>
  <div class="orca-plan-row">
    <span class="orca-milestone orca-milestone--upcoming" aria-hidden="true"></span>
    <span class="orca-plan-row__body">
      <span>All sites live</span>
      <span class="orca-plan-row__meta"><time class="orca-date" datetime="2026-12-01">1 December 2026</time> · in 25 days</span>
    </span>
    <span class="orca-chip orca-chip--planned">Planned</span>
  </div>
</div>
```

**Classes:** `.orca-plan-row`, `.orca-plan-row__body`, `.orca-plan-row__meta`

**Tokens:** `--orca-space-4`, `--orca-space-12`, `--orca-space-8`, `--orca-hairline`, `--orca-border-weak`, `--orca-type-detail`, `--orca-text-muted`

**Principles applied:** Jakob's law: work the way products people already know work; Practical UI C03: Communicate meaning beyond colour

**ORCA guide items covered:** Milestone item

---

## Deadline item

`id: deadline-item` · level: simple components · source: ORCA

A deadline row: flag, name, due date and time left or overdue.

Built from: `overdue-marker`, `due-date-chip`

Composition: A deadline row: flag, name, due date and time left or overdue. Deadline item is a simple component composed of 2 parts: Overdue marker and Due-date chip. Overdue marker and Due-date chip are optional (0..1). Due-date chip is itself composed of Chip, Planning icons and Date label. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 4 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Deadline item"] {
    <<simple component>>
  }
  class n1["Overdue marker"] {
    <<primitive>>
  }
  class n2["Due-date chip"] {
    <<simple component>>
  }
  class n3["Chip"] {
    <<primitive>>
  }
  class n4["Planning icons"] {
    <<primitive>>
  }
  class n5["Date label"] {
    <<primitive>>
  }
  n0 *-- "0..1" n1
  n0 *-- "0..1" n2
  n2 *-- "1" n3
  n2 *-- "1" n4
  n2 *-- "1" n5
```

### General description

An entry for a date by which something must be done, showing what is due and how much time is left or how late it is.

#### Use cases

- Compliance and legal dates.
- Renewals for licences, contracts or subscriptions.
- Lists of what is due soon across several projects.

#### When not to use it

- Soft targets in a plan: use a milestone.
- Work that people tick off in a list: use a task.

#### Best practices

- Show the exact date and the time remaining.
- Make overdue items stand out with words as well as colour.
- Sort the nearest deadline first.
- Tell people what is due, not only that something is.

### When to use

- Deadline lists, compliance dates, renewals.

### How to use

- `.orca-plan-row` with the deadline marker icon, `.orca-plan-row__body` (name + due date) and `.orca-plan-row__meta` (the quieter date), then a due-date chip (`--soon`) or an overdue marker.

#### Example: Deadlines

```django
<div style="max-width: 32rem">
  <div class="orca-plan-row">
    {% icon "flag" %}
    <span class="orca-plan-row__body">
      <span>Licence renewal</span>
      <span class="orca-plan-row__meta">Due 9 November 2026</span>
    </span>
    <span class="orca-chip orca-chip--soon">
      {% icon "calendar" %}
      <time class="orca-date" datetime="2026-11-09">In 3 days</time>
    </span>
  </div>
  <div class="orca-plan-row">
    {% icon "flag" %}
    <span class="orca-plan-row__body">
      <span>Quarterly report</span>
      <span class="orca-plan-row__meta">Due 4 November 2026</span>
    </span>
    <span class="orca-overdue">
      {% icon "error" %}
      Overdue by 2 days
    </span>
  </div>
</div>
```

**Classes:** `.orca-plan-row`, `.orca-plan-row__body`, `.orca-plan-row__meta`

**Tokens:** `--orca-space-4`, `--orca-space-12`, `--orca-space-8`, `--orca-hairline`, `--orca-border-weak`, `--orca-type-detail`, `--orca-text-muted`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Tesler's law: move unavoidable complexity from the user to the system; Peak–end rule: people judge an experience by its peak and its end; Practical UI C03: Communicate meaning beyond colour

**ORCA guide items covered:** Deadline item

---

## Reminder item

`id: reminder-item` · level: simple components · source: ORCA

A reminder that has come due: bell, text, time and Snooze or Done.

Built from: `planning-icons`, `button`, `relative-time`

Composition: A reminder that has come due: bell, text, time and Snooze or Done. Reminder item is a simple component composed of 3 primitives: Planning icons, Button and Relative time label. Button comes one or more times (1..*); every other part is there exactly once (1). It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Reminder item"] {
    <<simple component>>
  }
  class n1["Planning icons"] {
    <<primitive>>
  }
  class n2["Button"] {
    <<primitive>>
  }
  class n3["Relative time label"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1..*" n2
  n0 *-- "1" n3
```

### General description

A prompt that reminds someone about something at a set time, with quick ways to act on it or put it off.

#### Use cases

- Notification lists of things that have come due.
- Follow-ups on tasks or appointments.
- Sidebars that gather what needs attention today.

#### When not to use it

- Messages that need a reply or a decision: use a message or task.
- System errors and warnings: use an alert.

#### Best practices

- State what the reminder is about in plain words.
- Show when it was set for.
- Offer snooze and done right on the item.
- Let people choose how long to snooze.

### When to use

- Notification lists, task sidebars.

### How to use

- `.orca-plan-row` with the bell icon, `.orca-plan-row__body` (reminder text + time) and `.orca-plan-row__meta` (the quieter time), then two small buttons: Snooze (menu of times) and Done.

#### Example: Reminder

```django
<div class="orca-plan-row" style="max-width: 34rem">
  {% icon "notifications" %}
  <span class="orca-plan-row__body">
    <span>Check Gate 1 framing after install</span>
    <span class="orca-plan-row__meta">
      <time class="orca-relative-time" datetime="2026-11-06T09:00">Today, 09:00</time>
    </span>
  </span>
  <span class="orca-row">
    <button class="orca-button orca-button--sm" type="button">Snooze</button>
    <button class="orca-button orca-button--sm" type="button">Done</button>
  </span>
</div>
```

**Classes:** `.orca-plan-row`, `.orca-plan-row__body`, `.orca-plan-row__meta`

**Tokens:** `--orca-space-4`, `--orca-space-12`, `--orca-space-8`, `--orca-hairline`, `--orca-border-weak`, `--orca-type-detail`, `--orca-text-muted`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Fitts's law: big, close, well-spaced targets are faster and safer; Postel's law: accept varied input, output reliable and accessible UI

**ORCA guide items covered:** Reminder item

---

## Assignee chip

`id: assignee-chip` · level: simple components · source: ORCA

A small avatar and name showing who owns the item.

Built from: `chip`, `avatar`, `icon`

Composition: A small avatar and name showing who owns the item. Assignee chip is a simple component composed of 3 primitives: Chip, Avatar and Icon. Avatar and Icon are optional (0..1); every other part is there exactly once (1). It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Assignee chip"] {
    <<simple component>>
  }
  class n1["Chip"] {
    <<primitive>>
  }
  class n2["Avatar"] {
    <<primitive>>
  }
  class n3["Icon"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "0..1" n2
  n0 *-- "0..1" n3
```

### General description

A small tag showing who is responsible for an item, usually a picture or initials with a name.

#### Use cases

- Showing the owner of a task or ticket.
- Cards on a board where people scan for their own work.
- Filter lists by person.

#### When not to use it

- Showing a group of many people: use an avatar stack with a count.
- Long contact details: link to a profile instead.

#### Best practices

- Show the person's name as well as their picture.
- Show 'Unassigned' clearly when nobody owns the item.
- Keep the chip the same size as other chips.
- Make it clickable only if it does something useful.

### When to use

- Tasks, board cards, tickets.

### How to use

- `<span class="orca-chip"><span class="orca-avatar orca-avatar--xs" aria-hidden="true">AL</span><span class="orca-chip__text">Ada Lovelace</span></span>`; if unassigned, show the user icon and 'Unassigned'.

#### Example: Chips

```django
<div class="orca-row">
  <span class="orca-chip">
    <span class="orca-avatar orca-avatar--xs" aria-hidden="true">AL</span>
    <span class="orca-chip__text">Ada Lovelace</span>
  </span>
  <span class="orca-chip">
    {% icon "user" %}
    <span class="orca-chip__text">Unassigned</span>
  </span>
</div>
```

**Classes:** `.orca-chip`, `.orca-chip__text`

**Tokens:** `--orca-space-4`, `--orca-space-8`, `--orca-hairline`, `--orca-border`, `--orca-bg`, `--orca-text`, `--orca-type-detail`, `--orca-icon-xs`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Miller's law: chunk information so working memory is not overloaded; Practical UI S06: Make essential content visible or discoverable

**ORCA guide items covered:** Assignee chip

---

## Due-date chip

`id: due-date-chip` · level: simple components · source: ORCA

A calendar icon and the due date, amber when close, red and bold when overdue.

Built from: `chip`, `planning-icons`, `date-label`

Composition: A calendar icon and the due date, amber when close, red and bold when overdue. Due-date chip is a simple component composed of 3 primitives: Chip, Planning icons and Date label. It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Due-date chip"] {
    <<simple component>>
  }
  class n1["Chip"] {
    <<primitive>>
  }
  class n2["Planning icons"] {
    <<primitive>>
  }
  class n3["Date label"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
  n0 *-- "1" n3
```

### General description

A small tag that shows the date something is due, and changes its look as the date gets close or passes.

#### Use cases

- Tasks and cards that have a due date.
- Lists where people sort or scan by date.
- Warning that something is late.

#### When not to use it

- Dates that are only informational, such as when something was created: use plain text.
- Exact times of meetings: use an event.

#### Best practices

- Use relative words such as 'Tomorrow' for dates close by.
- Show the full date for dates further away.
- Mark overdue items with a word, not only red.
- Use the same date format everywhere.

### When to use

- Tasks, cards, deadlines.

### How to use

- `<span class="orca-chip">{% icon "calendar" %}<time datetime=…>Fri 13 Nov</time></span>`; `--soon` within 2 days; `--overdue` with 'Overdue, 4 Nov'.

#### Example: Due dates

```django
<div class="orca-row">
  <span class="orca-chip">
    {% icon "calendar" %}
    <time class="orca-date" datetime="2026-11-13">Fri 13 Nov</time>
  </span>
  <span class="orca-chip orca-chip--soon">
    {% icon "calendar" %}
    <time class="orca-date" datetime="2026-11-07">Tomorrow</time>
  </span>
  <span class="orca-chip orca-chip--overdue">
    {% icon "calendar" %}
    Overdue,
    <time class="orca-date" datetime="2026-11-04">4 Nov</time>
  </span>
</div>
```

**Classes:** `.orca-chip`, `.orca-chip--soon`, `.orca-chip--overdue`

**Tokens:** `--orca-space-4`, `--orca-space-8`, `--orca-hairline`, `--orca-border`, `--orca-bg`, `--orca-text`, `--orca-type-detail`, `--orca-icon-xs`, `--orca-caution`, `--orca-negative`, `--orca-weight-strong`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Practical UI C03: Communicate meaning beyond colour; Peak–end rule: people judge an experience by its peak and its end; Tesler's law: move unavoidable complexity from the user to the system

**ORCA guide items covered:** Due-date chip

---

## Status chip (planned, in progress, done, overdue)

`id: status-chip` · level: simple components · source: ORCA

A plan item's state, each with its own shape: empty circle, half circle, full circle, square.

Built from: `chip`

Composition: A plan item's state, each with its own shape: empty circle, half circle, full circle, square. Status chip (planned, in progress, done, overdue) is a simple component composed of 1 primitive: Chip. It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Status chip (planned, in progress, done, overdue)"] {
    <<simple component>>
  }
  class n1["Chip"] {
    <<primitive>>
  }
  n0 *-- "1" n1
```

### General description

A small tag that says what state an item is in, such as planned, in progress, done or overdue.

#### Use cases

- Showing progress of tasks, requests or runs.
- Filtering lists by state.
- Helping people see at a glance what needs attention.

#### When not to use it

- Counts or percentages of progress: use a progress bar.
- Urgent system problems: use an alert.

#### Best practices

- Use a short word for every state, never colour alone.
- Keep the same set of states across the product.
- Give each state its own shape or icon.
- Do not invent extra states unless people need them.

### When to use

- Tasks, milestones, runs, requests.

### How to use

- `<span class="orca-chip orca-chip--planned">Planned</span>`, `--progress` (In progress), `--done` (Done), `--blocked` (Blocked), `--overdue` (Overdue).

#### Example: States

```django
<div class="orca-row">
  <span class="orca-chip orca-chip--planned">Planned</span>
  <span class="orca-chip orca-chip--progress">In progress</span>
  <span class="orca-chip orca-chip--done">Done</span>
  <span class="orca-chip orca-chip--blocked">Blocked</span>
  <span class="orca-chip orca-chip--overdue">Overdue</span>
</div>
```

**Classes:** `.orca-chip--planned`, `.orca-chip--progress`, `.orca-chip--done`, `.orca-chip--blocked`, `.orca-chip--overdue`

**Tokens:** `--orca-radius-round`, `--orca-neutral`, `--orca-info`, `--orca-positive`, `--orca-caution`, `--orca-negative`, `--orca-weight-strong`

**Principles applied:** Practical UI C03: Communicate meaning beyond colour; Practical UI W10: Use one term for one concept

**ORCA guide items covered:** Status chip (planned, in progress, done, overdue)

---

## Priority chip

`id: priority-chip` · level: simple components · source: ORCA

A priority marker in chip form, to sit beside other chips.

Built from: `chip`, `priority-marker`

Composition: A priority marker in chip form, to sit beside other chips. Priority chip is a simple component composed of 2 primitives: Chip and Priority marker. It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Priority chip"] {
    <<simple component>>
  }
  class n1["Chip"] {
    <<primitive>>
  }
  class n2["Priority marker"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
```

### General description

A small tag that shows how important or urgent an item is, such as low, medium, high or urgent.

#### Use cases

- Ordering tasks and tickets by importance.
- Helping teams decide what to work on first.
- Filtering lists to the most urgent items.

#### When not to use it

- Dates and deadlines: use a due date.
- Too many levels: three or four are enough.

#### Best practices

- Pair the symbol with a word so it works without colour.
- Hide the normal level to reduce clutter.
- Keep the scale small and the order obvious.
- Use the same wording everywhere.

### When to use

- Tasks and board cards.

### How to use

- `<span class="orca-chip"><span class="orca-priority orca-priority--medium">…bars…Medium</span></span>`. Omit it for 'normal' priority to cut noise.

#### Example: Priorities

```django
<div class="orca-row">
  <span class="orca-chip">
    <span class="orca-priority orca-priority--medium"><span class="orca-priority__bars" aria-hidden="true"><i></i><i></i><i></i></span>Medium</span>
  </span>
  <span class="orca-chip">
    <span class="orca-priority orca-priority--urgent"><span class="orca-priority__bars" aria-hidden="true"><i></i><i></i><i></i></span>Urgent</span>
  </span>
</div>
```

**Classes:** `.orca-chip`

**Tokens:** `--orca-space-4`, `--orca-space-8`, `--orca-hairline`, `--orca-border`, `--orca-bg`, `--orca-text`, `--orca-type-detail`, `--orca-icon-xs`

**Principles applied:** Practical UI C03: Communicate meaning beyond colour; Practical UI F09: Keep visual and functional behaviour consistent; Von Restorff effect: the one thing that differs is noticed; use emphasis sparingly

**ORCA guide items covered:** Priority chip

---

## Progress chip

`id: progress-chip` · level: simple components · source: ORCA

A tiny bar and a count ('3/5') of finished sub-items.

Built from: `chip`

Composition: A tiny bar and a count ('3/5') of finished sub-items. Progress chip is a simple component composed of 1 primitive: Chip. It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Progress chip"] {
    <<simple component>>
  }
  class n1["Chip"] {
    <<primitive>>
  }
  n0 *-- "1" n1
```

### General description

A small tag showing how much of an item is finished, with a tiny bar and a count such as 3/5.

#### Use cases

- Tasks with subtasks or checklists.
- Plans and projects shown in lists.
- Letting people see progress without opening the item.

#### When not to use it

- Long waits such as uploads: use a full progress bar.
- Items with only one step: use a status.

#### Best practices

- Show both the count and the bar.
- Count finished steps out of the total.
- Add a text label for screen readers.
- Update it as soon as a step is done.

### When to use

- Tasks with subtasks, checklists, plans.

### How to use

- `<span class="orca-chip"><span class="orca-chip__bar" style="--orca-value: 60%"><span></span></span>3/5</span>` with an `aria-label` '3 of 5 steps done'.

#### Example: Progress

```django
<span class="orca-chip" aria-label="3 of 5 steps done"><span class="orca-chip__bar" style="--orca-value: 60%"><span></span></span>3/5</span>
```

**Classes:** `.orca-chip`, `.orca-chip__bar`

**Tokens:** `--orca-space-4`, `--orca-space-8`, `--orca-hairline`, `--orca-border`, `--orca-bg`, `--orca-text`, `--orca-type-detail`, `--orca-icon-xs`, `--orca-accent`

**APIs:** `--orca-value` — Sets a progress or fill amount from 0 to 100 percent.

**Principles applied:** Doherty threshold: respond within 400 ms; show progress for anything slower; Practical UI W11: Make numbers scannable

**ORCA guide items covered:** Progress chip

---

## Gantt bar

`id: gantt-bar` · level: simple components · source: ORCA

A task drawn as a bar on a time grid, with a progress line and milestone diamonds.

Built from: `milestone-marker`

Composition: A task drawn as a bar on a time grid, with a progress line and milestone diamonds. Gantt bar is a simple component composed of 1 primitive: Milestone marker. Milestone marker is optional (0..1). It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Gantt bar"] {
    <<simple component>>
  }
  class n1["Milestone marker"] {
    <<primitive>>
  }
  n0 *-- "0..1" n1
```

### General description

A horizontal bar on a calendar-like grid, showing when a task starts and ends, and often how far along it is.

#### Use cases

- Project timelines with tasks that overlap.
- Roadmaps showing what happens when.
- Spotting delays and gaps in a plan.

#### When not to use it

- Simple to-do lists: use a task list.
- Tracking work by stage: use a board.

#### Best practices

- Show a clear time scale at the top.
- Mark late and finished work in more than colour.
- Offer a list version for screen readers.
- Let the grid scroll sideways on small screens.

### When to use

- Project timelines and roadmaps.

### How to use

- `<div class="orca-gantt" style="--orca-cols: 7">` of `.orca-gantt-row`s: `.orca-gantt-row__label` and `.orca-gantt-row__lane` holding `<a class="orca-gantt-bar" style="--orca-start: 14%; --orca-span: 43%; --orca-progress: 60%">`.
- Variants `--done`, `--late`; milestones are milestone markers with `--orca-start`. Wrap in `.orca-table-wrap` to scroll sideways, and offer a list view for screen readers.

#### Example: Timeline

```django
<div class="orca-table-wrap">
  <div class="orca-gantt" style="--orca-cols: 7" role="list" aria-label="Installation plan, week 45">
    <div class="orca-gantt-row" role="listitem">
      <span class="orca-gantt-row__label">Upload videos</span>
      <span class="orca-gantt-row__lane">
        <a class="orca-gantt-bar orca-gantt-bar--done" href="#" style="--orca-start: 0%; --orca-span: 28%; --orca-progress: 100%">Done</a>
      </span>
    </div>
    <div class="orca-gantt-row" role="listitem">
      <span class="orca-gantt-row__label">Connect media servers</span>
      <span class="orca-gantt-row__lane">
        <a class="orca-gantt-bar" href="#" style="--orca-start: 28%; --orca-span: 43%; --orca-progress: 60%">60%</a>
      </span>
    </div>
    <div class="orca-gantt-row" role="listitem">
      <span class="orca-gantt-row__label">Draw zones</span>
      <span class="orca-gantt-row__lane">
        <a class="orca-gantt-bar orca-gantt-bar--late" href="#" style="--orca-start: 57%; --orca-span: 28%">Late</a>
        <span class="orca-milestone" style="--orca-start: 92%" role="img" aria-label="Go live milestone"></span>
      </span>
    </div>
  </div>
</div>
```

**Classes:** `.orca-gantt`, `.orca-gantt-row`, `.orca-gantt-row__label`, `.orca-gantt-row__lane`, `.orca-gantt-bar`, `.orca-gantt-bar--done`, `.orca-gantt-bar--late`

**Tokens:** `--orca-space-8`, `--orca-hairline`, `--orca-border-weak`, `--orca-gridline`, `--orca-accent`, `--orca-bg`, `--orca-bar`, `--orca-text`, `--orca-font-sans`, `--orca-positive-bg-hover`, `--orca-positive`, `--orca-negative`

**APIs:** `--orca-cols` — Sets the number of columns in the component's grid; the CSS default applies when unset.; `--orca-start` — Sets an item's offset from the start of the timeline track, as a percentage.; `--orca-span` — Sets the portion of the timeline track occupied by an item, as a percentage.; `--orca-event` — Sets an event's raw chart color; it defaults to the ORCA accent color.; `--orca-progress` — Sets the completed portion of the track as a percentage.

**Principles applied:** Practical UI L03: Establish an order of importance; Practical UI C03: Communicate meaning beyond colour

**ORCA guide items covered:** Gantt bar

---

## Plan card

`id: plan-card` · level: simple components · source: ORCA

A plan summary: name, period, progress and counts of open, done and late items.

Built from: `linked-card`, `progress-bar`, `status-chip`

Composition: A plan summary: name, period, progress and counts of open, done and late items. Plan card is a simple component composed of 3 parts: Linked card, Progress bar and Status chip (planned, in progress, done, overdue). Status chip (planned, in progress, done, overdue) comes one or more times (1..*); every other part is there exactly once (1). Linked card is itself composed of Card. Status chip (planned, in progress, done, overdue) is itself composed of Chip. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 5 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Plan card"] {
    <<simple component>>
  }
  class n1["Linked card"] {
    <<simple component>>
  }
  class n2["Card"] {
    <<simple component>>
  }
  class n3["Card kicker"] {
    <<primitive>>
  }
  class n4["Card title"] {
    <<primitive>>
  }
  class n5["Card meta"] {
    <<primitive>>
  }
  class n6["Progress bar"] {
    <<primitive>>
  }
  class n7["Status chip (planned, in progress, done, overdue)"] {
    <<simple component>>
  }
  class n8["Chip"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n1 *-- "1" n2
  n2 *-- "0..1" n3
  n2 *-- "1" n4
  n2 *-- "0..1" n5
  n0 *-- "1" n6
  n0 *-- "1..*" n7
  n7 *-- "1" n8
```

### General description

A card that summarises one plan or project: its name, time period, how far along it is and what remains.

#### Use cases

- Lists of projects, sprints or rollouts.
- Dashboards showing several plans together.
- Quickly spotting which plans are late.

#### When not to use it

- Detailed plan content: open the plan page instead.
- A single task: use a task item.

#### Best practices

- Show the period and progress together.
- Put the name first and make the whole card clickable.
- Include counts of open, done and late items.
- Keep every card the same shape.

### When to use

- Lists of plans, sprints, projects.

### How to use

- A linked card with the name, the period (as date labels), progress with counts, and a footer of status chips with counts.

#### Example: Plan

```django
<article class="orca-card orca-card--link" style="max-width: 22rem">
  <div class="orca-card__body">
    <p class="orca-card-kicker">Rollout</p>
    <h3 class="orca-card-title">
      <a class="orca-card__link" href="#">North building go-live</a>
    </h3>
    <p class="orca-card-meta"><time datetime="2026-11-02">2 Nov</time>–<time datetime="2026-12-01">1 Dec 2026</time></p>
    <progress class="orca-progress" value="12" max="20" aria-label="12 of 20 tasks done" style="margin-top: var(--orca-space-8)"></progress>
  </div>
  <div class="orca-card__footer">
    <span class="orca-chip orca-chip--done">12 done</span>
    <span class="orca-chip orca-chip--progress">6 open</span>
    <span class="orca-chip orca-chip--overdue">2 late</span>
  </div>
</article>
```

**Classes:** `.orca-card`, `.orca-card--link`

**Tokens:** `--orca-bg-panel`, `--orca-text`, `--orca-focus-width`, `--orca-focus`

**Principles applied:** Miller's law: chunk information so working memory is not overloaded; Peak–end rule: people judge an experience by its peak and its end

**ORCA guide items covered:** Plan card

---

## Board card

`id: board-card` · level: simple components · source: ORCA

A card on a kanban board: title, labels, due date, assignee and a drag handle.

Built from: `drag-handle`, `tag`, `due-date-chip`, `avatar`

Composition: A card on a kanban board: title, labels, due date, assignee and a drag handle. Board card is a simple component composed of 4 parts: Drag handle, Tag, Due-date chip and Avatar. Tag comes one or more times (1..*); every other part is there exactly once (1). Due-date chip is itself composed of Chip, Planning icons and Date label. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 6 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Board card"] {
    <<simple component>>
  }
  class n1["Drag handle"] {
    <<primitive>>
  }
  class n2["Tag"] {
    <<primitive>>
  }
  class n3["Due-date chip"] {
    <<simple component>>
  }
  class n4["Chip"] {
    <<primitive>>
  }
  class n5["Planning icons"] {
    <<primitive>>
  }
  class n6["Date label"] {
    <<primitive>>
  }
  class n7["Avatar"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1..*" n2
  n0 *-- "1" n3
  n3 *-- "1" n4
  n3 *-- "1" n5
  n3 *-- "1" n6
  n0 *-- "1" n7
```

### General description

A small card for one piece of work on a board of columns, such as a kanban board.

#### Use cases

- Tracking work as it moves between stages.
- Team task boards.
- Sales or hiring pipelines.

#### When not to use it

- Long text or lots of detail: link to a full page.
- Work with strict date order: use a timeline.

#### Best practices

- Show only the key facts: title, owner and date.
- Keep every card the same layout.
- Provide a menu to move cards without dragging.
- Make the title a link to the full item.

### When to use

- Kanban boards and planners.

### How to use

- `<article class="orca-board-card">` with `.orca-board-card__head` (drag handle + `.orca-board-card__title` link), tags, and `.orca-board-card__foot` (due-date chip, priority chip, assignee avatar).
- Offer a 'Move to' menu as an alternative to dragging.

#### Example: Card

```django
<article class="orca-board-card" style="max-width: 18rem">
  <div class="orca-board-card__head">
    <button class="orca-drag-handle" type="button" aria-label="Move Trim Entrance A video">
      {% icon "drag" %}
    </button>
    <h3 class="orca-board-card__title">
      <a href="#">Trim Entrance A video</a>
    </h3>
  </div>
  <div class="orca-row">
    <span class="orca-tag">Video</span>
    <span class="orca-tag">North building</span>
  </div>
  <div class="orca-board-card__foot">
    <span class="orca-chip orca-chip--soon">
      {% icon "calendar" %}
      <time class="orca-date" datetime="2026-11-07">Tomorrow</time>
    </span>
    <span class="orca-avatar orca-avatar--xs" title="Ada Lovelace">AL</span>
  </div>
</article>
```

**Classes:** `.orca-board-card`, `.orca-board-card__head`, `.orca-board-card__title`, `.orca-board-card__foot`

**Tokens:** `--orca-space-8`, `--orca-space-12`, `--orca-bg-elevated`, `--orca-space-4`, `--orca-type-body`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Miller's law: chunk information so working memory is not overloaded; Postel's law: accept varied input, output reliable and accessible UI; Fitts's law: big, close, well-spaced targets are faster and safer

**ORCA guide items covered:** Board card

---

## Resource row

`id: resource-row` · level: simple components · source: ORCA

A person or resource with their workload and a row of day cells showing availability.

Built from: `avatar`, `availability-color`, `small-text`

Composition: A person or resource with their workload and a row of day cells showing availability. Resource row is a simple component composed of 3 primitives: Avatar, Availability colour (free, busy, tentative) and Small text. Availability colour (free, busy, tentative) comes one or more times (1..*); Small text can appear any number of times, or not at all (0..*); every other part is there exactly once (1). It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Resource row"] {
    <<simple component>>
  }
  class n1["Avatar"] {
    <<primitive>>
  }
  class n2["Availability colour (free, busy, tentative)"] {
    <<primitive>>
  }
  class n3["Small text"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1..*" n2
  n0 *-- "0..*" n3
```

### General description

A row for one person, team or piece of equipment, showing how busy they are across days or weeks.

#### Use cases

- Planning who can take on more work.
- Staff rosters and shift schedules.
- Booking shared equipment or rooms.

#### When not to use it

- Individual task lists: use tasks.
- Showing a single appointment: use a calendar event.

#### Best practices

- Line up every row on the same days.
- Show hours as numbers, not only colours.
- Label each day cell for screen readers.
- Show total load beside the name.

### When to use

- Capacity planners, rosters, resource schedulers.

### How to use

- `<div class="orca-resource-row" style="--orca-cols: 7">` with `.orca-resource-row__who` (avatar, name, `__load` '32 of 40 h') and `.orca-resource-row__slots` of spans using availability fills and hour counts.
- Give each slot an accessible label ('Monday, 8 h, busy').

#### Example: Two people

```django
<div style="max-width: 40rem">
  <div class="orca-resource-row" style="--orca-cols: 5">
    <div class="orca-resource-row__who">
      <span class="orca-avatar orca-avatar--s" aria-hidden="true">AL</span>
      <span>
        <span>Ada Lovelace</span>
        <br>
        <span class="orca-resource-row__load">32 of 40 h</span>
      </span>
    </div>
    <div class="orca-resource-row__slots">
      <span class="orca-avail-fill--busy" aria-label="Monday, 8 h, busy">8</span>
      <span class="orca-avail-fill--busy" aria-label="Tuesday, 8 h, busy">8</span>
      <span class="orca-avail-fill--free" aria-label="Wednesday, free">0</span>
      <span class="orca-avail-fill--tentative" aria-label="Thursday, 8 h, tentative">8</span>
      <span class="orca-avail-fill--busy" aria-label="Friday, 8 h, busy">8</span>
    </div>
  </div>
  <div class="orca-resource-row" style="--orca-cols: 5">
    <div class="orca-resource-row__who">
      <span class="orca-avatar orca-avatar--s" aria-hidden="true">GH</span>
      <span>
        <span>Grace Hopper</span>
        <br>
        <span class="orca-resource-row__load">On holiday</span>
      </span>
    </div>
    <div class="orca-resource-row__slots">
      {% for i in "12345" %}
        <span class="orca-avail-fill--busy orca-small" aria-label="Away">Away</span>
      {% endfor %}
    </div>
  </div>
</div>
```

**Classes:** `.orca-resource-row`, `.orca-resource-row__who`, `.orca-resource-row__load`, `.orca-resource-row__slots`

**Tokens:** `--orca-hairline`, `--orca-border-weak`, `--orca-space-8`, `--orca-type-detail`, `--orca-text-muted`, `--orca-space-4`, `--orca-font-sans`

**APIs:** `--orca-cols` — Sets the number of columns in the component's grid; the CSS default applies when unset.

**Principles applied:** Miller's law: chunk information so working memory is not overloaded; Practical UI C03: Communicate meaning beyond colour

**ORCA guide items covered:** Resource row

---

## Task list

`id: task-list` · level: simple components · source: ORCA

Tasks grouped by status or due date, each with checkbox, assignee, due date and status, plus a row to add more.

Built from: `task-item`, `status-chip`, `button`, `text-input`, `button-size`

Composition: Tasks grouped by status or due date, each with checkbox, assignee, due date and status, plus a row to add more. Task list is a simple component composed of 5 parts: Task item, Status chip (planned, in progress, done, overdue), Button, Text input and Button sizes. Task item and Status chip (planned, in progress, done, overdue) come one or more times (1..*); every other part is there exactly once (1). Task item is itself composed of Checkbox, Assignee chip, Due-date chip and Priority chip. Status chip (planned, in progress, done, overdue) is itself composed of Chip. Chip is used by more than one part, so it is drawn once, with a composition from each part that owns it. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 10 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Task list"] {
    <<simple component>>
  }
  class n1["Task item"] {
    <<simple component>>
  }
  class n2["Checkbox"] {
    <<primitive>>
  }
  class n3["Assignee chip"] {
    <<simple component>>
  }
  class n4["Chip"] {
    <<primitive>>
  }
  class n5["Avatar"] {
    <<primitive>>
  }
  class n6["Icon"] {
    <<primitive>>
  }
  class n7["Due-date chip"] {
    <<simple component>>
  }
  class n8["Planning icons"] {
    <<primitive>>
  }
  class n9["Date label"] {
    <<primitive>>
  }
  class n10["Priority chip"] {
    <<simple component>>
  }
  class n11["Priority marker"] {
    <<primitive>>
  }
  class n12["Status chip (planned, in progress, done, overdue)"] {
    <<simple component>>
  }
  class n13["Button"] {
    <<primitive>>
  }
  class n14["Text input"] {
    <<primitive>>
  }
  class n15["Button sizes"] {
    <<primitive>>
  }
  n0 *-- "1..*" n1
  n1 *-- "1" n2
  n1 *-- "0..*" n3
  n3 *-- "1" n4
  n3 *-- "0..1" n5
  n3 *-- "0..1" n6
  n1 *-- "0..1" n7
  n7 *-- "1" n4
  n7 *-- "1" n8
  n7 *-- "1" n9
  n1 *-- "0..1" n10
  n10 *-- "1" n4
  n10 *-- "1" n11
  n0 *-- "1..*" n12
  n12 *-- "1" n4
  n0 *-- "1" n13
  n0 *-- "1" n14
  n0 *-- "1" n15
```

### General description

A list of things to do, each with a checkbox so people can tick them off. Tasks often show who owns them and when they are due.

#### Use cases

- Personal to-do lists and team checklists.
- Showing the open steps of a project or record.
- Tracking what is due this week.

#### When not to use it

- Work with several stages needs a board, not a flat list.
- Tasks with dependencies and dates are clearer on a Gantt chart.

#### Best practices

- Group tasks by status or due date so the list is easy to scan.
- Let people add a task right in the list.
- Show who owns each task and when it is due.
- Offer undo after a task is ticked off by mistake.
- Put overdue tasks first.

### When to use

- Personal and team to-dos, and tasks tied to one record (a video's maintenance).

### How to use

- `<div class="orca-task-list">` with `h3.orca-task-list__group` headings and task items, ending with `.orca-task-list__add` (input + Add).
- Ticking saves at once (htmx) and moves the task to Done with an undo toast. Sort overdue tasks first.

#### Example: Tasks

```django
<div class="orca-task-list" style="max-width: 40rem">
  <h3 class="orca-task-list__group">This week</h3>
  {% for t in sample.tasks %}
    <div class="orca-task{% if t.status == "done" %} orca-task--done{% endif %}">
      <label class="orca-check">
        <input type="checkbox" aria-label="{{ t.title }}"{% if t.status == "done" %} checked{% endif %}>
        <span class="orca-check__box"></span>
      </label>
      <span class="orca-task__title">{{ t.title }}</span>
      <div class="orca-task__meta">
        <span class="orca-avatar orca-avatar--xs" aria-hidden="true">{{ t.assignee }}</span>
        {% if t.status != "done" %}
          <span class="orca-chip{% if t.due_state %} orca-chip--{{ t.due_state }}{% endif %}">
            {% icon "calendar" %}
            <time class="orca-date" datetime="{{ t.due_on }}">{{ t.due }}</time>
          </span>
        {% endif %}
        <span class="orca-chip orca-chip--{{ t.status }}">{{ t.status|capfirst }}</span>
      </div>
    </div>
  {% endfor %}
  <form class="orca-task-list__add" onsubmit="return false">
    <input class="orca-input orca-input--dense" aria-label="New task" placeholder="Add a task">
    <button class="orca-button orca-button--dense" type="submit">Add</button>
  </form>
</div>
```

**Classes:** `.orca-task-list`, `.orca-task-list__group`, `.orca-task-list__add`

**Tokens:** `--orca-space-16`, `--orca-space-8`, `--orca-type-label`, `--orca-text-muted`, `--orca-hairline`, `--orca-border-weak`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Jakob's law: work the way products people already know work; Peak–end rule: people judge an experience by its peak and its end; Practical UI L09: Set spacing by relationship

**ORCA guide items covered:** Task list

---

## Milestone timeline

`id: milestone-timeline` · level: simple components · source: ORCA

Key dates on one line: reached, next and upcoming milestones with their dates.

Built from: `muted-text`, `milestone-marker`

Composition: Key dates on one line: reached, next and upcoming milestones with their dates. Milestone timeline is a simple component composed of 2 primitives: Muted text and Milestone marker. Muted text and Milestone marker come one or more times (1..*). It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Milestone timeline"] {
    <<simple component>>
  }
  class n1["Muted text"] {
    <<primitive>>
  }
  class n2["Milestone marker"] {
    <<primitive>>
  }
  n0 *-- "1..*" n1
  n0 *-- "1..*" n2
```

### General description

A line of key dates that marks important points in a project, showing which are reached and which are still ahead.

#### Use cases

- Project overviews and status reports.
- Onboarding or customer journeys.
- Showing how far a rollout has come.

#### When not to use it

- Detailed task scheduling needs a Gantt chart.
- A long list of dates is better shown as a deadline list.

#### Best practices

- Keep to a handful of milestones, about 3 to 7.
- Show each date next to its name.
- Make reached and upcoming milestones look different, and say which in words.
- Point out the next milestone and how soon it is.

### When to use

- Project overviews, status reports, onboarding journeys.

### How to use

- `<ol class="orca-milestones" style="--orca-cols: 4">` of items with a milestone marker (done or upcoming), `.orca-milestones__name` and the date.
- Keep to 3–7 milestones; the next one carries 'in N days'.

#### Example: Rollout

```django
<div class="orca-table-wrap">
  <ol class="orca-milestones" style="--orca-cols: 4">
    <li>
      <span class="orca-milestone orca-milestone--done" aria-hidden="true"></span>
      <span class="orca-milestones__name">Pilot live</span>
      <span class="orca-muted">3 March 2026 · reached</span>
    </li>
    <li>
      <span class="orca-milestone orca-milestone--done" aria-hidden="true"></span>
      <span class="orca-milestones__name">North building</span>
      <span class="orca-muted">2 November · reached</span>
    </li>
    <li>
      <span class="orca-milestone orca-milestone--upcoming" aria-hidden="true"></span>
      <span class="orca-milestones__name">All sites live</span>
      <span>1 December · in 25 days</span>
    </li>
    <li>
      <span class="orca-milestone orca-milestone--upcoming" aria-hidden="true"></span>
      <span class="orca-milestones__name">Second city</span>
      <span class="orca-muted">March 2027</span>
    </li>
  </ol>
</div>
```

**Classes:** `.orca-milestones`, `.orca-milestones__name`

**Tokens:** `--orca-space-16`, `--orca-space-24`, `--orca-border`, `--orca-space-4`, `--orca-type-detail`, `--orca-space-8`, `--orca-type-body-strong`

**APIs:** `--orca-cols` — Sets the number of columns in the component's grid; the CSS default applies when unset.

**Principles applied:** Miller's law: chunk information so working memory is not overloaded; Peak–end rule: people judge an experience by its peak and its end

**ORCA guide items covered:** Milestone timeline

---

## Sprint or period overview

`id: period-overview` · level: simple components · source: ORCA

A sprint or period at a glance: dates, days left, goal, progress, plan summary and open work.

Built from: `summary-tiles`, `segmented-control`, `callout`, `heading`, `muted-text`, `progress-bar`, `small-text`

Composition: A sprint or period at a glance: dates, days left, goal, progress, plan summary and open work. Sprint or period overview is a simple component composed of 7 parts: Summary tiles, Segmented control, Callout (info, success, warning, danger), Heading (h1–h6), Muted text, Progress bar and Small text. Summary tiles is itself composed of Summary tile. Callout (info, success, warning, danger) is itself composed of Icon. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 8 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Sprint or period overview"] {
    <<simple component>>
  }
  class n1["Summary tiles"] {
    <<simple component>>
  }
  class n2["Summary tile"] {
    <<simple component>>
  }
  class n3["Tabular number"] {
    <<primitive>>
  }
  class n4["Status dot"] {
    <<primitive>>
  }
  class n5["Segmented control"] {
    <<primitive>>
  }
  class n6["Callout (info, success, warning, danger)"] {
    <<simple component>>
  }
  class n7["Icon"] {
    <<primitive>>
  }
  class n8["Heading (h1–h6)"] {
    <<primitive>>
  }
  class n9["Muted text"] {
    <<primitive>>
  }
  class n10["Progress bar"] {
    <<primitive>>
  }
  class n11["Small text"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n1 *-- "1..*" n2
  n2 *-- "1" n3
  n2 *-- "1" n4
  n0 *-- "1" n5
  n0 *-- "1" n6
  n6 *-- "1" n7
  n0 *-- "1" n8
  n0 *-- "1" n9
  n0 *-- "1" n10
  n0 *-- "1" n11
```

### General description

A summary page for a sprint, month or other period. It shows the dates, the goal, progress and the work still open.

#### Use cases

- Sprint pages in software teams.
- Monthly plans and reviews.
- Campaign periods with a goal and a deadline.

#### When not to use it

- A single task list is enough when there is no goal or period.
- Long-term direction belongs on a roadmap.

#### Best practices

- Show days left next to progress.
- State the goal in one sentence.
- Count done, open and late work separately.
- Let people switch to the previous or next period.
- Link each number to the tasks behind it.

### When to use

- Sprint pages, monthly plans, campaign periods.

### How to use

- `<div class="orca-period-overview">` with a page head (period name, dates, period selector), summary tiles (done, open, late, days left), the goal callout, the planning summary and a task list or board.

#### Example: Sprint 45

```django
<div class="orca-period-overview" style="max-width: 44rem">
  <div class="orca-row" style="justify-content: space-between">
    <div>
      <h2 class="orca-h3" style="margin: 0">Sprint 45</h2>
      <p class="orca-small orca-muted">2–13 November · 5 working days left</p>
    </div>
    <nav class="orca-segmented orca-segmented--dense" aria-label="Sprint">
      <a class="orca-segmented__item" href="#">44</a>
      <a class="orca-segmented__item" href="#" aria-current="page">45</a>
      <a class="orca-segmented__item" href="#">46</a>
    </nav>
  </div>
  <div class="orca-callout">
    {% icon "flag" %}
    <p class="orca-callout__title">Goal: Warehouse videos published by Friday 13</p>
  </div>
  <ul class="orca-summary-tiles">
    <li>
      <span class="orca-summary-tile">
        <span class="orca-summary-tile__value orca-num">12</span>
        <span class="orca-summary-tile__label"><span class="orca-dot orca-dot--positive"></span>Done</span>
      </span>
    </li>
    <li>
      <span class="orca-summary-tile">
        <span class="orca-summary-tile__value orca-num">6</span>
        <span class="orca-summary-tile__label"><span class="orca-dot"></span>Open</span>
      </span>
    </li>
    <li>
      <span class="orca-summary-tile">
        <span class="orca-summary-tile__value orca-num">2</span>
        <span class="orca-summary-tile__label"><span class="orca-dot orca-dot--negative"></span>Late</span>
      </span>
    </li>
  </ul>
  <progress class="orca-progress" value="12" max="20" aria-label="12 of 20 tasks done"></progress>
</div>
```

**Classes:** `.orca-period-overview`

**Tokens:** `--orca-space-16`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Peak–end rule: people judge an experience by its peak and its end; Von Restorff effect: the one thing that differs is noticed; use emphasis sparingly

**ORCA guide items covered:** Sprint or period overview

---

## Capacity planner

`id: capacity-planner` · level: simple components · source: ORCA

One row per person showing booked hours per day against capacity, with totals and over-allocation flagged.

Built from: `resource-row`, `icon`

Composition: One row per person showing booked hours per day against capacity, with totals and over-allocation flagged. Capacity planner is a simple component composed of 2 parts: Resource row and Icon. Resource row comes one or more times (1..*); every other part is there exactly once (1). Resource row is itself composed of Avatar, Availability colour (free, busy, tentative) and Small text. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 4 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Capacity planner"] {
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
  class n4["Small text"] {
    <<primitive>>
  }
  class n5["Icon"] {
    <<primitive>>
  }
  n0 *-- "1..*" n1
  n1 *-- "1" n2
  n1 *-- "1..*" n3
  n1 *-- "0..*" n4
  n0 *-- "1" n5
```

### General description

A grid of people against days that shows how many hours each person is booked compared with what they can do. It makes overloaded people easy to spot.

#### Use cases

- Assigning tasks or shifts fairly.
- Weekly planning meetings.
- Checking whether a team can take on more work.

#### When not to use it

- Tracking tasks themselves is better in a task list or board.
- Showing availability only is clearer in a calendar.

#### Best practices

- Show each person's total against their capacity.
- Flag over-allocation with an icon and words, not only colour.
- Show hours per day, not only a weekly total.
- Include each person's role for context.

### When to use

- Assigning tasks or shifts, weekly planning meetings.

### How to use

- `<div class="orca-capacity">` with `.orca-capacity__scale` (days and 'Total') then resource rows plus `.orca-capacity__total` (`is-over` when above capacity, with an icon and words).

#### Example: This week

```django
<div class="orca-table-wrap">
  <div class="orca-capacity">
    <div class="orca-capacity__scale" style="--orca-cols: 5">
      <span></span>
      <span>Mon</span>
      <span>Tue</span>
      <span>Wed</span>
      <span>Thu</span>
      <span>Fri</span>
      <span>Total</span>
    </div>
    {% for p in sample.people %}
      <div class="orca-resource-row" style="--orca-cols: 5">
        <div class="orca-resource-row__who">
          <span class="orca-avatar orca-avatar--s" aria-hidden="true">{{ p.initials }}</span>
          <span>
            <span>{{ p.name }}</span>
            <br>
            <span class="orca-resource-row__load">{{ p.role }}</span>
          </span>
        </div>
        <div class="orca-resource-row__slots">
          {% for h in p.days %}
            <span class="{% if h %}orca-avail-fill--busy{% else %}orca-avail-fill--free{% endif %}" aria-label="{{ h }} h">{{ h }}</span>
          {% endfor %}
        </div>
        <span class="orca-capacity__total{% if p.hours > p.capacity %} is-over{% endif %}">
          {% if p.hours > p.capacity %}
            {% icon "error" size="xs" %}
          {% endif %}
          {{ p.hours }}
          /
          {{ p.capacity }}
          h
        </span>
      </div>
    {% endfor %}
  </div>
</div>
```

**Classes:** `.orca-capacity`, `.orca-capacity__scale`, `.orca-capacity__total`

**Tokens:** `--orca-space-4`, `--orca-type-label`, `--orca-text-muted`, `--orca-space-8`, `--orca-type-detail`, `--orca-negative`, `--orca-weight-strong`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.; `--orca-cols` — Sets the number of columns in the component's grid; the CSS default applies when unset.

**Principles applied:** Von Restorff effect: the one thing that differs is noticed; use emphasis sparingly; Practical UI L01: Group related information

**ORCA guide items covered:** Capacity planner (workload by resource)

---

## Deadline list

`id: deadline-list` · level: simple components · source: ORCA

Deadlines grouped as Overdue, This week and Later, each with its date and time left.

Built from: `deadline-item`

Composition: Deadlines grouped as Overdue, This week and Later, each with its date and time left. Deadline list is a simple component composed of 1 simple component: Deadline item. Deadline item comes one or more times (1..*). Deadline item is itself composed of Overdue marker and Due-date chip. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 4 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Deadline list"] {
    <<simple component>>
  }
  class n1["Deadline item"] {
    <<simple component>>
  }
  class n2["Overdue marker"] {
    <<primitive>>
  }
  class n3["Due-date chip"] {
    <<simple component>>
  }
  class n4["Chip"] {
    <<primitive>>
  }
  class n5["Planning icons"] {
    <<primitive>>
  }
  class n6["Date label"] {
    <<primitive>>
  }
  n0 *-- "1..*" n1
  n1 *-- "0..1" n2
  n1 *-- "0..1" n3
  n3 *-- "1" n4
  n3 *-- "1" n5
  n3 *-- "1" n6
```

### General description

A list of upcoming due dates, usually grouped as overdue, this week and later. It helps people see what needs attention first.

#### Use cases

- Dashboards and record sidebars.
- Compliance and renewal tracking.
- Reminding people what is due soon.

#### When not to use it

- Work with many stages is better on a board.
- Events at a set time belong in a calendar.

#### Best practices

- Put overdue items first and mark them clearly.
- Show relative times like 'in 3 days' next to the date.
- Group by urgency, not by date alone.
- Keep each row to a name, a date and a state.

### When to use

- Dashboards, record sidebars, compliance and renewal tracking.

### How to use

- `<div class="orca-deadline-list">` with `h3.orca-deadline-list__group` (overdue modifier) and deadline items.

#### Example: Deadlines

```django
<div class="orca-deadline-list" style="max-width: 32rem">
  <h3 class="orca-deadline-list__group orca-deadline-list__group--overdue">Overdue</h3>
  <div class="orca-plan-row">
    {% icon "flag" %}
    <span class="orca-plan-row__body">
      <span>Quarterly report</span>
      <span class="orca-plan-row__meta">Due 4 November 2026</span>
    </span>
    <span class="orca-overdue">
      {% icon "error" %}
      Overdue by 2 days
    </span>
  </div>
  <h3 class="orca-deadline-list__group">This week</h3>
  <div class="orca-plan-row">
    {% icon "flag" %}
    <span class="orca-plan-row__body">
      <span>Licence renewal</span>
      <span class="orca-plan-row__meta">Due 9 November 2026</span>
    </span>
    <span class="orca-chip orca-chip--soon">
      {% icon "calendar" %}
      <time class="orca-date" datetime="2026-11-09">In 3 days</time>
    </span>
  </div>
  <h3 class="orca-deadline-list__group">Later</h3>
  <div class="orca-plan-row">
    {% icon "flag" %}
    <span class="orca-plan-row__body">
      <span>All sites live</span>
      <span class="orca-plan-row__meta">Due 1 December 2026</span>
    </span>
    <span class="orca-chip">
      {% icon "calendar" %}
      <time class="orca-date" datetime="2026-12-01">In 25 days</time>
    </span>
  </div>
</div>
```

**Classes:** `.orca-deadline-list`, `.orca-deadline-list__group`, `.orca-deadline-list__group--overdue`

**Tokens:** `--orca-space-16`, `--orca-space-4`, `--orca-type-label`, `--orca-text-muted`, `--orca-negative`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Practical UI L03: Establish an order of importance; Von Restorff effect: the one thing that differs is noticed; use emphasis sparingly

**ORCA guide items covered:** Deadline list

---

## Planning summary

`id: planning-summary` · level: simple components · source: ORCA

Paired bars comparing planned with done for each team, person or category, with the numbers.

Built from: `tabular-number`

Composition: Paired bars comparing planned with done for each team, person or category, with the numbers. Planning summary is a simple component composed of 1 primitive: Tabular number. Tabular number comes one or more times (1..*). It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Planning summary"] {
    <<simple component>>
  }
  class n1["Tabular number"] {
    <<primitive>>
  }
  n0 *-- "1..*" n1
```

### General description

A summary that compares what was planned with what was done, usually as paired bars with numbers, for each team, person or category.

#### Use cases

- Sprint reviews and monthly reports.
- Checking whether plans are realistic.
- Comparing workload across people or teams.

#### When not to use it

- Trends over many periods are better shown in a line chart.
- A single progress figure only needs a progress bar.

#### Best practices

- Show the numbers as well as the bars.
- Use outline and fill, not only colour, to tell planned from done.
- Scale all bars against the same maximum.
- Label each bar with a name.

### When to use

- Sprint reviews, monthly reports, period overviews.

### How to use

- `<ul class="orca-plan-summary">` of `.orca-plan-summary__row`: label, `.orca-plan-summary__bar` with `.orca-plan-summary__planned` (`--orca-planned`) and `.orca-plan-summary__done` (`--orca-done`) widths relative to the largest plan, and `.orca-plan-summary__value` ('12 of 15').

#### Example: Planned vs done

```django
<ul class="orca-plan-summary" aria-label="Tasks planned and done by person">
  <li class="orca-plan-summary__row">
    <span>Ada Lovelace</span>
    <span class="orca-plan-summary__bar" aria-hidden="true">
      <span class="orca-plan-summary__planned" style="--orca-planned: 100%"></span>
      <span class="orca-plan-summary__done" style="--orca-done: 80%"></span>
    </span>
    <span class="orca-plan-summary__value orca-num">12 of 15</span>
  </li>
  <li class="orca-plan-summary__row">
    <span>Grace Hopper</span>
    <span class="orca-plan-summary__bar" aria-hidden="true">
      <span class="orca-plan-summary__planned" style="--orca-planned: 67%"></span>
      <span class="orca-plan-summary__done" style="--orca-done: 67%"></span>
    </span>
    <span class="orca-plan-summary__value orca-num">10 of 10</span>
  </li>
  <li class="orca-plan-summary__row">
    <span>Alan Turing</span>
    <span class="orca-plan-summary__bar" aria-hidden="true">
      <span class="orca-plan-summary__planned" style="--orca-planned: 53%"></span>
      <span class="orca-plan-summary__done" style="--orca-done: 20%"></span>
    </span>
    <span class="orca-plan-summary__value orca-num">3 of 8</span>
  </li>
</ul>
```

**Classes:** `.orca-plan-summary`, `.orca-plan-summary__row`, `.orca-plan-summary__bar`, `.orca-plan-summary__planned`, `.orca-plan-summary__done`, `.orca-plan-summary__value`

**Tokens:** `--orca-space-12`, `--orca-type-detail`, `--orca-border-weak`, `--orca-border-width`, `--orca-border-strong`, `--orca-accent`

**APIs:** `--orca-planned` — Sets the total planned item count shown alongside completed items.; `--orca-done` — Sets the count of completed items shown alongside the planned total.

**Principles applied:** Peak–end rule: people judge an experience by its peak and its end; Practical UI C03: Communicate meaning beyond colour

**ORCA guide items covered:** Planning summary (planned vs done)

---

## Plan filter bar

`id: plan-filter-bar` · level: simple components · source: ORCA

A bar above a plan showing the period, applied assignee and status filters as removable chips, and the result count.

Built from: `filter-bar`, `period-selector`

Composition: A bar above a plan showing the period, applied assignee and status filters as removable chips, and the result count. Plan filter bar is a simple component composed of 2 simple components: Filter bar and Period selector. Filter bar is itself composed of Applied filters. Period selector is itself composed of Segmented control and Date label. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 8 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Plan filter bar"] {
    <<simple component>>
  }
  class n1["Filter bar"] {
    <<simple component>>
  }
  class n2["Applied filters"] {
    <<simple component>>
  }
  class n3["Tag"] {
    <<primitive>>
  }
  class n4["Link (tertiary action)"] {
    <<primitive>>
  }
  class n5["Icon"] {
    <<primitive>>
  }
  class n6["Button"] {
    <<primitive>>
  }
  class n7["Muted text"] {
    <<primitive>>
  }
  class n8["Small text"] {
    <<primitive>>
  }
  class n9["Period selector"] {
    <<simple component>>
  }
  class n10["Segmented control"] {
    <<primitive>>
  }
  class n11["Date label"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n1 *-- "0..1" n2
  n2 *-- "1" n3
  n2 *-- "1" n4
  n2 *-- "1" n5
  n2 *-- "1" n6
  n2 *-- "1..*" n7
  n2 *-- "1..*" n8
  n0 *-- "1" n9
  n9 *-- "1" n10
  n9 *-- "1..*" n11
```

### General description

A bar above a plan that shows the period being viewed and the filters applied, with a count of results. It keeps the plan's current view clear.

#### Use cases

- Above task lists, boards and Gantt charts.
- Narrowing a plan by period, person or status.
- Showing which filters are currently active.

#### When not to use it

- Pages with no filters do not need it.
- Many filters at once belong in a filter panel.

#### Best practices

- Show applied filters as chips that can be removed one by one.
- Offer one 'Clear all' action.
- Show the number of results.
- Keep the period control always visible.

### When to use

- Above task lists, boards, Gantt charts and deadline lists.

### How to use

- A row with the period selector, the applied filters as removable chips with 'Clear all', and a result count announced politely.
- Assignee and status are chosen in the `filter-drawer`, opened by the Filters button in the page actions.

#### Example: Plan filters

```django
<div class="orca-filter-bar">
  <nav class="orca-segmented orca-segmented--dense" aria-label="Period">
    <a class="orca-segmented__item" href="#" aria-current="page">This week</a>
    <a class="orca-segmented__item" href="#">Next week</a>
    <a class="orca-segmented__item" href="#">This month</a>
  </nav>
  <p class="orca-small orca-muted" style="margin: 0"><time class="orca-date" datetime="2026-11-02">2</time>–<time class="orca-date" datetime="2026-11-08">8 November 2026</time></p>
  <div class="orca-filter-bar__applied">
    <span class="orca-small orca-muted">Filtered by</span>
    <span class="orca-tag">
      <span class="orca-tag__text">Assignee: Alan Turing</span>
      <button class="orca-tag__remove" type="button" aria-label="Remove filter Assignee: Alan Turing">
        {% icon "close" %}
      </button>
    </span>
    <button class="orca-button orca-button--link" type="button">Clear all</button>
    <span class="orca-small orca-muted" aria-live="polite">2 tasks</span>
  </div>
</div>
```

**Classes:** `.orca-filter-bar`, `.orca-filter-bar__applied`

**Tokens:** `--orca-space-8`, `--orca-space-16`, `--orca-space-12`, `--orca-bg-alt`, `--orca-type-detail`, `--orca-space-4`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Hick's law: fewer, clearer choices mean faster decisions; Practical UI S08: Simplify decisions: remove, group, stage, recommend

**ORCA guide items covered:** Plan filter bar (period, assignee, status)

---
