import re
from pathlib import Path

from django.test import SimpleTestCase

from orca import tokens
from orca.build import tokens_css

ROOT = Path(__file__).resolve().parent.parent
TOKENS_CSS = (ROOT / "orca/static/orca/css/tokens.css").read_text()


def declarations(selector):
    match = re.search(rf"(?m)^[ \t]*{re.escape(selector)}\s*\{{([^{{}}]*)\}}", TOKENS_CSS)
    if match is None:
        return None
    return {
        name.strip(): value.strip()
        for declaration in match.group(1).split(";")
        if declaration.strip()
        for name, value in (declaration.split(":", 1),)
    }


class ControlTokenTests(SimpleTestCase):
    def test_control_md_is_2_5rem_by_default_and_in_comfortable_regions(self):
        scales = {scale.name: scale.value for scale in tokens.ALL_SCALES}
        self.assertEqual(scales["control-md"], "2.5rem")
        self.assertEqual(declarations(":root")["--orca-control-md"], "2.5rem")
        self.assertEqual(declarations('[data-density="comfortable"]')["--orca-control-md"], "2.5rem")

    def test_dense_density_keeps_its_smaller_control_height(self):
        self.assertEqual(tokens.DENSE["control-md"], "2.2rem")
        self.assertEqual(declarations('[data-density="dense"]')["--orca-control-md"], "2.2rem")

    def test_generated_tokens_match_the_token_source(self):
        self.assertEqual(tokens_css(), TOKENS_CSS)