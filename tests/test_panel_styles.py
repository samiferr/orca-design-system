import re
from pathlib import Path

from django.test import SimpleTestCase

CSS = (Path(__file__).resolve().parent.parent / "orca/static/orca/css/patterns.css").read_text()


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


class PanelStyleTests(SimpleTestCase):
    def test_panel_header_uses_ten_pixel_token_inset_on_large_screens(self):
        self.assertEqual(
            declarations(".orca-panel > .orca-panel-header"),
            {"padding": "calc(var(--orca-space-8) + var(--orca-space-2))"},
        )
        self.assertEqual(
            declarations(".orca-panel > .orca-panel-header .orca-panel-header__text").get("overflow-wrap"),
            "anywhere",
        )

    def test_panel_and_body_keep_their_existing_spacing(self):
        self.assertIsNone(declarations(".orca-panel").get("padding"))
        self.assertEqual(declarations(".orca-panel__body").get("padding"), "var(--orca-space-16)")
        self.assertEqual(
            declarations(".orca-panel__body--flush").get("padding"),
            "var(--orca-space-8) 0 0",
        )

    def test_footer_and_tabs_keep_their_existing_spacing(self):
        self.assertEqual(
            declarations(".orca-panel__foot").get("padding"),
            "var(--orca-space-12) var(--orca-space-16)",
        )
        self.assertEqual(
            declarations(".orca-panel > .orca-tabs").get("padding"),
            "0 var(--orca-space-16)",
        )
        self.assertEqual(
            declarations(".orca-panel > .orca-tabs .orca-tabs__panel").get("padding-bottom"),
            "var(--orca-space-16)",
        )

    def test_phone_panel_headers_use_eight_pixel_inset(self):
        self.assertIn(
            "@media (max-width: 619px) {\n"
            "  .orca-panel > .orca-panel-header { padding: var(--orca-space-8); }\n"
            "}",
            CSS,
        )