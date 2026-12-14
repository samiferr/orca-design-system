# Dialogs and notifications

Modal dialogs, confirmations before a destructive action, and toasts. orca.js opens them, moves focus and closes them.

## Dialog

`id: dialog` · level: complex components · source: ORCA

A modal window with a title, body and actions, built on the native <dialog>.

Built from: `dialog-backdrop`, `dialog-title`, `button`, `icon-button`, `icon`

Composition: A modal window with a title, body and actions, built on the native <dialog>. Dialog is a complex component composed of 5 primitives: Dialog backdrop, Dialog title, Button, Icon button and Icon. Button comes one or more times (1..*); every other part is there exactly once (1). It is complex rather than simple because it needs orca.js (data-orca-dialog-close and data-orca-dialog-open).

```mermaid
classDiagram
  direction LR
  class n0["Dialog"] {
    <<complex component>>
  }
  class n1["Dialog backdrop"] {
    <<primitive>>
  }
  class n2["Dialog title"] {
    <<primitive>>
  }
  class n3["Button"] {
    <<primitive>>
  }
  class n4["Icon button"] {
    <<primitive>>
  }
  class n5["Icon"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1" n2
  n0 *-- "1..*" n3
  n0 *-- "1" n4
  n0 *-- "1" n5
```

### General description

A window that opens on top of the page and asks people to finish a short task or make a choice before going on.

#### Use cases

- Short tasks such as renaming or choosing an option.
- Confirming a choice.
- Collecting one or two details.

#### When not to use it

- Long forms: use a separate page.
- Content people need to compare with the page: use a side panel.

#### Best practices

- Give it a clear title that names the task.
- Move focus into the dialog and back when it closes.
- Let Escape and a close button dismiss it.
- Put the main action first and label it with a verb.

### When to use

- Short focused tasks: rename, confirm, pick an option.

### When not to use

- Long forms, or content people compare with the page: use a page or drawer.

### How to use

- `<dialog class="orca-dialog" id=… aria-labelledby=…>` with `.orca-dialog__header` (title + close icon button with `data-orca-dialog-close`), `.orca-dialog__body` and `.orca-dialog__footer`.
- Open with a button carrying `data-orca-dialog-open="id"`; forms inside use `method="dialog"` or post normally.
- `--lg` for wider content. Primary action first in the footer.

### Accessibility

- Focus moves into the dialog and returns to the opener when it closes.

#### Example: Rename dialog

```django
<button class="orca-button" type="button" data-orca-dialog-open="dl-rename">Rename video</button>
<dialog class="orca-dialog" id="dl-rename" aria-labelledby="dl-rename-t">
  <form method="dialog">
    <div class="orca-dialog__header">
      <h2 class="orca-dialog-title" id="dl-rename-t">Rename video</h2>
      <button class="orca-icon-button" type="button" aria-label="Close" data-orca-dialog-close>
        {% icon "close" %}
      </button>
    </div>
    <div class="orca-dialog__body">
      <div class="orca-field">
        <label class="orca-label" for="dl-name">Name</label>
        <input class="orca-input" id="dl-name" value="Entrance A">
      </div>
    </div>
    <div class="orca-dialog__footer">
      <button class="orca-button orca-button--primary" type="submit" value="save">Save name</button>
      <button class="orca-button" type="submit" value="cancel">Cancel</button>
    </div>
  </form>
</dialog>
```

**Classes:** `.orca-dialog`, `.orca-dialog__header`, `.orca-dialog__body`, `.orca-dialog__footer`, `.orca-dialog--lg`

**Tokens:** `--orca-border-width`, `--orca-border`, `--orca-radius-none`, `--orca-bg-elevated`, `--orca-text`, `--orca-shadow-dragged`, `--orca-bg-overlay`, `--orca-duration-brisk`, `--orca-ease-out`, `--orca-space-16`, `--orca-space-24`, `--orca-space-8`, `--orca-space-4`, `--orca-space-12`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Von Restorff effect: the one thing that differs is noticed; use emphasis sparingly; Postel's law: accept varied input, output reliable and accessible UI; Practical UI B08: Keep action order predictable

**Related:** `confirm-dialog`

**ORCA guide items covered:** Dialog

---

## Confirm dialog

`id: confirm-dialog` · level: complex components · source: Tangerine

