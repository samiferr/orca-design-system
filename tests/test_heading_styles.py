import json
import re
from pathlib import Path

from django.test import SimpleTestCase

ROOT = Path(__file__).resolve().parent.parent
CSS = (ROOT / "orca/static/orca/css/orca.css").read_text()
TOKENS = (ROOT / "orca/static/orca/css/tokens.css").read_text()
CATALOGUE = json.loads((ROOT / "docs/catalogue.json").read_text(encoding="utf-8"))
TEXT_GUIDE = (ROOT / "docs/primitives/text.md").read_text(encoding="utf-8")


def declarations(selector):
    match = re.search(rf"(?m)^{re.escape(selector)}\s*\{{([^{{}}]*)\}}", CSS)
    if match is None:
        return None
    return {
        name.strip(): value.strip()
        for declaration in match.group(1).split(";")
        if declaration.strip()
        for name, value in (declaration.split(":", 1),)
    }


class HeadingStyleTests(SimpleTestCase):
    def test_heading_levels_use_fluid_or_body_sized_token_scale(self):
        expected = {
            "h1": "clamp(2rem, calc(4vw + 1rem), 3.25rem)",
            "h2": "clamp(1.5rem, calc(2.5vw + 1rem), 2.25rem)",
            "h3": "clamp(1.25rem, calc(1.5vw + 0.875rem), 1.625rem)",
            "h4": "1.125rem",
            "h5": "1rem",
            "h6": "1rem",
        }
        for level, value in expected.items():
            with self.subTest(level=level):
                self.assertIn(f"--orca-type-size-{level}: {value};", TOKENS)
                style = declarations(f".orca-{level}")
                self.assertEqual(style["font-size"], f"var(--orca-type-size-{level})")
                self.assertEqual(style["font-weight"], "var(--orca-weight-strong)")

    def test_heading_line_heights_tracking_and_balanced_wrapping(self):
        expected_line_heights = {
            "h1": "1.1",
            "h2": "1.15",
            "h3": "1.3",
            "h4": "1.3",
            "h5": "1.35",
            "h6": "1.35",
        }
        for level, line_height in expected_line_heights.items():
            with self.subTest(level=level):
                style = declarations(f".orca-{level}")
                self.assertEqual(style["line-height"], line_height)
                tracking = "var(--orca-tracking-tight)" if level in ("h1", "h2", "h3") else "var(--orca-tracking-snug)"
                self.assertEqual(style["letter-spacing"], tracking)
        self.assertEqual(
            declarations(".orca-h1, .orca-h2, .orca-h3, .orca-h4, .orca-h5, .orca-h6"),
            {"margin": "0", "color": "var(--orca-text)", "text-wrap": "balance"},
        )

    def test_paragraph_and_heading_spacing_keeps_copy_closer_to_its_heading(self):
        self.assertEqual(
            declarations(
                ".orca-p + .orca-h1, .orca-p + .orca-h2, .orca-p + .orca-h3, "
                ".orca-p + .orca-h4, .orca-p + .orca-h5, .orca-p + .orca-h6"
            ),
            {"margin-block-start": "var(--orca-space-24)"},
        )
        self.assertEqual(
            declarations(
                ".orca-h1 + .orca-p, .orca-h2 + .orca-p, .orca-h3 + .orca-p, "
                ".orca-h4 + .orca-p, .orca-h5 + .orca-p, .orca-h6 + .orca-p"
            ),
            {"margin-block-start": "var(--orca-space-8)"},
        )

    def test_heading_catalogue_describes_the_updated_typography(self):
        heading = next(item for item in CATALOGUE["elements"] if item["id"] == "heading")
        self.assertIn("type-size-h1", heading["tokens"])
        self.assertTrue(any("fluid" in item and "clamp" in item for item in heading["how"]))
        self.assertTrue(any("balance" in item for item in heading["how"]))
        self.assertTrue(any("spacing" in item.lower() for item in heading["how"]))
        self.assertIn("fluid", TEXT_GUIDE)
        self.assertIn("text-wrap: balance", TEXT_GUIDE)

    def test_heading_page_shows_responsive_typography_guidance(self):
        response = self.client.get("/orca/heading/")
        self.assertEqual(response.status_code, 200)
        for guidance in ("clamp()", "text-wrap: balance", "20ch–30ch", "24px before and 8px after"):
            with self.subTest(guidance=guidance):
                self.assertContains(response, guidance)