import re
from pathlib import Path

from django.test import SimpleTestCase

CSS = (Path(__file__).resolve().parent.parent / "orca/static/orca/css/orca.css").read_text()
VISUAL_VARIANTS = (
    "orca-button--primary",
    "orca-button-submit",
    "orca-button--brand",
    "orca-button--danger",
    "orca-button--neutral",
    "orca-button--ghost",
    "orca-button--outline",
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
    def test_submit_button_matches_primary_with_wider_inline_padding(self):
        self.assertEqual(
            declarations(".orca-button--primary, .orca-button-submit"),
            {
                "background": "var(--orca-primary)",
                "border-color": "var(--orca-primary)",
                "color": "var(--orca-primary-on)",
            },
        )
        self.assertEqual(
            declarations(".orca-button--primary:hover, .orca-button-submit:hover"),
            {"background": "var(--orca-primary-hover)", "border-color": "var(--orca-primary-hover)"},
        )
        self.assertEqual(
            declarations(".orca-button--primary:active, .orca-button-submit:active"),
            {"background": "var(--orca-primary-active)", "border-color": "var(--orca-primary-active)"},
        )
        self.assertEqual(
            declarations(".orca-button--primary:focus-visible, .orca-button-submit:focus-visible"),
            {"outline-color": "var(--orca-primary-on)"},
        )
        self.assertEqual(
            declarations(".orca-button-submit"),
            {"padding-inline": "var(--orca-space-32)"},
        )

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

        self.assertNotIn(".orca-button--elevated", CSS)
        outline_variants = ".orca-button--outline, .orca-button--outline-accent, .orca-button--outline-danger"
        self.assertEqual(
            declarations(outline_variants),
            {"--_border-width": "calc(2 * var(--orca-hairline))"},
        )
        self.assertEqual(
            declarations(".orca-button--outline"),
            {
                "background": "transparent",
                "border-color": "var(--orca-border-strong)",
                "color": "var(--orca-text-inactive)",
            },
        )
        self.assertEqual(
            declarations(".orca-button--outline-accent"),
            {"color": "var(--orca-accent)", "border-color": "var(--orca-accent)"},
        )
        self.assertEqual(
            declarations(".orca-button--outline-danger"),
            {"color": "var(--orca-negative)", "border-color": "var(--orca-negative)"},
        )
        self.assertEqual(
            declarations(".orca-button")["border"],
            "var(--_border-width) solid var(--orca-border-strong)",
        )
        self.assertIn("- var(--_border-width)", declarations(".orca-button")["padding"])
        self.assertIn("- var(--_border-width)", declarations(".orca-button--sm")["padding-block"])

        self.assertEqual(
            declarations(".orca-button--primary, .orca-button-submit"),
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

    def test_outlined_icon_button_uses_the_shared_outline_border(self):
        self.assertEqual(
            declarations(".orca-icon-button--outlined"),
            {
                "border-width": "calc(2 * var(--orca-hairline))",
                "border-color": "var(--orca-border-strong)",
                "background": "var(--orca-bg)",
                "color": "var(--orca-text-inactive)",
            },
        )
        self.assertEqual(
            declarations(".orca-icon-button--outlined")["color"],
            declarations(".orca-button--outline")["color"],
        )
        self.assertEqual(
            declarations(".orca-icon-button--accent"),
            {"color": "var(--orca-accent)"},
        )
        self.assertEqual(
            declarations(".orca-icon-button")["border"],
            "var(--orca-border-width) solid transparent",
        )
        icon_button = declarations(".orca-icon-button")
        self.assertEqual(icon_button["width"], "var(--_h)")
        self.assertEqual(icon_button["height"], "var(--_h)")
        for modifier, token in (
            ("sm", "var(--orca-control-sm)"),
            ("dense", "var(--orca-control-dense)"),
            ("lg", "var(--orca-control-lg)"),
        ):
            with self.subTest(modifier=modifier):
                self.assertEqual(
                    declarations(f".orca-icon-button--{modifier}")["--_h"],
                    token,
                )