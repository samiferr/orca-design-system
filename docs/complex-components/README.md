# ORCA complex components

Generated from `orca/catalogue/` by `python -m orca build`. Do not edit by hand.

Every element below has a general description, **when**, **when not**, **how**, accessibility notes, the tokens and
classes it uses, the UX principles it applies, and a copy-ready Django template example.
Load the tags with `{% load orca %}` and put `{% orca_head %}` in `<head>`.

## [Page frame and navigation](complex-frame.md) (12)

A sidebar that collapses and opens on phones, drawers, tab bars, the account menu and the theme settings.

- `tab-bar` **Tab bar**: Tabs that switch between views of one object, in place or by page.
- `settings-toggle` **Settings toggle**: An icon button that opens the display settings panel (theme, density).
- `user-chip` **User chip**: Avatar, name and role of the signed-in person; opens the account menu.
- `theme-toggle` **Theme toggle**: A segmented choice of Auto, Light, Dark and Paper themes, remembered per browser.
- `email-fallback` **Email button (with fallback link)**: An email button with the address shown and a Copy button, for when no mail app opens.
- `collapse-toggle` **Collapse toggle**: An icon button that collapses or expands a region and remembers the choice. Its label says what a press will do.
- `sidebar` **Sidebar**: Side navigation for an application: grouped section links that collapse to an icon rail, remembered per person.
- `drawer` **Drawer**: A panel that slides in over the page from one edge, built on the native dialog.
- `top-actions-header` **Top actions header**: A thin row above a detail or form page with a back link on one side and page actions on the other.
- `settings-panel` **Settings panel**: Grouped display preferences, theme and density, applied live. ORCA has one appearance; the project sets brand colours.
- `filter-drawer` **Filter drawer**: Page filters in a right drawer opened by a Filters button in the page actions, with Show results and Clear all.
- `page-landmarks` **Page landmarks**: The regions every page has: skip navigation, the main landmark and a place for dialogs.

## [Dialogs and notifications](complex-overlays.md) (3)

Modal dialogs, confirmations before a destructive action, and toasts. orca.js opens them, moves focus and closes them.

- `dialog` **Dialog**: A modal window with a title, body and actions, built on the native <dialog>.
- `confirm-dialog` **Confirm dialog**: A dialog that names the consequence and action before something irreversible happens.
- `toast` **Toast**: A short message that appears in the bottom corner after an action and goes away on its own; several can stack.

## [Menus and actions](complex-actions.md) (4)

Dropdown menus, record and row action menus, and copy buttons.

- `dropdown-menu` **Dropdown menu**: A button that opens a list of actions.
- `copy-button` **Copy button**: A value with a Copy button that confirms 'Copied' in place and for screen readers.
- `record-actions` **Record actions**: On a record's page: one visible main action and a 'More actions' menu for the rest.
- `row-actions` **Row actions**: Small actions at the end of a table row: one or two ghost buttons and an overflow menu.

## [Form controls and editors](complex-forms.md) (11)

Controls that need orca.js: dropdown selects, comboboxes, pickers for long lists, one-time codes, repeating rows, rich text and zone editors.

- `multi-picker` **Multi-picker**: A dropdown with a filter and a checkbox list, showing the chosen values as removable tags.
- `language-switcher` **Language switcher**: A select of languages, each named in its own language, posting to Django's set_language view.
- `filter-button` **Filter button**: A button that opens the filters, showing how many are active.
- `dropdown-select` **Dropdown select (picker)**: A select-style button that opens a listbox whose options can have a description.
- `combobox` **Combobox (autocomplete)**: A text input that suggests matching options as people type. The value must be one of them.
- `otp-input` **OTP input**: A one-time-code field: label, digit boxes, hint, error and a resend link.
- `property-row` **Property row**: An editable key and value pair with a remove button, repeated to edit free-form properties.
- `schedule-editor` **Schedule editor**: A weekly schedule of rows (day, start, end) with presets, add and remove, and overlap checks.
- `zone-editor` **Zone/line editor**: Draw a counting zone by clicking its corners on the video image, with the zone list beside it.
- `properties-editor` **Properties editor**: A list of key and value rows with add and remove, for free-form metadata.
- `rich-text-editor` **Rich text editor**: A text area with a small formatting toolbar (bold, italic, lists, link) that saves HTML to a field.

