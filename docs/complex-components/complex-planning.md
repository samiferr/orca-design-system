# Planning boards

The kanban board with drag and drop, the Gantt chart, and planning filters by period.

## Kanban board

`id: kanban-board` · level: complex components · source: ORCA

Status columns of cards that move by drag and drop or a 'Move to' menu, with work-in-progress limits.

Built from: `board-card`, `column-header`

Composition: Status columns of cards that move by drag and drop or a 'Move to' menu, with work-in-progress limits. Kanban board is a complex component composed of 2 simple components: Board card and Column header. Board card and Column header come one or more times (1..*). Board card is itself composed of Drag handle, Tag, Due-date chip and Avatar. Column header is itself composed of Badge. It is complex rather than simple because it needs orca.js (data-orca-board and 2 more) and server code. Altogether it comes down to 7 distinct primitives.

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
  class n5["Chip"] {
    <<primitive>>
  }
  class n6["Planning icons"] {
    <<primitive>>
  }
  class n7["Date label"] {
    <<primitive>>
  }
  class n8["Avatar"] {
    <<primitive>>
  }
  class n9["Column header"] {
    <<simple component>>
  }
  class n10["Badge"] {
    <<primitive>>
  }
  n0 *-- "1..*" n1
  n1 *-- "1" n2
  n1 *-- "1..*" n3
  n1 *-- "1" n4
  n4 *-- "1" n5
  n4 *-- "1" n6
  n4 *-- "1" n7
  n1 *-- "1" n8
  n0 *-- "1..*" n9
  n9 *-- "1" n10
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
            <time class="orca-date" datetime="2026-11-13">Fri 13 Nov</time>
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
            <time class="orca-date" datetime="2026-11-07">Tomorrow</time>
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
            <time class="orca-date" datetime="2026-11-09">Mon 9 Nov</time>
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
            <time class="orca-date" datetime="2026-11-02">2 Nov</time>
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

**Tokens:** `--orca-space-16`, `--orca-space-8`, `--orca-bg-alt`, `--orca-negative`, `--orca-weight-strong`, `--orca-space-4`, `--orca-type-body-strong`, `--orca-type-detail`, `--orca-text-muted`, `--orca-accent`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Practical UI L01: Group related information; Von Restorff effect: the one thing that differs is noticed; use emphasis sparingly; Jakob's law: work the way products people already know work

**ORCA guide items covered:** Kanban board

---

## Gantt chart

`id: gantt-chart` · level: complex components · source: ORCA

Task bars on a time scale, showing progress, dependencies, milestones and a today line.

Built from: `gantt-bar`

Composition: Task bars on a time scale, showing progress, dependencies, milestones and a today line. Gantt chart is a complex component composed of 1 simple component: Gantt bar. Gantt bar is itself composed of Milestone marker. It is complex rather than simple because it needs the orca_gantt template tag to draw it from your data and server code. Altogether it comes down to 1 distinct primitive.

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
  n0 *-- "1" n1
  n1 *-- "0..1" n2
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

**Tokens:** `--orca-hairline`, `--orca-border`, `--orca-space-4`, `--orca-type-label`, `--orca-text-muted`, `--orca-today`, `--orca-weight-strong`

**APIs:** `{% orca_gantt rows=() start=None days=7 today=None label='' %}` — Gantt chart with a day scale and a today line (see calendar_views.gantt_context).; `--orca-cols` — Sets the number of columns in the component's grid; the CSS default applies when unset.; `--orca-at` — Positions a timeline marker across the track as a fraction from 0 to 1.

**Principles applied:** Practical UI L01: Group related information; Von Restorff effect: the one thing that differs is noticed; use emphasis sparingly

**ORCA guide items covered:** Gantt chart

---

## Date-range filter bar

`id: date-range-filter-bar` · level: complex components · source: ORCA

A period filter for reports and plans: quick presets or a custom from–to range, with the chosen dates shown.

Built from: `date-range-picker`, `filter-bar`, `sr-only`

Composition: A period filter for reports and plans: quick presets or a custom from–to range, with the chosen dates shown. Date-range filter bar is a complex component composed of 3 parts: Date-range picker, Filter bar and Screen-reader-only text. Date-range picker is itself composed of Date input and Form field. Filter bar is itself composed of Applied filters. Icon is used by more than one part, so it is drawn once, with a composition from each part that owns it. It is complex rather than simple because it needs orca.js (data-orca-range and data-orca-range-output), server code and the complex component Date-range picker. Altogether it comes down to 15 distinct primitives.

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
  class n12["Filter bar"] {
    <<simple component>>
  }
  class n13["Applied filters"] {
    <<simple component>>
  }
  class n14["Tag"] {
    <<primitive>>
  }
  class n15["Link (tertiary action)"] {
    <<primitive>>
  }
  class n16["Button"] {
    <<primitive>>
  }
  class n17["Muted text"] {
    <<primitive>>
  }
  class n18["Small text"] {
    <<primitive>>
  }
  class n19["Screen-reader-only text"] {
    <<primitive>>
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
  n12 *-- "0..1" n13
  n13 *-- "1" n14
  n13 *-- "1" n15
  n13 *-- "1" n11
  n13 *-- "1" n16
  n13 *-- "1..*" n17
  n13 *-- "1..*" n18
  n0 *-- "1" n19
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

**Tokens:** `--orca-space-8`, `--orca-space-16`, `--orca-space-12`, `--orca-bg-alt`, `--orca-type-detail`, `--orca-space-4`

**Principles applied:** Practical UI S08: Simplify decisions: remove, group, stage, recommend; Hick's law: fewer, clearer choices mean faster decisions

**ORCA guide items covered:** Date-range filter bar

---
