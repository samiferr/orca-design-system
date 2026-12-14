import html
import json
import re
import shutil
import subprocess
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
CSS_DIR = ROOT / "orca/static/orca/css"
CSS_FILES = ("tokens.css", "orca.css", "components.css", "patterns.css")
JS_FILE = ROOT / "orca/static/orca/js/orca.js"
CHROME = shutil.which("google-chrome") or shutil.which("chromium") or shutil.which("chromium-browser")


def build_html():
    styles = "\n".join((CSS_DIR / name).read_text() for name in CSS_FILES)
    script = JS_FILE.read_text()
    return """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <style>__STYLES__</style>
  <style>
    body { min-height: 100vh; }
    #clip-panel { position: relative; width: 20rem; height: 5rem; margin: var(--orca-space-24); overflow: hidden; transform: translateZ(0); }
    #clip-wrap { width: 14rem; height: 3rem; padding: 0; overflow: auto; }
    #clip-wrap table { min-width: 24rem; }
    #clip-row { height: 8rem; }
    #clip-anchor { margin: var(--orca-space-4); }
    .position-fixture { position: fixed; }
    #end-anchor { inset-block-start: 12rem; inset-inline-end: 2rem; }
    #up-anchor { inset-block-start: 30rem; inset-inline-start: 5rem; }
    #scroll-frame { position: fixed; inset-block-start: 25rem; inset-inline-start: 2rem; width: 20rem; height: 5rem; overflow: auto; }
    #scroll-content { height: 20rem; }
    #scroll-anchor { margin-block-start: 8rem; }
    #stack-cover { position: fixed; z-index: var(--orca-layer-toast); display: none; pointer-events: auto; }
  </style>
</head>
<body>
  <section class="orca-panel" id="clip-panel">
    <div class="orca-table-wrap" id="clip-wrap">
      <table class="orca-table"><tbody><tr id="clip-row"><td>Row</td><td>
        <div class="orca-anchor" id="clip-anchor">
          <button class="orca-button" type="button" id="clip-trigger" aria-haspopup="menu" aria-expanded="false" aria-controls="clip-menu" data-orca-menu>Actions</button>
          <ul class="orca-popover" id="clip-menu" role="menu" hidden style="top: 100%; --fixture-preserved: yes">
            <li role="none"><button class="orca-menu__item" role="menuitem" type="button">First action</button></li>
            <li role="none"><button class="orca-menu__item" role="menuitem" type="button">Second action</button></li>
            <li role="none"><button class="orca-menu__item" role="menuitem" type="button">Third action</button></li>
          </ul>
        </div>
      </td></tr></tbody></table>
    </div>
  </section>
  <div class="orca-anchor position-fixture" id="end-anchor">
    <button class="orca-button" type="button" id="end-trigger" aria-haspopup="menu" aria-expanded="false" aria-controls="end-menu" data-orca-menu>Open end menu</button>
    <ul class="orca-popover orca-popover--end" id="end-menu" role="menu" hidden>
      <li role="none"><button class="orca-menu__item" role="menuitem" type="button">A longer option label</button></li>
      <li role="none"><button class="orca-menu__item" role="menuitem" type="button">Another option</button></li>
    </ul>
  </div>
  <div class="orca-anchor position-fixture" id="up-anchor">
    <button class="orca-button" type="button" id="up-trigger" aria-haspopup="menu" aria-expanded="false" aria-controls="up-menu" data-orca-menu>Open up menu</button>
    <ul class="orca-popover orca-popover--up" id="up-menu" role="menu" hidden>
      <li role="none"><button class="orca-menu__item" role="menuitem" type="button">First option</button></li>
      <li role="none"><button class="orca-menu__item" role="menuitem" type="button">Second option</button></li>
    </ul>
  </div>
  <div id="scroll-frame"><div id="scroll-content">
    <div class="orca-anchor" id="scroll-anchor">
      <button class="orca-button" type="button" id="scroll-trigger" aria-haspopup="menu" aria-expanded="false" aria-controls="scroll-menu" data-orca-menu>Scroll menu</button>
      <ul class="orca-popover" id="scroll-menu" role="menu" hidden>
        <li role="none"><button class="orca-menu__item" role="menuitem" type="button">First option</button></li>
        <li role="none"><button class="orca-menu__item" role="menuitem" type="button">Second option</button></li>
      </ul>
    </div>
  </div></div>
  <div class="orca-anchor" id="fallback-anchor">
    <button class="orca-button" type="button" id="fallback-trigger" aria-haspopup="menu" aria-expanded="false" aria-controls="fallback-menu" data-orca-menu>Fallback menu</button>
    <ul class="orca-popover" id="fallback-menu" role="menu" hidden>
      <li role="none"><button class="orca-menu__item" role="menuitem" type="button">Fallback action</button></li>
    </ul>
  </div>
  <div class="orca-anchor orca-anchor--block" data-orca-listbox-wrap>
    <button class="orca-picker-btn" type="button" id="picker-trigger" data-orca-listbox aria-haspopup="listbox" aria-expanded="false" aria-controls="picker-list"><span class="orca-picker-btn__value">Choose</span></button>
    <input type="hidden" id="picker-value" value="">
    <ul class="orca-popover" id="picker-list" role="listbox" hidden>
      <li class="orca-option" role="option" tabindex="-1" data-value="one">One</li>
      <li class="orca-option" role="option" tabindex="-1" data-value="two">Two</li>
    </ul>
  </div>
  <div class="orca-combobox" data-orca-combobox-wrap>
    <input class="orca-input" type="text" id="combo-input" data-orca-combobox aria-expanded="false" aria-controls="combo-list" autocomplete="off">
    <ul class="orca-popover" id="combo-list" role="listbox" hidden>
      <li class="orca-option" id="combo-one" role="option" data-value="be" data-label="Belgium">Belgium</li>
      <li class="orca-option" id="combo-two" role="option" data-value="de" data-label="Denmark">Denmark</li>
    </ul>
  </div>
  <details class="orca-multipicker" id="details-picker">
    <summary class="orca-picker-btn" id="details-trigger">Pick several</summary>
    <div class="orca-popover orca-multipicker__panel" id="details-panel">
      <label class="orca-check"><input type="checkbox" id="details-choice"><span class="orca-check__box"></span>One choice</label>
    </div>
  </details>
  <button class="orca-button" type="button" id="dialog-trigger" data-orca-dialog-open="test-dialog">Open dialog</button>
  <dialog class="orca-dialog" id="test-dialog"><p class="orca-p">Dialog content</p><button class="orca-button" type="button" data-orca-dialog-close>Close</button></dialog>
  <div id="stack-cover"></div>
  <pre id="layout-results" hidden></pre>
  <script>__ORCA_JS__</script>
  <script>
    (function () {
      "use strict";
      const direction = location.hash === "#rtl" ? "rtl" : "ltr";
      document.documentElement.dir = direction;
      const get = id => document.getElementById(id);
      const assert = (condition, message) => { if (!condition) throw new Error(message); };
      const closeWithEscape = (id) => get(id).dispatchEvent(new KeyboardEvent("keydown", { key: "Escape", bubbles: true }));
      const near = (a, b) => Math.abs(a - b) <= 1;
      try {
        const clip = get("clip-panel"), wrap = get("clip-wrap"), trigger = get("clip-trigger"), menu = get("clip-menu");
        trigger.click();
        const item = menu.querySelector('[role="menuitem"]');
        const itemRect = item.getBoundingClientRect();
        const panelRect = clip.getBoundingClientRect();
        const wrapRect = wrap.getBoundingClientRect();
        const clipPointY = Math.max(wrapRect.bottom + 1, itemRect.top + 1);
        const panelPointY = Math.max(panelRect.bottom + 1, itemRect.top + 1);
        const itemAt = (x, y) => {
          const hit = document.elementFromPoint(x, y);
          return hit && hit.closest('[role="menuitem"]') === item;
        };
        assert(menu.matches(":popover-open"), "Menu did not enter the browser top layer");
        assert(getComputedStyle(menu).position === "fixed", "Promoted menu is not positioned against the viewport");
        assert(clipPointY < itemRect.bottom && itemAt(itemRect.left + 8, clipPointY), "Menu was clipped by the table wrapper");
        assert(panelPointY < itemRect.bottom && itemAt(itemRect.left + 8, panelPointY), "Menu was clipped by its panel or stacking context");

        const cover = get("stack-cover");
        cover.style.left = (itemRect.left + 8) + "px";
        cover.style.top = panelPointY + "px";
        cover.style.width = "1rem";
        cover.style.height = "1rem";
        cover.style.display = "block";
        assert(itemAt(itemRect.left + 8, panelPointY), "Menu was covered by a higher CSS stacking layer");
        cover.style.display = "none";
        closeWithEscape("clip-trigger");
        assert(menu.hidden && !menu.matches(":popover-open"), "Escape did not close the menu");
        assert(document.activeElement === trigger && trigger.getAttribute("aria-expanded") === "false", "Escape did not restore menu focus and state");
        assert(!menu.hasAttribute("popover") && menu.style.getPropertyValue("top") === "100%" && menu.style.getPropertyValue("--fixture-preserved") === "yes", "Closing the menu did not restore authored attributes and inline styles");

        const endTrigger = get("end-trigger"), endMenu = get("end-menu");
        endTrigger.click();
        const endTriggerRect = endTrigger.getBoundingClientRect(), endRect = endMenu.getBoundingClientRect();
        assert(direction === "rtl" ? near(endRect.left, endTriggerRect.left) : near(endRect.right, endTriggerRect.right), "End alignment did not follow inline direction");
        endTrigger.click();

        const upTrigger = get("up-trigger"), upMenu = get("up-menu");
        upTrigger.click();
        const upTriggerRect = upTrigger.getBoundingClientRect(), upRect = upMenu.getBoundingClientRect();
        assert(upRect.bottom <= upTriggerRect.top && near(upRect.bottom, upTriggerRect.top - 2), "Up placement did not stay above its trigger");
        upTrigger.click();

        const scrollFrame = get("scroll-frame"), scrollTrigger = get("scroll-trigger"), scrollMenu = get("scroll-menu");
        scrollTrigger.click();
        const initialTop = scrollMenu.getBoundingClientRect().top;
        scrollFrame.scrollTop = 24;
        scrollFrame.dispatchEvent(new Event("scroll"));
        const scrolledTop = scrollMenu.getBoundingClientRect().top;
        assert(near(initialTop - scrolledTop, 24), "Menu did not follow its anchor while its container scrolled");
        scrollTrigger.click();

        const pickerTrigger = get("picker-trigger"), pickerList = get("picker-list");
        pickerTrigger.click();
        assert(pickerList.matches(":popover-open"), "Dropdown picker did not promote its listbox");
        pickerList.querySelector('[data-value="two"]').click();
        assert(get("picker-value").value === "two" && pickerList.hidden && !pickerList.matches(":popover-open"), "Picker selection did not persist or close its listbox");

        const comboInput = get("combo-input"), comboList = get("combo-list");
        comboInput.value = "Be";
        comboInput.dispatchEvent(new Event("input", { bubbles: true }));
        assert(comboList.matches(":popover-open"), "Combobox suggestions did not enter the top layer");
        get("combo-one").click();
        assert(comboInput.value === "Belgium" && comboList.hidden && !comboList.matches(":popover-open"), "Combobox selection did not persist or close its listbox");

        const details = get("details-picker"), detailsPanel = get("details-panel");
        details.open = true;
        details.dispatchEvent(new Event("toggle"));
        assert(detailsPanel.matches(":popover-open"), "Details picker did not promote its panel");
        get("details-choice").click();
        assert(get("details-choice").checked, "Details picker controls stopped working in the top layer");
        details.open = false;
        details.dispatchEvent(new Event("toggle"));
        assert(!detailsPanel.matches(":popover-open"), "Closing details did not close its top-layer panel");

        const fallbackTrigger = get("fallback-trigger"), fallbackMenu = get("fallback-menu");
        fallbackMenu.showPopover = undefined;
        fallbackMenu.hidePopover = undefined;
        fallbackTrigger.click();
        assert(!fallbackMenu.hidden && !fallbackMenu.hasAttribute("popover") && getComputedStyle(fallbackMenu).position === "absolute", "Legacy fallback changed the original in-container behavior");
        closeWithEscape("fallback-trigger");
        assert(fallbackMenu.hidden && fallbackTrigger.getAttribute("aria-expanded") === "false", "Legacy fallback did not close correctly");

        trigger.click();
        get("dialog-trigger").click();
        assert(get("test-dialog").open && menu.hidden && !menu.matches(":popover-open"), "An open menu covered or remained above a modal dialog");
        get("test-dialog").close();

        get("layout-results").textContent = JSON.stringify({ ok: true, direction: direction, viewportWidth: innerWidth });
      } catch (error) {
        get("layout-results").textContent = JSON.stringify({ error: error.message, direction: direction, viewportWidth: innerWidth });
      }
    }());
  </script>
</body>
</html>""".replace("__STYLES__", styles).replace("__ORCA_JS__", script)


