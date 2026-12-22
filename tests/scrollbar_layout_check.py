import html
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
CSS_DIR = ROOT / "orca/static/orca/css"
CSS_FILES = ("tokens.css", "orca.css", "components.css", "patterns.css")
CHROME = shutil.which("google-chrome") or shutil.which("chromium") or shutil.which("chromium-browser")
sys.path.insert(0, str(ROOT))

from orca.catalogue import registry


def build_html(density):
    styles = "\n".join((CSS_DIR / name).read_text() for name in CSS_FILES)
    examples = "\n".join(markup for _, markup in registry.get("scrollbar").examples)
    return f"""<!doctype html>
<html lang="en" data-density="{density}">
<head>
  <meta charset="utf-8">
  <style>{styles}</style>
  <style>#layout-fixture {{ width: min(calc(100% - var(--orca-space-16)), var(--orca-grid-max-width)); margin-inline: auto; }}</style>
</head>
<body>
  <main id="layout-fixture">{examples}</main>
  <pre id="layout-results" style="display: none"></pre>
  <script>
    const regions = [...document.querySelectorAll('.orca-scroll[role="region"]')].map(element => {{
      const descriptionId = element.getAttribute("aria-describedby");
      return {{
        label: element.getAttribute("aria-label"),
        role: element.getAttribute("role"),
        tabIndex: element.tabIndex,
        clientHeight: element.clientHeight,
        scrollHeight: element.scrollHeight,
        clientWidth: element.clientWidth,
        scrollWidth: element.scrollWidth,
        descriptionVisible: Boolean(descriptionId && document.getElementById(descriptionId)?.getClientRects().length),
      }};
    }});
    const results = {{
      density: document.documentElement.dataset.density,
      viewportWidth: innerWidth,
      documentWidth: document.documentElement.scrollWidth,
      regions,
    }};
    document.querySelector("#layout-results").textContent = JSON.stringify(results);
  </script>
</body>
</html>"""


def check_layout(results, viewport_width):
    assert results["viewportWidth"] == viewport_width, results
    assert results["documentWidth"] <= viewport_width, results
    regions = {region["label"]: region for region in results["regions"]}
    assert set(regions) == {"Recent activity", "Long configuration example", "Monthly report periods"}, results

    for region in regions.values():
        assert region["role"] == "region", region
        assert region["tabIndex"] == 0, region
        assert region["descriptionVisible"], region

    assert regions["Recent activity"]["scrollHeight"] > regions["Recent activity"]["clientHeight"], results
    code = regions["Long configuration example"]
    assert code["scrollHeight"] > code["clientHeight"], results
    assert code["scrollWidth"] > code["clientWidth"], results
    report = regions["Monthly report periods"]
    assert report["scrollWidth"] > report["clientWidth"], results


def main():
    if CHROME is None:
        raise SystemExit("Chrome or Chromium is required for this layout check")

    with tempfile.TemporaryDirectory(prefix="orca-scrollbar-layout-", dir=Path(__file__).parent) as temp_dir:
        for density in ("comfortable", "dense"):
            page = Path(temp_dir) / f"scrollbar-{density}.html"
            page.write_text(build_html(density))
            for viewport_width in (1200, 500):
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
                    page.as_uri(),
                ]
                completed = subprocess.run(command, capture_output=True, text=True, timeout=30)
                if completed.returncode:
                    raise SystemExit(completed.stderr)
                match = re.search(r'<pre id="layout-results"[^>]*>(.*?)</pre>', completed.stdout, re.DOTALL)
                if match is None:
                    raise SystemExit(f"Chrome did not return layout measurements: {completed.stdout}")
                results = json.loads(html.unescape(match.group(1)))
                check_layout(results, viewport_width)
                print(f"Scrollbar layout passed at {viewport_width}px ({density})")


if __name__ == "__main__":
    main()