import re
from pathlib import Path

from django.test import SimpleTestCase

CSS = (Path(__file__).resolve().parent.parent / "orca/static/orca/css/components.css").read_text()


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


class CardStyleTests(SimpleTestCase):
    def test_link_card_hover_uses_inset_focus_highlight_without_shadow(self):
        self.assertEqual(
            declarations(".orca-card--link:hover"),
            {
                "outline": "var(--orca-focus-width) solid var(--orca-focus)",
                "outline-offset": "calc(-1 * var(--orca-focus-width))",
            },
        )

    def test_link_card_keyboard_focus_keeps_visible_focus_outline(self):
        self.assertEqual(
            declarations(".orca-card--link:has(.orca-card__link:focus-visible)"),
            {"outline": "var(--orca-focus-width) solid var(--orca-focus)", "outline-offset": "2px"},
        )