A dialog that names the consequence and action before something irreversible happens.

Built from: `dialog-title`, `button`, `checkbox`

Composition: A dialog that names the consequence and action before something irreversible happens. Confirm dialog is a complex component composed of 3 primitives: Dialog title, Button and Checkbox. Button comes one or more times (1..*); every other part is there exactly once (1). It is complex rather than simple because it needs orca.js (data-orca-confirm and 3 more) and server code.

```mermaid
classDiagram
  direction LR
  class n0["Confirm dialog"] {
    <<complex component>>
  }
  class n1["Dialog title"] {
    <<primitive>>
  }
  class n2["Button"] {
    <<primitive>>
  }
  class n3["Checkbox"] {
    <<primitive>>
  }
  n0 *-- "1" n1
  n0 *-- "1..*" n2
  n0 *-- "1" n3
```

### General description

A dialog that asks people to confirm before something that cannot be undone, such as a deletion.

#### Use cases

- Deleting data or accounts.
- Cancelling a running process.
- Removing someone's access.

#### When not to use it

- Actions that can be reversed: do them and offer Undo.
- Common, harmless actions: asking each time causes fatigue.

#### Best practices

- Ask a question that names the thing affected.
- Say what will happen in one sentence.
- Label the button with the action, such as Delete video.
- Put focus on the safe choice, Cancel.

### When to use

- Deleting, cancelling a run, revoking access: anything that cannot be undone.

### When not to use

- Reversible actions: do them and offer Undo in a toast.

### How to use

- A dialog with a question title ('Delete Entrance A?'), one sentence on the consequence, a `--danger` button repeating the verb and object, and Cancel (focused first).
- Shortcut: add `data-orca-confirm="Its zones and alert rules are deleted." data-orca-confirm-title="Delete Entrance A?" data-orca-confirm-action="Delete video"` to the form or submit button.
- For very serious consequences, add a required acknowledgement checkbox in `.orca-dialog__ack`.

#### Example: Shortcut attribute

```django
<form method="post" action="#" onsubmit="return false" data-orca-confirm="Shots already taken are kept." data-orca-confirm-title="Cancel this run?" data-orca-confirm-action="Cancel run">
  <button class="orca-button orca-button--outline-danger" type="submit">Cancel run</button>
</form>
```

#### Example: With acknowledgement

```django
<button class="orca-button orca-button--outline-danger" type="button" data-orca-dialog-open="cd-site">Delete site</button>
<dialog class="orca-dialog" id="cd-site" aria-labelledby="cd-site-t">
  <form method="dialog">
    <div class="orca-dialog__header">
      <h2 class="orca-dialog-title" id="cd-site-t">Delete North building?</h2>
    </div>
    <div class="orca-dialog__body">
      <p class="orca-p">Its 12 videos, 5 zones and alert rules are deleted. Reports keep their counts.</p>
      <label class="orca-check orca-dialog__ack"><input type="checkbox" required><span class="orca-check__box"></span>I understand this cannot be undone</label>
    </div>
    <div class="orca-dialog__footer">
      <button class="orca-button orca-button--danger" type="submit" value="delete">Delete site</button>
      <button class="orca-button" type="submit" value="cancel" formnovalidate autofocus>Cancel</button>
    </div>
  </form>
</dialog>
```

### Server code

What your views, forms, URLs or settings provide for this element.

#### View

```python
# videos/views.py — the dialog only confirms; the delete is a POST the server checks
from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect
from django.views.decorators.http import require_POST

from .models import Video


@require_POST
def delete_video(request, pk):
    video = get_object_or_404(Video, pk=pk, owner=request.user)
    video.delete()
    messages.success(request, f"Video “{video}” deleted.")
    return redirect("video-list")
```

**Classes:** `.orca-dialog`, `.orca-dialog__header`, `.orca-dialog__body`, `.orca-dialog__footer`, `.orca-dialog__ack`

**Tokens:** `--orca-border-width`, `--orca-border`, `--orca-radius-none`, `--orca-bg-elevated`, `--orca-text`, `--orca-shadow-dragged`, `--orca-bg-overlay`, `--orca-duration-brisk`, `--orca-ease-out`, `--orca-space-16`, `--orca-space-24`, `--orca-space-8`, `--orca-space-4`, `--orca-space-12`

