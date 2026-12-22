# Form text

The words around a field: label, requirement marker, help and errors. They decide whether people finish a form.

## Label

`id: label` · level: primitives · source: Tangerine

A name that stays visible above every field.

### General description

A short text above or beside a form field that names what to enter. It tells people and assistive technology what the field is for.

#### Use cases

- Naming every text field, select and text area.
- Titling a group of options with a legend.
- Giving a clear click target that focuses the field.

#### When not to use it

- Using placeholder text as the only name; it disappears while typing.
- Vague words like 'Info'; use specific names.

#### Best practices

- Place the label above the field and keep it visible.
- Use short nouns in sentence case.
- Connect the label to its field in the code.
- Avoid colons and unneeded words like 'Your'.

### When to use

- Every input, select, textarea and group of ticks (use `<legend>` for groups).

### When not to use

- Placeholder text as the only label.
- 'My' or 'Your' in labels (W09): 'Email', not 'Your email'.
- Labels in a separate column left of the field.

### How to use

- `<label class="orca-label" for="id">` directly above the control; 2px gap (`--orca-space-2`).
- Short noun phrase, sentence case, no colon.
- Group of ticks or radios: `<fieldset>` with `<legend class="orca-label">`.

### Accessibility

- `for` must match the input `id`, so the label text becomes the field's accessible name.

#### Example: Label and input

```django
<label class="orca-label" for="image-name">Image name</label>
<input class="orca-input orca-input--w30" id="image-name" name="name" autocomplete="off">
```

**Classes:** `.orca-label`

**Tokens:** `--orca-type-body`, `--orca-space-2`, `--orca-space-4`, `--orca-text`

**Principles applied:** Practical UI R01: Keep the main form flow in one column; Practical UI R09: Persistent labels, not placeholders; Practical UI R10: Keep labels close to their inputs; Fitts's law: big, close, well-spaced targets are faster and safer

**Related:** `text-input`, `required-marker`, `help-text`

**ORCA guide items covered:** Label

---

## Required marker

`id: required-marker` · level: primitives · source: Tangerine

A red asterisk for required fields, or an optional note after a label.

### General description

A red asterisk or a short optional note beside a label that tells people whether they must fill in a field.

#### Use cases

- Marking required fields with a red asterisk.
- Marking optional fields in a mostly required form.
- Long or unfamiliar forms where both states help.

#### When not to use it

- Using an asterisk without explaining what it means.
- A general 'all fields required' notice that people skip.

#### Best practices

- Use a red asterisk for required fields and explain it once above the form.
- Mark whichever kind of field is rarer.
- Also set the required attribute so assistive technology knows.
- Keep the marker beside the label, not in the field.

### When to use

- Mark required fields with a red asterisk.
- Mark optional fields with '(optional)' when most fields are required; mark both in long or unfamiliar forms.

### When not to use

- An asterisk with no explanation of what it means.
- 'All fields are required' notices people skip.

### How to use

- Inside the label: `<span class="orca-required" aria-hidden="true">*</span>` for a required field or `<span class="orca-optional">(optional)</span>` for an optional one.
- Also set the `required` attribute on required controls.

### Accessibility

- `required` tells assistive technology; the asterisk is decorative and hidden from screen readers.
- Explain the asterisk once above the form ('* Required') when its meaning may be unclear.

#### Example: Optional field

```django
<label class="orca-label" for="image-note">Note <span class="orca-optional">(optional)</span></label>
<input class="orca-input" id="image-note" name="note">
```

#### Example: Required field

```django
<label class="orca-label" for="image-name-required">Image name <span class="orca-required" aria-hidden="true">*</span></label>
<input class="orca-input" id="image-name-required" name="name" required>
```

**Classes:** `.orca-required`, `.orca-optional`

**Tokens:** `--orca-negative`, `--orca-text-muted`, `--orca-space-4`, `--orca-type-body`, `--orca-type-detail`

**Principles applied:** Practical UI R03: Label optional information; Practical UI R05: Make requirement status clear; Postel's law: accept varied input, output reliable and accessible UI

**ORCA guide items covered:** Required marker

---

## Help text

`id: help-text` · level: primitives · source: Tangerine

A hint between label and field that helps people answer correctly.

### General description

A short hint placed with a field that explains what to enter, such as a format or where to find the value. It helps people get it right the first time.

#### Use cases

- Showing the expected format, such as a date or address.
- Explaining what a choice will cause.
- Telling people where to find a number or code.

#### When not to use it

- Repeating the label; cut it instead.
- Long instructions; link to a help page.
- Hiding essential information in a tooltip.

#### Best practices

- Keep it to one or two short sentences.
- Place it between the label and the field.
- Link it to the field so screen readers read it.
- Use it to prevent errors, not explain them afterwards.

### When to use

