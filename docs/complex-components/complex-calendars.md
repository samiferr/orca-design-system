# Calendars

Month, week, day, agenda and year views rendered on the server from a list of events.

## Month calendar

`id: month-calendar` · level: complex components · source: ORCA

Weeks of day cells showing each day's events, '+N more' when a day overflows, and a count dot on phones.

Built from: `calendar-header`, `weekday-header`, `week-row`

```mermaid
graph LR
  n0[["Month calendar<br/>complex component"]]
  n1["Calendar header<br/>simple component"]
  n2["Calendar navigation<br/>simple component"]
  n3("Icon button<br/>primitive")
  n4("Button<br/>primitive")
  n5("Planning icons<br/>primitive")
  n6["Calendar view switcher<br/>simple component"]
  n7("Month name<br/>primitive")
  n8["Weekday header<br/>simple component"]
  n9("Weekday name<br/>primitive")
  n10["Week row<br/>simple component"]
  n11["Day cell<br/>simple component"]
  n12("Day number<br/>primitive")
  n13("Today marker<br/>primitive")
  n14["Event chip<br/>simple component"]
  n15("Event dot<br/>primitive")
  n16("Time label<br/>primitive")
  n17["More-events link<br/>simple component"]
  n18("Link (tertiary action)<br/>primitive")
  n19["Holiday label<br/>simple component"]
  n20("Holiday marker<br/>primitive")
  n21("Week number<br/>primitive")
  n0 --> n1
  n1 --> n2
  n2 --> n3
  n2 --> n4
  n2 --> n5
  n1 --> n6
  n6 --> n4
  n1 --> n7
  n0 --> n8
  n8 --> n9
  n0 --> n10
  n10 --> n11
  n11 --> n12
  n11 --> n13
  n11 --> n14
  n14 --> n15
  n14 --> n16
  n11 --> n17
  n17 --> n18
  n11 --> n19
  n19 --> n20
  n10 --> n21
```

### General description

A calendar page showing a whole month as a grid of days, with the events that fall on each day.

#### Use cases

- Planning bookings, rotas and deadlines across weeks.
- Seeing which days are busy or free.
- Choosing dates for events.

#### When not to use it

- Exact times in one or two days: use a day or week view.
- Many events per day: use an agenda list.

#### Best practices

- Show today clearly.
- Limit events per day and add a '+N more' link.
- Start the week on the day users expect.
- Make each day open its detail.

### When to use

- Planning across weeks: bookings, rotas, events, deadlines.

### When not to use

- Detailed times on one or two days: use the week or day view.

### How to use

- `{% orca_month_calendar events month="2026-11" today=today selected=day day_url="?day={date}" holidays=holidays max_per_day=3 %}`.
- Events are dicts: `title`, `start` and `end` (ISO date or datetime), `all_day`, `color` (1–8, the chart palette, or any CSS colour), `url`, `location`, `status` ('tentative', 'cancelled'). Pass your queryset as `.values()` or build the dicts in the view.
- Pass `today` (and `now` for time grids) from the view, in the site's timezone. Tests and previews pin a fixed date.
- Navigation uses plain links with the period in the query string (`?month=2026-11`), so back, refresh and sharing work; htmx can swap just the grid.
- Multi-day all-day events show as bars across their days; holidays label the cell.

### Accessibility

- Each day is a link or cell labelled with its full date and event count; weekday column headers label the table.

#### Example: November 2026

```django
{% orca_month_calendar sample.events month="2026-11" today=sample.today holidays=sample.holidays day_url="#{date}" %}
```

### Server code

What your views, forms, URLs or settings provide for this element.

#### View

