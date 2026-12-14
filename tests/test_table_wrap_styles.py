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


class TableWrapStyleTests(SimpleTestCase):
    def test_table_wrap_has_ten_pixel_token_padding_and_keeps_horizontal_scrolling(self):
        self.assertEqual(
            declarations(".orca-table-wrap"),
            {
                "width": "100%",
                "overflow-x": "auto",
                "background": "var(--orca-bg-panel)",
                "padding": "calc(var(--orca-space-8) + var(--orca-space-2))",
            },
        )