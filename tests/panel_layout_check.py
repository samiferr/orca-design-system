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
CHROME = shutil.which("google-chrome") or shutil.which("chromium") or shutil.which("chromium-browser")
LONG_HEADING = "panel-heading-" + "x" * 256


def build_html():
    styles = "\n".join((CSS_DIR / name).read_text() for name in CSS_FILES)
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <style>{styles}</style>
  <style>
    #layout-fixture {{ width: min(calc(100% - 32px), 30rem); margin: var(--orca-space-16) auto; }}
    #wide-table {{ min-width: 40rem; }}
  </style>
</head>
<body>
  <main id="layout-fixture">
    <section class="orca-panel" id="panel">
      <header class="orca-panel-header" id="header">
        <div class="orca-panel-header__text"><h2 class="orca-panel-title" id="heading-title">{LONG_HEADING}</h2></div>
      </header>
      <div class="orca-panel__body" id="body"><p class="orca-p" id="body-text">Regular panel body content</p></div>
      <div class="orca-panel__body orca-panel__body--flush" id="flush-body"><p id="flush-text">Flush panel body content</p></div>
      <div class="orca-panel__body orca-panel__body--flush" id="table-body">
        <div class="orca-table-wrap" id="table-wrap">
          <table class="orca-table" id="wide-table"><thead><tr><th>First</th><th>Second</th></tr></thead><tbody><tr><td>One</td><td>Two</td></tr></tbody></table>
        </div>
      </div>
      <div class="orca-tabs" id="tabs">
        <div class="orca-tabs__list"><button class="orca-tab" type="button" aria-selected="true">Details</button></div>
        <div class="orca-tabs__panel" id="tab-content">Tabbed panel content</div>
      </div>
      <footer class="orca-panel__foot" id="footer"><button class="orca-button" type="button" id="footer-action">Continue</button></footer>
    </section>
    <div class="orca-table-wrap" id="fitting-table-wrap">
      <table class="orca-table" id="fitting-table"><thead><tr><th>First</th><th>Second</th></tr></thead><tbody><tr><td>One</td><td>Two</td></tr></tbody></table>
    </div>
    <section class="orca-panel" id="bare-panel">
      <div class="orca-panel__body" id="bare-body">Panel without a header</div>
    </section>
    <section class="orca-panel" id="outer-panel">
      <div class="orca-panel__body">
        <section class="orca-panel" id="nested-panel"><div id="nested-content">Nested panel content</div></section>
      </div>
    </section>
    <div class="orca-panel-header" id="standalone-header">Standalone header</div>
  </main>
  <pre id="layout-results" style="display: none"></pre>
  <script>
    const direction = location.hash === "#rtl" ? "rtl" : "ltr";
    document.querySelector("#layout-fixture").dir = direction;
    function measure(id) {{
      const element = document.getElementById(id);
      const rect = element.getBoundingClientRect();
      const style = getComputedStyle(element);
      return {{
        left: rect.left,
        right: rect.right,
        width: rect.width,
        clientWidth: element.clientWidth,
        scrollWidth: element.scrollWidth,
        paddingLeft: parseFloat(style.paddingLeft),
        paddingRight: parseFloat(style.paddingRight),
        paddingTop: parseFloat(style.paddingTop),
        paddingBottom: parseFloat(style.paddingBottom),
        marginLeft: parseFloat(style.marginLeft),
        marginRight: parseFloat(style.marginRight),
      }};
    }}
    const ids = ["panel", "header", "heading-title", "body", "body-text", "flush-body", "flush-text", "table-body", "table-wrap", "wide-table", "fitting-table-wrap", "fitting-table", "tabs", "tab-content", "footer", "footer-action", "bare-panel", "bare-body", "nested-panel", "nested-content", "standalone-header"];
    const results = {{ direction, viewportWidth: innerWidth, documentWidth: document.documentElement.scrollWidth, elements: Object.fromEntries(ids.map(id => [id, measure(id)])) }};
    document.querySelector("#layout-results").textContent = JSON.stringify(results);
  </script>
