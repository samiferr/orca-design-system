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
    <div class="orca-tabs__panel" role="tabpanel" id="status-dot-preview">
      <div class="orca-vstack orca-vstack--tight">
        <span class="orca-status"><span class="orca-dot orca-dot--positive" id="positive-dot"></span>Online</span>
        <span class="orca-status"><span class="orca-dot orca-dot--negative orca-dot--pulse" id="pulse-dot"></span>Recording</span>
        <span class="orca-status"><span class="orca-dot" id="neutral-dot"></span>Disabled</span>
        <span class="orca-status"><span class="orca-dot orca-dot--sm" id="small-dot"></span>Small</span>
      </div>
    </div>
  </div>
  <pre id="layout-results" hidden></pre>
  <script>
    function measure(id) {{
      const dot = document.getElementById(id);
      const rect = dot.getBoundingClientRect();
      const style = getComputedStyle(dot);
      const status = dot.parentElement;
      const statusRect = status.getBoundingClientRect();
      return {{
        width: rect.width,
        height: rect.height,
        centerX: (rect.left + rect.right) / 2,
        centerY: (rect.top + rect.bottom) / 2,
        statusCenterY: (statusRect.top + statusRect.bottom) / 2,
        borderRadius: style.borderRadius,
        backgroundColor: style.backgroundColor,
        boxSizing: style.boxSizing,
      }};
    }}
    document.getElementById("layout-results").textContent = JSON.stringify({{
      direction: document.documentElement.dir,
      density: document.documentElement.dataset.density,
      fontSize: parseFloat(getComputedStyle(document.documentElement).fontSize),
      dots: {{
        positive: measure("positive-dot"),
        pulse: measure("pulse-dot"),
        neutral: measure("neutral-dot"),
        small: measure("small-dot"),
      }},
    }});
  </script>
</body>
</html>"""


def check_radius(dot, context):
    radius = dot["borderRadius"]
    if radius.endswith("%"):
        assert abs(float(radius[:-1]) - 50) <= 0.01, context
    else:
        assert abs(float(radius.replace("px", "")) - dot["width"] / 2) <= 0.01, context


def check_dots(results, font_size, direction, density):
    context = f"{font_size}px root, {direction}, {density}: {results}"
    assert results["fontSize"] == font_size, context
    assert results["direction"] == direction, context
    assert results["density"] == density, context

    dots = results["dots"]
    for name, dot in dots.items():
        assert dot["width"] > 0, context
        assert abs(dot["width"] - dot["height"]) <= 0.01, f"{name} is not square: {context}"
        check_radius(dot, f"{name}: {context}")
        assert dot["boxSizing"] == "border-box", context
        assert abs(dot["centerY"] - dot["statusCenterY"]) <= 0.5, f"{name} is not centred: {context}"

    default_size = font_size * 0.75
    small_size = font_size * 0.5
    for name in ("positive", "pulse", "neutral"):
        assert abs(dots[name]["width"] - default_size) <= 0.01, context
    assert abs(dots["small"]["width"] - small_size) <= 0.01, context


def main():
    if CHROME is None:
        raise SystemExit("Chrome or Chromium is required for this layout check")

    with tempfile.TemporaryDirectory(prefix="orca-status-dot-layout-", dir=Path(__file__).parent) as temp_dir:
        page = Path(temp_dir) / "status-dot-layout.html"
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
                    check_dots(results, font_size, direction, density)
                    print(f"Status dot layout passed at {font_size}px root ({direction}, {density})")


if __name__ == "__main__":
    main()