def main():
    if CHROME is None:
        raise SystemExit("Chrome or Chromium is required for this layout check")

    with tempfile.TemporaryDirectory(prefix="orca-popover-layout-", dir=Path(__file__).parent) as temp_dir:
        page = Path(temp_dir) / "popover-layout.html"
        page.write_text(build_html())
        for viewport_width in (1200, 500):
            for direction in ("ltr", "rtl"):
                command = [
                    CHROME,
                    "--headless=new",
                    "--no-sandbox",
                    "--disable-gpu",
                    "--disable-dev-shm-usage",
                    "--hide-scrollbars",
                    f"--window-size={viewport_width},900",
                    "--force-device-scale-factor=1",
                    "--dump-dom",
                    f"{page.as_uri()}#{direction}",
                ]
                completed = subprocess.run(command, capture_output=True, text=True, timeout=30)
                if completed.returncode:
                    raise SystemExit(completed.stderr)
                match = re.search(r'<pre id="layout-results"[^>]*>(.*?)</pre>', completed.stdout, re.DOTALL)
                if match is None:
                    raise SystemExit(f"Chrome did not return layout results: {completed.stdout}")
                results = json.loads(html.unescape(match.group(1)))
                if "error" in results:
                    raise AssertionError(f"Popover layout failed at {viewport_width}px ({direction}): {results['error']}")
                if not results["ok"] or results["viewportWidth"] != viewport_width:
                    raise AssertionError(f"Unexpected popover layout result: {results}")
                print(f"Popover layout passed at {viewport_width}px ({direction})")


if __name__ == "__main__":
    main()