</body>
</html>"""


def assert_within_content_box(elements, child_id, container_id):
    child = elements[child_id]
    container = elements[container_id]
    left = container["left"] + container["paddingLeft"]
    right = container["right"] - container["paddingRight"]
    if child["left"] < left - 0.5 or child["right"] > right + 0.5:
        raise AssertionError(f"{child_id} escapes {container_id} content box: {child} vs {container}")


def check_layout(results, viewport_width):
    elements = results["elements"]
    panel = elements["panel"]
    expected_padding = 8 if viewport_width <= 619 else 10
    assert results["viewportWidth"] == viewport_width, results
    assert results["documentWidth"] <= viewport_width, results
    assert panel["paddingLeft"] == 0, panel
    assert panel["paddingRight"] == 0, panel

    assert abs(elements["header"]["left"] - panel["left"]) <= 0.5, elements
    assert abs(elements["header"]["right"] - panel["right"]) <= 0.5, elements
    assert elements["header"]["paddingLeft"] == expected_padding, elements["header"]
    assert elements["header"]["paddingRight"] == expected_padding, elements["header"]
    assert_within_content_box(elements, "heading-title", "header")
    assert elements["heading-title"]["scrollWidth"] <= elements["heading-title"]["clientWidth"] + 1, elements["heading-title"]
    assert elements["body"]["paddingLeft"] == 16, elements["body"]
    assert elements["body"]["paddingRight"] == 16, elements["body"]
    assert elements["flush-body"]["paddingLeft"] == 0, elements["flush-body"]
    assert elements["flush-body"]["paddingRight"] == 0, elements["flush-body"]
    assert elements["tabs"]["paddingLeft"] == 16, elements["tabs"]
    assert elements["tabs"]["paddingRight"] == 16, elements["tabs"]
    assert elements["footer"]["paddingLeft"] == 16, elements["footer"]
    assert elements["footer"]["paddingRight"] == 16, elements["footer"]
    assert_within_content_box(elements, "table-wrap", "panel")
    for side in ("paddingLeft", "paddingRight", "paddingTop", "paddingBottom"):
        assert elements["table-wrap"][side] == 10, elements["table-wrap"]
        assert elements["fitting-table-wrap"][side] == 10, elements["fitting-table-wrap"]
    table_content_left = elements["table-wrap"]["left"] + elements["table-wrap"]["paddingLeft"]
    table_content_right = elements["table-wrap"]["right"] - elements["table-wrap"]["paddingRight"]
    if results["direction"] == "rtl":
        assert abs(elements["wide-table"]["right"] - table_content_right) <= 0.5, elements["wide-table"]
    else:
        assert abs(elements["wide-table"]["left"] - table_content_left) <= 0.5, elements["wide-table"]
    assert elements["wide-table"]["width"] > table_content_right - table_content_left, elements["wide-table"]
    assert elements["table-wrap"]["scrollWidth"] > elements["table-wrap"]["clientWidth"], elements["table-wrap"]
    assert_within_content_box(elements, "fitting-table", "fitting-table-wrap")
    assert elements["fitting-table"]["scrollWidth"] <= elements["fitting-table"]["clientWidth"] + 1, elements["fitting-table"]
    assert_within_content_box(elements, "footer-action", "footer")
    assert elements["standalone-header"]["marginLeft"] == 0, elements["standalone-header"]
    assert elements["standalone-header"]["marginRight"] == 0, elements["standalone-header"]


def main():
    if CHROME is None:
        raise SystemExit("Chrome or Chromium is required for this layout check")

    with tempfile.TemporaryDirectory(prefix="orca-panel-layout-", dir=Path(__file__).parent) as temp_dir:
        page = Path(temp_dir) / "panel-layout.html"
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
                    raise SystemExit(f"Chrome did not return layout measurements: {completed.stdout}")
                results = json.loads(html.unescape(match.group(1)))
                check_layout(results, viewport_width)
                print(f"Panel layout passed at {viewport_width}px ({direction})")


if __name__ == "__main__":
    main()