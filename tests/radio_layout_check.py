import html
import json
import re
import shutil
import subprocess
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
CSS_DIR = ROOT / "orca/static/orca/css"
CSS_FILES = ("tokens.css", "orca.css", "components.css", "patterns.css", "templates.css")
CHROME = shutil.which("google-chrome") or shutil.which("chromium") or shutil.which("chromium-browser")


def build_html(font_size, direction, density):
    styles = "\n".join((CSS_DIR / name).read_text() for name in CSS_FILES)
    return f"""<!doctype html>
<html lang="en" dir="{direction}" data-density="{density}" style="font-size: {font_size}px">
<head>
  <meta charset="utf-8">
  <style>{styles}</style>
</head>
<body>
  <div class="orca-live-example">
    <div class="orca-tabs__panel" role="tabpanel" id="radio-preview">
      <fieldset class="orca-stack" id="radio-fixture">
        <legend class="orca-label">Plan</legend>
        <label class="orca-radio" id="first-label"><input type="radio" name="plan" value="first" id="first-input" checked><span class="orca-radio__dot" id="first-dot"></span>First plan</label>
        <label class="orca-radio" id="second-label"><input type="radio" name="plan" value="second" id="second-input"><span class="orca-radio__dot" id="second-dot"></span>Second plan</label>
        <label class="orca-radio" id="disabled-label"><input type="radio" name="plan" value="disabled" id="disabled-input" disabled><span class="orca-radio__dot" id="disabled-dot"></span>Unavailable plan</label>
      </fieldset>
    </div>
  </div>
  <pre id="layout-results" hidden></pre>
  <script>
    function measure(id) {{
      const dot = document.getElementById(`${{id}}-dot`);
      const input = document.getElementById(`${{id}}-input`);
      const label = document.getElementById(`${{id}}-label`);
      const dotRect = dot.getBoundingClientRect();
      const dotStyle = getComputedStyle(dot);
      const markStyle = getComputedStyle(dot, "::after");
      const inputStyle = getComputedStyle(input);
      const borderLeft = parseFloat(dotStyle.borderLeftWidth);
      const borderRight = parseFloat(dotStyle.borderRightWidth);
      const borderTop = parseFloat(dotStyle.borderTopWidth);
      const borderBottom = parseFloat(dotStyle.borderBottomWidth);
      const markBaseLeft = dotRect.left + borderLeft + parseFloat(markStyle.left) + parseFloat(markStyle.marginLeft);
      const markBaseTop = dotRect.top + borderTop + parseFloat(markStyle.top) + parseFloat(markStyle.marginTop);
      const markWidth = parseFloat(markStyle.width);
      const markHeight = parseFloat(markStyle.height);
      const matrix = markStyle.transform === "none" ? new DOMMatrix() : new DOMMatrix(markStyle.transform);
      const [originX, originY] = markStyle.transformOrigin.split(" ").map(parseFloat);
      function transformPoint(x, y) {{
        return [
          originX + matrix.a * (x - originX) + matrix.c * (y - originY) + matrix.e,
          originY + matrix.b * (x - originX) + matrix.d * (y - originY) + matrix.f,
        ];
      }}
      const corners = [[0, 0], [markWidth, 0], [markWidth, markHeight], [0, markHeight]].map(([x, y]) => transformPoint(x, y));
      const markCenter = transformPoint(markWidth / 2, markHeight / 2);
      const markLeft = markBaseLeft + Math.min(...corners.map(([x]) => x));
      const markTop = markBaseTop + Math.min(...corners.map(([, y]) => y));
      const markRight = markBaseLeft + Math.max(...corners.map(([x]) => x));
      const markBottom = markBaseTop + Math.max(...corners.map(([, y]) => y));
      return {{
        checked: input.checked,
        disabled: input.disabled,
        tabIndex: input.tabIndex,
        boxCenterX: (dotRect.left + dotRect.right) / 2,
        boxCenterY: (dotRect.top + dotRect.bottom) / 2,
        markCenterX: markBaseLeft + markCenter[0],
        markCenterY: markBaseTop + markCenter[1],
        markLeft,
        markTop,
        markRight,
        markBottom,
        markWidth,
        markHeight,
        markOpacity: parseFloat(markStyle.opacity),
        markBorderRadius: markStyle.borderRadius,
        innerLeft: dotRect.left + borderLeft,
        innerTop: dotRect.top + borderTop,
        innerRight: dotRect.right - borderRight,
        innerBottom: dotRect.bottom - borderBottom,
        labelOpacity: parseFloat(getComputedStyle(label).opacity),
        labelCursor: getComputedStyle(label).cursor,
        outlineStyle: dotStyle.outlineStyle,
        outlineWidth: parseFloat(dotStyle.outlineWidth),
        outlineColor: dotStyle.outlineColor,
        inputFocused: input.matches(":focus-visible"),
        inputPosition: inputStyle.position,
      }};
    }}
    const firstInput = document.getElementById("first-input");
    const secondInput = document.getElementById("second-input");
    firstInput.focus({{ focusVisible: true }});
    const focus = measure("first");
    const initial = {{ first: measure("first"), second: measure("second"), disabled: measure("disabled") }};
    secondInput.click();
    const selected = {{ first: measure("first"), second: measure("second"), disabled: measure("disabled") }};
    document.getElementById("layout-results").textContent = JSON.stringify({{
      direction: document.documentElement.dir,
      density: document.documentElement.dataset.density,
      fontSize: parseFloat(getComputedStyle(document.documentElement).fontSize),
      focus,
      initial,
      selected,
    }});
  </script>
</body>
</html>"""


