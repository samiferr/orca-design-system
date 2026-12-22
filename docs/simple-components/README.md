# ORCA simple components

Generated from `orca/catalogue/` by `python -m orca build`. Do not edit by hand.

Every element below has a general description, **when**, **when not**, **how**, accessibility notes, the tokens and
classes it uses, the UX principles it applies, and a copy-ready Django template example.
Load the tags with `{% load orca %}` and put `{% orca_head %}` in `<head>`.

## [Layouts](simple-layouts.md) (8)

Containers that place other elements: stacks, grids, columns and split views. Plain CSS: put any element inside.

- `vertical-stack` **Vertical stack**: Sections stacked with one spacing step between them, in tight and loose variants.
- `stat-grid` **Stat grid**: Stat cards in equal columns that wrap, each at least 12rem wide.
- `card-grid-layout` **Card grid**: Cards in as many equal columns as fit, at least 15rem wide.
- `two-column-grid` **Two-column grid**: Two equal columns from 1036px, one column below.
- `split-layout` **Split (main + aside)**: A main column and a 20rem aside (at the end by default; start and wider variants) that drops below on narrow screens.
- `media-split` **Media split**: The live picture in two thirds, details and actions in one third; the picture stays in view as the details scroll.
- `form-grid` **Form grid**: Short fields side by side in as many 16rem columns as fit; long fields span the full width.
- `narrow-form` **Narrow form**: One column of fields at most 36rem wide.

## [Page frame](simple-page-frame.md) (7)

The fixed parts of a page: site header, top bar, page head with its actions, footer, messages and error messages.

- `site-header` **Header**: Header of public pages: logo, a few section links and one or two actions, sticky at the top.
- `footer` **Footer**: The bottom of public pages: link columns, legal text and version.
- `page-head` **Page head**: The top of a page's content: breadcrumbs or back link, title, subtitle, meta info and page actions.
- `messages-region` **Messages region**: A region under the page head that shows the result of the last action, announced politely.
- `filter-panel` **Filter panel**: Labelled groups of filters with a result count and Clear all: the content of the filter drawer.
- `page-landmarks` **Page landmarks**: The regions every page has: skip navigation, the main landmark and a place for dialogs.
- `error-message` **Error message**: What an error page says: the code, what happened in plain words, what to do, and a way back.

## [Navigation](simple-navigation.md) (13)

Links that move between pages and views: primary and utility navigation, breadcrumbs, pagination, back links and view switches.

- `sidebar-link` **Sidebar link**: One sidebar destination: icon, label and optional count.
- `breadcrumbs` **Breadcrumbs**: The path from the top level down to the current page.
- `pagination` **Pagination**: Previous, page numbers with gaps, next, and a summary of what is shown.
- `pagination-summary` **Pagination summary**: 'Showing 121–140 of 312 videos': which part of the list is on screen.
- `table-pager` **Table pager**: A compact pager under a table: rows per page, range shown, previous and next.
- `child-tabs` **Child tabs (with counts)**: Page tabs on a parent record, one per kind of child, each with a count.
- `bottom-navigation` **Bottom navigation bar**: 3 to 5 main sections as icon-and-label buttons fixed to the bottom of phone screens.
- `nav-tree` **Nav tree**: Collapsible groups of navigation links for large hierarchies.
- `back-link` **Back link**: A link to the previous level, above the page title.
- `view-toggle` **View toggle (cards, table)**: A segmented control that switches a collection between cards and a table.
- `create-button` **Create button (floating on phones)**: The page's create action: a primary button in the page head that floats on phones.
- `skip-navigation` **Skip navigation**: A skip link and the focusable main area it jumps to.
- `link-column` **Link column**: A titled list of links, as in a footer or a site map.

## [Forms](simple-forms.md) (20)

Fields with their labels, help and errors, groups of choices, form sections, the sign-in card and form actions. They post as plain HTML forms; {% orca_field %} writes them from a Django form.