## [Date, time and planning inputs](complex-dates.md) (7)

Date and time ranges that keep their order, the timezone selector, the mini calendar, and recurrence, reminder and period selectors.

- `date-range-picker` **Date-range picker**: Start and end dates with presets, always in order, and the length in days.
- `time-range-input` **Time-range input (start and end)**: Start and end times with the duration, noting when it ends the next day.
- `timezone-selector` **Timezone selector**: A timezone select with a 'Use my timezone' button and the current offset.
- `mini-calendar` **Mini calendar**: A server-rendered month grid with today, selected, outside, weekend and holiday days.
- `recurrence-selector` **Recurrence selector**: A repeat select with common rules and a Custom option that reveals interval, days and end.
- `reminder-selector` **Reminder selector**: One or more reminder offsets, each removable, with an Add reminder button.
- `period-selector` **Period selector**: A segmented choice of Today, This week, This month and Custom, revealing a date range for Custom.

## [Tables and records](complex-data.md) (8)

Data tables with sorting and bulk actions, card lists, tabbed panels, record detail views and their action menus.

- `zone-row` **Zone row**: A counting zone in a list: its swatch, name, type, count and actions.
- `data-table` **Data table**: A table of records with a toolbar, selectable rows, sortable headers, row actions and a pager; rows become cards on phones.
- `tabbed-panel-set` **Tabbed panel set**: One panel whose body switches between related views with tabs.
- `card-list` **Card list**: Records as a vertical list of cards with name, key facts and actions; a phone-friendly alternative to a table.
- `detail-panel` **Detail panel**: A record's title, status, actions and a table of its properties.
- `child-list-tab` **Child list tab**: One child tab's content: a list header for the parent, the children's table and an empty state.
- `confirm-action-panel` **Confirm action panel**: A full-page confirmation for serious actions: what will happen, what is kept and a button naming the action.
- `capture-run-progress` **Video export progress**: A running job's progress: overall bar with counts and time left, the steps, and each video's state.

## [Charts](complex-charts.md) (10)

Charts drawn from plain Python data by one template tag: Chart.js plots, sparklines and donuts in token colours, each with a summary and a data table.

- `sparkline` **Sparkline**: A tiny trend line without axes, ending with a dot on the latest value.
- `donut-chart` **Donut chart**: A ring of up to about five shares with the total in the middle and a legend with values.
- `bar-chart` **Bar chart**: Bars comparing values across categories; grouped, stacked or horizontal.
- `line-chart` **Line chart**: Lines showing how one or more values change over time.
- `pie-chart` **Pie chart**: A circle split into shares of one total, with a legend showing each value and percentage.
- `doughnut-chart` **Doughnut chart**: A pie with the total in the middle.
- `scatter-chart` **Scatter chart**: Points placed by two values to show a relationship.
- `bubble-chart` **Bubble chart**: A scatter chart whose point size shows a third value.
- `radar-chart` **Radar chart**: Scores on several axes drawn as a polygon, comparing one or two items.
- `polar-area-chart` **Polar area chart**: Equal-angle segments whose radius shows each value.

## [Calendars](complex-calendars.md) (7)

Month, week, day, agenda and year views rendered on the server from a list of events.

- `month-calendar` **Month calendar**: Weeks of day cells showing each day's events, '+N more' when a day overflows, and a count dot on phones.
- `week-view` **Week view**: Seven day columns on an hour grid, with events placed by time, an all-day row and a current-time line.
- `day-view` **Day view**: One day on the hour grid, with full detail; the phone default.
- `agenda-view` **Agenda view**: Upcoming events listed by day with times, colours and places; readable on any screen.
- `year-view` **Year view**: Twelve small months with event days marked, to see the year at a glance and jump to any day.
- `multi-day-view` **Multi-day view**: A chosen number of days (such as three) on the hour grid, between the day and week views.
- `mini-calendar-sidebar` **Mini-calendar sidebar**: A calendar sidebar with a create button, a mini calendar to jump to any date, and the legend.