def check_mark(mark, state, font_size, direction, density):
    context = f"{state}, {font_size}px root, {direction}, {density}: {mark}"
    assert abs(mark["markWidth"] - mark["markHeight"]) <= 0.01, context
    assert abs(mark["markCenterX"] - mark["boxCenterX"]) <= 0.25, context
    assert abs(mark["markCenterY"] - mark["boxCenterY"]) <= 0.25, context
    assert mark["markLeft"] >= mark["innerLeft"] - 0.25, context
    assert mark["markTop"] >= mark["innerTop"] - 0.25, context
    assert mark["markRight"] <= mark["innerRight"] + 0.25, context
    assert mark["markBottom"] <= mark["innerBottom"] + 0.25, context
    inner_diameter = min(mark["innerRight"] - mark["innerLeft"], mark["innerBottom"] - mark["innerTop"])
    assert mark["markWidth"] < inner_diameter, context
    assert mark["markBorderRadius"] != "0px", context


def check_states(results, font_size, direction, density):
    context = f"{font_size}px root, {direction}, {density}: {results}"
    assert results["fontSize"] == font_size, context
    assert results["direction"] == direction, context
    assert results["density"] == density, context

    initial = results["initial"]
    selected = results["selected"]
    assert initial["first"]["checked"] and not initial["second"]["checked"], context
    assert not selected["first"]["checked"] and selected["second"]["checked"], context
    assert not selected["disabled"]["checked"] and selected["disabled"]["disabled"], context
    assert initial["first"]["markOpacity"] == 1, context
    assert initial["second"]["markOpacity"] == 0, context
    assert selected["first"]["markOpacity"] == 0, context
    assert selected["second"]["markOpacity"] == 1, context
    assert selected["disabled"]["labelOpacity"] < 1, context
    assert selected["disabled"]["labelCursor"] == "not-allowed", context
    assert results["focus"]["inputFocused"], context
    assert results["focus"]["outlineStyle"] != "none", context
    assert results["focus"]["outlineWidth"] > 0, context
    assert results["focus"]["tabIndex"] == 0, context
    assert results["focus"]["inputPosition"] == "absolute", context

    for state, mark in (("initial checked", initial["first"]), ("initial unchecked", initial["second"]), ("selected", selected["second"])):
        check_mark(mark, state, font_size, direction, density)
        assert abs(mark["markWidth"] - font_size / 2) <= 0.01, context


def main():
    if CHROME is None:
        raise SystemExit("Chrome or Chromium is required for this layout check")

    with tempfile.TemporaryDirectory(prefix="orca-radio-layout-", dir=Path(__file__).parent) as temp_dir:
        page = Path(temp_dir) / "radio-layout.html"
        for font_size in (16, 20):
            for direction in ("ltr", "rtl"):
                for density in ("comfortable", "dense"):
                    page.write_text(build_html(font_size, direction, density))
                    command = [
                        CHROME,
                        "--headless=new",
                        "--no-sandbox",
                        "--disable-gpu",
                        "--disable-dev-shm-usage",
                        "--hide-scrollbars",
                        "--window-size=1200,900",
                        "--force-device-scale-factor=1",
                        "--dump-dom",
                        page.as_uri(),
                    ]
                    completed = subprocess.run(command, capture_output=True, text=True, timeout=30)
                    if completed.returncode:
                        raise SystemExit(completed.stderr)
                    match = re.search(r'<pre id="layout-results"[^>]*>(.*?)</pre>', completed.stdout, re.DOTALL)
                    if match is None:
                        raise SystemExit(f"Chrome did not return layout measurements: {completed.stdout}")
                    results = json.loads(html.unescape(match.group(1)))
                    check_states(results, font_size, direction, density)
                    print(f"Radio layout passed at {font_size}px root ({direction}, {density})")


if __name__ == "__main__":
    main()