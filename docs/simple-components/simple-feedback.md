# Feedback

Messages that stay on the page: alerts, callouts, empty and no-data states, status lights, progress with counts and tooltips.

## Alert

`id: alert` · level: simple components · source: Tangerine

A message about an event, in a tinted box with a large status icon, title, text and optional actions.

Built from: `button`, `icon`, `icon-button`, `status-icon`

Composition: A message about an event, in a tinted box with a large status icon, title, text and optional actions. Alert is a simple component composed of 4 primitives: Button, Icon, Icon button and Status icon. Button and Icon button are optional (0..1); Icon comes one or more times (1..*); every other part is there exactly once (1). It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Alert"] {
    <<simple component>>
  }
  class n1["Button"] {
    <<primitive>>
  }
  class n2["Icon"] {
    <<primitive>>
  }
  class n3["Icon button"] {
    <<primitive>>
  }
  class n4["Status icon"] {
    <<primitive>>
  }
  n0 *-- "0..1" n1
  n0 *-- "1..*" n2
  n0 *-- "0..1" n3
  n0 *-- "1" n4
```

### General description

A message that tells people something happened and needs their attention, such as an error, a warning or a success.

#### Use cases

- Showing that an action failed and how to fix it.
- Warnings about problems with the system or an account.
- Results that should stay visible on the page.

#### When not to use it

- Quick confirmations that can disappear: use a toast.
- Permanent tips and notes: use a callout.

#### Best practices

- Say what happened in the title and what to do in the text.
- Use plain words, not codes.
- Never rely on colour alone to show the type.
- Do not show more than one or two at a time.

### When to use

- Action results that stay on the page: a failed test, an offline video, a setting saved with a warning.
- Server messages after a redirect (see flash message).

### When not to use

- Permanent guidance: use a callout.
- Short success confirmations: use a toast.

### How to use

- `<div class="orca-alert orca-alert--negative" role="alert">` with `{% status_icon "negative" %}`, `.orca-alert__title`, `.orca-alert__body`, optional `.orca-alert__actions` and a dismiss button `.orca-alert__close` with `data-orca-dismiss`.
- Tones: info (default), positive, caution, negative, neutral. Use `role="alert"` for errors only; `role="status"` otherwise.
- Title states the fact; body says what to do. No 'Error:' prefix.

#### Example: Tones

```django
<div class="orca-stack" style="gap: var(--orca-space-12)">
  <div class="orca-alert orca-alert--negative" role="alert">
    {% status_icon "negative" %}
    <p class="orca-alert__title">Media server unreachable</p>
    <p class="orca-alert__body">Check that the media server is on and connected, then test again.</p>
    <div class="orca-alert__actions">
      <button class="orca-button orca-button--dense" type="button">Test again</button>
    </div>
    <button class="orca-icon-button orca-icon-button--dense orca-alert__close" type="button" aria-label="Dismiss" data-orca-dismiss>
      {% icon "close" %}
    </button>
  </div>
  <div class="orca-alert orca-alert--positive" role="status">
    {% status_icon "positive" %}
    <p class="orca-alert__title">Connection works</p>
    <p class="orca-alert__body">The stream answered in 120 ms.</p>
  </div>
  <div class="orca-alert orca-alert--caution" role="status">
    {% status_icon "caution" %}
    <p class="orca-alert__title">Disk 90% full</p>
    <p class="orca-alert__body">Recordings older than 20 days will be deleted tonight.</p>
  </div>
