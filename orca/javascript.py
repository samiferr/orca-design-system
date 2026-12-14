"""The reference of ``orca.js``: every data attribute it reads and the functions it exposes.

The JavaScript page of the documentation site is built from this module. A test checks that every ``data-orca-*``
attribute in ``static/orca/js/orca.js`` is named here, so the reference cannot fall behind the script.
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True)
class Hook:
    """One behaviour: the attribute that asks for it, where it goes, what it does and the extra attributes it reads."""

    attr: str
    on: str
    does: str
    extra: tuple[str, ...] = field(default_factory=tuple)


@dataclass(frozen=True)
class Group:
    key: str
    title: str
    intro: str
    hooks: tuple[Hook, ...]


GROUPS: tuple[Group, ...] = (
    Group("controls", "Controls", "Small behaviours on single inputs and buttons.", (
        Hook("data-orca-clear", "The clear button inside a search input", "Empties the input, fires an input event and returns focus to it."),
        Hook('data-orca-step="-1"', "The − and + buttons next to a number input", "Steps the value by the input's step, within its min and max. Use 1 or -1."),
        Hook("data-orca-otp", "The wrapper of the one-time-code digit boxes", "Moves to the next box on each digit, back on Backspace, and spreads a pasted code across the boxes."),
        Hook("data-orca-toggle", "A button with aria-pressed (pin, toggle button, tag)", "Flips aria-pressed. With labels, it also swaps the accessible name and the visible state text, and can announce the change.",
             ("data-orca-label-on", "data-orca-label-off", "data-orca-toggle-text", "data-orca-state-for", "data-orca-state-on", "data-orca-state-off", "data-orca-announce")),
        Hook('data-orca-copy="id"', "A Copy button", "Copies the text or value of the element with that id, says “Copied” for 1.5 s and sets data-copied so a check icon can show.",
             ("data-orca-copy-label",)),
        Hook("data-orca-countdown", "A <time> element with a datetime attribute", "Counts down to that time every second and adds orca-countdown--urgent in the last minute."),
        Hook("data-orca-autosubmit", "A select or input inside a form", "Submits the form when the value changes."),
        Hook('data-orca-file-list="id"', "A file input", "Lists the chosen files, with their sizes, in the list with that id and announces the count."),
        Hook('data-orca-reveal="id"', "A select", "Shows the element with that id only while the select's value equals data-orca-reveal-value, and hides it otherwise.",
             ("data-orca-reveal-value",)),
        Hook('data-orca-filter-list="id"', "A search input above a list or nav tree", "Hides the <li> items that do not contain the typed text, opens matching sections and writes the count to a status region.",
             ("data-orca-status",)),
    )),
    Group("popups", "Menus, selects and tabs", "Keyboard support for the components that open a list or switch a panel. Each trigger names its list with aria-controls.", (
        Hook("data-orca-menu", "A button with aria-controls pointing at a [role=menu]", "Opens and closes the menu, with arrow keys, Home, End, Escape and Tab, and returns focus to the button."),
        Hook("data-orca-listbox", "The button of a dropdown select", "Opens the [role=listbox] it controls. Choosing an option updates the button text and the hidden input, and fires change.",
             ("data-orca-listbox-wrap",)),
        Hook("data-orca-combobox", "An input with role=combobox", "Filters the options of the listbox it controls as you type, shows up to 10 with the match marked, and supports arrows, Enter and Escape.",
             ("data-orca-combobox-wrap", "data-orca-status")),
        Hook("data-orca-tabs", "The [role=tablist] container", "Switches panels on click and with arrow keys, Home and End. Arrow keys follow the reading direction, including right to left."),
    )),
    Group("dialogs", "Dialogs, confirmations and messages", "Opening native dialogs, asking before a destructive submit, and showing or dismissing messages.", (
        Hook('data-orca-dialog-open="id"', "Any button", "Opens the <dialog> with that id as a modal. Focus returns to the button when the dialog closes."),
        Hook("data-orca-dialog-close", "A button inside a dialog", "Closes the dialog, with the button's value as the return value."),
        Hook("data-orca-light-dismiss", "A <dialog> used as a drawer", "Closes the dialog when the backdrop is clicked."),
        Hook('data-orca-confirm="Question"', "A form, or one of its submit buttons", "Asks in a dialog before submitting. The danger button's label comes from data-orca-confirm-action, or from the submit button's own text.",
             ("data-orca-confirm-title", "data-orca-confirm-action")),
        Hook('data-orca-toast="Message"', "Any button", "Shows a toast with that text. data-orca-toast-tone sets positive (default), negative, caution or info.",
             ("data-orca-toast-tone",)),
        Hook("data-orca-dismiss", "The close button of an alert, toast or callout", "Removes the closest alert, toast or callout."),
        Hook("data-orca-disclose", "A button with aria-expanded and aria-controls", "Shows or hides the element it controls and moves focus to its first control when it opens."),
    )),
    Group("dates", "Dates, times and repeating rows", "Helpers for planning inputs and formsets.", (
        Hook('data-orca-set-date="+1"', "A shortcut button with aria-controls pointing at a date input", "Sets the date to today plus that many days and marks the pressed shortcut."),
        Hook("data-orca-range", "A fieldset holding two date or two time inputs", "Keeps the end on or after the start and writes the length (“3 days”, “1 h 30 min, ends the next day”) into data-orca-range-output.",
             ("data-orca-range-output",)),
        Hook("data-orca-detect-tz", "A button with aria-controls pointing at a timezone select", "Selects the browser's timezone and announces it."),
        Hook('data-orca-weekdays="mon,tue"', "A preset button with aria-controls pointing at the weekday fieldset", "Ticks exactly those weekdays and marks the pressed preset."),
        Hook('data-orca-add-row="template-id"', "An Add button with aria-controls pointing at the list of rows", "Clones the <template>, replaces __prefix__ with the row number, focuses the new row and updates the formset's TOTAL_FORMS field named by data-orca-total.",
             ("data-orca-row", "data-orca-total")),
        Hook("data-orca-remove-row", "A Remove button inside a data-orca-row", "Removes the row, or ticks its Django formset DELETE box and hides it, then announces the removal."),
    )),
    Group("layout", "Navigation, theme and layout", "Behaviours of the page frame.", (
        Hook("data-orca-theme-toggle", "An icon button in the top bar", "Cycles light and dark and remembers the choice in localStorage."),
        Hook("data-orca-theme-choice", "A radio group with the values auto, light and dark", "Applies and remembers the chosen theme, and ticks the saved one on load."),
        Hook("data-orca-sidebar-toggle", "A button with aria-controls pointing at the sidebar", "Collapses the sidebar to a rail or expands it, and remembers the state per sidebar."),
        Hook("data-orca-sidebar-open", "The menu button on phones", "Shows or hides the sidebar over the page and focuses the current page's link. Escape closes it."),
        Hook("data-orca-tree-toggle", "A button with aria-controls pointing at a nav tree", "Collapses every section of the tree, or expands them all when every one is closed."),
        Hook('data-orca-toc="id"', "The “On this page” <details>", "Lists the h2 headings of the element with that id, marks the section being read with aria-current, and opens only on wide screens."),
        Hook("data-orca-carousel", "The carousel wrapper", "Wires its previous, next and dot buttons, updates the “2 of 5” count and hides the slides that are not shown.",
             ("data-orca-prev", "data-orca-next", "data-orca-slide")),
    )),
    Group("patterns", "Media, editors and boards", "Behaviours of the larger patterns. Each pattern's example shows the full markup.", (
        Hook('data-orca-seek="90"', "A chapter button with aria-controls pointing at a <video>", "Jumps the video to that many seconds and plays it."),
        Hook("data-orca-gallery", "The image gallery wrapper", "Thumbnails with data-orca-gallery-src swap the stage image and its alt, and update the count.",
             ("data-orca-gallery-src", "data-orca-gallery-alt", "data-orca-gallery-stage", "data-orca-gallery-count")),
        Hook("data-orca-richtext", "The rich text editor wrapper", "Runs the toolbar commands named by data-orca-rt, shows their pressed state and copies the HTML into the hidden field.",
             ("data-orca-rt",)),
        Hook("data-orca-zone-editor", "The zone editor wrapper", "Adds a point on each click on the image. Undo, Clear and Close are buttons with data-orca-zone-action. The closed shape is saved as JSON in the hidden field.",
             ("data-orca-zone-action", "data-orca-zone-status")),
        Hook("data-orca-board", "The kanban board wrapper", "Lets draggable cards move between the lists marked data-orca-column, updates each column's data-orca-count and fires the orca:moved event.",
             ("data-orca-column", "data-orca-count")),
        Hook('data-orca-token="--orca-name"', "An input with aria-controls pointing at a preview element", "Sets that CSS custom property on the preview as you type. Used by the token panel."),
    )),
    Group("loading", "Charts and code", "These load a vendored library only on pages that need it. The template tags write the markup, so you rarely write these attributes yourself.", (
        Hook("data-orca-chart='{…}'", "A <canvas> written by {% orca_chart %}", "Loads Chart.js once, draws the chart in the --orca-chart-* colours and redraws it when the theme changes. data-orca-chartjs on <html> overrides where Chart.js is loaded from.",
             ("data-orca-chartjs",)),
        Hook('data-orca-highlight="python"', "A <code> element (code blocks are coloured without it)", "Loads highlight.js once and colours the code with the theme's --orca-code-* tokens. Leave the value empty to detect the language."),
        Hook('data-orca-icon="success"', "<template> elements written by {% orca_head %}", "The status icons that ORCA.toast() copies into new toasts. Do not write these yourself."),
    )),
)

# Functions on window.ORCA: (signature, what it does)
API: tuple[tuple[str, str], ...] = (
    ('ORCA.toast(text, {tone, action, timeout})',
     "Shows a toast. tone is info (default), positive, caution or negative. action is {label, onClick} and adds a link button such as Undo. "
     "Toasts close after 6 s, except negative ones, which stay until dismissed. timeout: 0 keeps any toast open. Returns the toast element."),
    ("ORCA.confirm(text, title, action, onYes)",
     "Opens the same confirmation dialog as data-orca-confirm and calls onYes when the person confirms. action is the label of the danger button."),
    ("ORCA.drawCharts()", "Draws every chart canvas on the page again. Call it after you insert a chart without a page load."),
)

API_HOOKS = {
    "ORCA.toast": ("data-orca-toast",),
    "ORCA.confirm": ("data-orca-confirm",),
    "ORCA.drawCharts": ("data-orca-chart",),
}

# Events orca.js dispatches: (event, fired on, detail)
EVENTS: tuple[tuple[str, str, str], ...] = (
    ("orca:moved", "The column a board card was dropped in", "{id, from, to}: the card's id and the data-orca-column values of the two columns."),
    ("change", "Hidden inputs of dropdown selects and comboboxes, stepped number inputs, dates set by shortcuts", "Fired so your own listeners and data-orca-autosubmit react as if the person had typed."),
)

EVENT_HOOKS = {
    "change": ("data-orca-listbox", "data-orca-combobox", "data-orca-step", "data-orca-set-date"),
}


def attributes() -> set[str]:
    """Every data-orca-* attribute name the reference documents."""
    names = set()
    for group in GROUPS:
        for hook in group.hooks:
            names.add(hook.attr.split("=")[0])
            names.update(hook.extra)
    return names
