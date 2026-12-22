import json
import re
from pathlib import Path

from django.test import SimpleTestCase

from orca import tokens
from orca.build import tokens_css

ROOT = Path(__file__).resolve().parent.parent
CSS = (ROOT / "orca/static/orca/css/orca.css").read_text()
TOKENS_CSS = (ROOT / "orca/static/orca/css/tokens.css").read_text()


def declarations(selector):
    match = re.search(rf"(?m)^[ \t]*{re.escape(selector)}\s*\{{([^{{}}]*)\}}", CSS)
    if match is None:
        return None
    return {
        name.strip(): value.strip()
        for declaration in match.group(1).split(";")
        if declaration.strip()
        for name, value in (declaration.split(":", 1),)
    }


class ShadowStyleTests(SimpleTestCase):
    def test_material_shadow_scale_has_six_levels(self):
        shadows = {scale.name: scale.value for scale in tokens.SHADOWS}
        self.assertEqual(shadows["shadow-0"], "none")
        self.assertEqual(
            [shadows[f"shadow-{level}"] for level in range(1, 6)],
            [
                "0 1px 2px 0 rgba(0,0,0,0.3), 0 1px 3px 1px rgba(0,0,0,0.15)",
                "0 1px 2px 0 rgba(0,0,0,0.3), 0 2px 6px 2px rgba(0,0,0,0.15)",
                "0 1px 3px 0 rgba(0,0,0,0.3), 0 4px 8px 3px rgba(0,0,0,0.15)",
                "0 2px 3px 0 rgba(0,0,0,0.3), 0 6px 10px 4px rgba(0,0,0,0.15)",
                "0 4px 4px 0 rgba(0,0,0,0.3), 0 8px 12px 6px rgba(0,0,0,0.15)",
            ],
        )

    def test_semantic_shadows_alias_their_elevation_levels(self):
        shadows = {scale.name: scale.value for scale in tokens.SHADOWS}
        self.assertEqual(shadows["shadow-card"], "var(--orca-shadow-1)")
        self.assertEqual(shadows["shadow-elevated"], "var(--orca-shadow-2)")
        self.assertEqual(shadows["shadow-dragged"], "var(--orca-shadow-5)")

    def test_elevation_utilities_map_levels_and_elevated_surfaces(self):
        for level in range(6):
            with self.subTest(level=level):
                rule = declarations(f".orca-elevation-{level}")
                self.assertEqual(rule["box-shadow"], f"var(--orca-shadow-{level})")
                if level >= 2:
                    self.assertEqual(rule["background"], "var(--orca-bg-elevated)")
                else:
                    self.assertNotIn("background", rule)

    def test_fab_uses_one_high_elevation_shadow(self):
        rule = declarations(".orca-fab")
        self.assertEqual(rule["box-shadow"], "var(--orca-shadow-dragged)")
        self.assertNotIn(",", rule["box-shadow"])

    def test_generated_tokens_match_the_token_source(self):
        self.assertEqual(tokens_css(), TOKENS_CSS)
        for level in range(6):
            self.assertIn(f"--orca-shadow-{level}:", TOKENS_CSS)

    def test_catalogue_documents_all_levels_and_examples(self):
        catalogue = json.loads((ROOT / "docs/catalogue.json").read_text(encoding="utf-8"))
        shadows = next(element for element in catalogue["elements"] if element["id"] == "shadows")
        for level in range(6):
            self.assertIn(f".orca-elevation-{level}", shadows["classes"])
            self.assertIn(f"shadow-{level}", shadows["tokens"])

        examples = {example["title"]: example["html"] for example in shadows["examples"]}
        self.assertIn("orca-elevation-5", examples["Floating surfaces"])
        self.assertTrue(all(f"orca-elevation-{level}" in examples["Elevation utilities"] for level in range(6)))