</div>
```

**Classes:** `.orca-alert`, `.orca-alert--positive`, `.orca-alert--caution`, `.orca-alert--negative`, `.orca-alert--neutral`, `.orca-alert__title`, `.orca-alert__body`, `.orca-alert__actions`, `.orca-alert__close`

**Tokens:** `--orca-space-4`, `--orca-space-12`, `--orca-measure`, `--orca-space-16`, `--orca-info-bg`, `--orca-text`, `--orca-icon-l`, `--orca-info`, `--orca-positive-bg`, `--orca-positive`, `--orca-caution-bg`, `--orca-caution`, `--orca-negative-bg`, `--orca-negative`, `--orca-neutral-bg`, `--orca-neutral`, `--orca-type-body-strong`, `--orca-space-8`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.; `{% status_icon %}` — Maps positive, caution, negative, info, and neutral tones to the corresponding status glyph.

**Principles applied:** Von Restorff effect: the one thing that differs is noticed; use emphasis sparingly; Practical UI W15: Help people recover from errors; Peak–end rule: people judge an experience by its peak and its end; Practical UI C03: Communicate meaning beyond colour

**Related:** `callout`, `toast`, `flash-message`

**ORCA guide items covered:** Alert

---

## Callout (info, success, warning, danger)

`id: callout` · level: simple components · source: ORCA

A tinted box of guidance that belongs to the page, not to an event.

Built from: `icon`

Composition: A tinted box of guidance that belongs to the page, not to an event. Callout (info, success, warning, danger) is a simple component composed of 1 primitive: Icon. It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Callout (info, success, warning, danger)"] {
    <<simple component>>
  }
  class n1["Icon"] {
    <<primitive>>
  }
  n0 *-- "1" n1
```

### General description

A highlighted box that draws attention to a note, tip, warning or limit within the content of a page.

#### Use cases

- Explaining a consequence before someone acts.
- Tips and limits on settings pages.
- Pointing out an important note inside documentation.

#### When not to use it

- Results of something the user just did: use an alert.
- Content that makes up most of the page: use normal text.

#### Best practices

- Keep it to a sentence or two.
- Use a clear title and an icon.
- Pick the tone to match the message.
- Use few callouts per page or they get ignored.

### When to use

- Stating a consequence before people act ('Deleting a site deletes its videos').
- Tips and limits on settings pages.

### When not to use

- Events and results: use an alert.
- More than one callout per section (banner blindness).

### How to use

- `<div class="orca-callout orca-callout--caution">{% icon "warning" %}<p class="orca-callout__title">…</p><div class="orca-callout__body">…</div></div>`.
- Tones: info (default), positive (success), caution (warning), negative (danger). Danger only for irreversible consequences.

#### Example: Four tones

```django
<div class="orca-stack" style="gap: var(--orca-space-12)">
  <div class="orca-callout">
    {% icon "info" %}
    <p class="orca-callout__title">Counts update every minute</p>
    <p class="orca-callout__body">Older data is grouped by hour after 30 days.</p>
  </div>
  <div class="orca-callout orca-callout--positive">
    {% icon "success" %}
    <p class="orca-callout__title">All videos are online</p>
  </div>
  <div class="orca-callout orca-callout--caution">
    {% icon "warning" %}
    <p class="orca-callout__title">This changes past reports</p>
    <p class="orca-callout__body">Moving a zone recalculates the last 7 days.</p>
  </div>
  <div class="orca-callout orca-callout--negative">
    {% icon "error" %}
    <p class="orca-callout__title">Deleting a site deletes its videos</p>
    <p class="orca-callout__body">Their counts are kept in reports.</p>
  </div>
</div>
```

**Classes:** `.orca-callout`, `.orca-callout--positive`, `.orca-callout--caution`, `.orca-callout--negative`, `.orca-callout__title`, `.orca-callout__body`

**Tokens:** `--orca-space-4`, `--orca-space-12`, `--orca-space-16`, `--orca-info-bg`, `--orca-text`, `--orca-info`, `--orca-positive-bg`, `--orca-positive`, `--orca-caution-bg`, `--orca-caution`, `--orca-negative-bg`, `--orca-negative`, `--orca-type-body-strong`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Von Restorff effect: the one thing that differs is noticed; use emphasis sparingly; Practical UI C04: Reserve status colours for their meanings; Practical UI B13: Scale friction to the consequence

**ORCA guide items covered:** Callout (info, success, warning, danger)

---

## Empty state

`id: empty-state` · level: simple components · source: Tangerine

An illustration, title, explanation and next action shown where a list or page is empty.

Built from: `illustration`, `empty-title`, `empty-text`, `button`, `icon`