## [Scheduling and events](complex-scheduling.md) (15)

Editors for availability, working hours, recurrence, exceptions and time off, the resource scheduler and the event editor.

- `schedule-row` **Schedule row**: One line of a weekly schedule: day, start time, end time and a remove button.
- `add-row-button` **Add-row button**: A ghost button that adds a row to a repeating group and focuses it.
- `remove-row-button` **Remove-row button**: An icon button that removes its row; named after the row and announced when used.
- `exception-entry` **Exception entry**: A one-day override of the usual schedule: date, new hours or Closed, and the reason.
- `overlap-warning` **Overlap warning**: An inline message under a schedule row that overlaps another row.
- `weekly-availability-editor` **Weekly availability editor**: Each weekday with an open switch and one or more time spans, to set opening hours or availability.
- `working-hours-editor` **Working-hours editor**: A compact editor for regular hours: working days, one start and end time, a break and the timezone.
- `recurrence-editor` **Recurrence editor**: Repeat rules for an event or task: frequency, interval, days, end and a plain-language summary.
- `exception-editor` **Exception and holiday editor**: A list of dates that differ from regular hours (closed or short days), with a form to add one.
- `time-off-editor` **Time-off editor**: A time-off request form (type, dates, half days, note) beside the person's balance and existing requests.
- `resource-scheduler` **Resource scheduler**: Resources (people, rooms, videos) as rows on a time scale, with bookings as bars.
- `event-editor` **Event editor**: The full event form: title, date and time (or all day), repeat, place, people, reminders, calendar and notes.
- `event-detail-panel` **Event detail panel**: An event's full details in a panel or page: title, status, time, place, description, attendees and actions.
- `reminder-manager` **Reminder manager**: The list of upcoming reminders with Snooze and Done, and the defaults for new events.
- `attendee-list` **Attendee list**: Invitees with their answers, a summary count and controls to add or remove people.

## [Planning boards](complex-planning.md) (5)

The kanban board with drag and drop, the Gantt chart, and planning filters by period.

- `kanban-board` **Kanban board**: Status columns of cards that move by drag and drop or a 'Move to' menu, with work-in-progress limits.
- `gantt-chart` **Gantt chart**: Task bars on a time scale, showing progress, dependencies, milestones and a today line.
- `period-overview` **Sprint or period overview**: A sprint or period at a glance: dates, days left, goal, progress, plan summary and open work.
- `plan-filter-bar` **Plan filter bar**: A bar above a plan showing the period, applied assignee and status filters as removable chips, and the result count.
- `date-range-filter-bar` **Date-range filter bar**: A period filter for reports and plans: quick presets or a custom from–to range, with the chosen dates shown.

## [Media](complex-media.md) (3)

Players with chapters, live streams, image galleries and carousels.

- `carousel` **Carousel**: One slide at a time with previous and next buttons, dots and a count.
- `recording-player` **Recording player**: A recorded clip with the native player, a timeline of event marks and an event list that jumps to each moment.
- `image-gallery` **Image gallery**: A large main image with a row of thumbnails and a count; clicking a thumbnail swaps the image.

## [Documentation site](complex-docs.md) (5)

Live examples, code blocks and samples with copy buttons, the token panel and the docs sidebar.

- `live-example` **Live example**: A rendered example and its source as two tabs.
- `code-block` **Code block**: Multi-line code with its language and a Copy button.
- `token-panel` **Live design-token panel**: Brand token controls beside a live preview, for trying a brand before setting it.
- `code-samples` **Code samples block**: One example in several languages or frameworks, as tabs of code blocks.
- `docs-sidebar` **Docs sidebar tree**: The documentation sidebar: an optional filter box and an optional Collapse all button over grouped, collapsible page links, with the current page open.

## [Email](complex-email.md) (1)

The email frame: table layout with inline brand colours, rendered and sent from Django.

- `email-frame` **Email frame**: A table-based email layout with inline styles in the brand's colours, one action and a copyable link.