- `form-field` **Form field**: One control with its label, requirement marker, help and error, linked together. For text inputs and selects.
- `toggle-field` **Toggle field**: One checkbox or switch with its label, description and error.
- `choice-group` **Choice group**: Radios (one answer) or checkboxes (several answers) in a fieldset with a legend, hint and error.
- `search-field` **Search field**: A labelled search input with magnifier, clear button and a live result count.
- `search-bar` **Search bar**: A search form: optional scope select, search field and a Search button.
- `table-toolbar` **Table toolbar**: The row above a table: search, filters and view options on the left, actions on the right, and a bulk-action bar when rows are selected.
- `input-group` **Input group**: An input joined to addons (unit, prefix) or a button that acts on it.
- `auto-suggest` **Auto-suggest input**: A free-text input with browser suggestions from a datalist.
- `rating-input` **Rating input**: One to five stars as a radio group, with the chosen value in words.
- `split-date` **Split date input**: Day, month and year as three labelled numeric fields.
- `file-field` **File input field**: A labelled drop zone around a native file input that lists chosen files.
- `form-alert` **Form alert**: A message at the top of a form for errors that belong to no single field.
- `error-list` **Error list**: An error summary at the top of a form, linking to each invalid field.
- `form-actions` **Form actions**: The row of buttons that ends a form: the primary action first, then the alternatives.
- `row-select` **Row selection**: A checkbox per table row and a select-all checkbox in the header.
- `formatting-toolbar` **Formatting toolbar**: A row of toggle icon buttons for bold, italic, lists and links above a text area.
- `applied-filters` **Applied filters**: Active filters as removable tags, with Clear all and the result count.
- `form-section` **Form section**: A titled group of related fields with a short explanation beside them.
- `form-stack` **Form stack**: Fields in one column (the default), or two columns for short, closely related fields.
- `login-card` **Login card**: The sign-in form: logo, title, email, password, remember me, sign-in button and recovery link.

## [Date and time inputs](simple-dates.md) (11)

Native date, time and duration inputs, and the period, granularity and calendar-view selectors around them.

- `date-picker` **Date picker**: A native date input with shortcut buttons for common dates.
- `time-picker` **Time picker**: A labelled native time input with a step and its timezone.
- `datetime-picker` **Date-time picker**: A date field and a time field in one group, with the timezone.
- `duration-picker` **Duration picker**: Hours and minutes fields with quick choices for common durations.
- `month-year-switcher` **Month and year switcher**: Previous and next buttons around a month select and a year select.
- `weekday-selector` **Weekday selector**: Seven weekday toggles with presets for weekdays, every day and clear.
- `period-selector` **Period selector**: A segmented choice of Today, This week, This month and Custom, revealing a date range for Custom.
- `granularity-selector` **Granularity selector**: A segmented choice of how data is grouped: hour, day, week or month.
- `calendar-view-switcher` **Calendar view switcher**: Day, Week, Month and Agenda views as a segmented control.
- `preset-buttons` **Preset buttons**: A row of one-tap choices (Today, Weekdays, This week, Next 7 days) that fill a more detailed control.
- `calendar-navigation` **Calendar navigation**: Previous, Today and Next buttons with the visible period's label.

## [Actions and controls](simple-actions.md) (5)

Groups of buttons, menu items, panel headers, the logo link and the pin control.

- `button-group` **Button group**: Related buttons joined into one control, or spaced as a set.
- `dropdown-item` **Dropdown item**: One action in a menu: icon, label, optional description or shortcut; danger and disabled variants.
- `panel-header` **Panel header**: A panel's top: title, short description and actions.
- `pin-control` **Pin control**: A pin toggle that shows 'Pinned' in words and announces changes.
- `logo-link` **Logo link**: The product logo as a link to the home page.

## [Feedback](simple-feedback.md) (10)

Messages that stay on the page: alerts, callouts, empty and no-data states, status lights, progress with counts and tooltips.

- `alert` **Alert**: A message about an event, in a tinted box with a large status icon, title, text and optional actions.
- `callout` **Callout (info, success, warning, danger)**: A tinted box of guidance that belongs to the page, not to an event.
- `empty-state` **Empty state**: An illustration, title, explanation and next action shown where a list or page is empty.
- `no-data-state` **No-data state**: A compact message in a chart, table or tile with no data for the chosen period.
- `status-light` **Status light**: A dot, a status word and an optional time: 'Offline since 08:14'.
- `progress-with-counts` **Progress bar with counts**: A labelled progress bar showing the value and the counts behind it.
- `flash-message` **Flash message**: Django messages shown as dismissible alerts at the top of the next page.
- `tooltip` **Tooltip**: A short label that appears on hover and keyboard focus, naming an icon-only control.
- `card-skeleton` **Card skeleton**: The grey shape of a card (image, title, two lines) while it loads.
- `capture-run-progress` **Video export progress**: A running job's progress: overall bar with counts and time left, the steps, and each video's state.

