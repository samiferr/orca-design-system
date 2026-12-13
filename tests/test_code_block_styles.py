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


class CodeBlockStyleTests(SimpleTestCase):
    def test_code_blocks_have_vertical_spacing_and_no_horizontal_margin(self):
        self.assertEqual(
            declarations(".orca-code-block").get("margin"),
            "var(--orca-space-16) 0",
        )