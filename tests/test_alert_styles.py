import re
from pathlib import Path

from django.test import SimpleTestCase

CSS = (Path(__file__).resolve().parent.parent / "orca/static/orca/css/components.css").read_text()


def declarations(selector):
    match = re.search(rf"{re.escape(selector)}\s*\{{([^{{}}]*)\}}", CSS)
    if match is None:
        return None
    return {
        name.strip(): value.strip()
        for declaration in match.group(1).split(";")
        if declaration.strip()
        for name, value in (declaration.split(":", 1),)
    }


class AlertStyleTests(SimpleTestCase):
    def test_alert_matches_callout_spacing_and_info_background(self):
        alert = declarations(".orca-alert")
        callout = declarations(".orca-callout")
        for prop in ("padding", "gap", "background", "color"):
            self.assertEqual(alert[prop], callout[prop])
        self.assertNotIn("border", alert)
        self.assertNotIn("border-inline-start", alert)

    def test_alert_tones_use_callout_backgrounds_and_status_colors(self):
        for tone in ("positive", "caution", "negative", "neutral"):
            with self.subTest(tone=tone):
                self.assertEqual(declarations(f".orca-alert--{tone}")["background"], f"var(--orca-{tone}-bg)")
                self.assertEqual(declarations(f".orca-alert--{tone} > .orca-icon")["color"], f"var(--orca-{tone})")

    def test_only_the_alert_status_icon_is_larger(self):
        icon = declarations(".orca-alert > .orca-icon")
        self.assertEqual(icon["width"], "var(--orca-icon-l)")
        self.assertEqual(icon["height"], "var(--orca-icon-l)")
        self.assertNotIn("width", declarations(".orca-callout > .orca-icon"))
        self.assertEqual(declarations(".orca-alert__close")["grid-column"], "3")
        self.assertEqual(declarations(".orca-alert__actions")["grid-column"], "2")