## [Data display](simple-data.md) (25)

Values and records: stat cards, key/value lists, lists, cards, timelines, steps, trees and table parts.

- `stat-card` **Stat card**: One measured value with its label, icon, change and comparison.
- `key-value-list` **Key/value list**: Properties of a record as label and value pairs.
- `list` **List**: A divided list of items with optional visual, text and end detail.
- `list-item` **List item**: One row of a list: leading visual, title and description, trailing detail; static, link, button or selected.
- `timeline-item` **Timeline item**: One event in a vertical timeline: status dot, title, time and description.
- `sortable-header` **Sortable column header**: A table header that sorts its column and shows the direction with an arrow and aria-sort.
- `legend-item` **Legend item**: A swatch, series name and optional value that key a chart.
- `zone-row` **Zone row**: A counting zone in a list: its swatch, name, type, count and actions.
- `line-count-item` **Line-count item**: A counting line with people in and out, each with a direction arrow.
- `media-object` **Media object**: An image or avatar beside a block of text.
- `card` **Card**: A container for one object: optional media, body and footer. Outlined (default), elevated or filled.
- `card-footer` **Card footer**: The bottom strip of a card for status and actions.
- `linked-card` **Linked card**: A card whose whole area opens the object, built with one real link on the title.
- `accordion` **Accordion**: A stack of sections that open and close, built on details and summary.
- `steps` **Steps**: The steps of a process with done, current and upcoming markers.
- `tree` **Tree**: A hierarchy of items that expand and collapse: sites, buildings, videos.
- `avatar-group` **Avatar group**: Overlapping avatars of the people involved, with '+N' for the rest.
- `table-card` **Table card**: A panel holding a titled table and its pager.
- `activity-entry` **Activity entry**: One audit-log change: what happened, who did it, when, and the before and after values.
- `scroller` **Scroller**: A horizontal row that scrolls and snaps, showing part of the next item.
- `chart-frame` **Chart frame**: The frame around every chart: title, subtitle, legend, reserved plot area, source line and a data table.
- `big-number` **Big number**: One large figure with its statement and source.
- `summary-tile` **Summary tile**: A count and status word, as a link that filters the list to that status.
- `heat-row` **Heat-map row**: One labelled row of heat-map cells, each with its value printed.
- `column-header` **Column header**: A board column's title with its card count and, when set, its limit.

## [Collections and filtering](simple-collections.md) (20)

Panels, grids of cards, filter bars, list headers, summary tiles, no-results states and record summaries.

- `product-grid` **Product grid**: Product items in a responsive grid whose column count adapts to the screen.
- `video-grid` **Video grid**: Video cards in a grid, pinned videos first, offline videos clearly marked.
- `kpi-grid` **KPI grid**: A row of stat cards that summarise current state, each linking to its detail.
- `capacity-heat-map` **Capacity heat map**: Occupancy by weekday and hour as shaded cells with printed values and a scale legend.
- `event-timeline` **Event timeline**: Alerts and events grouped by day, newest first, each with its status, time and snapshot.
- `accuracy-table` **Accuracy table**: Counted and reference values per video, with the difference and an accuracy bar coloured by threshold.
- `filter-bar` **Filter bar**: The row above results showing applied filters as removable tags, the result count and Clear all.
- `panel` **Panel**: A bordered page section with a header, a body and optional footer actions.
- `card-list` **Card list**: Records as a vertical list of cards with name, key facts and actions; a phone-friendly alternative to a table.
- `list-header` **List header**: The bar above a list: title with count, search, view toggle and, for a list panel in a page, its create action.
- `summary-tiles` **Summary tiles**: A row of small counts by status that also act as quick filters.
- `autocomplete-results-table` **Autocomplete results table**: Search-as-you-type results shown as a compact table with the matched text highlighted.
- `parent-child-tabs` **Parent record with child tabs**: A parent record's summary above tabs, one per kind of child, each with its count.
- `child-list-tab` **Child list tab**: One child tab's content: a list header for the parent, the children's table and an empty state.
- `activity-feed` **Activity feed**: Changes to a record or site, grouped by day, each showing who, what, when and the before and after values.
- `delete-blocked-notice` **Delete-blocked notice**: Why a record cannot be deleted yet, what depends on it and what to do next.
- `confirm-action-panel` **Confirm action panel**: A full-page confirmation for serious actions: what will happen, what is kept and a button naming the action.
- `card-grid` **Card grid**: Cards for records, products or people in as many equal columns as fit.
- `loading-placeholder` **Loading placeholder**: Placeholder cards shaped like the content while a grid or feed loads, announced to screen readers.
- `no-results` **No results**: What a list, table or feed shows when empty: the empty state, plus the applied filters when filters hide everything.