- Expected format ('Use the address from the video's Share menu'), consequences, or where to find a value.

### When not to use

- Repeating the label.
- Essential information hidden in a tooltip.
- More than two short sentences.

### How to use

- `<div class="orca-help" id="x-help">` after the label, before the field.
- Link it: `aria-describedby="x-help"` on the input.
- Rendered with `--orca-type-help` (13/18 400), one step below detail so it reads as supporting text.

### Accessibility

- `aria-describedby` makes screen readers read the hint after the label.

#### Example: Hint before the field

```django
<label class="orca-label" for="video-url">Video address</label>
<div class="orca-help" id="video-url-help">Starts with https://. Copy it from the video's Share menu.</div>
<input class="orca-input" id="video-url" name="video_url" inputmode="url" aria-describedby="video-url-help">
```

**Classes:** `.orca-help`

**Tokens:** `--orca-type-help`, `--orca-text-muted`, `--orca-space-4`, `--orca-measure`

**Principles applied:** Practical UI R08: Put essential help before the input; Peak–end rule: people judge an experience by its peak and its end; Tesler's law: move unavoidable complexity from the user to the system

**ORCA guide items covered:** Help text

---

## Error text

`id: error-text` · level: primitives · source: Tangerine

A message above the field that says what is wrong and how to fix it.

### General description

A message beside a field that says what is wrong and how to fix it. It helps people correct a mistake and continue.

#### Use cases

- Telling someone a value has the wrong format.
- Pointing out a missing required answer.
- Explaining why a value was rejected, such as a duplicate.

#### When not to use it

- Vague messages like 'Invalid input'; say what is wrong.
- Showing errors while someone is still typing their first answer; wait until they leave the field.

#### Best practices

- Write one sentence: what is wrong and how to fix it.
- Place it next to the field it belongs to.
- Use an icon and words, not colour alone.
- Link it to the field and mark the field as invalid.

### When to use

- After submit or after leaving a field with an invalid value.

### When not to use

- 'Invalid input', 'Error', or technical codes.
- Errors while the person is still typing a first answer (R22).

### How to use

- `<p class="orca-error" id="x-error">{% icon "error" %}<span>Enter a video address that starts with https://</span></p>` above the input, after the help text.
- Mark the field `aria-invalid="true"` and add the error id to `aria-describedby` (first).
- One sentence: what is wrong and how to fix it.

### Accessibility

- The icon is decorative; the text carries the meaning.
- Move focus to the error summary or first invalid field after submit.

#### Example: Invalid field

```django
<label class="orca-label" for="video-url2">Video address</label>
<p class="orca-error" id="video-url2-error">
  {% icon "error" %}
  <span>Enter an address that starts with https://, for example https://media.example.com/v/4821.</span>
</p>
<input class="orca-input" id="video-url2" name="video_url" value="media.example.com/v/4821" aria-invalid="true" aria-describedby="video-url2-error">
```

**Classes:** `.orca-error`

**Tokens:** `--orca-negative`, `--orca-type-detail`, `--orca-space-8`, `--orca-space-4`

**Principles applied:** Practical UI R20: Submit-time validation with an error summary; Practical UI W15: Help people recover from errors; Practical UI C03: Communicate meaning beyond colour; Postel's law: accept varied input, output reliable and accessible UI

**Related:** `error-list`

**ORCA guide items covered:** Error text

---

## Help icon

`id: help-icon` · level: primitives · source: ORCA

A question-mark button that reveals extra explanation in place.

### General description

A small question-mark button that reveals extra explanation on demand. It keeps background information out of the way until someone wants it.

#### Use cases

- Explaining a technical term or how a figure is calculated.
- Giving extra context in a dense form or report.
- Offering background that experts may want.

#### When not to use it

- Essential instructions; show them as visible help text.
- Hover-only tooltips; they fail on touch and for keyboard users.

#### Best practices

- Open it with a click or tap, as well as the keyboard.
- Give the button a name that says the topic.
- Keep the explanation brief.
- Place it right after the text it explains.

### When to use

- Background for experts: how a KPI is computed, what a technical term means.

### When not to use

- Essential instructions: use help text (R08).
- Hover-only tooltips: they fail on touch and keyboard (B07).

### How to use

- Use a native disclosure: `<details class="orca-help-toggle"><summary aria-label="About dwell time">{% icon "help" %}</summary><span class="orca-help-toggle__text">…</span></details>`.
- Place it right after the label text.

### Accessibility

- `<summary>` works with the keyboard and announces expanded or collapsed; the aria-label names the topic.

#### Example: Help disclosure

```django
<div>
  <span class="orca-label" style="display: inline">Dwell time</span>
  <details class="orca-help-toggle">
    <summary aria-label="About dwell time">
      {% icon "help" %}
    </summary>
    <span class="orca-help-toggle__text">The average time between a person entering and leaving the zone, in minutes.</span>
  </details>
</div>
```

**Classes:** `.orca-help-toggle`, `.orca-help-toggle__text`

**Tokens:** `--orca-control-dense`, `--orca-text-muted`, `--orca-text`, `--orca-bg-hover`, `--orca-bg-active`, `--orca-control-lg`, `--orca-space-4`, `--orca-space-8`, `--orca-space-12`, `--orca-type-detail`, `--orca-bg-alt`, `--orca-bar`, `--orca-info`

**Principles applied:** Practical UI S04: Reveal secondary information when needed; Tesler's law: move unavoidable complexity from the user to the system; Practical UI B07: Explain necessary disabled states

**ORCA guide items covered:** Help icon

---