Composition: An illustration, title, explanation and next action shown where a list or page is empty. Empty state is a simple component composed of 5 primitives: Illustration (empty, search, error), Empty-state title, Empty-state text, Button and Icon. Icon is optional (0..1); every other part is there exactly once (1). It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Empty state"] {
    <<simple component>>
  }
  class n1["Illustration (empty, search, error)"] {
    <<primitive>>
  }
  class n2["Empty-state title"] {
    <<primitive>>
  }
  class n3["Empty-state text"] {
    <<primitive>>
  }
  class n4["Button"] {
    <<primitive>>
  }
  class n5["Icon"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
  n0 *-- "1" n3
  n0 *-- "1" n4
  n0 *-- "0..1" n5
```

### General description

What people see when a page or list has nothing to show yet, such as a new account or a search with no results.

#### Use cases

- First use, before any content exists.
- Searches or filters with no matches.
- A cleared inbox or finished list.

#### When not to use it

- Small areas such as one chart: use a short no-data message.
- Loading in progress: use a loading indicator.

#### Best practices

- Say why it is empty in plain words.
- Offer the next step, such as a create button.
- Keep a friendly, calm tone.
- Suggest how to change the search when nothing matches.

### When to use

- First use (no records yet); filters that match nothing; a cleared inbox.

### When not to use

- Small regions like a chart or a table cell: use the no-data state.

### How to use

- `<div class="orca-empty">{% orca_illustration "empty" %}<h2 class="orca-empty-title">…</h2><p class="orca-empty-text">…</p><div class="orca-empty__actions">…</div></div>`.
- First use: the create action. Filtered: 'Clear filters'. Search: the 'search' illustration and the query in the title.

#### Example: First use and no results

```django
<div class="orca-row" style="align-items: flex-start; gap: var(--orca-space-32)">
  <div class="orca-empty">
    {% orca_illustration "empty" %}
    <h2 class="orca-empty-title">No videos yet</h2>
    <p class="orca-empty-text">Add a video to start counting people at an entrance.</p>
    <div class="orca-empty__actions">
      <a class="orca-button orca-button--primary" href="#">
        {% icon "plus" %}
        Add video
      </a>
    </div>
  </div>
  <div class="orca-empty">
    {% orca_illustration "search" %}
    <h2 class="orca-empty-title">No events match “dock”</h2>
    <p class="orca-empty-text">Check the spelling or clear the filters.</p>
    <div class="orca-empty__actions">
      <button class="orca-button" type="button">Clear filters</button>
    </div>
  </div>
</div>
```

**Classes:** `.orca-empty`, `.orca-empty__actions`

**Tokens:** `--orca-space-8`, `--orca-space-32`, `--orca-space-16`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.; `{% orca_illustration %}` — Renders the empty, search, or error illustration as decorative SVG.

**Principles applied:** Peak–end rule: people judge an experience by its peak and its end; Tesler's law: move unavoidable complexity from the user to the system

**ORCA guide items covered:** Empty state

---

## No-data state

`id: no-data-state` · level: simple components · source: ORCA

A compact message in a chart, table or tile with no data for the chosen period.

Built from: `muted-text`

Composition: A compact message in a chart, table or tile with no data for the chosen period. No-data state is a simple component composed of 1 primitive: Muted text. It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["No-data state"] {
    <<simple component>>
  }
  class n1["Muted text"] {
    <<primitive>>
  }
  n0 *-- "1" n1
```

### General description

A short message in a chart, table or tile that has nothing to show, saying there is no data and why.

#### Use cases

- Charts with no data for the chosen dates.
- Table bodies when filters match nothing.
- Dashboard tiles that have not collected data yet.

#### When not to use it

- Whole pages with nothing yet: use an empty state.
- Content still loading: use a loading indicator.

#### Best practices

- Say there is no data, and give the reason if known.
- Keep the message the same size as what it replaces.
- Do not leave charts or tables blank.
- Tell people how to get data if they can.

### When to use

- Charts, KPI tiles and table bodies with no data for the current filters or period.

### How to use

- `<div class="orca-no-data" role="status"><strong>No data for this period</strong>Counting started on 3 March.</div>` sized like the content it replaces.
- In a table, put it in one cell spanning all columns.

#### Example: In a chart area

```django
<div class="orca-no-data" role="status" style="max-width: 24rem">
  <strong>No data for this period</strong>
  <span class="orca-muted">Counting started on 3 March 2026.</span>
</div>
```

**Classes:** `.orca-no-data`

**Tokens:** `--orca-space-4`, `--orca-space-16`, `--orca-bg-alt`, `--orca-text-muted`, `--orca-type-detail`, `--orca-type-body-strong`, `--orca-text`

**Principles applied:** Peak–end rule: people judge an experience by its peak and its end; Doherty threshold: respond within 400 ms; show progress for anything slower

**ORCA guide items covered:** No-data state

---

## Status light

`id: status-light` · level: simple components · source: Tangerine

A dot, a status word and an optional time: 'Offline since 08:14'.

Built from: `status-dot`, `time-label`

Composition: A dot, a status word and an optional time: 'Offline since 08:14'. Status light is a simple component composed of 2 primitives: Status dot and Time label. Time label is optional (0..1); every other part is there exactly once (1). It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Status light"] {
    <<simple component>>
  }
  class n1["Status dot"] {
    <<primitive>>
  }
  class n2["Time label"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "0..1" n2
```

### General description

A small coloured dot with a word showing whether something is working, such as online, offline or degraded.

#### Use cases

- Showing whether a device or service is up.
- Job or connection state in lists and headers.
- Dashboards of many systems.

#### When not to use it

- Progress of a task: use a progress bar.
- Anything that needs explaining: use an alert.

#### Best practices

- Always include a word, not only a colour.
- Show since when the state has held.
- Use the same state words everywhere.
- Keep the dot small and consistent in size.

### When to use

- Device, service or job state in lists, cards and headers.

### How to use

- `<span class="orca-status"><span class="orca-dot orca-dot--negative"></span>Offline <span class="orca-status__meta">since 08:14</span></span>`.
- Use the same words everywhere: Online, Offline, Degraded, Disabled.

#### Example: Status lights

```django
<div class="orca-stack">
  <span class="orca-status"><span class="orca-dot orca-dot--positive"></span>Online <span class="orca-status__meta">for 12 days</span></span>
  <span class="orca-status"><span class="orca-dot orca-dot--negative"></span>Offline <span class="orca-status__meta">since <time class="orca-time" datetime="2026-11-06T08:14">08:14</time></span></span>
  <span class="orca-status"><span class="orca-dot orca-dot--caution"></span>Degraded <span class="orca-status__meta">2 of 4 streams</span></span>
</div>
```

**Classes:** `.orca-status`, `.orca-status__meta`

**Tokens:** `--orca-space-8`, `--orca-type-body`, `--orca-text`, `--orca-type-detail`, `--orca-text-muted`

**Principles applied:** Practical UI C03: Communicate meaning beyond colour; Miller's law: chunk information so working memory is not overloaded

**ORCA guide items covered:** Status light

---

## Progress bar with counts

`id: progress-with-counts` · level: simple components · source: ORCA

A labelled progress bar showing the value and the counts behind it.

Built from: `progress-bar`, `tabular-number`, `icon`, `status-icon`

Composition: A labelled progress bar showing the value and the counts behind it. Progress bar with counts is a simple component composed of 4 primitives: Progress bar, Tabular number, Icon and Status icon. Icon and Status icon are optional (0..1); every other part is there exactly once (1). It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Progress bar with counts"] {
    <<simple component>>
  }
  class n1["Progress bar"] {
    <<primitive>>
  }
  class n2["Tabular number"] {
    <<primitive>>
  }
  class n3["Icon"] {
    <<primitive>>
  }
  class n4["Status icon"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
  n0 *-- "0..1" n3
  n0 *-- "0..1" n4
```

### General description

A progress bar with a label and numbers saying how much is done, how much remains and how long it may take.

#### Use cases

- Uploads, exports and imports.
- Batch jobs that process many items.
- Multi-step tasks that take more than a few seconds.

#### When not to use it

- Waits under a second or two: no indicator is needed.
- Unknown length: use a simple loading spinner.

#### Best practices

- Show real numbers, such as 77 of 120.
- Give a time estimate when it is reliable.
- Tell people about failures as they happen.
- Announce when it finishes.

### When to use

- Video exports, imports, uploads, batch operations.

### How to use

- `<div class="orca-progress-counts">` with `__head` (label and `__value` '64%'), a `<progress class="orca-progress">`, and `__meta` ('77 of 120 shots · about 4 minutes left · 2 failed').
- Update at most once a second; announce completion with a toast or alert.

#### Example: Video export

```django
<div class="orca-progress-counts">
  <div class="orca-progress-counts__head">
    <span id="pc-l">Morning video export</span>
    <span class="orca-progress-counts__value orca-num">64%</span>
  </div>
  <progress class="orca-progress orca-progress--lg" value="77" max="120" aria-labelledby="pc-l">77 of 120</progress>
  <div class="orca-progress-counts__meta">
    <span>77 of 120 shots</span>
    <span>About 4 minutes left</span>
    <span class="orca-with-icon">
      {% status_icon "negative" size="xs" %}
      2 failed
    </span>
  </div>
</div>
```

#### Example: No failures

```django
<div class="orca-progress-counts">
  <div class="orca-progress-counts__head">
    <span id="pc-l2">Evening video export</span>
    <span class="orca-progress-counts__value orca-num">64%</span>
  </div>
  <progress class="orca-progress orca-progress--lg" value="77" max="120" aria-labelledby="pc-l2">77 of 120</progress>
  <div class="orca-progress-counts__meta">
    <span>77 of 120 shots</span>
    <span>About 4 minutes left</span>
  </div>
</div>
```

**Classes:** `.orca-progress-counts`, `.orca-progress-counts__head`, `.orca-progress-counts__value`, `.orca-progress-counts__meta`

**Tokens:** `--orca-space-8`, `--orca-space-4`, `--orca-space-16`, `--orca-text-muted`, `--orca-type-detail`

**APIs:** `{% status_icon %}` — Maps positive, caution, negative, info, and neutral tones to the corresponding status glyph.

**Principles applied:** Doherty threshold: respond within 400 ms; show progress for anything slower; Peak–end rule: people judge an experience by its peak and its end

**ORCA guide items covered:** Progress bar with counts

---

## Flash message

`id: flash-message` · level: simple components · source: ORCA

Django messages shown as dismissible alerts at the top of the next page.

Built from: `alert`

Composition: Django messages shown as dismissible alerts at the top of the next page. Flash message is a simple component composed of 1 simple component: Alert. Alert is itself composed of Button, Icon, Icon button and Status icon. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 4 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Flash message"] {
    <<simple component>>
  }
  class n1["Alert"] {
    <<simple component>>
  }
  class n2["Button"] {
    <<primitive>>
  }
  class n3["Icon"] {
    <<primitive>>
  }
  class n4["Icon button"] {
    <<primitive>>
  }
  class n5["Status icon"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n1 *-- "0..1" n2
  n1 *-- "1..*" n3
  n1 *-- "0..1" n4
  n1 *-- "1" n5
```

### General description

A message shown at the top of the next page after a form is sent, telling people what the result was.

#### Use cases

- Confirming a record was created, saved or deleted.
- Reporting that a form submission failed.
- Showing the result after a redirect.

#### When not to use it

- Errors next to a form field: show them beside the field.
- Instant feedback without leaving the page: use a toast.

#### Best practices

- Place it where people will see it first.
- State clearly what was done.
- Let people dismiss it.
- Use the right tone for success, warning and error.

### When to use

- Results of form posts that redirect: created, saved, deleted, failed.

### How to use

- Put `{% orca_messages %}` at the top of the main content in the base template.
- In views: `messages.success(request, "Video saved")`, `messages.error(…)`, `messages.warning(…)`, `messages.info(…)`.
- Errors render with `role="alert"`, others with `role="status"`.

#### Example: Rendered messages

```django
<div class="orca-messages">
  <div class="orca-alert orca-alert--positive" role="status">
    {% status_icon "positive" %}
    <p class="orca-alert__body">Video “Entrance A” saved.</p>
    <button class="orca-icon-button orca-icon-button--dense orca-alert__close" type="button" aria-label="Dismiss message" data-orca-dismiss>
      {% icon "close" %}
    </button>
  </div>
</div>
```

### Server code

What your views, forms, URLs or settings provide for this element.

#### View

```python
# videos/views.py — needs django.contrib.messages in INSTALLED_APPS and its middleware
from django.contrib import messages
from django.shortcuts import redirect


def publish(request, pk):
    video = publish_video(pk)
    messages.success(request, f"Video “{video}” published.")      # positive
    # messages.info / warning / error give the information, caution and negative tones.
    return redirect("video-detail", pk=pk)
    # The app shell shows messages under the page head; elsewhere use {% orca_messages %}.
```

**Classes:** `.orca-messages`, `.orca-alert`

**Tokens:** `--orca-space-8`, `--orca-space-24`, `--orca-space-4`, `--orca-space-12`, `--orca-measure`, `--orca-space-16`, `--orca-info-bg`, `--orca-text`, `--orca-icon-l`, `--orca-info`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.; `{% orca_messages %}` — Renders Django messages as dismissible ORCA alerts, with errors announced assertively.; `{% status_icon %}` — Maps positive, caution, negative, info, and neutral tones to the corresponding status glyph.

**Principles applied:** Peak–end rule: people judge an experience by its peak and its end; Tesler's law: move unavoidable complexity from the user to the system

**ORCA guide items covered:** Flash message

---

## Tooltip

`id: tooltip` · level: simple components · source: ORCA

A short label that appears on hover and keyboard focus, naming an icon-only control.

Built from: `icon-button`, `icon`

Composition: A short label that appears on hover and keyboard focus, naming an icon-only control. Tooltip is a simple component composed of 2 primitives: Icon button and Icon. It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Tooltip"] {
    <<simple component>>
  }
  class n1["Icon button"] {
    <<primitive>>
  }
  class n2["Icon"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
```

### General description

A small label that appears when someone hovers over or focuses on an item, to name or explain it.

#### Use cases

- Naming icon-only buttons.
- Showing the full text of a shortened label.
- Giving a quick hint about a control.

#### When not to use it

- Important information: put it on the page where everyone can see it.
- Touch devices, where hover does not exist: show the label.

#### Best practices

- Keep it to a few words.
- Make it appear on keyboard focus, not only on hover.
- Do not put links or buttons inside it.
- Let Escape close it.

### When to use

- Icon-only buttons in toolbars; truncated labels.

### When not to use

- Essential information or anything interactive inside the tip (Practical UI R08, B07).
- Touch-first screens: show the label instead.

### How to use

- `<span class="orca-tooltip-wrap"><button class="orca-icon-button" aria-label="Refresh" aria-describedby="tt-1">…</button><span class="orca-tooltip" role="tooltip" id="tt-1">Refresh</span></span>`.
- Appears after 0.3 s on hover, at once on focus; Escape hides it. `--below` places it under the trigger.
- Text of a few words, sentence case, no full stop.

#### Example: Tooltip

```django
<div style="padding-top: var(--orca-space-32)">
  <span class="orca-tooltip-wrap">
    <button class="orca-icon-button orca-icon-button--outlined" type="button" aria-label="Refresh counts">
      {% icon "restart" %}
    </button>
    <span class="orca-tooltip" role="tooltip">Refresh counts</span>
  </span>
</div>
```

**Classes:** `.orca-tooltip-wrap`, `.orca-tooltip`, `.orca-tooltip--below`

**Tokens:** `--orca-layer-tooltip`, `--orca-space-8`, `--orca-space-4`, `--orca-gray-900`, `--orca-type-detail`, `--orca-duration-fast`, `--orca-ease-out`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Hick's law: fewer, clearer choices mean faster decisions; Practical UI B07: Explain necessary disabled states; Practical UI R08: Put essential help before the input

**ORCA guide items covered:** Tooltip

---

## Card skeleton

`id: card-skeleton` · level: simple components · source: ORCA

The grey shape of a card (image, title, two lines) while it loads.

Built from: `skeleton`, `aspect-ratio`

Composition: The grey shape of a card (image, title, two lines) while it loads. Card skeleton is a simple component composed of 2 primitives: Skeleton and Aspect-ratio utilities. Aspect-ratio utilities is optional (0..1); every other part is there exactly once (1). It is simple because HTML and CSS are enough to do its job.

```mermaid
classDiagram
  direction LR
  class n0["Card skeleton"] {
    <<simple component>>
  }
  class n1["Skeleton"] {
    <<primitive>>
  }
  class n2["Aspect-ratio utilities"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "0..1" n2
```

### General description

A grey outline shaped like a card, shown while the real card is loading. It tells people content is coming and keeps the page from jumping.

#### Use cases

- Grids and feeds that load content after the page appears.
- Product, video or article cards.
- Slow data that takes more than a moment.

#### When not to use it

- Quick loads under about a second; show nothing instead.
- Actions in progress such as saving; use a spinner or progress message.

#### Best practices

- Match the size and shape of the real card.
- Replace it in place when content arrives.
- Hide the shapes from screen readers and announce loading instead.
- Use a calm look and avoid fast flashing.

### When to use

- Grids and feeds that load cards after the page.

### When not to use

- Content that arrives in under a second: show nothing.

### How to use

- `<div aria-hidden="true"><div class="orca-skeleton orca-aspect-16x9"></div><div class="orca-skeleton orca-skeleton--title"></div><div class="orca-skeleton orca-skeleton--text"></div></div>`; the region around the placeholders has `aria-busy="true"` and a label.

### Accessibility

- Placeholders are hidden from assistive technology; the region's label says what is loading.

#### Example: Card skeleton

```django
<div aria-busy="true" aria-label="Loading video" style="max-width: 16rem; padding: var(--orca-space-16); border: var(--orca-border-width) solid var(--orca-border)">
  <div aria-hidden="true">
    <div class="orca-skeleton orca-aspect-16x9" style="margin-bottom: var(--orca-space-8)"></div>
    <div class="orca-skeleton orca-skeleton--title"></div>
    <div class="orca-skeleton orca-skeleton--text" style="max-width: 70%"></div>
  </div>
</div>
```

**Classes:** `.orca-skeleton`, `.orca-skeleton--title`, `.orca-skeleton--text`

**Tokens:** `--orca-bg-hover`, `--orca-bg-active`, `--orca-radius-none`

**Principles applied:** Doherty threshold: respond within 400 ms; show progress for anything slower

**Related:** `video-grid`, `loading-placeholder`

---

## Video export progress

`id: capture-run-progress` · level: simple components · source: Tangerine

A running job's progress: overall bar with counts and time left, the steps, and each video's state.

Built from: `progress-with-counts`, `steps`, `status-dot`, `spinner`, `panel-header`

Composition: A running job's progress: overall bar with counts and time left, the steps, and each video's state. Video export progress is a simple component composed of 5 parts: Progress bar with counts, Steps, Status dot, Spinner and Panel header. Status dot comes one or more times (1..*); every other part is there exactly once (1). Progress bar with counts is itself composed of Progress bar, Tabular number, Icon and Status icon. Steps is itself composed of Step marker and Screen-reader-only text. Panel header is itself composed of Panel title, Button and Icon. Icon is used by more than one part, so it is drawn once, with a composition from each part that owns it. It is simple because HTML and CSS are enough to do its job. Altogether it comes down to 10 distinct primitives.

```mermaid
classDiagram
  direction LR
  class n0["Video export progress"] {
    <<simple component>>
  }
  class n1["Progress bar with counts"] {
    <<simple component>>
  }
  class n2["Progress bar"] {
    <<primitive>>
  }
  class n3["Tabular number"] {
    <<primitive>>
  }
  class n4["Icon"] {
    <<primitive>>
  }
  class n5["Status icon"] {
    <<primitive>>
  }
  class n6["Steps"] {
    <<simple component>>
  }
  class n7["Step marker"] {
    <<primitive>>
  }
  class n8["Screen-reader-only text"] {
    <<primitive>>
  }
  class n9["Status dot"] {
    <<primitive>>
  }
  class n10["Spinner"] {
    <<primitive>>
  }
  class n11["Panel header"] {
    <<simple component>>
  }
  class n12["Panel title"] {
    <<primitive>>
  }
  class n13["Button"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n1 *-- "1" n2
  n1 *-- "1" n3
  n1 *-- "0..1" n4
  n1 *-- "0..1" n5
  n0 *-- "1" n6
  n6 *-- "1..*" n7
  n6 *-- "1" n8
  n0 *-- "1..*" n9
  n0 *-- "1" n10
  n0 *-- "1" n11
  n11 *-- "1" n12
  n11 *-- "0..*" n13
  n11 *-- "0..1" n4
```

### General description

A view of a long-running job, such as an export, that shows overall progress, the current step, time left and the result for each item.

#### Use cases

- Following exports, imports and bulk updates.
- Showing which items finished or failed.
- Letting people cancel or retry a job.

#### When not to use it

- Quick actions under about 10 seconds: a simple spinner is enough.
- Jobs that run in the background for hours: send a notification when done.

#### Best practices

- Show progress, the current step and an estimate.
- Tell screen readers about updates politely.
- Update at a calm pace, not every frame.
- End with a clear summary and a way to retry failures.

### When to use

- Video exports, imports, bulk updates: anything running longer than ~10 seconds.

### How to use

- `<section class="orca-run-progress" aria-live="polite">` with progress-with-counts, steps (done, current), and `<ul class="orca-run-progress__cams">` with each item's status light.
- Offer 'Cancel run' (confirmed) while it runs and 'Retry failed' at the end; refresh with htmx polling every few seconds, not every frame.
- End with an alert stating what was done and what failed.

#### Example: Run

```django
<section class="orca-run-progress" aria-live="polite" aria-labelledby="crp-t" style="max-width: 40rem">
  <div class="orca-panel-header">
    <div class="orca-panel-header__text">
      <h2 class="orca-panel-title" id="crp-t">Morning video export</h2>
      <p class="orca-panel-header__desc">Started 08:00 by Ada Lovelace</p>
    </div>
    <div class="orca-panel-header__actions">
      <button class="orca-button orca-button--outline-danger orca-button--dense" type="button">Cancel run</button>
    </div>
  </div>
  <div class="orca-progress-counts" style="max-width: none">
    <div class="orca-progress-counts__head">
      <span>Taking snapshots</span>
      <span class="orca-progress-counts__value orca-num">64%</span>
    </div>
    <progress class="orca-progress orca-progress--lg" value="77" max="120" aria-label="77 of 120 shots"></progress>
    <div class="orca-progress-counts__meta">
      <span>77 of 120 shots</span>
      <span>About 4 minutes left</span>
    </div>
  </div>
  <ol class="orca-steps">
    <li class="orca-steps__item orca-steps__item--done">
      <span class="orca-step-marker orca-step-marker--done" aria-hidden="true"></span>
      <span class="orca-steps__title">Connect<span class="orca-sr-only">, done</span></span>
    </li>
    <li class="orca-steps__item" aria-current="step">
      <span class="orca-step-marker orca-step-marker--current" aria-hidden="true"></span>
      <span class="orca-steps__title">Capture</span>
    </li>
    <li class="orca-steps__item">
      <span class="orca-step-marker" aria-hidden="true"></span>
      <span class="orca-steps__title">Count</span>
    </li>
  </ol>
  <ul class="orca-run-progress__cams">
    <li>Entrance A <span class="orca-status"><span class="orca-dot orca-dot--positive"></span>Done</span></li>
    <li>Gate 1 <span class="orca-status"><span class="orca-spinner orca-spinner--sm" aria-hidden="true"></span>Capturing</span></li>
    <li>Loading dock <span class="orca-status"><span class="orca-dot orca-dot--negative"></span>Failed</span></li>
  </ul>
</section>
```

**Classes:** `.orca-run-progress`, `.orca-run-progress__cams`

**Tokens:** `--orca-space-16`, `--orca-space-8`, `--orca-space-12`, `--orca-bg-alt`, `--orca-type-detail`

**Principles applied:** Doherty threshold: respond within 400 ms; show progress for anything slower; Peak–end rule: people judge an experience by its peak and its end; Miller's law: chunk information so working memory is not overloaded

**ORCA guide items covered:** Video export progress

---