## [Content and media](simple-content.md) (18)

Headings, heroes, people, posts, products, captioned media, video players and editorial blocks.

- `product-item` **Product item**: A product tile: square image, name, price and one action.
- `person-block` **Person block**: Avatar, name and role, optionally with a contact action.
- `post-block` **Block post**: An article teaser: kicker, headline, excerpt, meta and a thumbnail.
- `hero` **Hero**: The opening block of a marketing or landing page: kicker, headline, lead, actions and an image.
- `photo-actions-bar` **Photo-actions bar**: The row under a photo: like, comment and share with counts, and save at the end.
- `video-card` **Video card**: A video's latest snapshot with its status, name, place and actions.
- `page-heading` **Page heading**: The page title, a one-sentence subtitle and an optional line of facts and status badges.
- `section-heading` **Section heading**: A section title with an optional short introduction.
- `feature-item` **Feature item**: One feature: an icon, a short title and one sentence.
- `captioned-media` **Captioned media**: An image or video in a fixed-ratio frame, with a caption or flag on a solid bar.
- `thumbnail-strip` **Thumbnail strip**: A row of thumbnail buttons that pick the image shown and mark the current one.
- `video-player` **Video player**: A native video with a live or recording flag and the current time.
- `call-to-action` **Call to action**: The one or two actions a section asks for: a primary button and an optional quieter one.
- `fine-print` **Fine print**: Small legal and version text on one line, with policy links.
- `live-stream-panel` **Live stream panel**: A live video view with its state, a live flag and live counts beside it.
- `photo-post` **Photo post**: A shared photo with its poster, time, actions and caption.
- `story-feature` **Story feature**: A featured article: large image, kicker, headline, lead and meta, side by side on wide screens.
- `factoid` **Factoid**: One striking number with a short statement and its source.

## [Marketing and documentation](simple-sites.md) (5)

Sections of marketing and documentation pages: hero, feature grid, docs page header, table of contents and nav tree.

- `docs-nav-tree` **Docs navigation tree**: A documentation sidebar: an optional filter box and an optional Collapse all button above a tree of sections and pages.
- `marketing-hero` **Marketing hero**: The full-width opening band of a landing page: headline, lead, actions, proof points and image, edged with the brand bar.
- `feature-grid` **Feature grid**: Three to six features, each an icon, a short title and one sentence.
- `docs-page-header` **Docs page header**: A documentation page's breadcrumb, title, short introduction and meta (status, source, version).
- `table-of-contents` **Table of contents**: An "On this page" list of a long page's sections, marking the one being read.

## [Calendar parts](simple-calendar.md) (13)

The cells, rows, headers, event chips and legends calendars are made of. To draw a whole calendar from events, use a calendar in Complex components.

- `day-cell` **Day cell**: One day of a month view: day number, up to three events and a '+N more' link.
- `week-header` **Week header**: The week number and its date range, heading a week view.
- `weekday-header` **Weekday header**: The row of weekday names above a month or week grid.
- `week-row` **Week row**: One row of a month grid: the week number and seven day cells.
- `hour-row` **Hour row**: One hour of a day or week view: the hour label and two half-hour slots.
- `all-day-row` **All-day row**: The strip above a week view's hours that holds all-day and multi-day bars.
- `event-chip` **Event chip**: A one-line event in a month cell: colour dot, time and title.
- `event-card` **Event card**: An event block in a day or week view: title, time, place and its calendar colour edge.
- `agenda-item` **Agenda item**: One event in a list view: time column, colour dot, title and details.
- `date-badge` **Date badge**: A small calendar-page box with month, day number and weekday.
- `calendar-header` **Calendar header**: The month or period title with navigation and the view switcher.
- `calendar-toolbar` **Calendar toolbar**: The bar above a calendar view: previous, Today, next, period title, view switcher and create button.
- `calendar-legend` **Calendar legend**: A list of calendars, each a coloured checkbox that shows or hides its events.

## [Scheduling and events](simple-scheduling.md) (18)

Booking slots, availability legends, conflict warnings, time-off entries, shift and appointment pickers and event summaries.

