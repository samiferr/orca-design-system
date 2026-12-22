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


class PaginationStyleTests(SimpleTestCase):
    def test_page_links_use_default_button_fill_and_interaction_states(self):
        page_link = declarations(".orca-page-link")
        self.assertEqual(page_link["background"], "var(--orca-neutral-bg)")
        self.assertEqual(page_link["border-color"], "var(--orca-neutral-bg)")
        self.assertEqual(
            declarations(".orca-page-link:hover"),
            {"background": "var(--orca-neutral-bg-hover)", "border-color": "var(--orca-neutral-bg-hover)"},
        )
        self.assertEqual(
            declarations(".orca-page-link:active"),
            {"background": "var(--orca-neutral-bg-active)", "border-color": "var(--orca-neutral-bg-active)"},
        )

    def test_current_page_uses_accent_fill_after_link_interaction_states(self):
        self.assertEqual(
            declarations('.orca-page-link[aria-current="page"]'),
            {
                "background": "var(--orca-accent)",
                "border-color": "var(--orca-accent)",
                "color": "var(--orca-bg)",
                "font-weight": "var(--orca-weight-strong)",
            },
        )
        current_page = CSS.index('.orca-page-link[aria-current="page"]')
        self.assertGreater(current_page, CSS.index(".orca-page-link:hover"))
        self.assertGreater(current_page, CSS.index(".orca-page-link:active"))

    def test_disabled_page_links_remain_noninteractive(self):
        self.assertEqual(
            declarations('.orca-page-link[aria-disabled="true"]'),
            {"opacity": "var(--orca-opacity-disabled)", "pointer-events": "none"},
        )