**Principles applied:** Doherty threshold: respond within 400 ms; show progress for anything slower; Practical UI B13: Scale friction to the consequence; Peak–end rule: people judge an experience by its peak and its end; Von Restorff effect: the one thing that differs is noticed; use emphasis sparingly

**ORCA guide items covered:** Confirm dialog

---

## Toast

`id: toast` · level: complex components · source: ORCA

A short message that appears in the bottom corner after an action and goes away on its own; several can stack.

Built from: `button`, `icon`, `icon-button`

Composition: A short message that appears in the bottom corner after an action and goes away on its own; several can stack. Toast is a complex component composed of 3 primitives: Button, Icon and Icon button. Button is optional (0..1); Icon comes one or more times (1..*); every other part is there exactly once (1). It is complex rather than simple because it needs orca.js (data-orca-dismiss and 2 more).

```mermaid
classDiagram
  direction LR
  class n0["Toast"] {
    <<complex component>>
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
  n0 *-- "0..1" n1
  n0 *-- "1..*" n2
  n0 *-- "1" n3
```

### General description

A small message that appears briefly, usually at the edge of the screen, to confirm something just happened.

#### Use cases

- Confirming a saved or sent item.
- Offering Undo after a quick action.
- Short updates that need no reply.

#### When not to use it

- Errors and warnings people must act on: use an alert.
- Messages people must be able to read later: keep them on the page.

#### Best practices

- Keep it to one short sentence.
- Leave it up long enough to read, about 5 seconds.
- Pause it while someone points at it.
- Never move keyboard focus to it.

### When to use

- Confirmations of completed, low-risk actions: 'Report sent', 'Video disabled. Undo'.

### When not to use

- Errors that need action: use an alert (toasts with errors do not auto-dismiss).
- Anything people must read later.

### How to use

- Script: `ORCA.toast("Report sent", {tone: "positive"})`; with an action: `{action: {label: "Undo", onClick: fn}}`.
- Server-rendered: an `<ol class="orca-toast-stack" aria-live="polite">` of `.orca-toast` items (icon, `.orca-toast__text`, `.orca-toast__actions`).
- Auto-dismiss after 6 s, paused on hover and focus; negative toasts stay until dismissed. One sentence, no title.

### Accessibility

- The stack is a polite live region; never move focus to a toast.

#### Example: Static stack and a trigger

```django
<ol class="orca-toast-stack orca-toast-stack--static" aria-label="Notifications">
  <li class="orca-toast orca-toast--positive">
    {% icon "success" %}
    <p class="orca-toast__text">Video disabled</p>
    <div class="orca-toast__actions">
      <button class="orca-button orca-button--link" type="button">Undo</button>
      <button class="orca-icon-button" type="button" aria-label="Dismiss" data-orca-dismiss>
        {% icon "close" %}
      </button>
    </div>
  </li>
  <li class="orca-toast orca-toast--info">
    {% icon "info" %}
    <p class="orca-toast__text">Report scheduled for 07:00</p>
    <div class="orca-toast__actions">
      <button class="orca-icon-button" type="button" aria-label="Dismiss" data-orca-dismiss>
        {% icon "close" %}
      </button>
    </div>
  </li>
</ol>
<button class="orca-button" type="button" data-orca-toast="Report sent" data-orca-toast-tone="positive" style="margin-top: var(--orca-space-16)">Show a toast</button>
```

**Classes:** `.orca-toast-stack`, `.orca-toast`, `.orca-toast--positive`, `.orca-toast--negative`, `.orca-toast--caution`, `.orca-toast--info`, `.orca-toast__text`, `.orca-toast__actions`, `.orca-toast-stack--static`

**Tokens:** `--orca-layer-toast`, `--orca-space-16`, `--orca-space-8`, `--orca-space-12`, `--orca-gray-900`, `--orca-shadow-dragged`, `--orca-duration-brisk`, `--orca-ease-out`, `--orca-control-dense`, `--orca-space-4`

**APIs:** `{% icon %}` — Renders an ORCA glyph by name or alias; supports size, an accessible label, and an additional class.

**Principles applied:** Doherty threshold: respond within 400 ms; show progress for anything slower; Peak–end rule: people judge an experience by its peak and its end

**ORCA guide items covered:** Toast; Toast stack

---