- `availability-legend` **Availability legend**: The key to the availability marks: free, busy, tentative, not working.
- `exception-entry` **Exception entry**: A one-day override of the usual schedule: date, new hours or Closed, and the reason.
- `time-off-entry` **Time-off entry**: A person's absence: who, dates, type and approval status.
- `booking-slot` **Booking slot**: A bookable time as a large button: free, limited ('2 left'), full or chosen.
- `conflict-warning` **Conflict warning**: A caution message naming what the plan conflicts with and how to fix it.
- `overlap-warning` **Overlap warning**: An inline message under a schedule row that overlaps another row.
- `working-hours-label` **Working-hours label**: 'Open now, closes at 18:00' or 'Closed, opens Monday 08:00', with a status dot.
- `exception-editor` **Exception and holiday editor**: A list of dates that differ from regular hours (closed or short days), with a form to add one.
- `shift-planner` **Shift planner**: A roster table of people by day, with shifts in each cell, weekly totals and over-hours highlighted.
- `booking-slot-picker` **Booking slot picker**: A date strip and the free slots on the chosen date, grouped by part of day.
- `appointment-picker` **Appointment picker**: Booking in steps: service and person, then date and time, then confirm, with a running summary.
- `conflict-resolver` **Conflict resolver**: Shows two clashing bookings side by side, with what conflicts and clear choices to resolve it.
- `event-popover` **Event detail popover**: A small card over the calendar when an event is clicked, showing title, time, place, people and quick actions.
- `event-detail-panel` **Event detail panel**: An event's full details in a panel or page: title, status, time, place, description, attendees and actions.
- `quick-add-event` **Quick-add event**: One text field that creates an event from a sentence ('Audit Friday 10:00 at North building') and shows what it understood before saving.
- `reminder-manager` **Reminder manager**: The list of upcoming reminders with Snooze and Done, and the defaults for new events.
- `attendee-list` **Attendee list**: Invitees with their answers, a summary count and controls to add or remove people.
- `invitation-response-bar` **Invitation response bar**: A bar on an invitation asking 'Going?' with Yes, Maybe and No buttons, showing the current answer.

## [Planning](simple-planning.md) (21)

Tasks, milestones, deadlines, status and priority chips, plan cards, roadmaps, task lists and planning summaries.

- `task-item` **Task item**: A task row with a checkbox, a title, and chips for assignee, due date and priority.
- `subtask-item` **Subtask item**: A smaller indented task under its parent, joined by a line.
- `milestone-item` **Milestone item**: A milestone row: diamond marker, name, date and state in words.
- `deadline-item` **Deadline item**: A deadline row: flag, name, due date and time left or overdue.
- `reminder-item` **Reminder item**: A reminder that has come due: bell, text, time and Snooze or Done.
- `assignee-chip` **Assignee chip**: A small avatar and name showing who owns the item.
- `due-date-chip` **Due-date chip**: A calendar icon and the due date, amber when close, red and bold when overdue.
- `status-chip` **Status chip (planned, in progress, done, overdue)**: A plan item's state, each with its own shape: empty circle, half circle, full circle, square.
- `priority-chip` **Priority chip**: A priority marker in chip form, to sit beside other chips.
- `progress-chip` **Progress chip**: A tiny bar and a count ('3/5') of finished sub-items.
- `gantt-bar` **Gantt bar**: A task drawn as a bar on a time grid, with a progress line and milestone diamonds.
- `plan-card` **Plan card**: A plan summary: name, period, progress and counts of open, done and late items.
- `board-card` **Board card**: A card on a kanban board: title, labels, due date, assignee and a drag handle.
- `resource-row` **Resource row**: A person or resource with their workload and a row of day cells showing availability.
- `task-list` **Task list**: Tasks grouped by status or due date, each with checkbox, assignee, due date and status, plus a row to add more.
- `milestone-timeline` **Milestone timeline**: Key dates on one line: reached, next and upcoming milestones with their dates.
- `period-overview` **Sprint or period overview**: A sprint or period at a glance: dates, days left, goal, progress, plan summary and open work.
- `capacity-planner` **Capacity planner**: One row per person showing booked hours per day against capacity, with totals and over-allocation flagged.
- `deadline-list` **Deadline list**: Deadlines grouped as Overdue, This week and Later, each with its date and time left.
- `planning-summary` **Planning summary**: Paired bars comparing planned with done for each team, person or category, with the numbers.
- `plan-filter-bar` **Plan filter bar**: A bar above a plan showing the period, applied assignee and status filters as removable chips, and the result count.