```python
# videos/views.py
import datetime as dt

from django.utils import timezone
from django.views.generic import TemplateView

from .models import Event


class CalendarView(TemplateView):
    template_name = "videos/calendar.html"

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        today = timezone.localdate()
        month = dt.date.fromisoformat(self.request.GET.get("month", today.strftime("%Y-%m")) + "-01")
        # Events are dicts or objects with title, start, end (date or datetime), all_day, color (1–8 or a
        # CSS colour), url, location and status ("tentative", "cancelled"). Aware datetimes are shown in the
        # active time zone.
        ctx["events"] = [
            {"title": e.title, "start": e.starts_at, "end": e.ends_at, "all_day": e.all_day,
             "color": e.calendar.color, "url": e.get_absolute_url(), "location": e.place}
            for e in Event.objects.filter(starts_at__date__lte=month + dt.timedelta(days=42),
                                          ends_at__date__gte=month - dt.timedelta(days=7))
        ]
        ctx["holidays"] = {"2026-11-11": "Armistice Day"}  # date → name
        ctx.update(month=month, today=today, now=timezone.localtime())
        return ctx
```

**Classes:** `.orca-month-view`, `.orca-cal-cell__count`

**Principles applied:** Miller's law: chunk information so working memory is not overloaded; Fitts's law: big, close, well-spaced targets are faster and safer; Jakob's law: work the way products people already know work

**ORCA guide items covered:** Month calendar

---

## Week view

`id: week-view` · level: complex components · source: ORCA

Seven day columns on an hour grid, with events placed by time, an all-day row and a current-time line.

Built from: `week-header`, `all-day-row`, `hour-row`, `event-card`, `calendar-header`

```mermaid
graph LR
  n0[["Week view<br/>complex component"]]
  n1["Week header<br/>simple component"]
  n2("Week number<br/>primitive")
  n3("Date label<br/>primitive")
  n4["All-day row<br/>simple component"]
  n5("All-day bar<br/>primitive")
  n6["Hour row<br/>simple component"]
  n7("Hour gridline<br/>primitive")
  n8["Time slot<br/>simple component"]
  n9("Availability colour (free, busy, tentative)<br/>primitive")
  n10("Time label<br/>primitive")
  n11["Event card<br/>simple component"]
  n12("Event bar<br/>primitive")
  n13["Calendar header<br/>simple component"]
  n14["Calendar navigation<br/>simple component"]
  n15("Icon button<br/>primitive")
  n16("Button<br/>primitive")
  n17("Planning icons<br/>primitive")
  n18["Calendar view switcher<br/>simple component"]
  n19("Month name<br/>primitive")
  n0 --> n1
  n1 --> n2
  n1 --> n3
  n0 --> n4
  n4 --> n5
  n0 --> n6
  n6 --> n7
  n6 --> n8
  n8 --> n9
  n6 --> n10
  n0 --> n11
  n11 --> n12
  n11 --> n10
  n0 --> n13
  n13 --> n14
  n14 --> n15
  n14 --> n16
  n14 --> n17
  n13 --> n18
  n18 --> n16
  n13 --> n19
```

### General description

A calendar view with seven day columns on an hour grid, so each event shows its length and time of day.

#### Use cases

- Scheduling meetings, shifts or appointments in a week.
- Spotting clashes between events.
- Planning around work hours.

#### When not to use it

- Overview of a whole month: use a month view.
- Small screens: use a day or agenda view.

#### Best practices

- Show a line for the current time.
- Place overlapping events side by side.
- Include an all-day row.
- Scroll to the start of the working day.

### When to use

- Scheduling within a week: meetings, installs, shifts.

### How to use

