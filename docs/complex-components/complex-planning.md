# Planning boards

The kanban board with drag and drop, the Gantt chart, and planning filters by period.

## Kanban board

`id: kanban-board` · level: complex components · source: ORCA

Status columns of cards that move by drag and drop or a 'Move to' menu, with work-in-progress limits.

Built from: `board-card`, `column-header`, `dropdown-menu`

Composition: Status columns of cards that move by drag and drop or a 'Move to' menu, with work-in-progress limits. Kanban board is a complex component composed of 3 parts: Board card, Column header and Dropdown menu. Board card is itself composed of Drag handle, Tag, Due-date chip and Avatar. Column header is itself composed of Badge. Dropdown menu is itself composed of Button and Dropdown item. It is complex rather than simple because it needs orca.js (data-orca-board and 2 more), server code and the complex component Dropdown menu. Altogether it comes down to 9 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Kanban board"] {
    <<complex component>>
  }
  class n1["Board card"] {
    <<simple component>>
  }
  class n2["Drag handle"] {
    <<primitive>>
  }
  class n3["Tag"] {
    <<primitive>>
  }
  class n4["Due-date chip"] {
    <<simple component>>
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
  class n8["Column header"] {
    <<simple component>>
  }
  class n9["Badge"] {
    <<primitive>>
  }
  class n10["Dropdown menu"] {
    <<complex component>>
  }
  class n11["Button"] {
    <<primitive>>
  }
  class n12["Dropdown item"] {
    <<simple component>>
  }
  class n13["Icon"] {
    <<primitive>>
  }
  class n14["Keyboard key"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n1 *-- "1" n2
  n1 *-- "1" n3
  n1 *-- "1" n4
  n4 *-- "1" n5
  n4 *-- "1" n6
  n1 *-- "1" n7
  n0 *-- "1" n8
  n8 *-- "1" n9
  n0 *-- "1" n10
  n10 *-- "1" n11
  n10 *-- "1" n12
  n12 *-- "1" n13
  n12 *-- "1" n14
```

### General description

A board of columns, one per stage of work, with cards that move from left to right as work progresses. It makes the flow of work visible.

#### Use cases

- Team workflows with a few stages.
- Support tickets, hiring pipelines or installation jobs.
- Spotting bottlenecks where cards pile up.

#### When not to use it

- Hundreds of cards or many columns are hard to read; use a filtered table.
- Work with fixed dates is better shown on a timeline.

#### Best practices

- Keep to a handful of columns with clear names.
- Limit how many cards can be in progress at once.
- Offer a non-drag way to move cards, for keyboard and touch.
- Keep card content short: title, owner and date.
- Show a count at the top of each column.

### When to use

- Team workflows with a few stages, such as installation jobs or support tickets.

### When not to use

- More than ~6 columns or hundreds of cards: use a table with a status filter.

### How to use

- `<div class="orca-board" data-orca-board>` of `section.orca-board__col` each with a head (name, `[data-orca-count]` badge, `.orca-board__limit`) and `<ul class="orca-board__cards" data-orca-column="key">` of board cards with `draggable="true"` and an `id`.
- Save on the `orca:moved` event (`detail.id`, `from`, `to`). Give each card a 'Move to' dropdown for keyboard and touch.
- Mark a column `is-over` when its count exceeds the limit.

### Accessibility

- Drag and drop is never the only way: each card has a 'Move to' menu; moves are announced.

#### Example: Board

```django
<div class="orca-board" data-orca-board aria-label="Installation board">
  <section class="orca-board__col" aria-label="Planned">
    <h3 class="orca-board__head">Planned <span class="orca-badge orca-badge--grey" data-orca-count>1</span></h3>
    <ul class="orca-board__cards" data-orca-column="planned">
      <li class="orca-board-card" id="kb-1" draggable="true">
        <div class="orca-board-card__head">
          <button class="orca-drag-handle" type="button" aria-label="Move Draw zones for Gate 1">
            {% icon "drag" %}
          </button>
          <h4 class="orca-board-card__title">
            <a href="#">Draw zones for Gate 1</a>
          </h4>
        </div>
        <div class="orca-row">
          <span class="orca-tag">Zones</span>
        </div>
        <div class="orca-board-card__foot">
          <span class="orca-chip">
            {% icon "calendar" %}
            Fri 13 Nov
          </span>
          <span class="orca-avatar orca-avatar--xs" title="GH">GH</span>
        </div>
      </li>
    </ul>
  </section>
  <section class="orca-board__col" aria-label="In progress">
    <h3 class="orca-board__head">In progress <span class="orca-badge orca-badge--grey" data-orca-count>2</span><span class="orca-board__limit">limit 2</span></h3>
    <ul class="orca-board__cards" data-orca-column="progress">
      <li class="orca-board-card" id="kb-2" draggable="true">
        <div class="orca-board-card__head">
          <button class="orca-drag-handle" type="button" aria-label="Move Trim Entrance A video">
            {% icon "drag" %}
          </button>
          <h4 class="orca-board-card__title">
            <a href="#">Trim Entrance A video</a>
          </h4>
        </div>
        <div class="orca-row">
          <span class="orca-tag">Video</span>
        </div>
        <div class="orca-board-card__foot">
          <span class="orca-chip orca-chip--soon">
            {% icon "calendar" %}
            Tomorrow
          </span>
          <span class="orca-avatar orca-avatar--xs" title="AL">AL</span>
        </div>
      </li>
      <li class="orca-board-card" id="kb-3" draggable="true">
        <div class="orca-board-card__head">
          <button class="orca-drag-handle" type="button" aria-label="Move Connect Gate 1 media server">
            {% icon "drag" %}
          </button>
          <h4 class="orca-board-card__title">
            <a href="#">Connect Gate 1 media server</a>
          </h4>
        </div>
        <div class="orca-row">
          <span class="orca-tag">Network</span>
        </div>
        <div class="orca-board-card__foot">
          <span class="orca-chip">
            {% icon "calendar" %}
            Mon 9 Nov
          </span>
          <span class="orca-avatar orca-avatar--xs" title="AT">AT</span>
        </div>
      </li>
    </ul>
  </section>
  <section class="orca-board__col" aria-label="Done">
    <h3 class="orca-board__head">Done <span class="orca-badge orca-badge--grey" data-orca-count>1</span></h3>
    <ul class="orca-board__cards" data-orca-column="done">
      <li class="orca-board-card" id="kb-4" draggable="true">
        <div class="orca-board-card__head">
          <button class="orca-drag-handle" type="button" aria-label="Move Mount Gate 1 bracket">
            {% icon "drag" %}
          </button>
          <h4 class="orca-board-card__title">
            <a href="#">Mount Gate 1 bracket</a>
          </h4>
        </div>
        <div class="orca-row">
          <span class="orca-tag">Install</span>
        </div>
        <div class="orca-board-card__foot">
          <span class="orca-chip">
            {% icon "calendar" %}
            2 Nov
          </span>
          <span class="orca-avatar orca-avatar--xs" title="AT">AT</span>
        </div>
      </li>
    </ul>
  </section>
</div>
```

### Server code

What your views, forms, URLs or settings provide for this element.

#### Board view and move endpoint

```python
# tasks/views.py
import json

from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from django.views.decorators.http import require_POST
from django.views.generic import TemplateView

from .models import Task


class Board(TemplateView):
    template_name = "orca/layouts/board.html"

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        tasks = Task.objects.select_related("assignee")
        ctx["board_columns"] = [
            {"key": key, "name": name, "limit": 4 if key == "progress" else None,
             "cards": [{"id": t.pk, "title": t.title, "url": t.get_absolute_url(), "tags": t.tag_names,
                        "due": t.due.strftime("%a %-d %b") if t.due else "", "due_state": t.due_state,
                        "assignee": t.assignee.get_full_name() if t.assignee else ""}
                       for t in tasks if t.status == key]}
            for key, name in Task.Status.choices
        ]
        ctx["title"] = "Board"
        return ctx


@login_required
@require_POST
def move_task(request):
    """Called by the page script when a card is dropped in another column."""
    data = json.loads(request.body)
    task = get_object_or_404(Task, pk=data["id"].removeprefix("card-"))
    task.status = data["to"]
    task.save(update_fields=["status"])
    return JsonResponse({"ok": True})


# The page script (in {% block extra_scripts %}): send each move to the view.
#   document.addEventListener("orca:moved", (e) => fetch("/tasks/move/", {
#     method: "POST", headers: {"X-CSRFToken": csrftoken, "Content-Type": "application/json"},
#     body: JSON.stringify(e.detail),   // {id: "card-12", from: "planned", to: "progress"}
#   }));
```

**Classes:** `.orca-board`, `.orca-board__col`, `.orca-board__head`, `.orca-board__limit`, `.orca-board__cards`

**Principles applied:** Practical UI L01: Group related information; Von Restorff effect: the one thing that differs is noticed; use emphasis sparingly; Jakob's law: work the way products people already know work

**ORCA guide items covered:** Kanban board

---

## Gantt chart

`id: gantt-chart` · level: complex components · source: ORCA

Task bars on a time scale, showing progress, dependencies, milestones and a today line.

Built from: `gantt-bar`, `milestone-item`

Composition: Task bars on a time scale, showing progress, dependencies, milestones and a today line. Gantt chart is a complex component composed of 2 simple components: Gantt bar and Milestone item. Gantt bar is itself composed of Milestone marker and Progress bar. Milestone item is itself composed of Milestone marker, Date label and Status chip (planned, in progress, done, overdue). Milestone marker is used by more than one part, so it is drawn once, with a composition from each part that owns it. It is complex rather than simple because it needs the orca_gantt template tag to draw it from your data and server code. Altogether it comes down to 4 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Gantt chart"] {
    <<complex component>>
  }
  class n1["Gantt bar"] {
    <<simple component>>
  }
  class n2["Milestone marker"] {
    <<primitive>>
  }
  class n3["Progress bar"] {
    <<primitive>>
  }
  class n4["Milestone item"] {
    <<simple component>>
  }
  class n5["Date label"] {
    <<primitive>>
  }
  class n6["Status chip (planned, in progress, done, overdue)"] {
    <<simple component>>
  }
  class n7["Badge"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n1 *-- "1" n2
  n1 *-- "1" n3
  n0 *-- "1" n4
  n4 *-- "1" n2
  n4 *-- "1" n5
  n4 *-- "1" n6
  n6 *-- "1" n7
```

### General description

A chart that shows tasks as horizontal bars along a time scale. It shows when each task starts and ends, how tasks overlap and how far along they are.

#### Use cases

- Planning projects with dated tasks and dependencies.
- Tracking rollouts or installations over weeks.
- Seeing which tasks are running late.

#### When not to use it

- Work without dates is better on a board or task list.
- High-level plans for stakeholders suit a roadmap.

#### Best practices

- Mark today with a clear line.
- Show progress inside each bar.
- Label late tasks with a word, not only a colour.
- Order tasks so dependencies read top to bottom.
- Keep the time scale short enough to read without scrolling.

### When to use

- Projects with dated, dependent tasks, such as rollouts and installations.

### When not to use

- Undated work: use a board or task list.

### How to use

- From your data: `{% orca_gantt rows start=start days=7 today=today label="Installation plan" %}` computes every position; rows are `[{"label", "start", "end", "progress", "state", "milestone", "url"}]`.
- By hand: `<div class="orca-gantt-chart" style="--orca-cols: 7">` with `.orca-gantt-chart__scale` (label column then period labels, `is-today`), then the Gantt rows, and `.orca-gantt-chart__today` with `--orca-at` (0–1) inside the gantt.
- Compute the `--orca-start` and `--orca-span` percentages in the view. Late bars get the late modifier and the word 'Late'.

#### Example: Week 45

```django
<div class="orca-table-wrap">
  <div class="orca-gantt-chart" style="--orca-cols: 7">
    <div class="orca-gantt-chart__scale">
      <span></span>
      <span>Mon 2</span>
      <span>Tue 3</span>
      <span>Wed 4</span>
      <span>Thu 5</span>
      <span class="is-today">Fri 6</span>
      <span>Sat 7</span>
      <span>Sun 8</span>
    </div>
    <div class="orca-gantt" style="--orca-cols: 7" role="list" aria-label="Installation plan, week 45">
      <span class="orca-gantt-chart__today" style="--orca-at: 0.64" aria-hidden="true"></span>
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
          <a class="orca-gantt-bar orca-gantt-bar--late" href="#" style="--orca-start: 43%; --orca-span: 28%">Late</a>
          <span class="orca-milestone" style="--orca-start: 92%" role="img" aria-label="Go live milestone, Sunday 8"></span>
        </span>
      </div>
    </div>
  </div>
</div>
```

### Server code

What your views, forms, URLs or settings provide for this element.

#### View

```python
# projects/views.py
import datetime as dt

from django.utils import timezone
from django.views.generic import TemplateView

from .models import Task


class Timeline(TemplateView):
    template_name = "orca/layouts/timeline.html"

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        today = timezone.localdate()
        start = dt.date.fromisoformat(self.request.GET.get("start", (today - dt.timedelta(days=today.weekday())).isoformat()))
        # Rows: label, start, end (dates, end included), progress 0–100, state "done" or "late", url, milestone.
        ctx["rows"] = [{"label": t.title, "start": t.starts_on, "end": t.due_on, "progress": t.progress,
                        "state": "done" if t.done else ("late" if t.due_on < today else ""), "url": t.get_absolute_url()}
                       for t in Task.objects.filter(due_on__gte=start)]
        ctx.update(title="Timeline", start=start, days=14, today=today,
                   period_title=f"{start:%-d %b} – {start + dt.timedelta(days=13):%-d %b %Y}",
                   prev_url=f"?start={start - dt.timedelta(days=14)}", next_url=f"?start={start + dt.timedelta(days=14)}",
                   today_url="?")
        return ctx
```

**Classes:** `.orca-gantt-chart`, `.orca-gantt-chart__scale`, `.orca-gantt-chart__today`

**Principles applied:** Practical UI L01: Group related information; Von Restorff effect: the one thing that differs is noticed; use emphasis sparingly

**ORCA guide items covered:** Gantt chart

---

## Sprint or period overview

`id: period-overview` · level: complex components · source: ORCA

A sprint or period at a glance: dates, days left, goal, progress, plan summary and open work.

Built from: `summary-tiles`, `planning-summary`, `period-selector`, `callout`

Composition: A sprint or period at a glance: dates, days left, goal, progress, plan summary and open work. Sprint or period overview is a complex component composed of 4 parts: Summary tiles, Planning summary, Period selector and Callout (info, success, warning, danger). Summary tiles is itself composed of Summary tile. Planning summary is itself composed of Legend item. Period selector is itself composed of Date-range picker and Date label. Callout (info, success, warning, danger) adds its own parts, shown in the diagram. It is complex rather than simple because it needs the complex components Period selector and Date-range picker. Altogether it comes down to 8 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Sprint or period overview"] {
    <<complex component>>
  }
  class n1["Summary tiles"] {
    <<simple component>>
  }
  class n2["Summary tile"] {
    <<simple component>>
  }
  class n3["Stat value"] {
    <<primitive>>
  }
  class n4["Status dot"] {
    <<primitive>>
  }
  class n5["Planning summary"] {
    <<simple component>>
  }
  class n6["Legend item"] {
    <<simple component>>
  }
  class n7["Swatch"] {
    <<primitive>>
  }
  class n8["Dot (chart marker)"] {
    <<primitive>>
  }
  class n9["Period selector"] {
    <<complex component>>
  }
  class n10["Date-range picker"] {
    <<complex component>>
  }
  class n11["Date input"] {
    <<primitive>>
  }
  class n12["Preset buttons"] {
    <<simple component>>
  }
  class n13["Tag"] {
    <<primitive>>
  }
  class n14["Date label"] {
    <<primitive>>
  }
  class n15["Callout (info, success, warning, danger)"] {
    <<simple component>>
  }
  class n16["Status icon"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n1 *-- "1" n2
  n2 *-- "1" n3
  n2 *-- "1" n4
  n0 *-- "1" n5
  n5 *-- "1" n6
  n6 *-- "1" n7
  n6 *-- "1" n8
  n0 *-- "1" n9
  n9 *-- "1" n10
  n10 *-- "1" n11
  n10 *-- "1" n12
  n12 *-- "1" n13
  n9 *-- "1" n14
  n0 *-- "1" n15
  n15 *-- "1" n16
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
  <dl class="orca-summary-tiles">
    <div class="orca-summary-tile">
      <dt>Done</dt>
      <dd>12</dd>
    </div>
    <div class="orca-summary-tile">
      <dt>Open</dt>
      <dd>6</dd>
    </div>
    <div class="orca-summary-tile">
      <dt>Late</dt>
      <dd>2</dd>
    </div>
  </dl>
  <progress class="orca-progress" value="12" max="20" aria-label="12 of 20 tasks done"></progress>
</div>
```

**Classes:** `.orca-period-overview`

**Principles applied:** Peak–end rule: people judge an experience by its peak and its end; Von Restorff effect: the one thing that differs is noticed; use emphasis sparingly

**ORCA guide items covered:** Sprint or period overview

---

## Plan filter bar

`id: plan-filter-bar` · level: complex components · source: ORCA

A bar above a plan showing the period, applied assignee and status filters as removable chips, and the result count.

Built from: `filter-bar`, `period-selector`

Composition: A bar above a plan showing the period, applied assignee and status filters as removable chips, and the result count. Plan filter bar is a complex component composed of 2 parts: Filter bar and Period selector. Filter bar is itself composed of Applied filters. Period selector is itself composed of Date-range picker and Date label. Tag is used by more than one part, so it is drawn once, with a composition from each part that owns it. It is complex rather than simple because it needs the complex components Period selector and Date-range picker. Altogether it comes down to 4 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Plan filter bar"] {
    <<complex component>>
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
  class n5["Period selector"] {
    <<complex component>>
  }
  class n6["Date-range picker"] {
    <<complex component>>
  }
  class n7["Date input"] {
    <<primitive>>
  }
  class n8["Preset buttons"] {
    <<simple component>>
  }
  class n9["Date label"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n1 *-- "1" n2
  n2 *-- "1" n3
  n2 *-- "1" n4
  n0 *-- "1" n5
  n5 *-- "1" n6
  n6 *-- "1" n7
  n6 *-- "1" n8
  n8 *-- "1" n3
  n5 *-- "1" n9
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

**Principles applied:** Hick's law: fewer, clearer choices mean faster decisions; Practical UI S08: Simplify decisions: remove, group, stage, recommend

**ORCA guide items covered:** Plan filter bar (period, assignee, status)

---

## Date-range filter bar

`id: date-range-filter-bar` · level: complex components · source: ORCA

A period filter for reports and plans: quick presets or a custom from–to range, with the chosen dates shown.

Built from: `date-range-picker`, `filter-bar`

Composition: A period filter for reports and plans: quick presets or a custom from–to range, with the chosen dates shown. Date-range filter bar is a complex component composed of 2 parts: Date-range picker and Filter bar. Date-range picker is itself composed of Date input and Preset buttons. Filter bar is itself composed of Applied filters. Tag is used by more than one part, so it is drawn once, with a composition from each part that owns it. It is complex rather than simple because it needs orca.js (data-orca-range and data-orca-range-output), server code and the complex component Date-range picker. Altogether it comes down to 3 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Date-range filter bar"] {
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
  class n5["Filter bar"] {
    <<simple component>>
  }
  class n6["Applied filters"] {
    <<simple component>>
  }
  class n7["Link (tertiary action)"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n1 *-- "1" n2
  n1 *-- "1" n3
  n3 *-- "1" n4
  n0 *-- "1" n5
  n5 *-- "1" n6
  n6 *-- "1" n4
  n6 *-- "1" n7
```

### General description

A control for choosing a time period, with quick presets such as 'last 30 days' and a custom start and end date.

#### Use cases

- Filtering reports and charts by period.
- Choosing the dates of a plan view.
- Setting the range of an export.

#### When not to use it

- Picking a single date is simpler with a date picker.
- Filtering by something other than time needs a regular filter.

#### Best practices

- Put common presets first.
- Always show the exact dates chosen.
- Use a clear format for dates.
- Reveal the custom range only when asked.

### When to use

- Above charts, reports, plan views and exports.

### How to use

- A filter bar with preset buttons (`aria-pressed`), a date range picker revealed by 'Custom', and the resolved dates; submit as `?from=…&to=…`.
- The period is a view control and stays visible; other page filters go in the filter drawer.

#### Example: Period

```django
<form class="orca-filter-bar" method="get" onsubmit="return false">
  <div class="orca-presets" role="group" aria-label="Quick periods">
    <button class="orca-tag" type="button" aria-pressed="false">Today</button>
    <button class="orca-tag" type="button" aria-pressed="true">This week</button>
    <button class="orca-tag" type="button" aria-pressed="false">Last 30 days</button>
    <button class="orca-tag" type="button" aria-pressed="false">Custom</button>
  </div>
  <fieldset class="orca-inline-fields" data-orca-range>
    <legend class="orca-sr-only">Custom period</legend>
    <div class="orca-field">
      <label class="orca-label" for="drf-a">From</label>
      <input class="orca-input orca-input--dense" type="date" id="drf-a" value="2026-11-02">
    </div>
    <span class="orca-inline-fields__sep" aria-hidden="true">–</span>
    <div class="orca-field">
      <label class="orca-label" for="drf-b">To</label>
      <input class="orca-input orca-input--dense" type="date" id="drf-b" value="2026-11-08">
    </div>
    <p class="orca-inline-fields__note" data-orca-range-output aria-live="polite">7 days</p>
  </fieldset>
</form>
```

### Server code

What your views, forms, URLs or settings provide for this element.

#### Form and view helper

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

**Classes:** `.orca-filter-bar`, `.orca-presets`

**Principles applied:** Practical UI S08: Simplify decisions: remove, group, stage, recommend; Hick's law: fewer, clearer choices mean faster decisions

**ORCA guide items covered:** Date-range filter bar

---
