import re
from pathlib import Path
from unittest import TestCase

ROOT = Path(__file__).resolve().parent.parent
CSS = (ROOT / "orca/static/orca/css/orca.css").read_text()
TOKENS_CSS = (ROOT / "orca/static/orca/css/tokens.css").read_text()


def declarations(selector, css):
    match = re.search(rf"(?m)^[ \t]*{re.escape(selector)}\s*\{{([^{{}}]*)\}}", css)
    if match is None:
        return None
    return {
        name.strip(): value.strip()
        for declaration in match.group(1).split(";")
        if declaration.strip()
        for name, value in (declaration.split(":", 1),)
    }


class ReadonlyInputStyleTests(TestCase):
    def test_readonly_inputs_use_darker_text_and_a_two_pixel_light_border(self):
        readonly = declarations(".orca-input[readonly], .orca-textarea[readonly]", CSS)
        self.assertIsNotNone(readonly)
        self.assertEqual(readonly.get("color"), "var(--orca-text-readonly)")
        self.assertEqual(
            readonly.get("border"),
            "calc(var(--orca-hairline) + var(--orca-hairline)) solid var(--orca-border)",
        )
        self.assertEqual(readonly.get("background"), "var(--orca-bg-hover)")
        self.assertEqual(readonly.get("cursor"), "default")

    def test_readonly_text_token_has_light_and_dark_values(self):
        for selector, expected in (
            (":root", "#464646"),
            (':root:not([data-theme="light"])', "#ffffff"),
            (':root[data-theme="dark"]', "#ffffff"),
        ):
            with self.subTest(selector=selector):
                self.assertEqual(
                    declarations(selector, TOKENS_CSS).get("--orca-text-readonly"),
                    expected,
                )