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


def build_html(font_size, direction):
    styles = "\n".join((CSS_DIR / name).read_text() for name in CSS_FILES)
    return f"""<!doctype html>
<html lang="en" dir="{direction}" style="font-size: {font_size}px">
<head>
  <meta charset="utf-8">
  <style>{styles}</style>
</head>
<body>
  <label class="orca-check"><input type="checkbox" checked><span class="orca-check__box" id="checked-box"></span>Checked</label>
  <label class="orca-check"><input type="checkbox" id="indeterminate-input"><span class="orca-check__box" id="indeterminate-box"></span>Partially checked</label>
  <pre id="layout-results" hidden></pre>
  <script>
    document.getElementById("indeterminate-input").indeterminate = true;
    function measure(id) {{
      const box = document.getElementById(id);
      const boxRect = box.getBoundingClientRect();
      const boxStyle = getComputedStyle(box);
      const markStyle = getComputedStyle(box, "::after");
      const matrix = markStyle.transform === "none" ? new DOMMatrix() : new DOMMatrix(markStyle.transform);
      const [originX, originY] = markStyle.transformOrigin.split(" ").map(parseFloat);
      const markWidth = parseFloat(markStyle.width);
      const markHeight = parseFloat(markStyle.height);
      const markBaseLeft = boxRect.left + parseFloat(boxStyle.borderLeftWidth) + parseFloat(markStyle.left) + parseFloat(markStyle.marginLeft);
      const markBaseTop = boxRect.top + parseFloat(boxStyle.borderTopWidth) + parseFloat(markStyle.top) + parseFloat(markStyle.marginTop);
      function transformPoint(x, y) {{
        return [
          originX + matrix.a * (x - originX) + matrix.c * (y - originY) + matrix.e,
          originY + matrix.b * (x - originX) + matrix.d * (y - originY) + matrix.f,
        ];
      }}
      const corners = [[0, 0], [markWidth, 0], [markWidth, markHeight], [0, markHeight]].map(([x, y]) => [
        ...transformPoint(x, y),
      ]);
      const borderLeft = parseFloat(markStyle.borderLeftWidth);
      const borderBottom = parseFloat(markStyle.borderBottomWidth);
      const leftArea = borderLeft * markHeight;
      const bottomArea = borderBottom * markWidth;
      const overlapArea = borderLeft * borderBottom;
      const strokeArea = leftArea + bottomArea - overlapArea;
      const strokeCenterX = (leftArea * borderLeft / 2 + bottomArea * markWidth / 2 - overlapArea * borderLeft / 2) / strokeArea;
      const strokeCenterY = (leftArea * markHeight / 2 + bottomArea * (markHeight - borderBottom / 2) - overlapArea * (markHeight - borderBottom / 2)) / strokeArea;
      const [inkCenterX, inkCenterY] = transformPoint(strokeCenterX, strokeCenterY);
      const left = boxRect.left + parseFloat(boxStyle.borderLeftWidth);
      const top = boxRect.top + parseFloat(boxStyle.borderTopWidth);
      const right = boxRect.right - parseFloat(boxStyle.borderRightWidth);
      const bottom = boxRect.bottom - parseFloat(boxStyle.borderBottomWidth);
      const markLeft = markBaseLeft + Math.min(...corners.map(([x]) => x));
      const markTop = markBaseTop + Math.min(...corners.map(([, y]) => y));
      const markRight = markBaseLeft + Math.max(...corners.map(([x]) => x));
      const markBottom = markBaseTop + Math.max(...corners.map(([, y]) => y));
      return {{
        boxCenterX: (boxRect.left + boxRect.right) / 2,
        boxCenterY: (boxRect.top + boxRect.bottom) / 2,
        inkCenterX: markBaseLeft + inkCenterX,
        inkCenterY: markBaseTop + inkCenterY,
        markLeft,
        markTop,
        markRight,
        markBottom,
        borderLeftWidth: parseFloat(markStyle.borderLeftWidth),
        borderBottomWidth: parseFloat(markStyle.borderBottomWidth),
        innerLeft: left,
        innerTop: top,
        innerRight: right,
        innerBottom: bottom,
      }};
    }}
    document.getElementById("layout-results").textContent = JSON.stringify({{
      direction: document.documentElement.dir,
      fontSize: parseFloat(getComputedStyle(document.documentElement).fontSize),
      checked: measure("checked-box"),
      indeterminate: measure("indeterminate-box"),
    }});
  </script>
</body>
</html>"""


def check_mark(mark, state, font_size, direction):
    context = f"{state}, {font_size}px root, {direction}: {mark}"
    if state == "checked":
        assert mark["borderLeftWidth"] == 2, context
        assert mark["borderBottomWidth"] == 2, context
    else:
        assert mark["borderLeftWidth"] == 0, context
        assert mark["borderBottomWidth"] == 1, context
    assert abs(mark["inkCenterX"] - mark["boxCenterX"]) <= 0.35, context
    assert abs(mark["inkCenterY"] - mark["boxCenterY"]) <= 0.35, context
    assert mark["markLeft"] >= mark["innerLeft"] - 0.25, context
    assert mark["markTop"] >= mark["innerTop"] - 0.25, context
    assert mark["markRight"] <= mark["innerRight"] + 0.25, context
    assert mark["markBottom"] <= mark["innerBottom"] + 0.25, context


def main():
    if CHROME is None:
        raise SystemExit("Chrome or Chromium is required for this layout check")

    with tempfile.TemporaryDirectory(prefix="orca-checkbox-layout-", dir=Path(__file__).parent) as temp_dir:
        page = Path(temp_dir) / "checkbox-layout.html"
        for font_size in (16, 20):
            for direction in ("ltr", "rtl"):
                page.write_text(build_html(font_size, direction))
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
                assert results["fontSize"] == font_size, results
                assert results["direction"] == direction, results
                check_mark(results["checked"], "checked", font_size, direction)
                check_mark(results["indeterminate"], "indeterminate", font_size, direction)
                print(f"Checkbox layout passed at {font_size}px root ({direction})")


if __name__ == "__main__":
    main()