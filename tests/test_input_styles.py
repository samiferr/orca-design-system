import re
from pathlib import Path

from django.test import SimpleTestCase

from orca import tokens

CSS = (Path(__file__).resolve().parent.parent / "orca/static/orca/css/orca.css").read_text()


def declarations(selector, css=CSS):
    match = re.search(rf"(?m)^[ \t]*{re.escape(selector)}\s*\{{([^{{}}]*)\}}", css)
    if match is None:
        return None
    return {
        name.strip(): value.strip()
        for declaration in match.group(1).split(";")
        if declaration.strip()
        for name, value in (declaration.split(":", 1),)
    }


class InputStyleTests(SimpleTestCase):
    def test_dense_text_inputs_use_medium_height_while_dense_selects_stay_compact(self):
        self.assertNotIn(".orca-input--sm", CSS)
        self.assertEqual(
            declarations(".orca-input--dense"),
            {"--_h": "var(--orca-control-md)"},
        )
        self.assertEqual(
            declarations(".orca-select--dense"),
            {"--_h": "var(--orca-control-dense)"},
        )

    def test_small_select_sizing_remains_available(self):
        self.assertEqual(
            declarations(".orca-select--sm"),
            {
                "--_h": "var(--orca-control-sm)",
                "padding-inline": "var(--orca-space-8)",
                "font": "var(--orca-type-detail)",
            },
        )

    def test_color_input_border_matches_outlined_icon_button(self):
        color_input = declarations('.orca-color input[type="color"]')
        outlined_button = declarations(".orca-icon-button--outlined")

        self.assertEqual(
            color_input["border"],
            f'{outlined_button["border-width"]} solid {outlined_button["border-color"]}',
        )

    def test_form_help_text_uses_the_smaller_help_type_style(self):
        self.assertEqual(declarations(".orca-help")["font"], "var(--orca-type-help)")
        self.assertEqual(declarations(".orca-check__desc")["font"], "var(--orca-type-help)")
        scales = {scale.name: scale.value for scale in tokens.ALL_SCALES}
        self.assertEqual(scales["type-help"], "400 0.8125rem/1.125rem var(--orca-font-sans)")

    def test_touch_rules_keep_dense_inputs_and_small_selects_at_the_minimum_height(self):
        touch = re.search(r"@media \(pointer: coarse\), \(max-width: 619px\) \{(.*?)^\}", CSS, re.S | re.M)
        self.assertIsNotNone(touch)
        touch_rules = touch.group(1)
        self.assertNotIn(".orca-input--sm", touch_rules)
        self.assertEqual(
            declarations(".orca-input--dense, .orca-select--sm, .orca-select--dense", touch_rules),
            {"--_h": "var(--orca-control-lg)"},
        )