- `{% orca_week_view events start=monday today=today now=now start_hour=7 end_hour=19 %}` (start defaults to this week's start).
- Events are dicts: `title`, `start` and `end` (ISO date or datetime), `all_day`, `color` (1–8, the chart palette, or any CSS colour), `url`, `location`, `status` ('tentative', 'cancelled'). Pass your queryset as `.values()` or build the dicts in the view.
- Pass `today` (and `now` for time grids) from the view, in the site's timezone. Tests and previews pin a fixed date.
- Navigation uses plain links with the period in the query string (`?month=2026-11`), so back, refresh and sharing work; htmx can swap just the grid.
- The grid scrolls sideways on narrow screens; offer day view as the phone default.

### Accessibility

- Every event is a link or button whose text gives title, day and times; the now-line is decorative.

#### Example: This week

```django
{% orca_week_view sample.events start="2026-11-02" today=sample.today now=sample.now start_hour=8 end_hour=19 %}
```

### Server code

What your views, forms, URLs or settings provide for this element.

#### View

```python
# videos/views.py
import datetime as dt

from django.utils import timezone
from django.views.generic import TemplateView

from .models import Event


class CalendarView(TemplateView):
    template_name = "videos/calendar.html"

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        today = timezone.localdate()
        month = dt.date.fromisoformat(self.request.GET.get("month", today.strftime("%Y-%m")) + "-01")
        # Events are dicts or objects with title, start, end (date or datetime), all_day, color (1–8 or a
        # CSS colour), url, location and status ("tentative", "cancelled"). Aware datetimes are shown in the
        # active time zone.
        ctx["events"] = [
            {"title": e.title, "start": e.starts_at, "end": e.ends_at, "all_day": e.all_day,
             "color": e.calendar.color, "url": e.get_absolute_url(), "location": e.place}
            for e in Event.objects.filter(starts_at__date__lte=month + dt.timedelta(days=42),
                                          ends_at__date__gte=month - dt.timedelta(days=7))
        ]
        ctx["holidays"] = {"2026-11-11": "Armistice Day"}  # date → name
        ctx.update(month=month, today=today, now=timezone.localtime())
        return ctx
```

**Classes:** `.orca-timegrid`, `.orca-timegrid__head`, `.orca-timegrid__allday`, `.orca-timegrid__body`, `.orca-timegrid__col`, `.orca-timegrid__event`, `.orca-timegrid__now`

**Principles applied:** Practical UI L01: Group related information; Jakob's law: work the way products people already know work; Miller's law: chunk information so working memory is not overloaded

**ORCA guide items covered:** Week view

---

## Day view

`id: day-view` · level: complex components · source: ORCA

One day on the hour grid, with full detail; the phone default.

Built from: `hour-row`, `event-card`, `calendar-navigation`

```mermaid
graph LR
  n0[["Day view<br/>complex component"]]
  n1["Hour row<br/>simple component"]
  n2("Hour gridline<br/>primitive")
  n3["Time slot<br/>simple component"]
  n4("Availability colour (free, busy, tentative)<br/>primitive")
  n5("Time label<br/>primitive")
  n6["Event card<br/>simple component"]
  n7("Event bar<br/>primitive")
  n8["Calendar navigation<br/>simple component"]
  n9("Icon button<br/>primitive")
  n10("Button<br/>primitive")
  n11("Planning icons<br/>primitive")
  n0 --> n1
  n1 --> n2
  n1 --> n3
  n3 --> n4
  n1 --> n5
  n0 --> n6
  n6 --> n7
  n6 --> n5
  n0 --> n8
  n8 --> n9
  n8 --> n10
  n8 --> n11
```

### General description

A calendar view of one day on an hour grid, with room to show full event details.

#### Use cases

- Phones and narrow screens.
- A person's or a room's busy day.
- Days with many events.

#### When not to use it

- Planning across several days: use a week or multi-day view.
- A simple list of what is next: use an agenda.

#### Best practices

- Make events large enough to tap.
- Show title, time and place for each event.
- Let people change day easily.
- Show the current time.

### When to use

- Phones; a person's or a room's day; dense days.

### How to use

- `{% orca_week_view events start=day days=1 today=today now=now %}`.
- Events are dicts: `title`, `start` and `end` (ISO date or datetime), `all_day`, `color` (1–8, the chart palette, or any CSS colour), `url`, `location`, `status` ('tentative', 'cancelled'). Pass your queryset as `.values()` or build the dicts in the view.
- Pass `today` (and `now` for time grids) from the view, in the site's timezone. Tests and previews pin a fixed date.
- Pair with a mini calendar or a date strip to change day.

#### Example: Friday 6 November

```django
{% orca_week_view sample.events start=sample.today days=1 today=sample.today now=sample.now start_hour=9 end_hour=18 %}
```

### Server code

What your views, forms, URLs or settings provide for this element.

#### View

```python
# videos/views.py
import datetime as dt

from django.utils import timezone
from django.views.generic import TemplateView

from .models import Event


class CalendarView(TemplateView):
    template_name = "videos/calendar.html"

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        today = timezone.localdate()
        month = dt.date.fromisoformat(self.request.GET.get("month", today.strftime("%Y-%m")) + "-01")
        # Events are dicts or objects with title, start, end (date or datetime), all_day, color (1–8 or a
        # CSS colour), url, location and status ("tentative", "cancelled"). Aware datetimes are shown in the
        # active time zone.
        ctx["events"] = [
            {"title": e.title, "start": e.starts_at, "end": e.ends_at, "all_day": e.all_day,
             "color": e.calendar.color, "url": e.get_absolute_url(), "location": e.place}
            for e in Event.objects.filter(starts_at__date__lte=month + dt.timedelta(days=42),
                                          ends_at__date__gte=month - dt.timedelta(days=7))
        ]
        ctx["holidays"] = {"2026-11-11": "Armistice Day"}  # date → name
        ctx.update(month=month, today=today, now=timezone.localtime())
        return ctx
```

**Classes:** `.orca-timegrid--day`

**Principles applied:** Fitts's law: big, close, well-spaced targets are faster and safer; Jakob's law: work the way products people already know work

**ORCA guide items covered:** Day view

---

## Agenda view

`id: agenda-view` · level: complex components · source: ORCA

Upcoming events listed by day with times, colours and places; readable on any screen.

Built from: `agenda-item`, `empty-state`

```mermaid
graph LR
  n0[["Agenda view<br/>complex component"]]
  n1["Agenda item<br/>simple component"]
  n2("Event dot<br/>primitive")
  n3("Time label<br/>primitive")
  n4["Date badge<br/>simple component"]
  n5("Month name<br/>primitive")
  n6("Day number<br/>primitive")
  n7("Weekday name<br/>primitive")
  n8["Empty state<br/>simple component"]
  n9("Illustration (empty, search, error)<br/>primitive")
  n10("Empty-state title<br/>primitive")
  n11("Empty-state text<br/>primitive")
  n12("Button<br/>primitive")
  n0 --> n1
  n1 --> n2
  n1 --> n3
  n1 --> n4
  n4 --> n5
  n4 --> n6
  n4 --> n7
  n0 --> n8
  n8 --> n9
  n8 --> n10
  n8 --> n11
  n8 --> n12
```

### General description

A list of upcoming events grouped by day, with times and details, instead of a grid.

#### Use cases

- Phones and small screens.
- A 'what is next' panel.
- A screen reader friendly or printable calendar.

#### When not to use it

- Seeing gaps in a schedule: use a grid view.
- Dragging events to new times: use a grid view.

#### Best practices

- Group events under clear date headings.
- Skip days with nothing planned.
- Show time and place for each event.
- Show a friendly message when nothing is planned.

### When to use

- Phones, 'what's next' panels, printing, and a screen-reader friendly alternative to grids.

### How to use

- `{% orca_agenda events start=today days=7 today=today %}`.
- Events are dicts: `title`, `start` and `end` (ISO date or datetime), `all_day`, `color` (1–8, the chart palette, or any CSS colour), `url`, `location`, `status` ('tentative', 'cancelled'). Pass your queryset as `.values()` or build the dicts in the view.
- Show an empty state when nothing is planned ('Nothing planned this week').

#### Example: This week

```django
{% orca_agenda sample.events start="2026-11-02" days=7 today=sample.today %}
```

### Server code

What your views, forms, URLs or settings provide for this element.

#### View

```python
# videos/views.py
import datetime as dt

from django.utils import timezone
from django.views.generic import TemplateView

from .models import Event


class CalendarView(TemplateView):
    template_name = "videos/calendar.html"

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        today = timezone.localdate()
        month = dt.date.fromisoformat(self.request.GET.get("month", today.strftime("%Y-%m")) + "-01")
        # Events are dicts or objects with title, start, end (date or datetime), all_day, color (1–8 or a
        # CSS colour), url, location and status ("tentative", "cancelled"). Aware datetimes are shown in the
        # active time zone.
        ctx["events"] = [
            {"title": e.title, "start": e.starts_at, "end": e.ends_at, "all_day": e.all_day,
             "color": e.calendar.color, "url": e.get_absolute_url(), "location": e.place}
            for e in Event.objects.filter(starts_at__date__lte=month + dt.timedelta(days=42),
                                          ends_at__date__gte=month - dt.timedelta(days=7))
        ]
        ctx["holidays"] = {"2026-11-11": "Armistice Day"}  # date → name
        ctx.update(month=month, today=today, now=timezone.localtime())
        return ctx
```

**Classes:** `.orca-agenda-view`, `.orca-agenda-view__day`

**Principles applied:** Jakob's law: work the way products people already know work; Practical UI L03: Establish an order of importance

**ORCA guide items covered:** Agenda (list) view

---

## Year view

`id: year-view` · level: complex components · source: ORCA

Twelve small months with event days marked, to see the year at a glance and jump to any day.

Built from: `mini-calendar`

```mermaid
graph LR
  n0[["Year view<br/>complex component"]]
  n1[["Mini calendar<br/>complex component"]]
  n2("Day number<br/>primitive")
  n3("Weekday name<br/>primitive")
  n4("Today marker<br/>primitive")
  n5("Selected-day marker<br/>primitive")
  n6("Out-of-month day marker<br/>primitive")
  n7("Weekend marker<br/>primitive")
  n8("Holiday marker<br/>primitive")
  n9("Event dot<br/>primitive")
  n0 --> n1
  n1 --> n2
  n1 --> n3
  n1 --> n4
  n1 --> n5
  n1 --> n6
  n1 --> n7
  n1 --> n8
  n1 --> n9
```

### General description

A calendar showing all twelve months at once, with days that have events marked.

#### Use cases

- Planning holidays and annual schedules.
- Picking dates far ahead.
- Seeing the pattern of a whole year.

#### When not to use it

- Details of a single day: use a month or day view.
- Many events per day: use a list.

#### Best practices

- Mark days with events by a dot, not only colour.
- Highlight today.
- Make every day open its detail.
- Keep month labels clear and consistent.

### When to use

- Holiday planning, annual schedules, picking dates far ahead.

### How to use

- `{% orca_year_view year=2026 events=events today=today url="?day={date}" %}`.
- Days with events carry a dot; the URL template gets the ISO date.

#### Example: 2026

```django
{% orca_year_view year=2026 events=sample.events today=sample.today url="#{date}" %}
```

### Server code

What your views, forms, URLs or settings provide for this element.

#### View

```python
# videos/views.py
import datetime as dt

from django.utils import timezone
from django.views.generic import TemplateView

from .models import Event


class CalendarView(TemplateView):
    template_name = "videos/calendar.html"

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        today = timezone.localdate()
        month = dt.date.fromisoformat(self.request.GET.get("month", today.strftime("%Y-%m")) + "-01")
        # Events are dicts or objects with title, start, end (date or datetime), all_day, color (1–8 or a
        # CSS colour), url, location and status ("tentative", "cancelled"). Aware datetimes are shown in the
        # active time zone.
        ctx["events"] = [
            {"title": e.title, "start": e.starts_at, "end": e.ends_at, "all_day": e.all_day,
             "color": e.calendar.color, "url": e.get_absolute_url(), "location": e.place}
            for e in Event.objects.filter(starts_at__date__lte=month + dt.timedelta(days=42),
                                          ends_at__date__gte=month - dt.timedelta(days=7))
        ]
        ctx["holidays"] = {"2026-11-11": "Armistice Day"}  # date → name
        ctx.update(month=month, today=today, now=timezone.localtime())
        return ctx
```

**Classes:** `.orca-year-view`

**Principles applied:** Practical UI L09: Set spacing by relationship; Miller's law: chunk information so working memory is not overloaded

**ORCA guide items covered:** Year view

---

## Multi-day view

`id: multi-day-view` · level: complex components · source: ORCA

A chosen number of days (such as three) on the hour grid, between the day and week views.

Built from: `week-header`, `all-day-row`, `event-card`

```mermaid
graph LR
  n0[["Multi-day view<br/>complex component"]]
  n1["Week header<br/>simple component"]
  n2("Week number<br/>primitive")
  n3("Date label<br/>primitive")
  n4["All-day row<br/>simple component"]
  n5("All-day bar<br/>primitive")
  n6["Event card<br/>simple component"]
  n7("Event bar<br/>primitive")
  n8("Time label<br/>primitive")
  n0 --> n1
  n1 --> n2
  n1 --> n3
  n0 --> n4
  n4 --> n5
  n0 --> n6
  n6 --> n7
  n6 --> n8
```

### General description

A calendar view showing a few days side by side on an hour grid, such as today and the next two days.

#### Use cases

- Tablets and side panels.
- A short look ahead at upcoming days.
- Teams planning across a few days.

#### When not to use it

- A full week: use a week view.
- One busy day: use a day view.

#### Best practices

- Pick a number of days that fits the width.
- Show times down one side.
- Show the current time.
- Let people move forward and back.

### When to use

- Tablets, side panels, 'today and the next two days'.

### How to use

- `{% orca_week_view events start=today days=3 today=today now=now %}`.
- Events are dicts: `title`, `start` and `end` (ISO date or datetime), `all_day`, `color` (1–8, the chart palette, or any CSS colour), `url`, `location`, `status` ('tentative', 'cancelled'). Pass your queryset as `.values()` or build the dicts in the view.

#### Example: Next three days

```django
{% orca_week_view sample.events start="2026-11-04" days=3 today=sample.today now=sample.now start_hour=8 end_hour=18 %}
```

### Server code

What your views, forms, URLs or settings provide for this element.

#### View

```python
# videos/views.py
import datetime as dt

from django.utils import timezone
from django.views.generic import TemplateView

from .models import Event


class CalendarView(TemplateView):
    template_name = "videos/calendar.html"

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        today = timezone.localdate()
        month = dt.date.fromisoformat(self.request.GET.get("month", today.strftime("%Y-%m")) + "-01")
        # Events are dicts or objects with title, start, end (date or datetime), all_day, color (1–8 or a
        # CSS colour), url, location and status ("tentative", "cancelled"). Aware datetimes are shown in the
        # active time zone.
        ctx["events"] = [
            {"title": e.title, "start": e.starts_at, "end": e.ends_at, "all_day": e.all_day,
             "color": e.calendar.color, "url": e.get_absolute_url(), "location": e.place}
            for e in Event.objects.filter(starts_at__date__lte=month + dt.timedelta(days=42),
                                          ends_at__date__gte=month - dt.timedelta(days=7))
        ]
        ctx["holidays"] = {"2026-11-11": "Armistice Day"}  # date → name
        ctx.update(month=month, today=today, now=timezone.localtime())
        return ctx
```

**Classes:** `.orca-timegrid`

**Principles applied:** Miller's law: chunk information so working memory is not overloaded; Jakob's law: work the way products people already know work

**ORCA guide items covered:** Multi-day view

---

## Mini-calendar sidebar

`id: mini-calendar-sidebar` · level: complex components · source: ORCA

A calendar sidebar with a create button, a mini calendar to jump to any date, and the legend.

Built from: `mini-calendar`, `create-button`

```mermaid
graph LR
  n0[["Mini-calendar sidebar<br/>complex component"]]
  n1[["Mini calendar<br/>complex component"]]
  n2("Day number<br/>primitive")
  n3("Weekday name<br/>primitive")
  n4("Today marker<br/>primitive")
  n5("Selected-day marker<br/>primitive")
  n6("Out-of-month day marker<br/>primitive")
  n7("Weekend marker<br/>primitive")
  n8("Holiday marker<br/>primitive")
  n9("Event dot<br/>primitive")
  n10["Create button (floating on phones)<br/>simple component"]
  n11("Button<br/>primitive")
  n12("Floating action button (FAB)<br/>primitive")
  n0 --> n1
  n1 --> n2
  n1 --> n3
  n1 --> n4
  n1 --> n5
  n1 --> n6
  n1 --> n7
  n1 --> n8
  n1 --> n9
  n0 --> n10
  n10 --> n11
  n10 --> n12
```

### General description

A side panel next to a main calendar with a small month for jumping to a date, plus options such as a create button and calendar list.

#### Use cases

- Jumping to a date far from today.
- Calendars with several sources to filter.
- Full calendar pages on desktop.

#### When not to use it

- Phone screens with little room: move it below or hide it.
- Simple calendars with one source.

#### Best practices

- Match the selected day to the main view.
- Mark days that have events.
- Keep the create button at the top.
- Move the panel below the calendar on small screens.

### When to use

- Full calendar pages with several calendars or long-range navigation.

### How to use

- `<div class="orca-cal-layout">` with `<aside class="orca-cal-sidebar">` first and the toolbar and view second.
- The mini calendar's selected day matches the main view; event days carry a dot.

#### Example: Sidebar

```django
<div class="orca-cal-layout">
  <aside class="orca-cal-sidebar" aria-label="Calendar options">
    <a class="orca-button orca-button--primary" href="#">
      {% icon "plus" %}
      New event
    </a>
    {% orca_mini_calendar "2026-11-01" selected="2026-11-06" today="2026-11-06" url="#{date}" nav_url="#{month}" events="2026-11-02,2026-11-03,2026-11-04,2026-11-05,2026-11-06,2026-11-10" %}
    <fieldset class="orca-cal-legend">
      <legend>Calendars</legend>
      <label class="orca-check" style="--orca-event: var(--orca-chart-1)"><input type="checkbox" checked><span class="orca-check__box"></span>Deliveries</label>
      <label class="orca-check" style="--orca-event: var(--orca-chart-3)"><input type="checkbox" checked><span class="orca-check__box"></span>Meetings</label>
    </fieldset>
  </aside>
  {% orca_agenda sample.events start="2026-11-06" days=5 today=sample.today %}
</div>
```

### Server code

What your views, forms, URLs or settings provide for this element.

#### View

```python
# videos/views.py
import datetime as dt

from django.utils import timezone
from django.views.generic import TemplateView

from .models import Event


class CalendarView(TemplateView):
    template_name = "videos/calendar.html"

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        today = timezone.localdate()
        month = dt.date.fromisoformat(self.request.GET.get("month", today.strftime("%Y-%m")) + "-01")
        # Events are dicts or objects with title, start, end (date or datetime), all_day, color (1–8 or a
        # CSS colour), url, location and status ("tentative", "cancelled"). Aware datetimes are shown in the
        # active time zone.
        ctx["events"] = [
            {"title": e.title, "start": e.starts_at, "end": e.ends_at, "all_day": e.all_day,
             "color": e.calendar.color, "url": e.get_absolute_url(), "location": e.place}
            for e in Event.objects.filter(starts_at__date__lte=month + dt.timedelta(days=42),
                                          ends_at__date__gte=month - dt.timedelta(days=7))
        ]
        ctx["holidays"] = {"2026-11-11": "Armistice Day"}  # date → name
        ctx.update(month=month, today=today, now=timezone.localtime())
        return ctx
```

**Classes:** `.orca-cal-layout`, `.orca-cal-sidebar`

**Principles applied:** Fitts's law: big, close, well-spaced targets are faster and safer; Hick's law: fewer, clearer choices mean faster decisions

**ORCA guide items covered:** Mini-calendar sidebar

---
