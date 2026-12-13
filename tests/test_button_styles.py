import re
from pathlib import Path

from django.test import SimpleTestCase

CSS = (Path(__file__).resolve().parent.parent / "orca/static/orca/css/orca.css").read_text()
VISUAL_VARIANTS = (
    "orca-button--primary",
    "orca-button--brand",
    "orca-button--danger",
    "orca-button--neutral",
    "orca-button--ghost",
    "orca-button--elevated",
    "orca-button--outline-accent",
    "orca-button--outline-danger",
    "orca-button--link",
)
DEFAULT_BUTTON = ".orca-button" + "".join(f":not(.{variant})" for variant in VISUAL_VARIANTS)
DEFAULT_ACTIVE = f'{DEFAULT_BUTTON}:is(:active, [aria-pressed="true"], [aria-expanded="true"])'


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


class ButtonStyleTests(SimpleTestCase):
    def test_default_and_size_modifier_buttons_use_neutral_fill(self):
        self.assertEqual(
            declarations(DEFAULT_BUTTON),
            {"background": "var(--orca-neutral-bg)", "border-color": "var(--orca-neutral-bg)"},
        )
        modifiers = (
            "orca-button--sm",
            "orca-button--dense",
            "orca-button--lg",
            "orca-button--xl",
            "orca-button--block",
            "orca-button--icon-only",
        )
        for modifier in modifiers:
            with self.subTest(modifier=modifier):
                self.assertNotIn(f".orca-button:not(.{modifier})", DEFAULT_BUTTON)

    def test_default_hover_and_active_states_use_neutral_fills(self):
        self.assertEqual(
            declarations(f"{DEFAULT_BUTTON}:hover"),
            {"background": "var(--orca-neutral-bg-hover)", "border-color": "var(--orca-neutral-bg-hover)"},
        )
        self.assertEqual(
            declarations(DEFAULT_ACTIVE),
            {
                "background": "var(--orca-neutral-bg-active)",
                "border-color": "var(--orca-neutral-bg-active)",
                "transition-duration": "0s",
            },
        )

    def test_visual_variants_keep_their_own_styles(self):
        for variant in VISUAL_VARIANTS:
            with self.subTest(variant=variant):
                self.assertIn(f":not(.{variant})", DEFAULT_BUTTON)

        self.assertEqual(
            declarations(".orca-button--primary"),
            {
                "background": "var(--orca-primary)",
                "border-color": "var(--orca-primary)",
                "color": "var(--orca-primary-on)",
            },
        )
        self.assertEqual(
            declarations(".orca-button--neutral"),
            {"background": "var(--orca-neutral-bg)", "border-color": "var(--orca-neutral-bg)"},
        )
        self.assertEqual(
            declarations(".orca-button--ghost"),
            {"background": "transparent", "border-color": "transparent"},
        )
        link_states = declarations(".orca-button--link:hover, .orca-button--link:active")
        self.assertEqual(link_states["background"], "none")