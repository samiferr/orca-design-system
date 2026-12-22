import ast
import html as html_lib
import io
import json
import random
import re
import subprocess
import sys
import tempfile
from pathlib import Path

from django.core import checks
from django.core.management import call_command
from django.template import Context, Template
from django.test import SimpleTestCase, override_settings
from django.urls import reverse

from orca import build, color, conf, icons, tokens
from orca.catalogue import registry
from orca.catalogue.guide import LEVELS as GUIDE_LEVELS, all_items
from orca.conf import compute_brand
from orca.views import render_snippet

ROOT = Path(__file__).resolve().parent.parent
CSS = (ROOT / "orca/static/orca/css/orca.css").read_text() + (ROOT / "orca/static/orca/css/components.css").read_text() + (ROOT / "orca/static/orca/css/patterns.css").read_text() + (ROOT / "orca/static/orca/css/templates.css").read_text()
TOKENS_CSS = (ROOT / "orca/static/orca/css/tokens.css").read_text()
CSS_CLASSES = set(m[1:] for m in re.findall(r"\.orca-[a-z0-9_-]+", CSS))
CSS_TOKENS = set(re.findall(r"--orca-([a-z0-9-]+)\s*:", TOKENS_CSS))
LOCAL_CSS_PROPERTIES = {"ratio", "value", "swatch", "zone", "event", "days", "cols", "start", "span", "progress",
                       "rows", "at", "planned", "done", "table-max"}
ACCORDION_MARKERS = r'<span class="orca-accordion__marker orca-accordion__marker--plus">.*?</span><span class="orca-accordion__marker orca-accordion__marker--minus">.*?</span>'


class GuideCoverageTests(SimpleTestCase):
    def test_every_guide_item_is_covered_once(self):
        """The guide groups its items in its own parts (primitives, components, patterns, templates); any level may cover them."""
        covered = {}
        for el in registry.all_elements():
            for item in el.guide:
                covered.setdefault(item, []).append(el.id)
        guide = [item for part in GUIDE_LEVELS for _, item in all_items(part)]
        self.assertEqual([i for i in guide if i not in covered], [], "guide items with no element")
        # An item named in two guide parts (a "Page title" primitive and a "Page title" slot) has one element per part.
        self.assertEqual({k: v for k, v in covered.items() if len(v) > guide.count(k)}, {}, "guide items claimed twice")
        self.assertEqual([k for k in covered if k not in guide], [], "element.guide entries not in the guide")

    def test_components_say_what_they_are_built_from(self):
        from orca.catalogue import levels

        for el in registry.all_elements("simple") + registry.all_elements("complex"):
            if el.id in levels.ATOMIC:
                self.assertEqual(el.uses, [], f"{el.id}: drawn whole by a script")
                continue
            self.assertTrue(el.uses, f"{el.id}: a component lists the elements it is built from")


class CatalogueTests(SimpleTestCase):
    def test_every_element_has_when_how_and_an_example(self):
        for el in registry.all_elements():
            with self.subTest(el=el.id):
                self.assertTrue(re.fullmatch(r"[a-z0-9-]+", el.id))
                self.assertGreater(len(el.summary), 10)
                self.assertTrue(el.when and el.how and (el.examples or el.preview))
                self.assertTrue(el.laws, "every element names the principle it applies")
                self.assertIn(el.level, registry.RELEASED_LEVELS)

    def test_every_element_has_a_general_description(self):
        for el in registry.all_elements():
            with self.subTest(el=el.id):
                about = el.about
                self.assertEqual(set(about), {"what", "uses", "avoid", "practices"}, "what, uses, avoid and practices")
                self.assertGreater(len(about["what"]), 20)
                self.assertLessEqual(len(about["what"].split()), 40)
                self.assertTrue(2 <= len(about["uses"]) <= 4)
                self.assertTrue(1 <= len(about["avoid"]) <= 3)
                self.assertTrue(3 <= len(about["practices"]) <= 5)
                for text in [about["what"], *about["uses"], *about["avoid"], *about["practices"]]:
                    self.assertNotIn("orca-", text.lower(), "the general description is not about ORCA's classes")

    def test_principles_are_known(self):
        for el in registry.all_elements():
            for key in el.laws:
                self.assertTrue(key in registry.LAWS or key in registry.PRACTICAL_UI, f"{el.id}: unknown principle {key}")

    def test_related_ids_exist(self):
        for el in registry.all_elements():
            for rid in el.related + el.uses:
                self.assertIsNotNone(registry.get(rid), f"{el.id}: related {rid} missing")

    def test_removed_button_capabilities_are_absent_but_related_controls_remain(self):
        removed = {"email-button", "toggle-button", "email-fallback"}
        for element_id in removed:
            with self.subTest(element=element_id):
                self.assertIsNone(registry.get(element_id))

        for element_id in ("pin-button", "pin-control", "theme-toggle", "email-frame", "copy-button"):
            with self.subTest(element=element_id):
                self.assertIsNotNone(registry.get(element_id))

        self.assertNotIn("toggle-button", registry.get("pin-button").related)
        guide_items = [item for _, item in all_items("primitive")]
        self.assertNotIn("Email button", guide_items)
        self.assertNotIn("Toggle button (pressed)", guide_items)
        self.assertNotIn("Email button (with fallback link)", [item for _, item in all_items("component")])

        catalogue = json.loads((ROOT / "docs/catalogue.json").read_text(encoding="utf-8"))
        documented_ids = {element["id"] for element in catalogue["elements"]}
        self.assertTrue(removed.isdisjoint(documented_ids))

        self.assertNotIn(".orca-email-button__fallback", CSS)
        self.assertIn('.orca-pin[aria-pressed="true"]', CSS)

        from orca.javascript import GROUPS

        toggle_hook = next(hook for group in GROUPS for hook in group.hooks if hook.attr == "data-orca-toggle")
        self.assertIn("pin and tag controls", toggle_hook.on)
        self.assertNotIn("toggle button", toggle_hook.on.lower())

    def test_documented_classes_and_tokens_exist(self):
        for el in registry.all_elements():
            for cls in el.classes:
                name = re.match(r"\.([a-z0-9_-]+)", cls).group(1)
                self.assertTrue(name in CSS_CLASSES, f"{el.id}: class {cls} not in orca.css")
            for tok in el.tokens:
                self.assertIn(tok, CSS_TOKENS, f"{el.id}: token --orca-{tok} not in tokens.css")

    def test_primitives_document_every_direct_token_from_their_css_classes(self):
        css = re.sub(r"/\*.*?\*/", "", CSS, flags=re.S)
        by_class = {}
        for selector_group, declarations in re.findall(r"([^{}]+)\{([^{}]*)\}", css):
            tokens_in_rule = set(re.findall(r"var\(--orca-([a-z0-9-]+)", declarations)) & CSS_TOKENS
            for selector in selector_group.split(","):
                classes = re.findall(r"\.([a-z0-9_-]+)", selector)
                if classes:
                    by_class.setdefault(classes[0], set()).update(tokens_in_rule)

        for el in registry.all_elements("primitive"):
            if el.category == "foundations":
                continue
            expected = set()
            for class_name in el.classes:
                match = re.match(r"\.([a-z0-9_-]+)", class_name)
                if match:
                    expected.update(by_class.get(match.group(1), set()))
            with self.subTest(element=el.id):
                self.assertEqual(sorted(expected - set(el.tokens)), [], "missing direct CSS token references")

    def test_simple_components_document_every_direct_token_from_their_css_classes(self):
        css = re.sub(r"/\*.*?\*/", "", CSS, flags=re.S)
        by_class = {}
        for selector_group, declarations in re.findall(r"([^{}]+)\{([^{}]*)\}", css):
            tokens_in_rule = set(re.findall(r"var\(--orca-([a-z0-9-]+)", declarations)) & CSS_TOKENS
            for selector in selector_group.split(","):
                classes = re.findall(r"\.([a-z0-9_-]+)", selector)
                if classes:
                    by_class.setdefault(classes[0], set()).update(tokens_in_rule)

        for el in registry.all_elements("simple"):
            expected = set()
            for class_name in el.classes:
                match = re.match(r"\.([a-z0-9_-]+)", class_name)
                if match:
                    expected.update(by_class.get(match.group(1), set()))
            with self.subTest(element=el.id):
                self.assertEqual(sorted(expected - set(el.tokens)), [], "missing direct CSS token references")

    def test_complex_components_document_every_direct_token_from_their_css_classes(self):
        css = re.sub(r"/\*.*?\*/", "", CSS, flags=re.S)
        by_class = {}
        for selector_group, declarations in re.findall(r"([^{}]+)\{([^{}]*)\}", css):
            tokens_in_rule = set(re.findall(r"var\(--orca-([a-z0-9-]+)", declarations)) & CSS_TOKENS
            for selector in selector_group.split(","):
                classes = re.findall(r"\.([a-z0-9_-]+)", selector)
                if classes:
                    by_class.setdefault(classes[0], set()).update(tokens_in_rule)

        for el in registry.all_elements("complex"):
            expected = set()
            for class_name in el.classes:
                match = re.match(r"\.([a-z0-9_-]+)", class_name)
                if match:
                    expected.update(by_class.get(match.group(1), set()))
            with self.subTest(element=el.id):
                self.assertEqual(sorted(expected - set(el.tokens)), [], "missing direct CSS token references")

    def test_simple_components_document_custom_css_properties_as_apis(self):
        css = re.sub(r"/\*.*?\*/", "", CSS, flags=re.S)
        by_class = {}
        for selector_group, declarations in re.findall(r"([^{}]+)\{([^{}]*)\}", css):
            custom = set(re.findall(r"var\(--orca-([a-z0-9-]+)", declarations)) & LOCAL_CSS_PROPERTIES
            for selector in selector_group.split(","):
                classes = re.findall(r"\.([a-z0-9_-]+)", selector)
                if classes:
                    by_class.setdefault(classes[0], set()).update(custom)

        for el in registry.all_elements("simple"):
            expected = set()
            for class_name in el.classes:
                match = re.match(r"\.([a-z0-9_-]+)", class_name)
                if match:
                    expected.update(by_class.get(match.group(1), set()))
            documented = {api.name.removeprefix("--orca-") for api in el.apis if api.name.startswith("--orca-")}
            with self.subTest(element=el.id):
                self.assertEqual(sorted(expected - documented), [], "missing non-token CSS API references")

    def test_complex_components_document_custom_css_properties_as_apis(self):
        css = re.sub(r"/\*.*?\*/", "", CSS, flags=re.S)
        by_class = {}
        for selector_group, declarations in re.findall(r"([^{}]+)\{([^{}]*)\}", css):
            custom = set(re.findall(r"var\(--orca-([a-z0-9-]+)", declarations)) - CSS_TOKENS
            for selector in selector_group.split(","):
                classes = re.findall(r"\.([a-z0-9_-]+)", selector)
                if classes:
                    by_class.setdefault(classes[0], set()).update(custom)

        for el in registry.all_elements("complex"):
            expected = set()
            for class_name in el.classes:
                match = re.match(r"\.([a-z0-9_-]+)", class_name)
                if match:
                    expected.update(by_class.get(match.group(1), set()))
            documented = {api.name.removeprefix("--orca-") for api in el.apis if api.name.startswith("--orca-")}
            with self.subTest(element=el.id):
                self.assertEqual(sorted(expected - documented), [], "missing non-token CSS API references")

    def test_simple_how_to_lists_every_owned_class_it_names(self):
        for el in registry.all_elements("simple"):
            declared = {re.match(r"\.([a-z0-9_-]+)", class_name).group(1) for class_name in el.classes}
            own_roots = {name.split("--", 1)[0].split("__", 1)[0] for name in declared}
            dependency_classes = {
                re.match(r"\.([a-z0-9_-]+)", class_name).group(1)
                for element_id in el.uses if registry.get(element_id)
                for class_name in registry.get(element_id).classes
            }
            mentioned = set(re.findall(r"\.orca-[a-z0-9_-]+", " ".join(el.how)))
            missing = sorted(
                name for name in mentioned
                if name.removeprefix(".").split("--", 1)[0].split("__", 1)[0] in own_roots
                and name.removeprefix(".") not in declared
                and name.removeprefix(".") not in dependency_classes
            )
            with self.subTest(element=el.id):
                self.assertEqual(missing, [], "how-to mentions owned classes missing from the reference catalogue")

    def test_complex_how_to_lists_every_owned_class_it_names(self):
        for el in registry.all_elements("complex"):
            declared = {re.match(r"\.([a-z0-9_-]+)", class_name).group(1) for class_name in el.classes}
            own_roots = {name.split("--", 1)[0].split("__", 1)[0] for name in declared}
            dependency_classes = {
                re.match(r"\.([a-z0-9_-]+)", class_name).group(1)
                for element_id in el.uses if registry.get(element_id)
                for class_name in registry.get(element_id).classes
            }
            mentioned = set(re.findall(r"\.orca-[a-z0-9_-]+", " ".join(el.how)))
            missing = sorted(
                name for name in mentioned
                if name.removeprefix(".").split("--", 1)[0].split("__", 1)[0] in own_roots
                and name.removeprefix(".") not in declared
                and name.removeprefix(".") not in dependency_classes
            )
            with self.subTest(element=el.id):
                self.assertEqual(missing, [], "how-to mentions owned classes missing from the reference catalogue")

    def test_complex_examples_list_every_owned_css_class_they_use(self):
        from orca import composition

        for el in registry.all_elements("complex"):
            declared = {re.match(r"\.([a-z0-9_-]+)", class_name).group(1) for class_name in el.classes}
            own_roots = {name.split("--", 1)[0].split("__", 1)[0] for name in declared}
            dependency_classes = {
                re.match(r"\.([a-z0-9_-]+)", class_name).group(1)
                for part in composition.parts(el.id)
                for class_name in part.classes
            }
            source = " ".join(html for _, html in el.example_list())
            used = {
                name for group in re.findall(r"class=[\"']([^\"']+)", source)
                for name in group.split()
                if name.startswith("orca-") and name in CSS_CLASSES
            }
            missing = sorted(
                name for name in used
                if name.split("--", 1)[0].split("__", 1)[0] in own_roots
                and name not in declared
                and name not in dependency_classes
            )
            with self.subTest(element=el.id):
                self.assertEqual(missing, [], "examples use owned CSS classes missing from the catalogue")

    def test_complex_catalogue_lists_tag_rendered_css_variants(self):
        from orca import composition

        for el in registry.all_elements("complex"):
            declared = {re.match(r"\.([a-z0-9_-]+)", class_name).group(1) for class_name in el.classes}
            dependency_classes = {
                re.match(r"\.([a-z0-9_-]+)", class_name).group(1)
                for part in composition.parts(el.id)
                for class_name in part.classes
            }
            raw_markup = " ".join(html for _, html in el.example_list())
            rendered_markup = " ".join(render_snippet(html) for _, html in el.example_list())
            raw_classes = {
                name for group in re.findall(r'class=["\']([^"\']+)', raw_markup)
                for name in group.split()
            }
            rendered_classes = {
                name for group in re.findall(r'class=["\']([^"\']+)', rendered_markup)
                for name in group.split()
            }
            owned_roots = {name.split("--", 1)[0] for name in declared}
            generated_variants = {
                name for name in rendered_classes - raw_classes
                if name in CSS_CLASSES and "--" in name and name.split("--", 1)[0] in owned_roots
            }
            missing = sorted(generated_variants - declared - dependency_classes)
            with self.subTest(element=el.id):
                self.assertEqual(missing, [], "tag-rendered owned variants are missing from the catalogue")

        self.assertIn(".orca-dialog--lg", registry.get("dialog").classes)

    def test_simple_template_tag_apis_match_registered_tags_used_by_components(self):
        from orca.templatetags.orca import register

        for el in registry.all_elements("simple"):
            source = " ".join([html for _, html in el.examples] + el.how)
            used = set(re.findall(r"{%\s*([a-zA-Z_][a-zA-Z0-9_]*)", source)) & set(register.tags)
            api_names = {api.name.strip("{% }%") for api in el.apis}
            with self.subTest(element=el.id):
                self.assertTrue(used <= api_names, f"missing template tag API descriptions: {sorted(used - api_names)}")
                for api in el.apis:
                    self.assertGreater(len(api.description), 20, f"{api.name} needs a useful description")

    def test_complex_template_tag_apis_match_registered_tags_used_by_components(self):
        from orca.catalogue import levels
        from orca.templatetags.orca import register

        for el in registry.all_elements("complex"):
            used = set(levels.needs(el)["tags"])
            api_names = {
                match.group(1)
                for api in el.apis
                if (match := re.match(r"\{%\s*([a-zA-Z_][a-zA-Z0-9_]*)", api.name))
            }
            with self.subTest(element=el.id):
                self.assertTrue(used <= api_names, f"missing template tag API descriptions: {sorted(used - api_names)}")
                for tag in used:
                    api = next(api for api in el.apis if api.name.startswith(f"{{% {tag}"))
                    self.assertGreater(len(api.description), 20, f"{api.name} needs a useful description")
                    self.assertIn(tag, register.tags)

    def test_complex_needs_include_rendered_tag_hooks_and_applicable_javascript_apis(self):
        from orca.catalogue import levels

        chart = registry.get("bar-chart")
        rendered_chart = render_snippet(chart.example_list()[0][1])
        chart_needs = levels.needs(chart, rendered_markup=rendered_chart)
        self.assertIn("data-orca-chart", chart_needs["js"])
        self.assertIn("orca_chart", chart_needs["tags"])
        self.assertIn("ORCA.drawCharts", {api["name"] for api in chart_needs["functions"]})

        board_needs = levels.needs(registry.get("kanban-board"))
        self.assertIn("orca:moved", {event["name"] for event in board_needs["events"]})
        self.assertTrue(board_needs["server"])

        confirm_needs = levels.needs(registry.get("confirm-dialog"))
        self.assertIn("ORCA.confirm", {api["name"] for api in confirm_needs["functions"]})
        toast_needs = levels.needs(registry.get("toast"))
        self.assertIn("ORCA.toast", {api["name"] for api in toast_needs["functions"]})

        select_needs = levels.needs(registry.get("dropdown-select"))
        self.assertIn("change", {event["name"] for event in select_needs["events"]})

    def test_primitives_document_custom_css_properties_as_apis(self):
        css = re.sub(r"/\*.*?\*/", "", CSS, flags=re.S)
        by_class = {}
        for selector_group, declarations in re.findall(r"([^{}]+)\{([^{}]*)\}", css):
            custom = set(re.findall(r"var\(--orca-([a-z0-9-]+)", declarations)) & LOCAL_CSS_PROPERTIES
            for selector in selector_group.split(","):
                classes = re.findall(r"\.([a-z0-9_-]+)", selector)
                if classes:
                    by_class.setdefault(classes[0], set()).update(custom)

        for el in registry.all_elements("primitive"):
            if el.category == "foundations":
                continue
            expected = set()
            for class_name in el.classes:
                match = re.match(r"\.([a-z0-9_-]+)", class_name)
                if match:
                    expected.update(by_class.get(match.group(1), set()))
            documented = {api.name.removeprefix("--orca-") for api in el.apis if api.name.startswith("--orca-")}
            with self.subTest(element=el.id):
                self.assertEqual(sorted(expected - documented), [], "missing non-token CSS API references")

    def test_audited_variants_and_api_references_are_canonical(self):
        expected_classes = {
            "button": {".orca-button--link"},
            "icon-button": {".orca-icon-button--sm", ".orca-icon-button--dense", ".orca-icon-button--lg"},
            "text-input": {".orca-input--dense", ".orca-input--w2", ".orca-input--w4", ".orca-input--w12", ".orca-input--w20"},
            "select": {".orca-select--sm", ".orca-select--dense", ".orca-select--lg"},
            "icon": {".orca-icon--small", ".orca-icon--large", ".orca-icon--spin"},
            "status-icon": {".orca-status-icon--neutral"},
            "status-dot": {".orca-dot--purple", ".orca-dot--brand", ".orca-dot--sm"},
            "divider": {".orca-divider--flush"},
            "dialog-backdrop": {".orca-backdrop--contained"},
            "popover": {".orca-anchor--block"},
            "progress-bar": {".orca-progress--positive", ".orca-progress--caution", ".orca-progress--negative",
                             ".orca-progress-fill--positive", ".orca-progress-fill--caution", ".orca-progress-fill--negative"},
            "heat-cell": {f".orca-heat--{level}" for level in range(6)},
            "date-input": {".orca-input--dense", ".orca-input--lg", ".orca-input--w2", ".orca-input--w4", ".orca-input--w8", ".orca-input--w12", ".orca-input--w20", ".orca-input--w30"},
            "time-input": {".orca-input--dense", ".orca-input--lg", ".orca-input--w2", ".orca-input--w4", ".orca-input--w8", ".orca-input--w12", ".orca-input--w20", ".orca-input--w30"},
            "datetime-input": {".orca-input--dense", ".orca-input--lg", ".orca-input--w2", ".orca-input--w4", ".orca-input--w8", ".orca-input--w12", ".orca-input--w20", ".orca-input--w30"},
            "timezone-select": {".orca-select--sm", ".orca-select--dense", ".orca-select--lg"},
            "recurrence-select": {".orca-select--sm", ".orca-select--dense", ".orca-select--lg"},
            "reminder-select": {".orca-select--sm", ".orca-select--dense", ".orca-select--lg"},
            "availability-color": {".orca-avail--off", ".orca-avail-fill--free", ".orca-avail-fill--busy", ".orca-avail-fill--tentative"},
        }
        for element_id, expected in expected_classes.items():
            element = registry.get(element_id)
            with self.subTest(element=element_id):
                self.assertTrue(expected <= set(element.classes), f"missing variants: {sorted(expected - set(element.classes))}")

        expected_apis = {
            "icon": {"{% icon %}"}, "icon-set": {"Glyph names and aliases"}, "status-icon": {"{% status_icon %}"},
            "alert-icon": {"{% status_icon %}"}, "text-input": {"{% orca_field %}"}, "textarea": {"{% orca_field %}"},
            "select": {"{% orca_field %}"}, "checkbox": {"{% orca_field %}"}, "radio": {"{% orca_field %}"},
            "switch": {"{% orca_field %}"}, "number-input": {"{% orca_field %}"}, "color-input": {"{% orca_field %}"},
            "file-input": {"{% orca_field %}"}, "date-input": {"{% orca_field %}"},
            "time-input": {"{% orca_field %}"}, "datetime-input": {"{% orca_field %}"},
            "timezone-select": {"{% orca_field %}", "{% orca_timezone_options %}"},
            "duration-input": {"orca_duration filter"}, "duration-label": {"orca_duration filter"},
            "logo": {"{% orca_logo %}"}, "avatar": {"orca_initials filter"},
            "favicon": {"{% orca_head %}", "{% orca_brand %}"}, "illustration": {"{% orca_illustration %}"},
            "planning-icons": {"{% icon %}"}, "recurrence-select": {"Recurrence options"}, "reminder-select": {"Reminder options"},
            "media-frame": {"--orca-ratio"}, "roadmap": {"--orca-cols", "--orca-event", "--orca-span"},
            "progress-bar": {"--orca-value"}, "progress-ring": {"--orca-value"},
            "swatch": {"--orca-swatch"}, "zone-swatch": {"--orca-zone"}, "chart-dot": {"--orca-swatch"},
            "event-dot": {"--orca-event"}, "event-bar": {"--orca-event"}, "allday-bar": {"--orca-event"},
            "color-input": {"orca.color.normalize", "orca.color.contrast"},
        }
        for element_id, expected in expected_apis.items():
            element = registry.get(element_id)
            actual = {api.name for api in element.apis}
            with self.subTest(api_element=element_id):
                self.assertTrue(expected <= actual, f"missing API references: {sorted(expected - actual)}")
                for api in element.apis:
                    self.assertGreater(len(api.description), 20, f"{element_id}: {api.name} needs a useful description")

    def test_input_catalogue_uses_dense_without_small_input_variant(self):
        for element_id in ("text-input", "date-input", "time-input", "datetime-input"):
            element = registry.get(element_id)
            with self.subTest(element=element_id):
                self.assertIn(".orca-input--dense", element.classes)
                self.assertNotIn(".orca-input--sm", element.classes)

        text_input = registry.get("text-input")
        self.assertNotIn("Small input", text_input.guide)
        self.assertTrue(all(".orca-input--sm" not in html for _, html in text_input.examples))
        self.assertNotIn("Small input", [item for _, item in all_items("primitive")])

        catalogue = json.loads((ROOT / "docs/catalogue.json").read_text(encoding="utf-8"))
        documented = {element["id"]: element for element in catalogue["elements"]}
        generated = {element["id"]: element for element in registry.as_json()["elements"]}
        for element_id in ("text-input", "date-input", "time-input", "datetime-input"):
            with self.subTest(documented_input=element_id):
                self.assertEqual(documented[element_id], generated[element_id])

    def test_generated_catalogue_records_are_synchronized_for_non_foundation_primitives(self):
        catalogue = json.loads((ROOT / "docs/catalogue.json").read_text(encoding="utf-8"))
        documented = {element["id"]: element for element in catalogue["elements"]}
        generated = {element["id"]: element for element in registry.as_json()["elements"]}

        for element in registry.all_elements("primitive"):
            if element.category == "foundations":
                continue
            with self.subTest(element=element.id):
                self.assertEqual(documented[element.id], generated[element.id])

    def test_generated_catalogue_records_are_synchronized_for_complex_components(self):
        catalogue = json.loads((ROOT / "docs/catalogue.json").read_text(encoding="utf-8"))
        documented = {element["id"]: element for element in catalogue["elements"]}
        generated = {element["id"]: element for element in registry.as_json()["elements"]}

        for element in registry.all_elements("complex"):
            with self.subTest(element=element.id):
                self.assertEqual(documented[element.id], generated[element.id])

    def test_examples_render_and_use_real_classes_and_icons(self):
        for el in registry.all_elements():
            for title, html in el.examples:
                with self.subTest(el=el.id, example=title):
                    out = render_snippet(html)
                    self.assertNotIn("Example failed to render", out)
                    for cls in re.findall(r'class="([^"]*)"', out):
                        for name in re.findall(r"\borca-[a-z0-9_-]+", cls):
                            self.assertTrue(name in CSS_CLASSES, f"{el.id}: example uses unknown class {name}")
                    for btn in re.findall(r"<button\b[^>]*>", out):
                        self.assertIn("type=", btn, f"{el.id}: button without type")
                    for img in re.findall(r"<img\b[^>]*>", out):
                        self.assertIn("alt=", img, f"{el.id}: img without alt")

    def test_submit_button_example_is_in_generated_documentation(self):
        from orca.catalogue.render import element_markdown

        button = registry.get("button")
        examples = dict(button.examples)
        example = examples["Form submission"]
        self.assertIn('class="orca-button orca-button-submit"', example)
        self.assertIn('type="submit"', example)
        self.assertIn("Save changes", render_snippet(example))

        actions_doc = (ROOT / "docs/primitives/actions.md").read_text(encoding="utf-8")
        documented_button = actions_doc.split("## Button\n", 1)[1].split("\n## ", 1)[0].rstrip()
        generated_button = element_markdown(button).removeprefix("## Button\n").rstrip()
        self.assertEqual(documented_button, generated_button)

        catalogue = json.loads((ROOT / "docs/catalogue.json").read_text(encoding="utf-8"))
        documented_button_record = next(item for item in catalogue["elements"] if item["id"] == "button")
        generated_button_record = next(item for item in registry.as_json()["elements"] if item["id"] == "button")
        self.assertEqual(documented_button_record, generated_button_record)

    def test_css_uses_only_defined_tokens(self):
        used = set(re.findall(r"var\(--orca-([a-z0-9-]+)", CSS))
        self.assertEqual(sorted(used - CSS_TOKENS - LOCAL_CSS_PROPERTIES), [])


class ContrastTests(SimpleTestCase):
    GROUNDS = ("bg", "bg-alt", "bg-input", "bg-page", "bg-panel", "bg-stat")

    def value(self, name, theme):
        tok = next(t for t in tokens.semantic_tokens() if t.name == name)
        return tok.value(theme)

    def test_text_reads_at_4_5_on_every_ground_in_every_theme(self):
        for theme in tokens.THEMES:
            for fg in ("text", "text-muted", "text-inactive"):
                for bg in self.GROUNDS + ("bg-hover", "bg-active", "bg-elevated"):
                    with self.subTest(theme=theme, fg=fg, bg=bg):
                        self.assertGreaterEqual(color.contrast(self.value(fg, theme), self.value(bg, theme)), 4.5)

    def test_control_boundaries_and_focus_hold_3_to_1(self):
        for theme in tokens.THEMES:
            for fg in ("border-strong", "focus"):
                for bg in self.GROUNDS + ("bg-active",):
                    with self.subTest(theme=theme, fg=fg, bg=bg):
                        self.assertGreaterEqual(color.contrast(self.value(fg, theme), self.value(bg, theme)), 3.0)

    def test_code_colours_read_on_every_code_ground(self):
        for theme in tokens.THEMES:
            for tok in [t.name for t in tokens.semantic_tokens() if t.name.startswith("code-")]:
                for bg in ("bg", "bg-alt", "bg-panel", "bg-input"):
                    with self.subTest(theme=theme, fg=tok, bg=bg):
                        self.assertGreaterEqual(color.contrast(self.value(tok, theme), self.value(bg, theme)), 4.5)

    def test_status_text_reads_on_page(self):
        for theme in tokens.THEMES:
            for fg in ("info", "negative", "today"):
                with self.subTest(theme=theme, fg=fg):
                    self.assertGreaterEqual(color.contrast(self.value(fg, theme), self.value("bg", theme)), 4.5)

    def test_text_on_fills(self):
        pairs = [("primary-on", "primary"), ("danger-on", "danger"), ("on-fill", "info-fill"), ("on-fill", "positive-fill"),
                 ("on-fill", "negative-fill"), ("on-fill", "neutral-fill"), ("on-caution", "caution-fill")]
        for theme in tokens.THEMES:
            for fg, bg in pairs:
                with self.subTest(theme=theme, pair=(fg, bg)):
                    self.assertGreaterEqual(color.contrast(self.value(fg, theme), self.value(bg, theme)), 4.5)


class BrandTests(SimpleTestCase):
    def test_defaults_are_readable(self):
        b = compute_brand({})
        self.assertEqual(b.errors, [])
        css = b.css["light"]
        self.assertGreaterEqual(color.contrast(css["--orca-brand-on"], css["--orca-brand-strong"]), 4.5)
        self.assertGreaterEqual(color.contrast(b.css["dark"]["--orca-accent"], "#262626"), 4.5)

    def test_primary_defaults_match_the_semantic_tokens_in_each_theme(self):
        brand = compute_brand({})
        semantic = {token.name: token for token in tokens.semantic_tokens()}
        for theme in tokens.THEMES:
            for name in ("primary", "primary-hover", "primary-active", "primary-on"):
                with self.subTest(theme=theme, token=name):
                    self.assertEqual(brand.css[theme][f"--orca-{name}"], semantic[name].value(theme))

    def test_primary_fill_is_customizable_with_readable_automatic_text(self):
        brand = compute_brand({"primary": "FFD400"})
        self.assertEqual(brand.errors, [])
        self.assertEqual(brand.values["primary"], "#ffd400")
        for theme in tokens.THEMES:
            css = brand.css[theme]
            self.assertEqual(css["--orca-primary-on"], color.best_on(css["--orca-primary"]))
            for name in ("--orca-primary", "--orca-primary-hover", "--orca-primary-active"):
                self.assertGreaterEqual(color.contrast(css["--orca-primary-on"], css[name]), 4.5)
        self.assertEqual(brand.css["light"]["--orca-primary"], brand.css["dark"]["--orca-primary"])

    def test_primary_on_custom_colour_is_normalized_and_readable(self):
        brand = compute_brand({"primary": "#ffcc00", "primary_on": "808080"})
        self.assertEqual(brand.errors, [])
        self.assertEqual(brand.values["primary_on"], "#808080")
        self.assertTrue(brand.notes)
        for theme in tokens.THEMES:
            css = brand.css[theme]
            self.assertEqual(css["--orca-primary-on"], "#808080")
            for name in ("--orca-primary", "--orca-primary-hover", "--orca-primary-active"):
                self.assertGreaterEqual(color.contrast(css["--orca-primary-on"], css[name]), 4.5)

    def test_primary_on_only_keeps_the_default_fills_when_they_pass(self):
        brand = compute_brand({"primary_on": "#ffffff"})
        semantic = {token.name: token for token in tokens.semantic_tokens()}
        self.assertEqual(brand.errors, [])
        for theme in tokens.THEMES:
            for name in ("primary", "primary-hover", "primary-active", "primary-on"):
                self.assertEqual(brand.css[theme][f"--orca-{name}"], semantic[name].value(theme))

    def test_primary_on_only_preserves_the_fill_except_for_contrast_adjustments(self):
        brand = compute_brand({"primary_on": "#ff0000"})
        self.assertEqual(brand.errors, [])
        self.assertTrue(brand.notes)
        for theme in tokens.THEMES:
            css = brand.css[theme]
            self.assertEqual(css["--orca-primary-on"], "#ff0000")
            for name in ("--orca-primary", "--orca-primary-hover", "--orca-primary-active"):
                self.assertGreaterEqual(color.contrast(css["--orca-primary-on"], css[name]), 4.5)

    def test_invalid_primary_colours_fall_back_to_semantic_defaults(self):
        brand = compute_brand({"primary": "not-a-colour", "primary_on": "rgba(0, 0, 0, 0.5)"})
        semantic = {token.name: token for token in tokens.semantic_tokens()}
        self.assertEqual(len(brand.errors), 2)
        for theme in tokens.THEMES:
            for name in ("primary", "primary-hover", "primary-active", "primary-on"):
                self.assertEqual(brand.css[theme][f"--orca-{name}"], semantic[name].value(theme))

    def test_primary_css_names_are_brand_tokens_and_focus_uses_primary_text(self):
        self.assertTrue({"--orca-primary", "--orca-primary-hover", "--orca-primary-active", "--orca-primary-on"} <= tokens.BRAND_CSS_NAMES)
        self.assertIn(".orca-button--primary:focus-visible { outline-color: var(--orca-primary-on);", CSS)
        self.assertIn(".orca-fab:focus-visible { outline-color: var(--orca-primary-on);", CSS)

    def test_brand_bar_matches_wise_people_analyzer_and_reads(self):
        css = compute_brand({}).css["light"]
        self.assertEqual(css["--orca-brand-bar"], color.mix("#0f95a1", "#000000", 0.30))
        for name in ("--orca-brand-bar", "--orca-brand-bar-hover", "--orca-brand-bar-active"):
            self.assertGreaterEqual(color.contrast("#ffffff", css[name]), 4.5, name)
        pale = compute_brand({"color": "#ffd400"}).css["light"]["--orca-brand-bar"]
        self.assertGreaterEqual(color.contrast("#ffffff", pale), 4.5)

    def test_stat_grounds_are_borderless_pale_brand_tints_with_readable_contrast(self):
        semantic = {token.name: token for token in tokens.semantic_tokens()}
        self.assertNotIn("border-stat", semantic)
        default = compute_brand({})
        for theme in tokens.THEMES:
            self.assertEqual(default.css[theme]["--orca-bg-stat"], semantic["bg-stat"].value(theme))
            self.assertNotIn("--orca-border-stat", default.css[theme])
        rng = random.Random(7)
        colours = ["#0f95a1", "#ffffff", "#000000", "#ffd400", "#4f46e5", "#66e6db"]
        colours += ["#%06x" % rng.randrange(1 << 24) for _ in range(64)]
        for value in colours:
            brand = compute_brand({"color": value})
            for theme in tokens.THEMES:
                stat = brand.css[theme]["--orca-bg-stat"]
                expected = (
                    color.mix(value, "#ffffff", 1 - conf.STAT_TINT)
                    if theme == "light"
                    else color.mix("#262626", value, conf.STAT_TINT)
                )
                with self.subTest(color=value, theme=theme):
                    self.assertEqual(stat, expected)
                    self.assertNotIn("--orca-border-stat", brand.css[theme])
                    for name in ("text", "text-muted", "text-inactive"):
                        self.assertGreaterEqual(color.contrast(semantic[name].value(theme), stat), 4.5, name)
                    for name in ("border-strong", "focus"):
                        self.assertGreaterEqual(color.contrast(semantic[name].value(theme), stat), 3.0, name)

    def test_liberal_input_is_normalised(self):
        b = compute_brand({"color": "7A1FA2", "accent": "#06C"})
        self.assertEqual(b.errors, [])
        self.assertEqual(b.values["color"], "#7a1fa2")
        self.assertEqual(b.css["light"]["--orca-accent"], "#0066cc")

    def test_light_brand_is_darkened_and_reported(self):
        b = compute_brand({"color": "#ffd400", "on_color": "#ffffff"})
        strong = b.css["light"]["--orca-brand-strong"]
        self.assertGreaterEqual(color.contrast("#ffffff", strong), 4.5)
        self.assertTrue(b.notes)

    def test_pale_accent_is_darkened_and_dark_variant_derived(self):
        b = compute_brand({"accent": "#7fb2ff"})
        self.assertGreaterEqual(color.contrast(b.css["light"]["--orca-accent"], "#f7f7f7"), 4.5)
        self.assertGreaterEqual(color.contrast(b.css["dark"]["--orca-accent"], "#2c2c2c"), 4.5)
        self.assertTrue(b.notes)

    def test_unknown_keys_and_bad_values_are_errors(self):
        b = compute_brand({"colour": "#fff", "color": "blue-ish", "font_sans": "x; } body { display:none"})
        self.assertEqual(len(b.errors), 3)
        self.assertEqual(b.values["color"], "#0f95a1")

    @override_settings(ORCA={"BRAND": {"color": "#ffd400", "on_color": "#ffffff"}, "SKIN": "x"})
    def test_system_checks(self):
        ids = {m.id for m in checks.run_checks(tags=["orca"])}
        self.assertIn("orca.E001", ids)
        self.assertIn("orca.W001", ids)

    @override_settings(ORCA={"BRAND": {"primary": "#ffcc00", "primary_on": "#808080"}})
    def test_primary_contrast_adjustment_is_a_system_check_warning(self):
        warnings = [message for message in checks.run_checks(tags=["orca"]) if message.id == "orca.W001"]
        self.assertTrue(any("primary action fill" in message.msg for message in warnings))


class TemplateTagTests(SimpleTestCase):
    def render(self, src, **ctx):
        return Template("{% load orca %}" + src).render(Context(ctx))

    def test_icon(self):
        out = self.render('{% icon "search" %}')
        self.assertIn('aria-hidden="true"', out)
        self.assertIn("orca-icon", out)
        self.assertIn('aria-label="Close"', self.render('{% icon "close" label="Close" %}'))
        self.assertIn("<svg", self.render('{% icon "bell" size="l" %}'))

    def test_unknown_icon_raises_with_help(self):
        with self.assertRaisesMessage(KeyError, "python -m orca icons"):
            icons.svg("does-not-exist")

    def test_all_icons_render(self):
        for name in icons.names():
            self.assertIn("<svg", icons.svg(name))

    def test_head(self):
        out = self.render("{% orca_head %}")
        self.assertIn("orca/css/tokens.css", out)
        self.assertIn("--orca-brand-strong", out)

    def test_head_emits_custom_primary_tokens(self):
        with self.settings(ORCA={"BRAND": {"primary": "#ffd400", "primary_on": "#000000"}}):
            out = self.render("{% orca_head %}")
        brand = compute_brand({"primary": "#ffd400", "primary_on": "#000000"})
        for name, value in brand.css["light"].items():
            if name.startswith("--orca-primary"):
                self.assertIn(f"{name}: {value};", out)

    @override_settings(ORCA={"THEME": "dark"})
    def test_fixed_theme(self):
        self.assertIn('data-theme="dark"', self.render("{% orca_html_attrs %}"))
        self.assertNotIn("localStorage", self.render("{% orca_head %}"))

    def test_density(self):
        with self.settings(ORCA={}):  # the default, whatever the demo project sets
            self.assertNotIn("data-density", self.render("{% orca_html_attrs %}"))
            self.assertIn('data-density="dense"', self.render('{% orca_html_attrs density="dense" %}'))
        with self.settings(ORCA={"DENSITY": "dense"}):
            self.assertIn('data-density="dense"', self.render("{% orca_html_attrs %}"))
            self.assertNotIn("data-density", self.render('{% orca_html_attrs density="comfortable" %}'))
        with self.settings(ORCA={"DENSITY": "tiny"}):
            self.assertIn("orca.E004", [m.id for m in checks.run_checks(tags=["orca"])])
        css = (ROOT / "orca/static/orca/css/tokens.css").read_text()
        self.assertIn('[data-density="dense"]', css)
        # Dense only overrides tokens that exist, keeps text readable and leaves the touch minimum alone.
        names = {s.name for s in tokens.ALL_SCALES}
        self.assertEqual(sorted(set(tokens.DENSE) - names), [])
        self.assertNotIn("control-lg", tokens.DENSE)
        self.assertIn("0.875rem", tokens.DENSE["type-body"])

    def test_filters(self):
        self.assertEqual(self.render("{{ v|orca_duration }}", v=90), "1 h 30 min")
        self.assertEqual(self.render("{{ v|orca_duration }}", v=45), "45 min")
        self.assertEqual(self.render("{{ v|orca_duration }}", v=1500), "1 d 1 h")
        self.assertEqual(self.render("{{ v|orca_initials }}", v="Ada King Lovelace"), "AL")
        self.assertEqual(self.render("{{ v|orca_initials }}", v=""), "?")

    def test_timezones(self):
        out = self.render('{% orca_timezone_options "Europe/Paris" %}')
        self.assertIn('<option value="Europe/Paris" selected>Paris</option>', out)


class DocsSiteTests(SimpleTestCase):
    def test_removed_themes_element_is_not_available(self):
        self.assertEqual(self.client.get(reverse("orca:element", args=["themes"])).status_code, 404)

    def test_accordion_uses_plus_and_minus_markers(self):
        example = registry.get("accordion").examples[0][1]
        self.assertIn('<span class="orca-accordion__marker orca-accordion__marker--plus">{% icon "plus" size="xs" %}</span>', example)
        self.assertIn('<span class="orca-accordion__marker orca-accordion__marker--minus">{% icon "minus" size="xs" %}</span>', example)
        self.assertNotIn("chevron", example)
        self.assertIn(".orca-accordion summary .orca-accordion__marker--minus { display: none; }", CSS)
        self.assertIn("details[open] > summary .orca-accordion__marker--minus { display: inline-flex; }", CSS)
        self.assertIn("details[open] > summary .orca-accordion__marker--plus { display: none; }", CSS)

    def test_primitive_pages_use_only_the_requested_sections(self):
        for element in registry.all_elements("primitive"):
            if element.category == "foundations":
                continue
            with self.subTest(element=element.id):
                html = self.client.get(reverse("orca:element", args=[element.id])).content.decode()
                article = html[html.index('class="orca-blog__article"'):]
                section_titles = [
                    re.sub(r"\s+", " ", html_lib.unescape(re.sub(r"<[^>]*>", "", title))).strip()
                    for title in re.findall(
                        r'<h2\b[^>]*id="(?:example-h|definition-h|practices-h|references-h)"[^>]*>(.*?)</h2>',
                        article, re.S,
                    )
                ]
                self.assertEqual(section_titles, ["Example", "Definition", "Best practices", "References"])
                self.assertIn('<nav aria-label="Primitive pages">', article)
                references = re.search(
                    r'<section class="orca-table-card" aria-labelledby="references-h">(.*?)</section>', article, re.S
                ).group(1)
                reference_rows = re.findall(r"<tr>(.*?)</tr>", re.search(r"<table class=\"orca-table\">(.*?)</table>", references, re.S).group(1), re.S)
                reference_names = re.findall(
                    r'<th scope="row"><code class="orca-code">([^<]+)</code></th>', references
                )
                expected_references = [*element.classes, *(f"--orca-{name}" for name in element.tokens), *(api.name for api in element.apis)]
                self.assertEqual(reference_names, expected_references)
                self.assertEqual(len(reference_rows), len(expected_references) + 1)
                self.assertRegex(references, rf'<details>\s*<summary>{ACCORDION_MARKERS}View all {re.escape(element.name.lower())} references</summary>')
                self.assertNotRegex(references, r'<details\s+[^>]*\bopen\b')
                self.assertNotIn("Unresolved token", references)
                self.assertNotIn("Not available", references)
                for row in reference_rows[1:]:
                    with self.subTest(reference_row=row[:120]):
                        self.assertEqual(len(re.findall(r"<td\b", row)), 4)
                        self.assertNotIn("<td></td>", row)
                self.assertNotIn("Principles", references)
                self.assertNotIn("Guide items", references)
                self.assertNotIn("Related elements", references)
                practices = re.search(
                    r'<section class="orca-panel" aria-labelledby="practices-h">(.*?)</section>', article, re.S
                ).group(1)
                self.assertEqual(len(re.findall(r"<ul\b", practices)), 1)
                self.assertNotRegex(practices, r"<h[3-6]\b")
                if element.id not in {"heading", "page-subtitle"}:
                    labels = re.findall(r"<strong>(.*?)</strong>", practices)
                    self.assertEqual(labels, ["When to use:", "Avoid:", "Implementation and states:", "Accessibility:"])

                example_titles = element.example_list()
                example_headings = re.findall(r'<h3\b[^>]*id="ex-(\d+)-t"[^>]*>(.*?)</h3>', article, re.S)
                self.assertEqual([int(key) for key, _ in example_headings], list(range(1, len(example_titles) + 1)))
                self.assertEqual(
                    [html_lib.unescape(re.sub(r"<[^>]*>", "", title)).strip() for _, title in example_headings],
                    [title for title, _ in example_titles],
                )
                example_ids = re.findall(r'\bid="(ex-\d+-(?:tp|tc|pp|pc|code))"', article)
                self.assertEqual(len(example_ids), len(set(example_ids)))
                for number, (title, _) in enumerate(example_titles, start=1):
                    with self.subTest(example=number):
                        self.assertIn(
                            f'id="ex-{number}-tp" aria-controls="ex-{number}-pp" aria-selected="true">Preview',
                            article,
                        )
                        self.assertIn(
                            f'id="ex-{number}-tc" aria-controls="ex-{number}-pc" aria-selected="false"',
                            article,
                        )
                        self.assertIn(
                            f'id="ex-{number}-pp" aria-labelledby="ex-{number}-tp" tabindex="0"', article,
                        )
                        self.assertIn(
                            f'id="ex-{number}-pc" aria-labelledby="ex-{number}-tc" tabindex="0" hidden', article,
                        )
                        self.assertIn(f'role="tablist" aria-label="{html_lib.escape(title)}"', article)

    def test_primitive_practices_preserve_button_usage_states_and_accessibility(self):
        html = self.client.get(reverse("orca:element", args=["button"])).content.decode()
        practices = re.search(
            r'<section class="orca-panel" aria-labelledby="practices-h">(.*?)</section>', html, re.S
        ).group(1)
        visible_practices = html_lib.unescape(re.sub(r"<[^>]*>", "", practices))

        for guidance in (
            "one primary button per screen",
            "aria-busy=\"true\"",
            "disabled state with a clear reason",
            "Navigation: use a link",
            "The focus ring is drawn inside the button",
        ):
            with self.subTest(guidance=guidance):
                self.assertIn(guidance, visible_practices)

    def test_primitive_practices_use_orca_accessibility_commitment_when_no_specific_note_exists(self):
        html = self.client.get(reverse("orca:element", args=["muted-text"])).content.decode()
        practices = re.search(
            r'<section class="orca-panel" aria-labelledby="practices-h">(.*?)</section>', html, re.S
        ).group(1)

        self.assertIn("Every interactive element shows a 3px ring on keyboard focus; never removed.", practices)

    def test_primitive_page_navigation_follows_catalogue_order(self):
        primitives = [el for category in registry.categories("primitive") for el in registry.by_category(category.key)]

        for index, element in enumerate(primitives):
            with self.subTest(element=element.id):
                html = self.client.get(reverse("orca:element", args=[element.id])).content.decode()
                pager = re.search(r'<nav aria-label="Primitive pages">(.*?)</nav>', html, re.S).group(1)
                links = {
                    relation: (href, html_lib.unescape(label))
                    for href, relation, label in re.findall(
                        r'<a[^>]*href="([^"]+)" rel="(prev|next)">([^<]+)</a>', pager
                    )
                }
                previous = (
                    (reverse("orca:element", args=[primitives[index - 1].id]), primitives[index - 1].name)
                    if index else (reverse("orca:index"), "Primitives")
                )
                following = (
                    (reverse("orca:element", args=[primitives[index + 1].id]), primitives[index + 1].name)
                    if index + 1 < len(primitives) else None
                )

                self.assertEqual(links.get("prev"), previous)
                self.assertEqual(links.get("next"), following)

    def test_heading_best_practices_are_compact_and_use_one_list(self):
        element = registry.get("heading")
        html = self.client.get(reverse("orca:element", args=[element.id])).content.decode()
        article = html[html.index('class="orca-blog__article"'):]
        practices = re.search(r'<section class="orca-panel" aria-labelledby="practices-h">(.*?)</section>', article, re.S).group(1)
        visible_practices = re.sub(r"\s+", " ", html_lib.unescape(re.sub(r"<[^>]*>", "", practices)))

        self.assertEqual(len(re.findall(r"<ul\b", practices)), 1)
        self.assertNotRegex(practices, r"<h[3-6]\b")
        for guidance in (
            "Choose a heading level for document structure, not appearance",
            "use real <h1>–<h6> elements and do not skip levels",
            "Use one <h1> per page",
            "a style class changes appearance, not semantic level",
            ".orca-display",
            ".orca-page-title",
            ".orca-panel-title",
            "sentence case, without a final full stop",
        ):
            with self.subTest(guidance=guidance):
                self.assertIn(guidance, visible_practices)

        references = re.search(r'<section class="orca-table-card" aria-labelledby="references-h">(.*?)</section>', article, re.S).group(1)
        self.assertNotIn("Guide items", references)
        self.assertNotIn("Principles", references)
        self.assertNotIn("Related elements", references)
        self.assertNotIn(reverse("orca:element", args=["page-title"]), references)

    def test_heading_page_has_only_the_requested_sections_and_reuses_example_tabs(self):
        element = registry.get("heading")
        html = self.client.get(reverse("orca:element", args=[element.id])).content.decode()
        article = html[html.index('class="orca-blog__article"'):]
        section_titles = [
            re.sub(r"\s+", " ", html_lib.unescape(re.sub(r"<[^>]*>", "", title))).strip()
            for title in re.findall(
                r'<h2\b[^>]*id="(?:example-h|definition-h|practices-h|references-h)"[^>]*>(.*?)</h2>',
                article, re.S,
            )
        ]

        self.assertEqual(section_titles, ["Example", "Definition", "Best practices", "References"])
        self.assertIn('id="ex-1-pp"', article)
        self.assertIn('id="ex-1-pc"', article)
        self.assertIn(f'role="tablist" aria-label="{html_lib.escape(element.example_list()[0][0])}"', article)
        self.assertIn("Capacity report", article)
        self.assertIn("id: heading", html)
        self.assertIn(f"Source: {element.source}", html)

    def test_heading_references_are_complete_authoritative_and_collapsed(self):
        element = registry.get("heading")
        html = self.client.get(reverse("orca:element", args=[element.id])).content.decode()
        references = re.search(r'<section class="orca-table-card" aria-labelledby="references-h">(.*?)</section>', html, re.S).group(1)
        table = re.search(r'<table class="orca-table">(.*?)</table>', references, re.S).group(1)
        rows = re.findall(r"<tr>(.*?)</tr>", table, re.S)[1:]
        scales = {scale.name: scale for scale in tokens.ALL_SCALES}
        semantic = {token.name: token for token in tokens.semantic_tokens()}
        brand = compute_brand()
        reference_names = re.findall(r'<th scope="row"><code class="orca-code">([^<]+)</code></th>', table)

        self.assertIn('<h2 class="orca-panel-title" id="references-h">References</h2>', html)
        self.assertRegex(references, rf'<details>\s*<summary>{ACCORDION_MARKERS}View all heading \(h1–h6\) references</summary>')
        self.assertNotRegex(references, r'<details\s+[^>]*\bopen\b')
        self.assertEqual(reference_names, [*element.classes, *(f"--orca-{name}" for name in element.tokens)])
        self.assertEqual(len(rows), len(reference_names))
        for token_name in element.tokens:
            with self.subTest(token_name=token_name):
                row = next(row for row in rows if f"--orca-{token_name}</code>" in row)
                self.assertIn(f'<code class="orca-code">--orca-{token_name}</code>', row)
                if token_name in scales:
                    scale = scales[token_name]
                    self.assertIn(scale.usage, row)
                    self.assertIn(html_lib.escape(scale.value), row)
                    self.assertIn(html_lib.escape(tokens.DENSE.get(token_name, scale.value)), row)
                elif token_name in semantic:
                    definition = semantic[token_name]
                    self.assertIn(definition.usage, row)
                    self.assertIn(html_lib.escape(definition.light), row)
                    self.assertIn(html_lib.escape(definition.dark or definition.light), row)
                else:
                    css_name = f"--orca-{token_name}"
                    self.assertIn(css_name, tokens.BRAND_CSS_NAMES)
                    self.assertIn(html_lib.escape(brand.css["light"][css_name]), row)
                    self.assertIn(html_lib.escape(brand.css["dark"][css_name]), row)

        self.assertNotIn("Guide items", references)
        self.assertNotIn("Principles", references)
        self.assertNotIn("Related elements", references)
        for related_id in element.related:
            self.assertNotIn(reverse("orca:element", args=[related_id]), references)

    def test_heading_template_does_not_change_neighboring_primitive_pages(self):
        html = self.client.get(reverse("orca:element", args=["page-title"])).content.decode()
        references = re.search(r'<section class="orca-table-card" aria-labelledby="references-h">(.*?)</section>', html, re.S).group(1)

        self.assertIn(".orca-page-title", references)
        self.assertIn("--orca-type-page-title", references)
        self.assertIn("<details", references)
        self.assertIn('<section class="orca-panel" aria-labelledby="practices-h">', html)

    def test_page_subtitle_has_only_requested_sections_and_reuses_example_tabs(self):
        element = registry.get("page-subtitle")
        html = self.client.get(reverse("orca:element", args=[element.id])).content.decode()
        article = html[html.index('class="orca-blog__article"'):]
        section_titles = [
            re.sub(r"\s+", " ", html_lib.unescape(re.sub(r"<[^>]*>", "", title))).strip()
            for title in re.findall(
                r'<h2\b[^>]*id="(?:example-h|definition-h|practices-h|references-h)"[^>]*>(.*?)</h2>',
                article, re.S,
            )
        ]

        self.assertEqual(section_titles, ["Example", "Definition", "Best practices", "References"])
        self.assertIn('id="ex-1-pp"', article)
        self.assertIn('id="ex-1-pc"', article)
        self.assertIn(f'role="tablist" aria-label="{html_lib.escape(element.example_list()[0][0])}"', article)
        self.assertIn("Rules decide who gets an email", article)
        self.assertIn("id: page-subtitle", html)
        self.assertIn(f"Source: {element.source}", html)

    def test_page_subtitle_best_practices_are_compact_and_exhaustive_in_one_list(self):
        html = self.client.get(reverse("orca:element", args=["page-subtitle"])).content.decode()
        practices = re.search(
            r'<section class="orca-panel" aria-labelledby="practices-h">(.*?)</section>', html, re.S
        ).group(1)
        visible_practices = html_lib.unescape(re.sub(r"<[^>]*>", "", practices))

        self.assertEqual(len(re.findall(r"<ul\b", practices)), 1)
        self.assertNotRegex(practices, r"<h[3-6]\b")
        for guidance in (
            "Use a subtitle only when the page purpose is unclear",
            "scope or time range",
            "without repeating the title",
            "one complete sentence under 20 words",
            "full stop",
            "--orca-measure",
            "70ch",
            "Put longer instructions in the relevant help text",
        ):
            with self.subTest(guidance=guidance):
                self.assertIn(guidance, visible_practices)

    def test_page_subtitle_references_are_complete_authoritative_and_collapsed(self):
        element = registry.get("page-subtitle")
        html = self.client.get(reverse("orca:element", args=[element.id])).content.decode()
        references = re.search(
            r'<section class="orca-table-card" aria-labelledby="references-h">(.*?)</section>', html, re.S
        ).group(1)
        table = re.search(r'<table class="orca-table">(.*?)</table>', references, re.S).group(1)
        rows = re.findall(r"<tr>(.*?)</tr>", table, re.S)
        reference_names = re.findall(
            r'<th scope="row"><code class="orca-code">([^<]+)</code></th>', table
        )
        css_rule = re.search(r"\.orca-page-subtitle\s*\{([^}]*)\}", CSS).group(1)
        css_tokens = re.findall(r"var\(--orca-([a-z0-9-]+)\)", css_rule)
        catalogue_doc = (ROOT / "docs/primitives/text.md").read_text()
        subtitle_doc = re.search(r"(?m)^## Page subtitle\n(.*?)(?=^---\s*$|\Z)", catalogue_doc, re.S).group(1)
        documented_tokens = re.findall(
            r"`--orca-([a-z0-9-]+)`", re.search(r"(?m)^\*\*Tokens:\*\*(.*)$", subtitle_doc).group(1)
        )
        scales = {scale.name: scale for scale in tokens.ALL_SCALES}
        semantic = {token.name: token for token in tokens.semantic_tokens()}

        self.assertIn('<h2 class="orca-panel-title" id="references-h">References</h2>', html)
        self.assertRegex(references, rf'<details>\s*<summary>{ACCORDION_MARKERS}View all page subtitle references</summary>')
        self.assertNotRegex(references, r'<details\s+[^>]*\bopen\b')
        self.assertEqual(element.tokens, css_tokens)
        self.assertEqual(documented_tokens, css_tokens)
        self.assertEqual(reference_names, [*element.classes, *(f"--orca-{name}" for name in css_tokens)])
        self.assertEqual(len(rows), len(reference_names) + 1)

        class_row = next(row for row in rows if element.classes[0] in row)
        visible_class_row = html_lib.unescape(re.sub(r"<[^>]*>", "", class_row))
        self.assertIn(element.summary, visible_class_row)
        for guidance in (
            "orca-page-subtitle",
            "directly after the page title; muted, max 70ch.",
            "Under 20 words (W01). A full sentence ends with a full stop.",
        ):
            self.assertIn(guidance, visible_class_row)

        for token_name in css_tokens:
            with self.subTest(token=token_name):
                row = html_lib.unescape(next(row for row in rows if f"--orca-{token_name}</code>" in row))
                definition = scales.get(token_name) or semantic[token_name]
                self.assertIn(definition.usage, row)
                if token_name in scales:
                    self.assertIn(scales[token_name].value, row)
                    self.assertIn(tokens.DENSE.get(token_name, scales[token_name].value), row)
                else:
                    self.assertIn(definition.light, row)
                    self.assertIn(definition.dark or definition.light, row)

        self.assertNotIn("Principles", references)
        self.assertNotIn("Related elements", references)
        self.assertNotIn("Guide items", references)

    @override_settings(ORCA={"BRAND": {
        "name": "Atlas", "logo": "brand/atlas.svg", "favicon": "brand/atlas.ico",
        "color": "#356b9a", "primary": "#4e38a2", "accent": "#007b5e",
    }})
    def test_reference_values_use_custom_brand_settings_and_authoritative_registries(self):
        brand = compute_brand()

        def find_reference(element_id, name):
            html = self.client.get(reverse("orca:element", args=[element_id])).content.decode()
            references = re.search(
                r'<section class="orca-table-card" aria-labelledby="references-h">(.*?)</section>', html, re.S
            ).group(1)
            return html_lib.unescape(next(
                row for row in re.findall(r"<tr>(.*?)</tr>", references, re.S)
                if f'<th scope="row"><code class="orca-code">{name}</code></th>' in row
            ))

        primary = find_reference("button", "--orca-primary")
        self.assertIn(brand.css["light"]["--orca-primary"], primary)
        self.assertIn(brand.css["dark"]["--orca-primary"], primary)
        accent = find_reference("checkbox", "--orca-accent")
        self.assertIn(brand.css["light"]["--orca-accent"], accent)
        self.assertIn(brand.css["dark"]["--orca-accent"], accent)
        logo = find_reference("logo", "{% orca_logo %}")
        self.assertIn("logo=brand/atlas.svg", logo)
        self.assertIn("name=Atlas", logo)
        icons_row = find_reference("icon", "{% icon %}")
        self.assertIn("bell → notifications", icons_row)
        self.assertIn("xs=0.75rem", icons_row)
        chart_token = next(token for token in tokens.chart_tokens() if token.name == "chart-1")
        palette = dict(tokens.hue_scale())
        palette.update({f"gray-{step}": value for step, value in tokens.NEUTRAL})
        palette_name = re.fullmatch(r"var\(--orca-([a-z0-9-]+)\)", chart_token.light).group(1)
        chart_row = find_reference("swatch", "--orca-chart-1")
        self.assertIn(palette[palette_name], chart_row)
        status_row = find_reference("status-icon", "{% status_icon %}")
        self.assertIn("positive → success", status_row)
        timezone_row = find_reference("timezone-select", "{% orca_timezone_options %}")
        self.assertIn("UTC", timezone_row)
        self.assertIn("Europe/Paris", timezone_row)

    def test_page_subtitle_navigation_follows_catalogue_order_and_neighbors_stay_unchanged(self):
        primitives = [el for category in registry.categories("primitive") for el in registry.by_category(category.key)]
        index = next(i for i, element in enumerate(primitives) if element.id == "page-subtitle")
        html = self.client.get(reverse("orca:element", args=["page-subtitle"])).content.decode()
        pager = re.search(r'<nav aria-label="Primitive pages">(.*?)</nav>', html, re.S).group(1)
        links = {
            relation: (href, html_lib.unescape(label))
            for href, relation, label in re.findall(r'<a[^>]*href="([^"]+)" rel="(prev|next)">([^<]+)</a>', pager)
        }

        self.assertEqual(links["prev"], (reverse("orca:element", args=[primitives[index - 1].id]), primitives[index - 1].name))
        self.assertEqual(links["next"], (reverse("orca:element", args=[primitives[index + 1].id]), primitives[index + 1].name))

        for element_id in ("page-title", "section-title"):
            with self.subTest(neighbor=element_id):
                neighbor_html = self.client.get(reverse("orca:element", args=[element_id])).content.decode()
                self.assertIn('aria-labelledby="definition-h"', neighbor_html)
                self.assertNotIn("View all page subtitle references", neighbor_html)

    def test_simple_pages_use_requested_sections_examples_and_sidebar_pager(self):
        from orca.catalogue import levels
        from orca.views import _simple_js_references

        elements = [el for category in registry.categories("simple") for el in registry.by_category(category.key)]
        for index, element in enumerate(elements):
            with self.subTest(element=element.id):
                html = self.client.get(reverse("orca:element", args=[element.id])).content.decode()
                article = html[html.index('class="orca-blog__article"'):]
                section_titles = [
                    re.sub(r"\s+", " ", html_lib.unescape(re.sub(r"<[^>]*>", "", title))).strip()
                    for title in re.findall(
                        r'<h2\b[^>]*id="(?:example-h|definition-h|composition-h|practices-h|references-h)"[^>]*>(.*?)</h2>',
                        article, re.S,
                    )
                ]
                self.assertEqual(section_titles, ["Example", "Definition", "Composition", "Best practices", "References"])
                self.assertIn(f"id: {element.id}", html)
                self.assertIn(f"Source: {element.source}", html)

                expected_examples = [("Live preview", element.example_list()[0][1])] if element.preview else element.example_list()
                example_headings = re.findall(r'<h3\b[^>]*id="ex-(\d+)-t"[^>]*>(.*?)</h3>', article, re.S)
                self.assertEqual([int(key) for key, _ in example_headings], list(range(1, len(expected_examples) + 1)))
                self.assertEqual(
                    [html_lib.unescape(re.sub(r"<[^>]*>", "", title)).strip() for _, title in example_headings],
                    [title for title, _ in expected_examples],
                )
                example_ids = re.findall(r'\bid="(ex-\d+-(?:tp|tc|pp|pc|code))"', article)
                self.assertEqual(len(example_ids), len(set(example_ids)))
                for number, (title, _) in enumerate(expected_examples, start=1):
                    with self.subTest(example=number):
                        self.assertIn(
                            f'id="ex-{number}-tp" aria-controls="ex-{number}-pp" aria-selected="true">Preview', article,
                        )
                        self.assertIn(
                            f'id="ex-{number}-tc" aria-controls="ex-{number}-pc" aria-selected="false"', article,
                        )
                        self.assertIn(
                            f'id="ex-{number}-pp" aria-labelledby="ex-{number}-tp" tabindex="0"', article,
                        )
                        self.assertIn(
                            f'id="ex-{number}-pc" aria-labelledby="ex-{number}-tc" tabindex="0" hidden', article,
                        )
                        self.assertIn(f'role="tablist" aria-label="{html_lib.escape(title)}"', article)

                if element.server:
                    self.assertLess(article.index('aria-labelledby="server-h"'), article.index('id="definition-h"'))
                    self.assertIn('data-orca-copy="server-1"', article)
                    self.assertIn('id="server-1" data-orca-highlight="python"', article)
                needed = levels.needs(element)
                for hook in _simple_js_references(needed):
                    with self.subTest(hook=hook["attr"]):
                        self.assertIn(f'href="{hook["url"]}"', article)
                for tag in needed["tags"]:
                    with self.subTest(tag=tag):
                        self.assertIn(tag, article[article.index('id="references-h"'):])

                pager = re.search(r'<nav aria-label="Simple component pages">(.*?)</nav>', article, re.S)
                self.assertIsNotNone(pager)
                links = {
                    relation: (href, html_lib.unescape(label))
                    for href, relation, label in re.findall(
                        r'<a[^>]*href="([^"]+)" rel="(prev|next)">([^<]+)</a>', pager.group(1),
                    )
                }
                previous = (
                    (reverse("orca:element", args=[elements[index - 1].id]), elements[index - 1].name)
                    if index else (reverse("orca:simple"), "Simple components")
                )
                following = (
                    (reverse("orca:element", args=[elements[index + 1].id]), elements[index + 1].name)
                    if index + 1 < len(elements) else None
                )
                self.assertEqual(links.get("prev"), previous)
                self.assertEqual(links.get("next"), following)

    def test_complex_pages_use_requested_sections_examples_and_sidebar_pager(self):
        from orca.catalogue import levels

        elements = [element for category in registry.categories("complex") for element in registry.by_category(category.key)]
        for index, element in enumerate(elements):
            with self.subTest(element=element.id):
                response = self.client.get(reverse("orca:element", args=[element.id]))
                self.assertEqual(response.status_code, 200)
                html = response.content.decode()
                article = html[html.index('class="orca-blog__article"'):]
                section_titles = [
                    re.sub(r"\s+", " ", html_lib.unescape(re.sub(r"<[^>]*>", "", title))).strip()
                    for title in re.findall(
                        r'<h2\b[^>]*id="(?:example-h|definition-h|composition-h|practices-h|references-h)"[^>]*>(.*?)</h2>',
                        article, re.S,
                    )
                ]
                self.assertEqual(section_titles, ["Example", "Definition", "Composition", "Best practices", "References"])
                self.assertIn(f"id: {element.id}", html)
                self.assertIn(f"Source: {element.source}", html)

                expected_examples = [("Live preview", element.example_list()[0][1])] if element.preview else element.example_list()
                example_headings = re.findall(r'<h3\b[^>]*id="ex-(\d+)-t"[^>]*>(.*?)</h3>', article, re.S)
                self.assertEqual([int(key) for key, _ in example_headings], list(range(1, len(expected_examples) + 1)))
                self.assertEqual(
                    [html_lib.unescape(re.sub(r"<[^>]*>", "", title)).strip() for _, title in example_headings],
                    [title for title, _ in expected_examples],
                )
                example_ids = re.findall(r'\bid="(ex-\d+-(?:tp|tc|pp|pc|code))"', article)
                self.assertEqual(len(example_ids), len(set(example_ids)))
                for number, (title, _) in enumerate(expected_examples, start=1):
                    with self.subTest(example=number):
                        self.assertIn(
                            f'id="ex-{number}-tp" aria-controls="ex-{number}-pp" aria-selected="true">Preview', article,
                        )
                        self.assertIn(
                            f'id="ex-{number}-tc" aria-controls="ex-{number}-pc" aria-selected="false"', article,
                        )
                        self.assertIn(
                            f'id="ex-{number}-pp" aria-labelledby="ex-{number}-tp" tabindex="0"', article,
                        )
                        self.assertIn(
                            f'id="ex-{number}-pc" aria-labelledby="ex-{number}-tc" tabindex="0" hidden', article,
                        )
                        self.assertIn(f'role="tablist" aria-label="{html_lib.escape(title)}"', article)

                if element.server:
                    self.assertIn('aria-labelledby="server-h"', article)
                    for number, _ in enumerate(element.server, start=1):
                        self.assertIn(f'data-orca-copy="server-{number}"', article)
                        self.assertIn(f'id="server-{number}" data-orca-highlight="python"', article)
                if element.template or element.blocks or element.context:
                    definition = re.search(
                        r'<section class="orca-panel" aria-labelledby="definition-h">(.*?)</section>', article, re.S,
                    ).group(1)
                    self.assertIn("Template details", definition)

                references = article[article.index('id="references-h"'):]
                rendered = " ".join(render_snippet(code) for _, code in element.example_list())
                needed = levels.needs(element, rendered_markup=rendered)
                table = re.search(r'<table class="orca-table">(.*?)</table>', references, re.S).group(1)
                reference_names = [
                    html_lib.unescape(name)
                    for name in re.findall(r'<th scope="row"><code class="orca-code">(.*?)</code></th>', table, re.S)
                ]
                for hook in needed["js"]:
                    with self.subTest(hook=hook):
                        self.assertIn(hook, reference_names)
                for tag in needed["tags"]:
                    with self.subTest(tag=tag):
                        self.assertTrue(any(name.startswith(f"{{% {tag}") for name in reference_names))
                if needed["server"] and element.server:
                    self.assertIn("Server code", reference_names)

                pager = re.search(r'<nav aria-label="Complex component pages">(.*?)</nav>', article, re.S)
                self.assertIsNotNone(pager)
                links = {
                    relation: (href, html_lib.unescape(label))
                    for href, relation, label in re.findall(
                        r'<a[^>]*href="([^"]+)" rel="(prev|next)">([^<]+)</a>', pager.group(1),
                    )
                }
                previous = (
                    (reverse("orca:element", args=[elements[index - 1].id]), elements[index - 1].name)
                    if index else (reverse("orca:complex"), "Complex components")
                )
                following = (
                    (reverse("orca:element", args=[elements[index + 1].id]), elements[index + 1].name)
                    if index + 1 < len(elements) else None
                )
                self.assertEqual(links.get("prev"), previous)
                self.assertEqual(links.get("next"), following)

    def test_simple_composition_has_recursive_text_links_multiplicity_and_accessible_diagrams(self):
        from orca import anatomy, composition

        level_names = {"primitive": "primitive", "simple": "simple component", "complex": "complex component", "template": "page template"}
        elements = [el for category in registry.categories("simple") for el in registry.by_category(category.key)]
        for element in elements:
            with self.subTest(element=element.id):
                html = self.client.get(reverse("orca:element", args=[element.id])).content.decode()
                section = re.search(
                    r'<section class="orca-panel" aria-labelledby="composition-h">(.*?)</section>', html, re.S,
                ).group(1)
                self.assertIn("Part counts describe the examples, not universal constraints.", section)
                self.assertIn('id="composition-parts-h">Direct and nested parts</h3>', section)
                diagram = section.find('role="region" aria-label="Composition diagram')
                parts_html = section if diagram == -1 else section[:diagram]

                def check_edges(whole_id, ancestors=frozenset({element.id})):
                    for part_id in registry.get(whole_id).uses:
                        if registry.get(part_id) is None or part_id in ancestors:
                            continue
                        part = registry.get(part_id)
                        self.assertIn(f'href="{reverse("orca:element", args=[part.id])}">{part.name}</a>', parts_html)
                        self.assertIn(
                            f"({level_names[part.level]}; multiplicity {anatomy.multiplicity(whole_id, part.id)} in examples)",
                            parts_html,
                        )
                        check_edges(part.id, ancestors | {part_id})

                check_edges(element.id)
                if element.uses:
                    self.assertNotEqual(diagram, -1)
                    self.assertIn('tabindex="0" role="region" aria-label="Composition diagram', section)
                    self.assertIn('role="img" aria-labelledby="comp-title comp-desc"', section)
                    self.assertIn(f"UML class diagram: composition of {element.name}", section)
                else:
                    self.assertIn("No composition diagram is available", section)

                text_links = set(re.findall(r'<a class="orca-link" href="([^"]+)">', parts_html))
                expected_links = {reverse("orca:element", args=[part.id]) for part in composition.parts(element.id)}
                self.assertEqual(text_links, expected_links)

        page_head = self.client.get(reverse("orca:element", args=["page-head"])).content.decode()
        page_head_section = re.search(
            r'<section class="orca-panel" aria-labelledby="composition-h">(.*?)</section>', page_head, re.S,
        ).group(1)
        self.assertIn("multiplicity 0..1 in examples", page_head_section)
        self.assertIn("multiplicity 0..* in examples", page_head_section)

        repeated = self.client.get(reverse("orca:element", args=["form-grid"])).content.decode()
        self.assertIn("multiplicity 1..* in examples", repeated)

        deep = self.client.get(reverse("orca:element", args=["video-grid"])).content.decode()
        deep_section = re.search(
            r'<section class="orca-panel" aria-labelledby="composition-h">(.*?)</section>', deep, re.S,
        ).group(1)
        self.assertGreaterEqual(deep_section.count("<ul"), 4)

    def test_simple_best_practices_are_one_comprehensive_list(self):
        elements = [el for category in registry.categories("simple") for el in registry.by_category(category.key)]
        expected_labels = ["When to use", "Avoid", "Implementation and states", "Accessibility"]
        for element in elements:
            with self.subTest(element=element.id):
                html = self.client.get(reverse("orca:element", args=[element.id])).content.decode()
                practices = re.search(
                    r'<section class="orca-panel" aria-labelledby="practices-h">(.*?)</section>', html, re.S,
                ).group(1)
                self.assertEqual(len(re.findall(r"<ul\b", practices)), 1)
                self.assertNotRegex(practices, r"<h[3-6]\b")
                labels = re.findall(r"<strong>(.*?):</strong>", practices)
                self.assertEqual(labels, expected_labels)
                self.assertEqual(len(re.findall(r"<li\b", practices)), 4)

        representative_guidance = {
            "form-field": "Django forms:",
            "two-column-grid": "exactly two children",
            "alert": "Never rely on colour alone",
            "plan-filter-bar": "removable chips with 'Clear all'",
        }
        for element_id, guidance in representative_guidance.items():
            with self.subTest(element=element_id):
                html = self.client.get(reverse("orca:element", args=[element_id])).content.decode()
                practices = re.search(
                    r'<section class="orca-panel" aria-labelledby="practices-h">(.*?)</section>', html, re.S,
                ).group(1)
                visible = html_lib.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]*>", "", practices)))
                self.assertIn(guidance, visible)

    def test_complex_composition_has_linked_parts_example_counts_and_accessible_diagrams(self):
        from orca import anatomy, composition

        elements = [el for category in registry.categories("complex") for el in registry.by_category(category.key)]
        for element in elements:
            with self.subTest(element=element.id):
                html = self.client.get(reverse("orca:element", args=[element.id])).content.decode()
                section = re.search(
                    r'<section class="orca-panel" aria-labelledby="composition-h">(.*?)</section>', html, re.S,
                ).group(1)
                self.assertIn("Part counts describe the examples, not universal constraints.", section)
                self.assertIn('id="composition-parts-h">Direct and nested parts</h3>', section)
                diagram = section.find('role="region" aria-label="Composition diagram')
                parts_html = section if diagram == -1 else section[:diagram]
                part_ids = {part.id for part in composition.parts(element.id)}
                expected_links = {reverse("orca:element", args=[part_id]) for part_id in part_ids}
                text_links = set(re.findall(r'<a class="orca-link" href="([^"]+)">', parts_html))
                self.assertEqual(text_links, expected_links)

                edge_count = 0
                for whole_id in [element.id, *part_ids]:
                    whole = registry.get(whole_id)
                    for part_id in whole.uses:
                        part = registry.get(part_id)
                        if part is None:
                            continue
                        edge_count += 1
                        with self.subTest(whole=whole_id, part=part_id):
                            self.assertIn(
                                f'href="{reverse("orca:element", args=[part.id])}">{part.name}</a>', parts_html,
                            )
                            self.assertIn(
                                f"({('primitive' if part.level == 'primitive' else part.level + ' component')}; "
                                f"multiplicity {anatomy.multiplicity(whole_id, part.id)} in examples)",
                                parts_html,
                            )
                self.assertEqual(len(re.findall(r"<li\b", parts_html)), edge_count)

                if element.uses:
                    self.assertNotEqual(diagram, -1)
                    self.assertIn('tabindex="0" role="region" aria-label="Composition diagram', section)
                    self.assertIn('role="img" aria-labelledby="comp-title comp-desc"', section)
                    self.assertIn(f"UML class diagram: composition of {element.name}", section)
                else:
                    self.assertIn("This is an atomic component with no ORCA parts.", section)
                    self.assertIn("No diagram is drawn because this component has no parts.", section)
                    self.assertEqual(element.id, "sparkline")

    def test_complex_best_practices_are_one_comprehensive_list(self):
        elements = [el for category in registry.categories("complex") for el in registry.by_category(category.key)]
        expected_labels = ["When to use", "Avoid", "Implementation and states", "Accessibility"]
        for element in elements:
            with self.subTest(element=element.id):
                html = self.client.get(reverse("orca:element", args=[element.id])).content.decode()
                practices = re.search(
                    r'<section class="orca-panel" aria-labelledby="practices-h">(.*?)</section>', html, re.S,
                ).group(1)
                self.assertEqual(len(re.findall(r"<ul\b", practices)), 1)
                self.assertNotRegex(practices, r"<h[3-6]\b")
                labels = re.findall(r"<strong>(.*?):</strong>", practices)
                self.assertEqual(labels, expected_labels)
                self.assertEqual(len(re.findall(r"<li\b", practices)), 4)

        representative_guidance = {
            "bar-chart": "Never write Chart.js configuration yourself",
            "month-calendar": "Each day is a link or cell labelled with its full date and event count",
            "dialog": "Focus moves into the dialog and returns to the opener when it closes",
            "kanban-board": "each card has a 'Move to' menu",
        }
        for element_id, guidance in representative_guidance.items():
            with self.subTest(element=element_id):
                html = self.client.get(reverse("orca:element", args=[element_id])).content.decode()
                practices = re.search(
                    r'<section class="orca-panel" aria-labelledby="practices-h">(.*?)</section>', html, re.S,
                ).group(1)
                visible = html_lib.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]*>", "", practices)))
                self.assertIn(guidance, visible)

    def test_complex_reference_disclosures_cover_all_catalogue_and_integration_rows(self):
        from orca.catalogue import levels

        elements = [el for category in registry.categories("complex") for el in registry.by_category(category.key)]
        expected_headers = ["Reference", "Kind", "Usage and description", "Light / comfortable", "Dark / dense"]
        scales = {scale.name: scale for scale in tokens.ALL_SCALES}
        semantic = {token.name: token for token in tokens.semantic_tokens()}
        raw_palette = {f"gray-{step}": value for step, value in tokens.NEUTRAL}
        raw_palette.update(dict(tokens.hue_scale()))
        brand = compute_brand()

        def display_value(value):
            match = re.fullmatch(r"var\(--orca-([a-z0-9-]+)\)", value.strip())
            return raw_palette.get(match.group(1), value) if match else value

        for element in elements:
            with self.subTest(element=element.id):
                response = self.client.get(reverse("orca:element", args=[element.id]))
                self.assertEqual(response.status_code, 200)
                html = response.content.decode()
                section = re.search(
                    r'<section class="orca-table-card" aria-labelledby="references-h">(.*?)</section>', html, re.S,
                ).group(1)
                self.assertIn('id="references-h">References</h2>', section)
                details = re.search(r"<details([^>]*)>", section)
                self.assertIsNotNone(details)
                self.assertNotIn("open", details.group(1).split())
                headers = re.findall(r'<th scope="col">(.*?)</th>', section)
                self.assertEqual(headers, expected_headers)
                table = re.search(r'<table class="orca-table">(.*?)</table>', section, re.S).group(1)
                rows = {}
                row_names = []
                for row in re.findall(r"<tr>(.*?)</tr>", table, re.S):
                    name = re.search(r'<th scope="row"><code class="orca-code">(.*?)</code></th>', row, re.S)
                    if not name:
                        continue
                    name = html_lib.unescape(name.group(1))
                    row_names.append(name)
                    cells = re.findall(r"<td(?:\s[^>]*)?>(.*?)</td>", row, re.S)
                    rows[name] = [
                        html_lib.unescape(re.sub(r"<[^>]*>", "", cell)).strip() for cell in cells
                    ]

                needed = levels.needs(element, rendered_markup=" ".join(render_snippet(code) for _, code in element.example_list()))
                required = {
                    *element.classes,
                    *(f"--orca-{token}" for token in element.tokens),
                    *(api.name for api in element.apis),
                    *needed["js"],
                    *(function["name"] for function in needed["functions"]),
                    *(event["name"] for event in needed["events"]),
                }
                if needed["server"]:
                    required.add("Server code")
                self.assertTrue(required <= rows.keys(), f"missing rows: {sorted(required - rows.keys())}")
                self.assertEqual(len(row_names), len(set(row_names)), "reference names should not be duplicated")
                for name, cells in rows.items():
                    with self.subTest(reference=name):
                        self.assertEqual(len(cells), 4)
                        self.assertGreater(len(cells[1]), 10)

                token_rows = {
                    name for name, cells in rows.items()
                    if cells[0].startswith(("Scale", "Semantic", "Brand token", "Raw palette", "Unresolved token"))
                }
                self.assertEqual(token_rows, {f"--orca-{token}" for token in element.tokens})
                for name in token_rows:
                    token_name = name.removeprefix("--orca-")
                    cells = rows[name]
                    if token_name in scales:
                        expected = [scales[token_name].value, tokens.DENSE.get(token_name, scales[token_name].value)]
                    elif name in tokens.BRAND_CSS_NAMES:
                        expected = [brand.css["light"][name], brand.css["dark"][name]]
                    elif token_name in semantic:
                        token = semantic[token_name]
                        expected = [display_value(token.light), display_value(token.dark or token.light)]
                    elif token_name in raw_palette:
                        expected = [raw_palette[token_name], raw_palette[token_name]]
                    else:
                        expected = ["Unresolved", "Unresolved"]
                    self.assertEqual(cells[2:], expected)

                for tag in needed["tags"]:
                    self.assertTrue(any(name.startswith(f"{{% {tag}") for name in rows))
                for unresolved_group in needed["unresolved"].values():
                    for unresolved_name in unresolved_group:
                        display_name = f"{{% {unresolved_name} %}}" if unresolved_name.startswith("orca_") else unresolved_name
                        self.assertIn(display_name, rows)

    def test_complex_reference_values_follow_custom_brand_settings(self):
        element = next(
            el for el in registry.all_elements("complex")
            if any(token in {name.removeprefix("--orca-") for name in tokens.BRAND_CSS_NAMES} for token in el.tokens)
        )
        brand_settings = {"color": "#4f46e5", "accent": "#008b8b"}
        with self.settings(ORCA={"BRAND": brand_settings}):
            html = self.client.get(reverse("orca:element", args=[element.id])).content.decode()
            brand = compute_brand(brand_settings)
        section = re.search(
            r'<section class="orca-table-card" aria-labelledby="references-h">(.*?)</section>', html, re.S,
        ).group(1)
        for token in element.tokens:
            name = f"--orca-{token}"
            if name not in tokens.BRAND_CSS_NAMES:
                continue
            row = next(row for row in re.findall(r"<tr>(.*?)</tr>", section, re.S)
                       if f'<th scope="row"><code class="orca-code">{name}</code></th>' in row)
            values = [html_lib.unescape(re.sub(r"<[^>]*>", "", cell)).strip()
                      for cell in re.findall(r"<td(?:\s[^>]*)?>(.*?)</td>", row, re.S)]
            self.assertEqual(values[2:], [brand.css["light"][name], brand.css["dark"][name]])

    def test_complex_css_api_values_and_template_tag_signatures_are_authoritative(self):
        import inspect

        from orca.templatetags.orca import register

        raw_palette = {f"gray-{step}": value for step, value in tokens.NEUTRAL}
        raw_palette.update(dict(tokens.hue_scale()))

        def find_row(html, name):
            section = re.search(
                r'<section class="orca-table-card" aria-labelledby="references-h">(.*?)</section>', html, re.S,
            ).group(1)
            row = next(
                row for row in re.findall(r"<tr>(.*?)</tr>", section, re.S)
                if (match := re.search(r'<th scope="row"><code class="orca-code">(.*?)</code></th>', row, re.S))
                and html_lib.unescape(match.group(1)) == name
            )
            cells = [html_lib.unescape(re.sub(r"<[^>]*>", "", cell)).strip()
                     for cell in re.findall(r"<td(?:\s[^>]*)?>(.*?)</td>", row, re.S)]
            return cells

        for element in registry.all_elements("complex"):
            html = self.client.get(reverse("orca:element", args=[element.id])).content.decode()
            for api in element.apis:
                with self.subTest(element=element.id, api=api.name):
                    cells = find_row(html, api.name)
                    self.assertGreater(len(cells[1]), 10)
                    source = api.source
                    if source.startswith("template-tag:"):
                        tag = source.removeprefix("template-tag:")
                        self.assertIn(tag, register.tags)
                        self.assertEqual(cells[0], "Template tag")
                        self.assertEqual(cells[1], api.description)
                        signature = inspect.signature(register.tags[tag])
                        for parameter in signature.parameters:
                            self.assertIn(parameter, api.name)
                        self.assertEqual(cells[2:], [
                            "See the registered tag signature and description for supported arguments and values.",
                            "Not theme- or density-specific.",
                        ])
                    elif api.name.startswith("--orca-"):
                        self.assertEqual(cells[1], api.description)
                        if source == "percentage":
                            expected = ["0–100 percent", "Not applicable"]
                        elif source == "fraction":
                            expected = ["Fraction from 0 to 1; see the description for the default.", "Not applicable"]
                        elif source == "css-length":
                            expected = ["Any valid CSS length; unset means no maximum.", "Not applicable"]
                        elif source == "positive-integer":
                            expected = ["Positive integer; see the default in the description.", "Not applicable"]
                        elif source == "ratio":
                            expected = [
                                "Positive width / height ratio; for example, 5 / 4. Presets: 1 / 1, 4 / 3, 3 / 2, 16 / 9, 21 / 9, 3 / 4.",
                                "Not applicable",
                            ]
                        elif source == "palette-values":
                            expected = [
                                "; ".join(f"{name}: {value}" for name, value in raw_palette.items()),
                                "Same raw palette values in both themes and densities.",
                            ]
                        elif source == "chart-values":
                            expected = [
                                "; ".join(
                                    f"{token.name}: {raw_palette.get(token.light.removeprefix('var(--orca-').removesuffix(')'), token.light)}"
                                    for token in tokens.chart_tokens() if token.name.startswith("chart-")
                                ),
                                "; ".join(
                                    f"{token.name}: {raw_palette.get((token.dark or token.light).removeprefix('var(--orca-').removesuffix(')'), token.dark or token.light)}"
                                    for token in tokens.chart_tokens() if token.name.startswith("chart-")
                                ),
                            ]
                        elif source == "unresolved-css":
                            expected = [
                                "Unresolved custom-property value; confirm its supported value before using it.",
                                "Unresolved",
                            ]
                        else:
                            self.fail(f"No authoritative values documented for CSS API source {source!r}")
                        self.assertEqual(cells[2:], expected)

    def test_complex_reference_builder_surfaces_unresolved_names(self):
        from copy import copy
        from orca.catalogue import levels
        from orca.views import _complex_reference_rows

        element = copy(registry.get("bar-chart"))
        element.classes = []
        element.tokens = ["unlisted-token"]
        element.apis = []
        element.how = [*element.how, "`data-orca-missing` `{% orca_missing %}` `ORCA.missing()` `orca:missing`"]
        needs = levels.needs(element)
        rows = {
            row["name"]: row for row in _complex_reference_rows(element, compute_brand(), needs)
        }
        expected = {
            "--orca-unlisted-token": "Unresolved token",
            "{% orca_missing %}": "Unresolved template tag",
            "data-orca-missing": "Unresolved JavaScript hook",
            "ORCA.missing": "Unresolved JavaScript function",
            "orca:missing": "Unresolved JavaScript event",
        }
        for name, kind in expected.items():
            with self.subTest(reference=name):
                self.assertEqual(rows[name]["kind"], kind)
                self.assertEqual((rows[name]["light"], rows[name]["dark"]), ("Unresolved", "Unresolved"))

    def test_simple_reference_disclosures_cover_catalogue_and_integrations(self):
        from orca.catalogue import levels

        elements = [el for category in registry.categories("simple") for el in registry.by_category(category.key)]
        expected_headers = ["Reference", "Kind", "Usage and description", "Light / comfortable", "Dark / dense"]
        for element in elements:
            with self.subTest(element=element.id):
                html = self.client.get(reverse("orca:element", args=[element.id])).content.decode()
                section = re.search(
                    r'<section class="orca-table-card" aria-labelledby="references-h">(.*?)</section>', html, re.S,
                ).group(1)
                details = re.search(r"<details([^>]*)>", section)
                self.assertIsNotNone(details)
                self.assertNotIn("open", details.group(1).split())
                self.assertIn('id="references-h">References</h2>', section)
                headers = re.findall(r'<th scope="col">(.*?)</th>', section)
                self.assertEqual(headers, expected_headers)
                table = re.search(r'<table class="orca-table">(.*?)</table>', section, re.S).group(1)
                names = [html_lib.unescape(name) for name in re.findall(
                    r'<th scope="row"><code class="orca-code">(.*?)</code></th>', table,
                )]
                needed = levels.needs(element)
                expected_names = [*element.classes, *(f"--orca-{token}" for token in element.tokens),
                                  *(api.name for api in element.apis), *needed["js"]]
                if needed["server"]:
                    expected_names.append("Server code")
                self.assertEqual(names, expected_names)
                body = re.search(r"<tbody>(.*?)</tbody>", table, re.S).group(1)
                rows = re.findall(r"<tr>(.*?)</tr>", body, re.S)
                for class_name, row in zip(element.classes, rows):
                    cells = re.findall(r"<td(?:\s[^>]*)?>(.*?)</td>", row, re.S)
                    usage = html_lib.unescape(re.sub(r"<[^>]*>", "", cells[1])).strip()
                    self.assertGreater(len(usage), 10)
                    self.assertNotEqual(usage, element.summary)
                for tag in needed["tags"]:
                    self.assertIn(f"{{% {tag} %}}", names)

        alert = self.client.get(reverse("orca:element", args=["alert"])).content.decode()
        alert_section = re.search(
            r'<section class="orca-table-card" aria-labelledby="references-h">(.*?)</section>', alert, re.S,
        ).group(1)
        alert_rows = {
            html_lib.unescape(name): html_lib.unescape(re.sub(r"<[^>]*>", "", usage))
            for name, usage in re.findall(
                r'<th scope="row"><code class="orca-code">(.*?)</code></th>\s*<td>.*?</td>\s*<td>(.*?)</td>',
                alert_section, re.S,
            )
        }
        self.assertIn("negative", alert_rows[".orca-alert--negative"].lower())
        self.assertIn("data-orca-dismiss", alert_rows)

    def test_simple_reference_values_follow_tokens_and_custom_brand_settings(self):
        from orca.catalogue import levels

        def find_reference(element_id, name):
            html = self.client.get(reverse("orca:element", args=[element_id])).content.decode()
            references = re.search(
                r'<section class="orca-table-card" aria-labelledby="references-h">(.*?)</section>', html, re.S,
            ).group(1)
            row = next(row for row in re.findall(r"<tr>(.*?)</tr>", references, re.S)
                       if f'<th scope="row"><code class="orca-code">{name}</code></th>' in row)
            return [html_lib.unescape(re.sub(r"<[^>]*>", "", cell)).strip()
                    for cell in re.findall(r"<td(?:\s[^>]*)?>(.*?)</td>", row, re.S)]

        scale = next(scale for scale in tokens.ALL_SCALES if scale.name in registry.get("form-field").tokens)
        scale_row = find_reference("form-field", f"--orca-{scale.name}")
        self.assertEqual(scale_row[2:], [scale.value, tokens.DENSE.get(scale.name, scale.value)])

        negative = next(token for token in tokens.semantic_tokens() if token.name == "negative")
        semantic_row = find_reference("alert", "--orca-negative")
        self.assertEqual(semantic_row[2:], [negative.light, negative.dark or negative.light])

        brand_element = next(el for el in registry.all_elements("simple") if "brand" in el.tokens)
        brand_name = "--orca-brand"
        brand_settings = {"color": "#4f46e5", "accent": "#008b8b"}
        with self.settings(ORCA={"BRAND": brand_settings}):
            brand = compute_brand()
            brand_row = find_reference(brand_element.id, brand_name)
        self.assertEqual(brand_row[2:], [brand.css["light"][brand_name], brand.css["dark"][brand_name]])

        from copy import copy
        from orca.views import _simple_reference_rows

        unresolved = copy(registry.get("alert"))
        unresolved.classes = []
        unresolved.tokens = ["unlisted-token"]
        unresolved.apis = []
        row = next(row for row in _simple_reference_rows(unresolved, compute_brand(), levels.needs(unresolved))
                   if row["name"] == "--orca-unlisted-token")
        self.assertEqual((row["kind"], row["light"], row["dark"]), ("Unresolved token", "Unresolved", "Unresolved"))

    def test_pages(self):
        for name in ("index", "simple", "complex", "templates", "tokens", "icons", "javascript", "catalogue-json"):
            with self.subTest(name=name):
                self.assertEqual(self.client.get(reverse(f"orca:{name}")).status_code, 200)

    def test_color_palette_page_has_requested_sections(self):
        html = self.client.get(reverse("orca:element", args=["color-palette"])).content.decode()
        article = html[html.index('class="orca-blog__article"'):]
        section_ids = re.findall(r'<h2[^>]*id="([^"]+)"', article)

        self.assertEqual(section_ids, ["ex-1-t", "definition-h", "practices-h", "references-h"])
        self.assertIn('id="ex-1-pp"', article)
        self.assertIn('id="ex-1-pc"', article)
        self.assertIn("--orca-gray-0", article)
        self.assertIn("--orca-red-100", article)
        self.assertIn("--orca-chart-1", article)
        self.assertIn("--orca-heat-0", article)
        self.assertIn('<th scope="col">Usage</th>', article)
        self.assertIn('<th scope="col">Description</th>', article)
        self.assertIn('<th scope="row">', article)
        self.assertIn(reverse("orca:tokens"), article)
        self.assertIn(reverse("orca:element", args=["semantic-colors"]), article)

    def test_color_palette_references_cover_every_raw_and_data_token(self):
        html = self.client.get(reverse("orca:element", args=["color-palette"])).content.decode()
        table = re.search(r'<section class="orca-table-card" aria-labelledby="references-h">.*?</table>', html, re.S).group()
        referenced_names = re.findall(r'<th scope="row">.*?<code class="orca-code">([^<]+)</code>.*?</th>', table, re.S)
        expected_names = [f"--orca-gray-{step}" for step, _ in tokens.NEUTRAL]
        expected_names += [f"--orca-{name}" for name, _ in tokens.hue_scale()]
        expected_names += [f"--orca-{token.name}" for token in tokens.chart_tokens()]

        self.assertEqual(referenced_names, expected_names)
        self.assertEqual(len(re.findall(r"<tr>", table)), len(expected_names) + 3)
        for name, value in [*tokens.NEUTRAL, *tokens.hue_scale()]:
            with self.subTest(palette_token=name):
                self.assertIn(f"({value})", table)
        for token in tokens.chart_tokens():
            with self.subTest(token=token.name):
                self.assertIn(f"Light theme source: <code class=\"orca-code\">{token.light}</code>", table)
                self.assertIn(f"dark theme source: <code class=\"orca-code\">{token.dark or token.light}</code>", table)

    def test_color_palette_references_are_collapsible(self):
        html = self.client.get(reverse("orca:element", args=["color-palette"])).content.decode()
        references = re.search(r'<section class="orca-table-card" aria-labelledby="references-h">.*?</section>', html, re.S).group()

        self.assertIn('<h2 class="orca-panel-title" id="references-h">References</h2>', references)
        self.assertRegex(references, rf'<details>\s*<summary>{ACCORDION_MARKERS}View all colour references</summary>')
        self.assertNotRegex(references, r'<details\s+[^>]*\bopen\b')
        self.assertIn('<table class="orca-table">', references)

    def test_color_palette_pager_follows_primitive_sidebar_order(self):
        from orca.views import _primitive_neighbors

        primitives = [el for category in registry.categories("primitive") for el in registry.by_category(category.key)]
        index = next(i for i, el in enumerate(primitives) if el.id == "color-palette")
        expected_previous = (
            (reverse("orca:element", args=[primitives[index - 1].id]), primitives[index - 1].name)
            if index else (reverse("orca:index"), "Primitives")
        )
        expected_next = (
            (reverse("orca:element", args=[primitives[index + 1].id]), primitives[index + 1].name)
            if index + 1 < len(primitives) else None
        )
        html = self.client.get(reverse("orca:element", args=["color-palette"])).content.decode()
        pager = re.search(r'<nav aria-label="Primitive pages">(.*?)</nav>', html, re.S).group(1)
        links = {
            relation: (href, html_lib.unescape(label))
            for href, relation, label in re.findall(r'<a[^>]*href="([^"]+)" rel="(prev|next)">([^<]+)</a>', pager)
        }

        self.assertEqual(links.get("prev"), expected_previous)
        if expected_next is None:
            self.assertNotIn("next", links)
        else:
            self.assertEqual(links.get("next"), expected_next)
        for href, _ in links.values():
            self.assertEqual(self.client.get(href).status_code, 200)
        self.assertIsNone(_primitive_neighbors(primitives[-1].id)[1])

    def test_semantic_colors_page_has_requested_sections(self):
        html = self.client.get(reverse("orca:element", args=["semantic-colors"])).content.decode()
        article = html[html.index('class="orca-blog__article"'):]
        section_ids = re.findall(r'<h2[^>]*id="([^"]+)"', article)

        self.assertEqual(section_ids, ["ex-1-t", "definition-h", "practices-h", "references-h"])
        self.assertIn('id="ex-1-pp"', article)
        self.assertIn('id="ex-1-pc"', article)
        self.assertIn("--orca-text-muted", article)
        self.assertIn('href="' + reverse("orca:tokens") + '"', article)
        self.assertIn('href="' + reverse("orca:element", args=["color-palette"]) + '"', article)
        self.assertIn('settings.ORCA["BRAND"]', article)

    def test_semantic_colors_references_cover_every_semantic_and_data_token(self):
        html = self.client.get(reverse("orca:element", args=["semantic-colors"])).content.decode()
        table = re.search(r'<section class="orca-table-card" aria-labelledby="references-h">.*?</table>', html, re.S).group()
        referenced_names = re.findall(r'<th scope="row">.*?<code class="orca-code">([^<]+)</code>.*?</th>', table, re.S)
        expected_tokens = tokens.semantic_tokens()

        self.assertEqual(referenced_names, [f"--orca-{token.name}" for token in expected_tokens])
        self.assertEqual(len(re.findall(r"<tr>", table)), len(expected_tokens) + 1)
        self.assertIn('<th scope="col">Usage</th>', table)
        self.assertIn('<th scope="col">Light default</th>', table)
        self.assertIn('<th scope="col">Dark default</th>', table)
        rows = re.findall(r"<tr>(.*?)</tr>", table, re.S)
        for token in expected_tokens:
            with self.subTest(token=token.name):
                row = html_lib.unescape(next(row for row in rows if f"--orca-{token.name}</code>" in row))
                self.assertIn(token.group, row)
                self.assertIn(token.usage, row)
                self.assertIn(token.light, row)
                self.assertIn(token.dark or token.light, row)

    def test_semantic_colors_references_are_collapsible(self):
        html = self.client.get(reverse("orca:element", args=["semantic-colors"])).content.decode()
        references = re.search(r'<section class="orca-table-card" aria-labelledby="references-h">.*?</section>', html, re.S).group()

        self.assertIn('<h2 class="orca-panel-title" id="references-h">References</h2>', references)
        self.assertRegex(references, rf'<details>\s*<summary>{ACCORDION_MARKERS}View all semantic colour tokens</summary>')
        self.assertNotRegex(references, r'<details\s+[^>]*\bopen\b')
        self.assertIn('<table class="orca-table">', references)

    def test_semantic_colors_pager_follows_primitive_sidebar_order(self):
        primitives = [el for category in registry.categories("primitive") for el in registry.by_category(category.key)]
        index = next(i for i, el in enumerate(primitives) if el.id == "semantic-colors")
        expected = {
            "prev": (reverse("orca:element", args=[primitives[index - 1].id]), primitives[index - 1].name),
            "next": (reverse("orca:element", args=[primitives[index + 1].id]), primitives[index + 1].name),
        }
        html = self.client.get(reverse("orca:element", args=["semantic-colors"])).content.decode()
        pager = re.search(r'<nav aria-label="Primitive pages">(.*?)</nav>', html, re.S).group(1)
        links = {
            relation: (href, html_lib.unescape(label))
            for href, relation, label in re.findall(r'<a[^>]*href="([^"]+)" rel="(prev|next)">([^<]+)</a>', pager)
        }

        self.assertEqual(links, expected)
        for href, _ in links.values():
            self.assertEqual(self.client.get(href).status_code, 200)

    def test_brand_color_page_has_requested_sections(self):
        html = self.client.get(reverse("orca:element", args=["brand-color"])).content.decode()
        article = html[html.index('class="orca-blog__article"'):]
        section_ids = re.findall(r'<h2[^>]*id="([^"]+)"', article)

        self.assertEqual(section_ids, ["ex-1-t", "definition-h", "practices-h", "references-h"])
        self.assertIn('id="ex-1-pp"', article)
        self.assertIn('id="ex-1-pc"', article)
        self.assertIn("--orca-brand-strong", article)
        self.assertIn('settings.ORCA["BRAND"]', article)
        self.assertIn('href="' + reverse("orca:tokens") + '"', article)

    def test_accent_color_page_has_requested_sections(self):
        html = self.client.get(reverse("orca:element", args=["accent-color"])).content.decode()
        article = html[html.index('class="orca-blog__article"'):]
        section_ids = re.findall(r'<h2[^>]*id="([^"]+)"', article)

        self.assertEqual(
            section_ids,
            ["ex-1-t", "ex-2-t", "ex-3-t", "definition-h", "practices-h", "references-h"],
        )
        for key in (1, 2, 3):
            with self.subTest(example=key):
                self.assertIn(f'id="ex-{key}-pp"', article)
                self.assertIn(f'id="ex-{key}-pc"', article)
        self.assertIn("retention policy", article)
        self.assertIn("Email me a daily report", article)
        self.assertIn("Autoplay videos", article)
        self.assertIn("Video export", article)
        self.assertIn('settings.ORCA["BRAND"]', article)
        self.assertIn('href="' + reverse("orca:tokens") + '"', article)
        self.assertIn('href="' + reverse("orca:element", args=["semantic-colors"]) + '"', article)
        self.assertIn('href="' + reverse("orca:guide", args=["brand-and-themes"]) + '"', article)

    def test_accent_color_references_cover_computed_tokens_and_contrast_backgrounds(self):
        raw_brand = {"accent": "#356b9a", "accent_dark": "#a84b35"}
        with self.settings(ORCA={"BRAND": raw_brand}):
            html = self.client.get(reverse("orca:element", args=["accent-color"])).content.decode()
        expected_brand = compute_brand(raw_brand)
        expected_accent_names = [
            name for name in expected_brand.css["light"] if name.startswith("--orca-accent")
        ]
        expected_backgrounds = [token for token in tokens.semantic_tokens() if token.name in {"bg", "bg-alt"}]
        expected_names = [*expected_accent_names, *(f"--orca-{token.name}" for token in expected_backgrounds)]
        table = re.search(r'<section class="orca-table-card" aria-labelledby="references-h">.*?</table>', html, re.S).group()
        referenced_names = re.findall(r'<th scope="row">.*?<code class="orca-code">([^<]+)</code>.*?</th>', table, re.S)
        rows = [html_lib.unescape(row) for row in re.findall(r"<tr>(.*?)</tr>", table, re.S)]

        self.assertEqual(referenced_names, expected_names)
        self.assertEqual(len(re.findall(r"<tr>", table)), len(expected_names) + 1)
        self.assertIn('<th scope="col">Setting or source</th>', table)
        self.assertIn('<th scope="col">Light</th>', table)
        self.assertIn('<th scope="col">Dark</th>', table)
        for name in expected_accent_names:
            with self.subTest(token=name):
                row = next(row for row in rows if f"{name}</code>" in row)
                self.assertIn(expected_brand.css["light"][name], row)
                self.assertIn(expected_brand.css["dark"][name], row)
                if name == "--orca-accent":
                    self.assertIn('settings.ORCA["BRAND"]["accent"]', row)
                    self.assertIn('settings.ORCA["BRAND"]["accent_dark"]', row)
                else:
                    self.assertIn("Derived from the accent settings", row)
        for token in expected_backgrounds:
            with self.subTest(background=token.name):
                row = next(row for row in rows if f"--orca-{token.name}</code>" in row)
                self.assertIn("Fixed ORCA token", row)
                self.assertIn(token.usage, row)
                self.assertIn(token.light, row)
                self.assertIn(token.dark or token.light, row)

    def test_accent_color_references_are_collapsible(self):
        html = self.client.get(reverse("orca:element", args=["accent-color"])).content.decode()
        references = re.search(r'<section class="orca-table-card" aria-labelledby="references-h">.*?</section>', html, re.S).group()

        self.assertIn('<h2 class="orca-panel-title" id="references-h">References</h2>', references)
        self.assertRegex(references, rf'<details>\s*<summary>{ACCORDION_MARKERS}View all accent and contrast references</summary>')
        self.assertNotRegex(references, r'<details\s+[^>]*\bopen\b')
        self.assertIn('<table class="orca-table">', references)

    def test_typography_page_shows_examples_and_complete_token_references(self):
        with self.settings(ORCA={"BRAND": {"font_sans": '"Inter", sans-serif', "font_mono": '"IBM Plex Mono", monospace'}}):
            response = self.client.get(reverse("orca:element", args=["typography"]))
        self.assertEqual(response.status_code, 200)
        html = response.content.decode()
        references = html_lib.unescape(re.search(r'<section class="orca-table-card" aria-labelledby="references-h">.*?</table>', html, re.S).group())
        referenced_names = re.findall(r'<th scope="row"><code class="orca-code">([^<]+)</code></th>', references)
        expected_names = [f"--orca-{scale.name}" for scale in tokens.TYPE] + [
            "--orca-measure", "--orca-font-sans", "--orca-font-mono",
        ]

        self.assertIn('<h2 class="orca-panel-title" id="ex-1-t">The scale</h2>', html)
        self.assertIn('<h2 class="orca-panel-title" id="ex-2-t">Font families</h2>', html)
        self.assertIn('<h2 class="orca-panel-title" id="ex-3-t">Measure and numbers</h2>', html)
        article = html[html.index('class="orca-blog__article"'):]
        self.assertEqual(
            re.findall(r'<h2[^>]*id="([^"]+)"', article),
            ["ex-1-t", "ex-2-t", "ex-3-t", "definition-h", "practices-h", "references-h"],
        )
        self.assertEqual(referenced_names, expected_names)
        for scale in tokens.TYPE:
            with self.subTest(token=scale.name):
                row = next(row for row in re.findall(r"<tr>(.*?)</tr>", references, re.S) if f"--orca-{scale.name}</code>" in row)
                self.assertIn(scale.value, row)
                self.assertIn(tokens.DENSE.get(scale.name, scale.value), row)
        self.assertIn('settings.ORCA["BRAND"]["font_sans"]', references)
        self.assertIn('settings.ORCA["BRAND"]["font_mono"]', references)
        self.assertIn('"Inter", sans-serif', references)
        self.assertIn('"IBM Plex Mono", monospace', references)
        self.assertIn("var(--orca-measure)", html)
        self.assertIn('<nav aria-label="Primitive pages">', html)

    def test_foundation_pages_show_examples_complete_references_and_navigation(self):
        foundation_ids = (
            "spacing", "borders", "radii", "shadows", "layers", "control-heights",
            "motion", "aspect-ratio", "scrollbar",
        )
        scales = {scale.name: scale for scale in tokens.ALL_SCALES}
        semantic = {token.name: token for token in tokens.semantic_tokens()}

        for element_id in foundation_ids:
            with self.subTest(element=element_id):
                el = registry.get(element_id)
                response = self.client.get(reverse("orca:element", args=[element_id]))
                self.assertEqual(response.status_code, 200)
                html = response.content.decode()
                self.assertIn('<nav aria-label="Primitive pages">', html)
                self.assertIn('<section class="orca-table-card" aria-labelledby="references-h">', html)
                if element_id == "spacing":
                    self.assertIn("data-density=\"dense\"", html)
                for index, (title, _) in enumerate(el.examples, start=1):
                    self.assertIn(f'id="ex-{index}-t">{title}</h2>', html)

                article = html[html.index('class="orca-blog__article"'):]
                expected_headings = [
                    *(f"ex-{index}-t" for index in range(1, len(el.examples) + 1)),
                    "definition-h",
                    *(["ratio-usage-h"] if element_id == "aspect-ratio" else []),
                    "practices-h", "references-h",
                ]
                if element_id == "layers":
                    expected_headings.insert(1, "layers-dialog-title")
                self.assertEqual(
                    re.findall(r'<h2[^>]*id="([^"]+)"', article),
                    expected_headings,
                )

                references = html_lib.unescape(
                    re.search(r'<section class="orca-table-card" aria-labelledby="references-h">.*?</table>', html, re.S).group()
                )
                if element_id == "aspect-ratio":
                    self.assertIn(".orca-ratio--3x4", references)
                    self.assertIn("Not available", references)
                    section = re.search(r'<section class="orca-panel" aria-labelledby="ratio-usage-h">.*?</section>', html, re.S).group()
                    self.assertIn("Wrapper, single element or custom ratio", section)
                    self.assertIn(".orca-ratio--contain", section)
                    self.assertIn(".orca-aspect-4x3", section)
                    self.assertIn("--orca-ratio: 5 / 4", section)
                    self.assertIn("<strong>Single element:</strong>", html)
                    self.assertIn("<strong>Custom ratio:</strong>", html)
                    continue

                names = re.findall(r'<th scope="row"><code class="orca-code">([^<]+)</code></th>', references)
                self.assertEqual(names, [f"--orca-{name}" for name in el.tokens])
                for name in el.tokens:
                    row = next(row for row in re.findall(r"<tr>(.*?)</tr>", references, re.S) if f"--orca-{name}</code>" in row)
                    if name in scales:
                        self.assertIn(scales[name].value, row)
                        self.assertIn(tokens.DENSE.get(name, scales[name].value), row)
                    else:
                        self.assertIn(semantic[name].light, row)
                        self.assertIn(semantic[name].dark or semantic[name].light, row)

        motion = self.client.get(reverse("orca:element", args=["motion"])).content.decode()
        self.assertIn("prefers-reduced-motion", motion)
        self.assertIn('<h2 class="orca-panel-title" id="ex-4-t">Reduced-motion support</h2>', motion)
        scrollbar = self.client.get(reverse("orca:element", args=["scrollbar"])).content.decode()
        self.assertIn("tabindex=\"0\"", scrollbar)
        self.assertIn('<h2 class="orca-panel-title" id="ex-3-t">Horizontal overflow</h2>', scrollbar)

    def test_scrollbar_examples_show_overflow_and_match_generated_docs(self):
        element = registry.get("scrollbar")
        examples = dict(element.examples)
        self.assertEqual(
            list(examples),
            ["Scrollable list", "Scrollable code sample", "Horizontal overflow"],
        )

        for title, snippet in examples.items():
            with self.subTest(example=title):
                rendered = render_snippet(snippet)
                self.assertNotIn("Example failed to render", rendered)
                region = re.search(r'<(?:div|pre) class="orca-scroll"([^>]*)>', rendered)
                self.assertIsNotNone(region)
                attributes = region.group(1)
                self.assertIn('role="region"', attributes)
                self.assertIn('tabindex="0"', attributes)
                description = re.search(r'aria-describedby="([^"]+)"', attributes)
                self.assertIsNotNone(description)
                self.assertIn(f'id="{description.group(1)}"', rendered)

        self.assertGreaterEqual(examples["Scrollable list"].count("<li>"), 10)
        code_sample = examples["Scrollable code sample"]
        self.assertIn("max-block-size: calc(var(--orca-space-96) + var(--orca-space-64))", code_sample)
        self.assertIn("max-inline-size: var(--orca-measure)", code_sample)
        configuration = re.search(r"<code>(.*?)</code>", code_sample, re.DOTALL).group(1)
        ast.parse(configuration)
        self.assertIn("max-inline-size: var(--orca-measure)", examples["Horizontal overflow"])

        catalogue = json.loads((ROOT / "docs/catalogue.json").read_text(encoding="utf-8"))
        documented = next(item for item in catalogue["elements"] if item["id"] == "scrollbar")
        generated = next(item for item in registry.as_json()["elements"] if item["id"] == "scrollbar")
        self.assertEqual(documented["examples"], generated["examples"])
        markdown = (ROOT / "docs/primitives/foundations.md").read_text(encoding="utf-8")
        scrollbar_markdown = markdown.split("## Scrollbar style", 1)[1].split("\n---\n", 1)[0]
        for example in generated["examples"]:
            with self.subTest(documented_example=example["title"]):
                self.assertIn(
                    f"#### Example: {example['title']}\n\n```django\n{example['html'].strip()}\n```",
                    scrollbar_markdown,
                )

    def test_layers_examples_use_orca_layers_and_match_generated_docs(self):
        element = registry.get("layers")
        examples = dict(element.examples)
        self.assertEqual(
            list(examples),
            ["Dialog layer", "Toast layer", "Dropdown layer", "Skip link visible on focus"],
        )

        dialog = render_snippet(examples["Dialog layer"])
        self.assertIn('data-orca-dialog-open="layers-dialog"', dialog)
        self.assertIn('style="z-index: var(--orca-layer-dialog)"', dialog)
        self.assertIn('<dialog class="orca-dialog" id="layers-dialog"', dialog)
        self.assertNotIn("data-orca-toast", dialog)

        toast = render_snippet(examples["Toast layer"])
        self.assertIn('data-orca-toast="Settings saved"', toast)
        self.assertIn('data-orca-toast-tone="positive"', toast)
        self.assertIn("--orca-layer-toast", toast)
        self.assertNotIn("<dialog", toast)

        dropdown = render_snippet(examples["Dropdown layer"])
        self.assertIn('aria-controls="layers-menu" data-orca-menu', dropdown)
        self.assertIn('class="orca-popover" role="menu" id="layers-menu" hidden', dropdown)
        self.assertIn('style="z-index: var(--orca-layer-dropdown)"', dropdown)
        self.assertNotIn("data-orca-toast", dropdown)

        skip_link = render_snippet(examples["Skip link visible on focus"])
        self.assertIn('class="orca-skip-link" href="#layers-main"', skip_link)
        self.assertIn('style="z-index: var(--orca-layer-skip)"', skip_link)
        self.assertIn('id="layers-main" tabindex="-1"', skip_link)

        catalogue = json.loads((ROOT / "docs/catalogue.json").read_text(encoding="utf-8"))
        documented = next(item for item in catalogue["elements"] if item["id"] == "layers")
        generated = next(item for item in registry.as_json()["elements"] if item["id"] == "layers")
        self.assertEqual(documented["examples"], generated["examples"])
        markdown = (ROOT / "docs/primitives/foundations.md").read_text(encoding="utf-8")
        layers_markdown = markdown.split("## Layers (z-index)", 1)[1].split("## Control heights", 1)[0]
        for example in generated["examples"]:
            with self.subTest(example=example["title"]):
                self.assertIn(
                    f"#### Example: {example['title']}\n\n```django\n{example['html'].strip()}\n```",
                    layers_markdown,
                )

    def test_accent_color_pager_follows_primitive_sidebar_order(self):
        primitives = [el for category in registry.categories("primitive") for el in registry.by_category(category.key)]
        index = next(i for i, el in enumerate(primitives) if el.id == "accent-color")
        expected = {
            "prev": (reverse("orca:element", args=[primitives[index - 1].id]), primitives[index - 1].name),
            "next": (reverse("orca:element", args=[primitives[index + 1].id]), primitives[index + 1].name),
        }
        html = self.client.get(reverse("orca:element", args=["accent-color"])).content.decode()
        pager = re.search(r'<nav aria-label="Primitive pages">(.*?)</nav>', html, re.S).group(1)
        links = {
            relation: (href, html_lib.unescape(label))
            for href, relation, label in re.findall(r'<a[^>]*href="([^"]+)" rel="(prev|next)">([^<]+)</a>', pager)
        }

        self.assertEqual(links, expected)
        for href, _ in links.values():
            self.assertEqual(self.client.get(href).status_code, 200)

    def test_regular_primitive_pager_continues_sidebar_order(self):
        primitives = [el for category in registry.categories("primitive") for el in registry.by_category(category.key)]
        index = next(i for i, el in enumerate(primitives) if el.id == "accent-color") + 1
        expected = {
            "prev": (reverse("orca:element", args=[primitives[index - 1].id]), primitives[index - 1].name),
            "next": (reverse("orca:element", args=[primitives[index + 1].id]), primitives[index + 1].name),
        }
        html = self.client.get(reverse("orca:element", args=[primitives[index].id])).content.decode()
        match = re.search(r'<nav aria-label="Primitive pages">(.*?)</nav>', html, re.S)

        self.assertIsNotNone(match)
        links = {
            relation: (href, html_lib.unescape(label))
            for href, relation, label in re.findall(r'<a[^>]*href="([^"]+)" rel="(prev|next)">([^<]+)</a>', match.group(1))
        }
        self.assertEqual(links, expected)
        for href, _ in links.values():
            self.assertEqual(self.client.get(href).status_code, 200)

    def test_brand_color_references_cover_computed_brand_and_all_surface_tokens(self):
        raw_brand = {"color": "#356b9a", "on_color": "#ffffff", "accent": "#a84b35", "primary": "#6e3aa8"}
        with self.settings(ORCA={"BRAND": raw_brand}):
            html = self.client.get(reverse("orca:element", args=["brand-color"])).content.decode()
        table = re.search(r'<section class="orca-table-card" aria-labelledby="references-h">.*?</table>', html, re.S).group()
        expected_brand = compute_brand(raw_brand)
        expected_brand_names = [
            name for name in expected_brand.css["light"]
            if name.startswith(("--orca-brand", "--orca-accent", "--orca-primary"))
        ]
        expected_surfaces = [token for token in tokens.semantic_tokens() if token.group == "Grounds"]
        referenced_names = re.findall(r'<th scope="row">.*?<code class="orca-code">([^<]+)</code>.*?</th>', table, re.S)

        self.assertEqual(referenced_names, [*expected_brand_names, *(f"--orca-{token.name}" for token in expected_surfaces)])
        self.assertEqual(len(re.findall(r"<tr>", table)), len(referenced_names) + 1)
        self.assertIn('<th scope="col">Setting or source</th>', table)
        self.assertIn('<th scope="col">Usage</th>', table)
        self.assertIn('<th scope="col">Light</th>', table)
        self.assertIn('<th scope="col">Dark</th>', table)
        rows = [html_lib.unescape(row) for row in re.findall(r"<tr>(.*?)</tr>", table, re.S)]
        brand_tokens = {token.key: token for token in tokens.BRAND_TOKENS}
        for name in expected_brand_names:
            with self.subTest(token=name):
                row = next(row for row in rows if f"{name}</code>" in row)
                self.assertIn(expected_brand.css["light"][name], row)
                self.assertIn(expected_brand.css["dark"][name], row)
                setting_keys = () if name == "--orca-brand-bar-on" else ("on_color",) if name == "--orca-brand-on" else (
                    ("primary_on",) if name == "--orca-primary-on" else
                    (("accent", "accent_dark") if name.startswith("--orca-accent") else
                     (("primary",) if name.startswith("--orca-primary") else ("color",)))
                )
                if not setting_keys:
                    self.assertIn("Fixed ORCA colour", row)
                for key in setting_keys:
                    self.assertIn(f'settings.ORCA["BRAND"]["{key}"]', row)
                    self.assertIn(brand_tokens[key].usage, row)
        for token in expected_surfaces:
            with self.subTest(surface=token.name):
                row = next(row for row in rows if f"--orca-{token.name}</code>" in row)
                self.assertIn("Fixed ORCA token", row)
                self.assertIn(token.usage, row)
                self.assertIn(token.light, row)
                self.assertIn(token.dark or token.light, row)

    def test_brand_color_references_are_collapsible(self):
        html = self.client.get(reverse("orca:element", args=["brand-color"])).content.decode()
        references = re.search(r'<section class="orca-table-card" aria-labelledby="references-h">.*?</section>', html, re.S).group()

        self.assertIn('<h2 class="orca-panel-title" id="references-h">References</h2>', references)
        self.assertRegex(references, rf'<details>\s*<summary>{ACCORDION_MARKERS}View all brand and surface references</summary>')
        self.assertNotRegex(references, r'<details\s+[^>]*\bopen\b')
        self.assertIn('<table class="orca-table">', references)

    def test_brand_color_pager_follows_primitive_sidebar_order(self):
        primitives = [el for category in registry.categories("primitive") for el in registry.by_category(category.key)]
        index = next(i for i, el in enumerate(primitives) if el.id == "brand-color")
        expected = {
            "prev": (reverse("orca:element", args=[primitives[index - 1].id]), primitives[index - 1].name),
            "next": (reverse("orca:element", args=[primitives[index + 1].id]), primitives[index + 1].name),
        }
        html = self.client.get(reverse("orca:element", args=["brand-color"])).content.decode()
        pager = re.search(r'<nav aria-label="Primitive pages">(.*?)</nav>', html, re.S).group(1)
        links = {
            relation: (href, html_lib.unescape(label))
            for href, relation, label in re.findall(r'<a[^>]*href="([^"]+)" rel="(prev|next)">([^<]+)</a>', pager)
        }

        self.assertEqual(links, expected)
        for href, _ in links.values():
            self.assertEqual(self.client.get(href).status_code, 200)

    def test_primitive_foundation_complex_and_template_pages_keep_their_layouts(self):
        primitive = self.client.get(reverse("orca:element", args=["button"])).content.decode()
        self.assertIn('<nav aria-label="Primitive pages">', primitive)
        self.assertNotIn('id="composition-h"', primitive)

        foundation = self.client.get(reverse("orca:element", args=["spacing"])).content.decode()
        self.assertNotIn('id="composition-h"', foundation)

        for level in ("complex", "template"):
            element = registry.all_elements(level)[0]
            html = self.client.get(reverse("orca:element", args=[element.id])).content.decode()
            with self.subTest(level=level, element=element.id):
                if level == "complex":
                    article = html[html.index('class="orca-blog__article"'):]
                    section_ids = re.findall(r'<h2[^>]*id="([^"]+)"', article)
                    self.assertEqual(
                        section_ids,
                        ["example-h", "definition-h", "composition-h", "practices-h", "references-h"],
                    )
                    self.assertNotIn("General guidance", html)
                    self.assertNotIn("Principles applied", html)
                else:
                    self.assertIn("General guidance", html)
                    self.assertIn("How to use", html)
                    self.assertIn("Principles applied", html)

    def test_primitive_brand_note_links_to_customization_guide(self):
        html = self.client.get(reverse("orca:index")).content.decode()
        guide_url = reverse("orca:guide", args=["brand-and-themes"])
        note = re.search(r'<p class="orca-p" data-docs-unfiltered>(.*?)</p>', html, re.S)

        self.assertIsNotNone(note)
        self.assertIn("how to customize your brand", note.group(1))
        self.assertIn(f'href="{guide_url}"', note.group(1))
        self.assertNotIn("What a project may change", html)
        for name in ("simple", "complex", "templates"):
            with self.subTest(name=name):
                level_html = self.client.get(reverse(f"orca:{name}")).content.decode()
                self.assertNotIn("data-docs-unfiltered", level_html)

    def test_ai_agents_instructions_are_a_single_copyable_markdown_file(self):
        html = self.client.get(reverse("orca:guide", args=["ai-agents"])).content.decode()
        self.assertIn("For the project owner", html)
        self.assertIn("pip install orca-design-system", html)
        self.assertIn("For the coding agent", html)
        self.assertIn("python -m orca search", html)
        self.assertIn("python manage.py orca_lint", html)
        self.assertNotIn('<h2 class="orca-section-title">The hard rules</h2>', html)
        self.assertNotIn('<h2 class="orca-section-title">Choosing between similar elements</h2>', html)
        self.assertIn('data-orca-copy="ai-agents-code-1"', html)
        self.assertIn('id="ai-agents-code-1"', html)
        instructions = re.search(r'<code id="ai-agents-code-1"[^>]*>(.*?)</code>', html, re.S)
        self.assertIsNotNone(instructions)
        self.assertEqual(html_lib.unescape(instructions.group(1)), (ROOT / "AGENTS.md").read_text())

    def test_javascript_reference_documents_every_hook(self):
        """Every data-orca-* attribute orca.js reads is on the JavaScript page, and the page names nothing the script lacks."""
        from orca.javascript import attributes

        script = set(re.findall(r"data-orca-[a-z-]+", (ROOT / "orca/static/orca/js/orca.js").read_text()))
        self.assertEqual(script - attributes(), set(), "document these attributes in orca/javascript.py")
        self.assertEqual(attributes() - script, set(), "orca.js no longer reads these attributes")
        html = self.client.get(reverse("orca:javascript")).content.decode()
        for name in script:
            self.assertIn(name, html)
        for fn in ("ORCA.toast", "ORCA.confirm", "ORCA.drawCharts", "orca:moved"):
            self.assertIn(fn, html)

    def test_usage_page_covers_every_part_and_links_the_references(self):
        html = self.client.get(reverse("orca:guide", args=["usage"])).content.decode()
        for anchor in ("primitives", "simple-components", "complex-components", "page-templates", "own-component", "own-template",
                       "css-tokens", "javascript-utilities", "profile-page", "login-page"):
            self.assertIn(f'id="{anchor}"', html)
        self.assertIn(f'href="{reverse("orca:tokens")}"', html)
        self.assertIn(f'href="{reverse("orca:javascript")}"', html)
        self.assertNotIn("orca-error", html, "every live example renders")

    def test_root_opens_the_first_guide_page(self):
        """There is no overview page: the site root redirects to Installation, and no page links to an Overview."""
        res = self.client.get(reverse("orca:home"))
        self.assertRedirects(res, reverse("orca:guide", args=["installation"]))
        html = self.client.get(reverse("orca:guide", args=["usage"])).content.decode()
        self.assertNotIn(">Overview<", html)

    def test_every_docs_page_is_a_blog_page(self):
        """Docs pages use the Blog page template: title, introduction, version and last update, a reading column and "On this page"."""
        from orca import __released__, __version__
        from orca.views import GUIDE

        urls = [reverse(f"orca:{n}") for n in ("index", "simple", "complex", "templates", "tokens", "icons", "javascript")]
        urls += [reverse("orca:guide", args=[slug]) for slug, _, _ in GUIDE] + [reverse("orca:element", args=[registry.all_elements("simple")[0].id])]
        for url in urls:
            with self.subTest(url=url):
                html = self.client.get(url).content.decode()
                self.assertEqual(html.count('class="orca-blog__article"'), 1)
                self.assertEqual(html.count("<h1"), 1)
                self.assertIn('class="orca-p orca-p--lead orca-blog__intro"', html)
                self.assertIn(f"<dd>{__version__}</dd>", html)
                self.assertIn(f'<time class="orca-date" datetime="{__released__:%Y-%m-%d}">{__released__.day} {__released__:%B %Y}</time>', html)
                self.assertIn('data-orca-toc="orca-blog-body"', html)
                self.assertIn('id="orca-blog-body"', html)
                self.assertNotIn('<div class="orca-page-head__meta"><code class="orca-code">', html)

    def test_blog_layout_toc_can_be_written_by_the_page(self):
        from django.template.loader import render_to_string

        html = render_to_string("orca/previews/blog-layout.html", {"title": "T", "subtitle": "S", "toc": [{"id": "a", "label": "Section A"}]})
        self.assertIn('<a href="#a">Section A</a>', html)
        self.assertNotIn("hidden", re.search(r"<details[^>]*orca-toc[^>]*>", html).group(0))
        bare = render_to_string("orca/previews/blog-layout.html", {"title": "T"})
        self.assertIn("hidden", re.search(r"<details[^>]*orca-toc[^>]*>", bare).group(0), "without a toc the column waits for the script")
        self.assertNotIn("Version", bare, "meta shows only what the page passes")

    def test_nav_tree_parents_have_icons_and_a_chevron_at_the_end(self):
        html = self.client.get(reverse("orca:guide", args=["installation"])).content.decode()
        tree = html[html.index('id="orca-docs-tree"'):]
        for summary in re.findall(r"<summary>(.*?)</summary>", tree[:tree.index("</nav>")], re.S):
            self.assertTrue(summary.endswith("</svg></span>") and summary.count('class="orca-chevron"') == 1, summary[:80])
            self.assertFalse(summary.startswith('<span class="orca-chevron">'), "the chevron is at the end, not the start")
        top = re.findall(r"<li><details[^>]*><summary>(<svg.*?)</summary>", tree[:tree.index("</nav>")], re.S)
        self.assertGreaterEqual(len(top), 6, "first-level parents lead with an icon")

    def test_code_blocks_are_cream_and_borderless(self):
        block = re.search(r"\.orca-code-block \{([^}]*)\}", CSS).group(1)
        self.assertIn("background: var(--orca-bg-snippet);", block)
        self.assertNotIn("border", block)

    def test_white_containers_have_no_border(self):
        for sel in ("orca-panel", "orca-card", "orca-table-card", "orca-chart-frame", "orca-live-example"):
            rule = re.search(r"\.%s \{([^}]*)\}" % sel, CSS).group(1)
            self.assertNotIn("border:", rule, sel)

    def test_every_element_page(self):
        base_style_pages = {
            "color-palette", "semantic-colors", "brand-color", "accent-color", "typography",
            "spacing", "borders", "radii", "shadows", "layers", "control-heights", "motion",
            "aspect-ratio", "scrollbar",
        }
        for el in registry.all_elements():
            with self.subTest(el=el.id):
                res = self.client.get(reverse("orca:element", args=[el.id]))
                self.assertEqual(res.status_code, 200)
                self.assertNotContains(res, "Example failed to render")
                if el.id in base_style_pages:
                    for heading in ("Definition", "Best practices", "References"):
                        self.assertContains(res, heading)
                    self.assertNotContains(res, "How to use")
                elif el.level == "simple":
                    for heading in ("Example", "Definition", "Composition", "Best practices", "References"):
                        self.assertContains(res, heading)
                    self.assertNotContains(res, "How to use")
                elif el.level == "primitive":
                    for heading in ("Definition", "Best practices", "References"):
                        self.assertContains(res, heading)
                elif el.level == "complex":
                    for heading in ("Example", "Definition", "Composition", "Best practices", "References"):
                        self.assertContains(res, heading)
                    self.assertNotContains(res, "How to use")
                else:
                    self.assertContains(res, "How to use")
                intro = 'class="orca-p orca-p--lead orca-blog__intro"'
                if el.level == "primitive":
                    self.assertNotContains(res, intro)
                else:
                    self.assertContains(res, intro)
                html = res.content.decode()
                meta = re.search(r'<dl class="orca-blog__meta">(.*?)</dl>', html, re.S).group(1)
                self.assertNotIn('<div class="orca-page-head__meta"><code class="orca-code">', html)
                self.assertIn(f'<code class="orca-code">id: {el.id}</code>', meta)
                self.assertIn(f"Source: {el.source}", meta)
                self.assertNotContains(res, 'id="why-h"')

    def test_every_guide_page(self):
        from orca.views import GUIDE

        for slug, title, _ in GUIDE:
            with self.subTest(slug=slug):
                res = self.client.get(reverse("orca:guide", args=[slug]))
                self.assertEqual(res.status_code, 200)
                self.assertContains(res, f'<h1 class="orca-page-title">{title}</h1>', html=False)
        self.assertEqual(self.client.get("/orca/guide/nope/").status_code, 404)

    def test_guide_pager_follows_sidebar_sections(self):
        from orca.views import GUIDE

        get_started = ["installation", "usage", "brand-and-themes", "brand-generator", "ai-agents", "localization", "tooling"]
        reference = ["javascript", "principles", "accessibility", "roadmap", "catalogue-json"]
        expected = {}
        for pages in (get_started, reference):
            for index, slug in enumerate(pages):
                previous = pages[index - 1] if index else None
                following = pages[index + 1] if index + 1 < len(pages) else None
                expected[slug] = (previous, following)

        guide_titles = {slug: title for slug, title, _ in GUIDE}
        guide_titles.update({"javascript": "JavaScript", "catalogue-json": "Catalogue JSON"})
        guide_urls = {slug: reverse("orca:guide", args=[slug]) for slug in guide_titles if slug not in {"javascript", "catalogue-json"}}
        guide_urls.update({"javascript": reverse("orca:javascript"), "catalogue-json": reverse("orca:catalogue-json")})
        primitives_url = reverse("orca:index")

        for slug, _, _ in GUIDE:
            with self.subTest(slug=slug):
                html = self.client.get(reverse("orca:guide", args=[slug])).content.decode()
                pager = re.search(r'<nav aria-label="Guide pages">(.*?)</nav>', html, re.S).group(1)
                links = {
                    relation: (href, html_lib.unescape(label))
                    for href, relation, label in re.findall(r'<a[^>]*href="([^"]+)" rel="(prev|next)">([^<]+)</a>', pager)
                }
                previous, following = expected[slug]
                if previous is None:
                    self.assertNotIn("prev", links)
                else:
                    self.assertEqual(links["prev"], (guide_urls[previous], guide_titles[previous]))
                if following is None:
                    self.assertEqual(links["next"], (primitives_url, "Primitives"))
                else:
                    self.assertEqual(links["next"], (guide_urls[following], guide_titles[following]))

    def test_principles_page_describes_each_rule_and_places_link_in_reference(self):
        from orca.catalogue.principles import PRINCIPLE_DESCRIPTIONS
        from orca.views import GUIDE, _principles

        all_keys = set(registry.LAWS) | set(registry.PRACTICAL_UI)
        self.assertEqual(set(PRINCIPLE_DESCRIPTIONS), all_keys)
        for key, description in PRINCIPLE_DESCRIPTIONS.items():
            with self.subTest(key=key):
                self.assertGreaterEqual(len(description.split()), 24)
                self.assertLessEqual(len(description.split()), 45)
        principles = _principles()
        html = self.client.get(reverse("orca:guide", args=["principles"])).content.decode()
        for principle in principles:
            with self.subTest(key=principle["key"]):
                self.assertIn(f'id="p-{principle["key"]}"', html)
                self.assertIn(html_lib.escape(principle["description"]), html)
        cards = "".join(re.findall(r'<li class="orca-card" id="p-[^"]+">.*?</li>', html, re.S))
        for el in registry.all_elements():
            self.assertNotIn(f'href="{reverse("orca:element", args=[el.id])}"', cards)

        tree_start = html.index('id="orca-docs-tree"')
        tree = html[tree_start:html.index("</nav>", tree_start)]
        get_started = re.search(r"<summary>.*?Get started.*?</summary>(.*?)</details>", tree, re.S).group(1)
        reference = re.search(r"<summary>.*?Reference.*?</summary>(.*?)</details>", tree, re.S).group(1)
        principles_url = reverse("orca:guide", args=["principles"])
        self.assertNotIn(f'href="{principles_url}"', get_started)
        self.assertIn(f'href="{principles_url}" aria-current="page"', reference)
        summary = next(summary for slug, _, summary in GUIDE if slug == "principles")
        self.assertNotIn("elements that apply", summary)

    def test_accessibility_page_link_is_in_reference_and_tracks_current_page(self):
        accessibility_url = reverse("orca:guide", args=["accessibility"])

        accessibility_html = self.client.get(accessibility_url).content.decode()
        tree_start = accessibility_html.index('id="orca-docs-tree"')
        accessibility_tree = accessibility_html[tree_start:accessibility_html.index("</nav>", tree_start)]
        get_started = re.search(r"<summary>.*?Get started.*?</summary>(.*?)</details>", accessibility_tree, re.S).group(1)
        reference = re.search(r"<summary>.*?Reference.*?</summary>(.*?)</details>", accessibility_tree, re.S).group(1)
        self.assertNotIn(f'href="{accessibility_url}"', get_started)
        self.assertEqual(accessibility_tree.count(f'href="{accessibility_url}"'), 1)
        self.assertIn(f'href="{accessibility_url}" aria-current="page">Accessibility</a>', reference)

        other_html = self.client.get(reverse("orca:guide", args=["installation"])).content.decode()
        tree_start = other_html.index('id="orca-docs-tree"')
        other_tree = other_html[tree_start:other_html.index("</nav>", tree_start)]
        other_reference = re.search(r"<summary>.*?Reference.*?</summary>(.*?)</details>", other_tree, re.S).group(1)
        self.assertEqual(other_tree.count(f'href="{accessibility_url}"'), 1)
        self.assertIn(f'href="{accessibility_url}">Accessibility</a>', other_reference)

    def test_roadmap_guide_link_is_in_reference_and_keeps_element_link(self):
        roadmap_url = reverse("orca:guide", args=["roadmap"])
        element_url = reverse("orca:element", args=["roadmap"])

        roadmap_html = self.client.get(roadmap_url).content.decode()
        tree_start = roadmap_html.index('id="orca-docs-tree"')
        roadmap_tree = roadmap_html[tree_start:roadmap_html.index("</nav>", tree_start)]
        get_started = re.search(r"<summary>.*?Get started.*?</summary>(.*?)</details>", roadmap_tree, re.S).group(1)
        reference = re.search(r"<summary>.*?Reference.*?</summary>(.*?)</details>", roadmap_tree, re.S).group(1)
        self.assertNotIn(f'href="{roadmap_url}"', get_started)
        self.assertEqual(roadmap_tree.count(f'href="{roadmap_url}"'), 1)
        self.assertIn(f'href="{roadmap_url}" aria-current="page">Levels and roadmap</a>', reference)
        self.assertIn(f'href="{element_url}">Roadmap</a>', roadmap_tree)

        other_html = self.client.get(reverse("orca:guide", args=["installation"])).content.decode()
        tree_start = other_html.index('id="orca-docs-tree"')
        other_tree = other_html[tree_start:other_html.index("</nav>", tree_start)]
        other_reference = re.search(r"<summary>.*?Reference.*?</summary>(.*?)</details>", other_tree, re.S).group(1)
        self.assertEqual(other_tree.count(f'href="{roadmap_url}"'), 1)
        self.assertIn(f'href="{roadmap_url}">Levels and roadmap</a>', other_reference)

    def test_static_export_has_no_broken_links(self):
        from orca.site import _PRE, export

        with tempfile.TemporaryDirectory() as d:
            export(d, fragment_index=True)
            root = Path(d)
            index = (root / "index.html").read_text()
            self.assertNotIn("<!doctype", index.lower())
            self.assertIn("<title>", index)
            self.assertIn('href="guide-installation.html"', index, "the root page leads to the first guide page")
            principles_page = (root / "guide-principles.html").read_text()
            self.assertIn('href="guide-principles.html" aria-current="page">Principles</a>', principles_page)
            broken = []
            for page in root.glob("*.html"):
                html = _PRE.sub("", page.read_text())  # code samples are text, as in the export: their links are not followed
                self.assertNotIn('href="/orca/', html)
                for target in re.findall(r'(?:href|src)="([^"#?]+)', html):
                    if ":" not in target and not target.startswith("/") and not (root / target).exists():
                        broken.append(f"{page.name} -> {target}")
            self.assertEqual(broken, [])
            self.assertTrue((root / "static/orca/fonts/GoogleSansFlex-Latin-Variable.woff2").exists())

    def test_site_uses_only_orca(self):
        """The documentation website is built from ORCA elements only: no stylesheet or classes of its own."""
        from orca.management.commands.orca_lint import Command, known_classes

        templates = ROOT / "orca/templates/orca/docs"
        problems = [p for path in templates.rglob("*.html") for p in Command()._check(path, known_classes())
                    if "unknown ORCA class" in p]
        self.assertEqual(problems, [])
        own = [str(p) for p in templates.rglob("*.html") if re.search(r'class="(?:[^"]* )?docs-', p.read_text())]
        self.assertEqual(own, [], "docs pages use ORCA classes, not docs-* ones")
        self.assertEqual(list((ROOT / "orca/static/orca/css").glob("docs*.css")), [])
        for url in (reverse("orca:guide", args=["installation"]), reverse("orca:index"), reverse("orca:element", args=["button"])):
            html = self.client.get(url).content.decode()
            self.assertNotIn("docs.css", html)
            self.assertIn('class="orca-topbar"', html)

    def test_unknown_element_404(self):
        self.assertEqual(self.client.get("/orca/nope/").status_code, 404)

    @override_settings(ORCA={"DOCS_ENABLED": False})
    def test_disabled(self):
        self.assertEqual(self.client.get(reverse("orca:index")).status_code, 404)


class LevelTests(SimpleTestCase):
    def test_each_level_groups_the_level_before_it(self):
        keys = [lv.key for lv in registry.LEVEL_DEFS]
        self.assertEqual(tuple(keys), registry.LEVELS)
        self.assertEqual(registry.LEVEL_DEFS[0].built_from, "")
        for before, level in zip(registry.LEVEL_DEFS, registry.LEVEL_DEFS[1:]):
            self.assertEqual(level.built_from, before.key)

    def test_no_element_is_built_from_a_later_level(self):
        order = {k: i for i, k in enumerate(registry.LEVELS)}
        els = {e.id: e for e in registry.all_elements()}
        later = [f"{e.id} ({e.level}) uses {u} ({els[u].level})" for e in els.values() for u in e.uses if order[els[u].level] > order[e.level]]
        self.assertEqual(later, [], "an element is built from its own level or the levels before it")

    def test_components_are_built_from_earlier_levels_than_page_templates(self):
        for el in registry.all_elements("simple") + registry.all_elements("complex"):
            with self.subTest(el=el.id):
                self.assertTrue(all(registry.get(u).level != "template" for u in el.uses))

    def test_a_simple_component_never_contains_a_complex_one(self):
        from orca.catalogue import levels

        for el in registry.all_elements("simple"):
            with self.subTest(el=el.id):
                self.assertNotIn(el.id, levels.COMPLEX)
                self.assertEqual([u for u in el.uses if registry.get(u).level == "complex"], [])

    def test_every_complex_component_says_what_it_needs(self):
        """Complex = needs orca.js, an ORCA template tag drawing Python data, or server code; or contains a complex part."""
        from orca.catalogue import levels

        self.assertEqual(sorted(levels.COMPLEX - {e.id for e in registry.all_elements("complex")}), [], "COMPLEX names unknown elements")
        for el in registry.all_elements("complex"):
            with self.subTest(el=el.id):
                needs = levels.needs(el)
                parts = [u for u in el.uses if registry.get(u).level == "complex"]
                self.assertTrue(needs["js"] or needs["tags"] or needs["server"] or parts, "no script, tag, server code or complex part")
                if needs["js"] or needs["tags"] or needs["server"]:
                    html = self.client.get(reverse("orca:element", args=[el.id])).content.decode()
                    self.assertIn('id="references-h">References</h2>', html)
                    self.assertNotIn('id="needs-h"', html)

    def test_page_templates_are_django_templates(self):
        for el in registry.all_elements("template"):
            with self.subTest(el=el.id):
                self.assertTrue(el.template or el.blocks or el.preview, "a page template names its template or block")

    def test_every_component_bottoms_out_in_primitives(self):
        from orca import composition

        from orca.catalogue import levels

        for el in registry.all_elements("simple") + registry.all_elements("complex"):
            if el.id in levels.ATOMIC:
                continue
            with self.subTest(el=el.id):
                prims = composition.primitives(el.id)
                self.assertTrue(prims, "a component is built from at least one primitive, directly or through other components")
                self.assertTrue(all(p.level == "primitive" for p in prims))

    def test_every_component_page_draws_a_uml_composition_diagram(self):
        """A UML 2 class diagram: a frame, a class per element with its level as a stereotype, a filled diamond per composition."""
        import xml.etree.ElementTree as ET

        from orca import anatomy, composition

        for level in ("simple", "complex", "template"):
            for el in registry.all_elements(level):
                if not el.uses:
                    continue
                with self.subTest(el=el.id):
                    svg = str(composition.svg(el.id))
                    root = ET.fromstring(svg)  # well-formed
                    self.assertTrue(root.tag.endswith("svg"))
                    self.assertNotRegex(svg, r"#[0-9a-fA-F]{3,8}\b", "tokens only: no hard-coded colours")
                    self.assertIn(f"class Composition of {el.name[:30]}", svg, "the diagram frame is labelled with its kind and name")
                    order, edges = composition._graph(el.id)
                    diamonds = svg.count("<polygon points=") - 1  # the frame label is a polygon too
                    self.assertEqual(diamonds, len(edges), "one filled diamond for every composition")
                    labels = re.findall(r'text-anchor="end">([^<]+)</text>', svg)
                    self.assertEqual(sorted(labels), sorted(anatomy.multiplicity(w, p) for w, p in edges),
                                     "every part end carries the multiplicity its examples show")
                    for part in el.uses:
                        self.assertIn(reverse("orca:element", args=[part]), svg, f"{part} is a class of the diagram of {el.id}")
                    for eid in order:  # every class once, with its stereotype
                        self.assertEqual(svg.count(f"«{composition.STEREOTYPE[registry.get(eid).level]}»") >= 1, True)
        html = self.client.get(reverse("orca:element", args=["login-card"])).content.decode()
        heading_id = "composition-h" if registry.get("login-card").level == "simple" else "comp-h"
        self.assertIn(f'id="{heading_id}"', html)
        self.assertEqual(self.client.get(reverse("orca:element", args=["button"])).content.decode().count('id="comp-h"'), 0)

    def test_every_example_has_the_structure_its_diagram_draws(self):
        """Every part of a diagram is in the element's example (for a component, also every part its parts always
        have), and the example's instances hold no ORCA element the diagram leaves out."""
        from orca import anatomy

        for el in registry.all_elements():
            if not el.uses:
                continue
            with self.subTest(el=el.id):
                self.assertEqual(anatomy.disagreements(el.id), {"missing": [], "extra": []})
                if el.level != "template":
                    self.assertTrue(anatomy.instances(el.id), "the example shows the element")

    def test_multiplicities_are_uml_and_read_from_the_examples(self):
        from orca import anatomy

        seen = set()
        for el in registry.all_elements():
            for part in el.uses:
                with self.subTest(whole=el.id, part=part):
                    m = anatomy.multiplicity(el.id, part)
                    self.assertIn(m, ("1", "0..1", "1..*", "0..*"))
                    seen.add(m)
        self.assertEqual(seen, {"1", "0..1", "1..*", "0..*"})
        self.assertEqual(anatomy.multiplicity("login-card", "form-field"), "1..*")  # email and password
        self.assertEqual(anatomy.multiplicity("card", "card-kicker"), "0..1")  # one card has none
        self.assertEqual(anatomy.multiplicity("form-field", "label"), "1")

    def test_composition_diagrams_are_drawn_cleanly(self):
        """Classes do not overlap; every composition is an orthogonal line from the diamond on the whole's right side to
        the part's left side, crossing no class and sharing no vertical run with another line; labels clear the classes;
        everything sits inside the frame."""
        import xml.etree.ElementTree as ET

        from orca import composition

        ns = "{http://www.w3.org/2000/svg}"

        def pts(text):
            return [tuple(float(v) for v in p.split(",")) for p in text.split()]

        for el in registry.all_elements():
            if not el.uses:
                continue
            svg = str(composition.svg(el.id))
            if not svg:
                continue
            with self.subTest(el=el.id):
                root = ET.fromstring(svg.replace("<svg ", f'<svg xmlns="{ns[1:-1]}" ', 1))
                width, height = (float(v) for v in root.get("viewBox").split()[2:])
                rects = [r for r in root.iter(f"{ns}rect")]
                boxes = [tuple(float(r.get(k)) for k in ("x", "y", "width", "height")) for r in rects[1:]]
                for x, y, w, h in boxes:
                    self.assertTrue(0 < x and x + w < width and 26 < y and y + h < height, "a class inside the frame")
                for i, a in enumerate(boxes):
                    for b in boxes[i + 1:]:
                        apart = a[0] + a[2] <= b[0] or b[0] + b[2] <= a[0] or a[1] + a[3] <= b[1] or b[1] + b[3] <= a[1]
                        self.assertTrue(apart, f"classes overlap: {a} {b}")
                polys = [pts(p.get("points")) for p in root.iter(f"{ns}polygon")][1:]  # the first is the frame label
                tips = {(round(p[2][0], 1), round(p[2][1], 1)) for p in polys}  # a diamond's right point
                lefts = {(round(p[0][0], 1), round(p[0][1], 1)) for p in polys}
                runs = []
                for line in root.iter(f"{ns}polyline"):
                    p = pts(line.get("points"))
                    self.assertIn((round(p[0][0], 1), round(p[0][1], 1)), tips, "a line starts at its diamond")
                    end = p[-1]
                    self.assertTrue(any(abs(end[0] - x) < 0.2 and y < end[1] < y + h for x, y, w, h in boxes),
                                    "a line ends on the left side of its part")
                    start_box = [b for b in boxes if any(abs(b[0] + b[2] - lx) < 0.2 and b[1] < ly < b[1] + b[3] for lx, ly in lefts)]
                    self.assertTrue(start_box, "a diamond sits on the right side of its whole")
                    for (x1, y1), (x2, y2) in zip(p, p[1:]):
                        self.assertTrue(x1 == x2 or y1 == y2, "orthogonal segments")
                        for x, y, w, h in boxes:
                            crosses = min(x1, x2) < x + w - 0.5 and max(x1, x2) > x + 0.5 and min(y1, y2) < y + h - 0.5 and max(y1, y2) > y + 0.5
                            self.assertFalse(crosses, f"a line crosses a class at {(x1, y1, x2, y2)}")
                        if x1 == x2 and y1 != y2:
                            runs.append((x1, min(y1, y2), max(y1, y2)))
                for i, (x, a1, a2) in enumerate(runs):
                    for xb, b1, b2 in runs[i + 1:]:
                        self.assertFalse(abs(x - xb) < 0.5 and a1 < b2 and b1 < a2, "two lines share a vertical run")
                for t in root.iter(f"{ns}text"):
                    if t.get("text-anchor") != "end":
                        continue
                    tx, ty = float(t.get("x")), float(t.get("y"))
                    tw = len(t.text) * 7
                    for x, y, w, h in boxes:
                        overlap = tx - tw < x + w and tx > x and ty - 10 < y + h and ty > y
                        self.assertFalse(overlap, f"multiplicity {t.text} over a class")
                    for x, a1, a2 in runs:
                        self.assertFalse(tx - tw < x < tx and a1 < ty and ty - 10 < a2, f"multiplicity {t.text} on a line")

    def test_a_shared_part_is_one_class_with_a_composition_from_each_owner(self):
        from orca import composition

        order, edges = composition._graph("login-card")
        self.assertEqual(len(order), len(set(order)), "a class is drawn once")
        owners = [whole for whole, part in edges if part == "icon"]
        self.assertEqual(sorted(owners), ["callout", "form-field"])

    def test_every_composition_panel_explains_the_composition_in_a_paragraph(self):
        from orca import composition

        for level in ("simple", "complex", "template"):
            for el in registry.all_elements(level):
                if not el.uses:
                    continue
                with self.subTest(el=el.id):
                    text = composition.explain(el.id)
                    self.assertIn(f"{el.name} is a", text)
                    if len(el.uses) <= composition.DIRECT_LIMIT:
                        for part in el.uses:
                            self.assertIn(registry.get(part).name, text, f"the paragraph names {part}")
                    else:
                        self.assertIn(" more", text)
        html = self.client.get(reverse("orca:element", args=["login-card"])).content.decode()
        self.assertIn("Login card is a simple component composed of 8 parts", html)
        self.assertIn("Form field comes one or more times (1..*)", html)
        self.assertIn("It is simple because HTML and CSS are enough", html)
        text = composition.explain("data-table")
        self.assertIn("complex rather than simple because it needs", text)

    def test_markdown_docs_carry_a_mermaid_class_diagram_with_compositions(self):
        from orca.catalogue.render import element_markdown

        text = element_markdown(registry.get("login-card"))
        self.assertIn("```mermaid", text)
        self.assertIn("classDiagram", text)
        self.assertIn('*-- "1..*"', text)  # the email and password fields
        self.assertIn('*-- "0..1"', text)  # a form field's optional parts
        self.assertIn("<<simple component>>", text)
        self.assertIn("Composition: ", text)
        self.assertIn("Login card is a simple component composed of 8 parts", text)
        self.assertNotRegex(text, r"#[0-9a-fA-F]{3,8}\b")

    def test_old_level_addresses_lead_to_the_new_pages(self):
        for old, new in (("old-components", "simple"), ("old-patterns", "complex"), ("old-templates", "templates")):
            with self.subTest(old=old):
                self.assertRedirects(self.client.get(reverse(f"orca:{old}")), reverse(f"orca:{new}"), status_code=301)

    def test_profile_page_template(self):
        from orca.previews import context

        html = self.client.get(reverse("orca:preview", args=["profile-page"])).content.decode()
        for text in ("Person name", "Edit profile", 'role="tablist"', "person@example.com", "Not set"):
            self.assertIn(text, html)
        self.assertEqual(html.count("<h1"), 1)
        self.assertEqual(registry.get("profile-page").category, "page-ready")
        self.assertIn("details", context("profile-page"))

    def test_built_from_lists_have_no_redundant_parts(self):
        els = {e.id: e for e in registry.all_elements()}

        def parts(eid, seen):
            for u in els[eid].uses:
                if u in els and u not in seen:
                    seen.add(u)
                    parts(u, seen)
            return seen

        redundant = [(e.id, u) for e in els.values() for u in e.uses
                     if any(u in parts(o, set()) for o in e.uses if o != u)]
        self.assertEqual(redundant, [], "a part already contained in another listed element is listed again")

    def test_roadmap_has_no_atomic_design_aliases(self):
        res = self.client.get(reverse("orca:guide", args=["roadmap"]))
        for alias in ("Atoms", "Molecules", "Organisms"):
            self.assertNotContains(res, alias)
        self.assertContains(res, "Built from primitives with HTML and CSS")


class GenericRecordPageTests(SimpleTestCase):
    def test_generic_detail_and_form_pages_keep_their_heading_and_content_in_a_panel(self):
        from django.template.loader import render_to_string
        from orca.previews import context as preview_context

        detail = preview_context("generic-detail")
        detail.update(list_url="/records/", update_url="/records/1/edit/", delete_url="/records/1/delete/")
        detail_html = render_to_string("orca/generic/detail.html", detail)
        detail_panel = detail_html.index('class="orca-panel"')
        self.assertLess(detail_panel, detail_html.index("<h1"))
        self.assertLess(detail_html.index("<h1"), detail_html.index("<dl"))
        self.assertIn('href="/records/" aria-label="Back"', detail_html)
        self.assertIn("Record name 1", detail_html)
        self.assertIn("Edit", detail_html)
        self.assertIn("Delete", detail_html)

        form = preview_context("generic-form")
        form.update(cancel_url="/records/1/", list_url="/records/")
        form_html = render_to_string("orca/generic/form.html", form)
        form_panel = form_html.index('class="orca-panel"')
        self.assertLess(form_panel, form_html.index("<h1"))
        self.assertLess(form_html.index("<h1"), form_html.index("<form"))
        self.assertIn('href="/records/1/" aria-label="Back"', form_html)
        self.assertIn('for="id_name"', form_html)

        form.pop("cancel_url")
        form_html = render_to_string("orca/generic/form.html", form)
        self.assertIn('href="/records/" aria-label="Back"', form_html)

    def test_parent_overview_and_child_record_pages_use_panels_and_real_back_urls(self):
        from django.template.loader import render_to_string
        from orca.previews import context as preview_context

        parent = preview_context("parent-detail")
        parent["list_url"] = "/parents/"
        parent_html = render_to_string("orca/generic/parent_detail.html", parent)
        parent_panel = parent_html.index('class="orca-panel"')
        self.assertLess(parent_panel, parent_html.index("<h1"))
        self.assertLess(parent_html.index("<h1"), parent_html.index("<dl"))
        self.assertIn('href="/parents/" aria-label="Back"', parent_html)

        child_form = preview_context("parent-child-form")
        child_form.update(cancel_url="/parents/1/records/", list_url="/parents/1/records/")
        child_form_html = render_to_string("orca/generic/child_form.html", child_form)
        self.assertIn('class="orca-panel"', child_form_html)
        self.assertIn('href="/parents/1/records/" aria-label="Back"', child_form_html)
        self.assertIn("Add record to", child_form_html)
        self.assertIn('for="id_name"', child_form_html)

        child_detail = preview_context("parent-child-detail")
        child_detail["list_url"] = "/parents/1/records/"
        child_detail_html = render_to_string("orca/generic/child_detail.html", child_detail)
        self.assertIn('class="orca-panel"', child_detail_html)
        self.assertIn('href="/parents/1/records/" aria-label="Back"', child_detail_html)
        self.assertIn("Record name 1", child_detail_html)
        self.assertIn("Edit", child_detail_html)

    def test_generic_record_pages_omit_back_links_without_a_destination(self):
        from django.template.loader import render_to_string
        from orca.previews import context as preview_context

        detail = preview_context("generic-detail")
        detail.pop("list_url", None)
        form = preview_context("generic-form")
        form.pop("cancel_url", None)
        form.pop("list_url", None)
        for name, ctx in (("orca/generic/detail.html", detail), ("orca/generic/form.html", form)):
            with self.subTest(template=name):
                html = render_to_string(name, ctx)
                self.assertNotRegex(html, r'<a class="orca-icon-button"[^>]*aria-label="Back"')

    def test_record_template_extension_blocks_still_render_inside_and_after_the_panel(self):
        from orca.previews import context as preview_context

        detail = preview_context("generic-detail")
        template = Template(
            '{% extends "orca/generic/detail.html" %}'
            "{% block detail %}<p>Custom record fields</p>{% endblock %}"
            "{% block detail_extra %}<p>Related records</p>{% endblock %}"
        )
        html = template.render(Context(detail))
        self.assertIn("Custom record fields", html)
        self.assertIn("Related records", html)
        self.assertLess(html.index('class="orca-panel"'), html.index("Custom record fields"))

        form = preview_context("generic-form")
        template = Template(
            '{% extends "orca/generic/form.html" %}'
            "{% block form_fields %}<p>Custom form fields</p>{% endblock %}"
        )
        html = template.render(Context(form))
        self.assertIn("Custom form fields", html)
        self.assertLess(html.index('class="orca-panel"'), html.index("Custom form fields"))


class DataTablePanelTests(SimpleTestCase):
    templates = (
        ("orca/generic/list.html", "generic-list"),
        ("orca/generic/child_list.html", "parent-child-list"),
        ("orca/layouts/simple_data.html", "simple-data-page"),
    )

    def list_context(self, request, object_list, page_obj=None):
        context = {
            "model_name": "record",
            "model_name_plural": "records",
            "object_list": object_list,
            "columns": [],
            "detail_url_name": "",
            "update_url_name": "",
            "delete_url_name": "",
            "request": request,
            "parent": "Project name",
            "parent_tabs": [],
            "parent_stats": [],
        }
        if page_obj is not None:
            context.update(page_obj=page_obj, paginator=page_obj.paginator)
        return context

    @staticmethod
    def records(count):
        return [{"name": f"Record {n}", "get_absolute_url": "#"} for n in range(1, count + 1)]

    def test_lists_render_header_table_and_pagination_inside_a_panel(self):
        from django.core.paginator import Paginator
        from django.template.loader import render_to_string
        from django.test import RequestFactory

        request = RequestFactory().get("/records/?q=door&status=active")
        page = Paginator(self.records(8), 3).page(2)
        for template, preview in self.templates:
            with self.subTest(template=template):
                context = self.list_context(request, page.object_list, page)
                if preview == "generic-list":
                    context.update(title="Records", create_url="/records/new/")
                html = render_to_string(template, context)
                panel_start = html.index('<section class="orca-panel"')
                panel_end = html.index("</section>", panel_start)
                if preview == "generic-list":
                    page_head = html.index('<header class="orca-page-head"', panel_start, panel_end)
                    body = html.index('class="orca-panel__body orca-panel__body--flush"', page_head, panel_end)
                    self.assertLess(panel_start, page_head)
                    self.assertNotIn("orca-list-header", html)
                else:
                    header = html.index('class="orca-panel-header"', panel_start, panel_end)
                    list_header = html.index('class="orca-list-header"', header, panel_end)
                    body = list_header
                table = html.index('class="orca-table orca-table--cards"', body, panel_end)
                footer = html.index('class="orca-panel__foot"', table, panel_end)
                pagination = html.index('class="orca-pagination"', footer, panel_end)
                summary = html.index('class="orca-pagination-summary"', footer, panel_end)

                if preview != "generic-list":
                    self.assertLess(panel_start, header)
                    self.assertLess(header, list_header)
                    self.assertLess(list_header, table)
                else:
                    self.assertLess(page_head, body)
                    self.assertLess(body, table)
                self.assertLess(table, footer)
                self.assertLess(footer, pagination)
                self.assertLess(pagination, summary)
                self.assertIn("Showing 4–6 of 8 records", html[footer:panel_end])
                self.assertIn("?q=door&amp;status=active&amp;page=1", html[footer:panel_end])

    def test_single_and_empty_paginated_lists_keep_the_summary_in_the_panel_footer(self):
        from django.core.paginator import Paginator
        from django.template.loader import render_to_string
        from django.test import RequestFactory

        request = RequestFactory().get("/records/")
        cases = (
            (self.records(1), "Showing 1–1 of 1 records"),
            ([], "No records"),
        )
        for template, preview in self.templates:
            for records, expected_summary in cases:
                with self.subTest(template=template, records=records):
                    page = Paginator(records, 3).page(1)
                    context = self.list_context(request, page.object_list, page)
                    if preview == "generic-list":
                        context["title"] = "Records"
                    html = render_to_string(template, context)
                    panel_start = html.index('<section class="orca-panel"')
                    panel_end = html.index("</section>", panel_start)
                    footer = html.index('class="orca-panel__foot"', panel_start, panel_end)
                    self.assertIn('class="orca-pagination-summary"', html[footer:panel_end])
                    self.assertIn(expected_summary, html[footer:panel_end])
                    self.assertNotIn('class="orca-pagination"', html[footer:panel_end])

    def test_unpaginated_lists_have_no_panel_footer(self):
        from django.template.loader import render_to_string
        from django.test import RequestFactory

        context = self.list_context(RequestFactory().get("/records/"), self.records(1))
        for template, _ in self.templates:
            with self.subTest(template=template):
                html = render_to_string(template, context)
                self.assertNotIn('class="orca-panel__foot"', html)

    def test_custom_list_block_stays_in_the_panel_body_and_keeps_the_footer(self):
        from django.core.paginator import Paginator
        from django.test import RequestFactory

        page = Paginator(self.records(2), 1).page(1)
        context = self.list_context(RequestFactory().get("/records/"), page.object_list, page)
        context.update(title="Records", create_url="/records/new/")
        template = Template(
            '{% extends "orca/generic/list.html" %}'
            '{% block list_header %}<p>Custom list heading</p>{% endblock %}'
            '{% block list_actions %}<a class="orca-button" href="/records/export/">Export</a>{{ block.super }}{% endblock %}'
            '{% block list %}<p>Custom records</p>{% endblock %}'
        )
        html = template.render(Context(context))
        panel_start = html.index('<section class="orca-panel"')
        panel_end = html.index("</section>", panel_start)
        page_head = html.index('<header class="orca-page-head"', panel_start, panel_end)
        custom_header = html.index("Custom list heading", page_head, panel_end)
        body = html.index('class="orca-panel__body orca-panel__body--flush"', panel_start, panel_end)
        custom = html.index("Custom records", body, panel_end)
        footer = html.index('class="orca-panel__foot"', custom, panel_end)
        actions_start = html.index('class="orca-page-head__actions"', page_head, panel_end)
        actions_end = html.index("</header>", actions_start, panel_end)
        actions = html[actions_start:actions_end]
        self.assertIn("Export", actions)
        self.assertIn("Add record", actions)
        self.assertNotIn("orca-list-header", html)
        self.assertLess(page_head, custom_header)
        self.assertLess(custom_header, body)
        self.assertLess(body, custom)
        self.assertLess(custom, footer)
        self.assertIn('class="orca-pagination-summary"', html[footer:panel_end])

    def test_generic_list_puts_search_filters_and_add_action_in_page_toolbar(self):
        from django import forms
        from django.template.loader import render_to_string
        from django.test import RequestFactory

        class Filters(forms.Form):
            kind = forms.ChoiceField(choices=[("image", "Image"), ("video", "Video")], required=False)

        context = self.list_context(RequestFactory().get("/records/", {"q": "door"}), self.records(1))
        context.update(title="Records", create_url="/records/new/", filter_form=Filters(), active_filters=1)
        html = render_to_string("orca/generic/list.html", context)
        panel_start = html.index('<section class="orca-panel"')
        panel_end = html.index("</section>", panel_start)
        page_head = html.index('<header class="orca-page-head"', panel_start, panel_end)
        actions_start = html.index('class="orca-page-head__actions"', page_head, panel_end)
        actions_end = html.index("</header>", actions_start, panel_end)
        actions = html[actions_start:actions_end]
        toolbar_start = actions.index('class="orca-toolbar"')
        search = actions.index('<form class="orca-search"', toolbar_start)
        filters = actions.index('data-orca-dialog-open="orca-filters"', toolbar_start)
        add = actions.index('class="orca-button orca-button--primary orca-create"', toolbar_start)

        self.assertIn('role="toolbar" aria-label="Records"', actions[toolbar_start:])
        self.assertLess(toolbar_start, search)
        self.assertLess(search, filters)
        self.assertLess(filters, add)
        self.assertIn('name="q" value="door"', actions)
        self.assertIn("1 active", actions)
        self.assertNotIn("orca-list-header", html)

    def test_generic_list_omits_optional_filter_and_add_actions(self):
        from django.template.loader import render_to_string
        from django.test import RequestFactory

        context = self.list_context(RequestFactory().get("/records/"), self.records(1))
        context["title"] = "Records"
        html = render_to_string("orca/generic/list.html", context)
        actions_start = html.index('class="orca-page-head__actions"')
        actions_end = html.index("</header>", actions_start)
        actions = html[actions_start:actions_end]

        self.assertIn('<form class="orca-search"', actions)
        self.assertNotIn('data-orca-dialog-open="orca-filters"', actions)
        self.assertNotIn("orca-create", actions)


class PageFilterTests(SimpleTestCase):
    def test_level_pages_have_filters_in_a_right_drawer_opened_from_the_page_actions(self):
        html = self.client.get(reverse("orca:index")).content.decode()
        actions = html[html.index('class="orca-page-head__actions"'):]
        self.assertIn('data-orca-dialog-open="docs-filters"', actions[:600])
        self.assertIn('<dialog class="orca-drawer" id="docs-filters"', html)

    def test_generic_templates_open_filters_from_the_page_actions(self):
        from django import forms
        from django.template.loader import render_to_string
        from django.test import RequestFactory

        class Filters(forms.Form):
            kind = forms.ChoiceField(choices=[("image", "Image"), ("video", "Video")], required=False)

        ctx = {"filter_form": Filters(), "active_filters": 1, "object_list": [], "model_name": "image",
               "model_name_plural": "images", "request": RequestFactory().get("/")}
        for name in ("orca/generic/list.html", "orca/layouts/simple_data.html", "orca/layouts/board.html"):
            with self.subTest(template=name):
                html = render_to_string(name, ctx)
                actions_start = html.index('class="orca-page-head__actions"')
                actions_end = html.index("</header>", actions_start)
                actions = html[actions_start:actions_end]
                self.assertIn('data-orca-dialog-open="orca-filters"', actions)
                self.assertIn('<dialog class="orca-drawer" id="orca-filters"', html)
                self.assertNotIn('class="orca-filter-bar" method', html)
                self.assertNotIn('<form class="orca-filter-panel"', html)

    def test_no_camera_terminology(self):
        sources = [ROOT / "AGENTS.md", ROOT / "README.md", *(ROOT / "orca").rglob("*.py"), *(ROOT / "orca/templates").rglob("*.html"),
                   *(ROOT / "orca/static/orca").rglob("*.css")]
        hits = [str(p) for p in sources if re.search(r"camera|rtsp|recorder|\bnvr\b|capture run", p.read_text(), re.I)]
        self.assertEqual(hits, [])


class ComponentTagTests(SimpleTestCase):
    def render(self, src, **ctx):
        return Template("{% load orca %}" + src).render(Context(ctx))

    def form(self, data=None):
        from django import forms

        class F(forms.Form):
            name = forms.CharField(help_text="Shown on dashboards.")
            note = forms.CharField(required=False, widget=forms.Textarea)
            kind = forms.ChoiceField(choices=[("a", "Door"), ("b", "Gate")], widget=forms.RadioSelect)
            on = forms.BooleanField(required=False)
            day = forms.DateField()

        f = F(data)
        if data is not None:
            f.is_valid()
        return f

    def test_field_wires_label_help_and_error(self):
        f = self.form({"name": "", "kind": "a", "day": "2026-11-06"})
        out = self.render("{% orca_field f.name %}", f=f)
        self.assertIn('for="id_name"', out)
        self.assertIn('aria-describedby="id_name-error id_name-help"', out)
        self.assertIn('aria-invalid="true"', out)
        self.assertIn('class="orca-input"', out)
        self.assertIn('<div class="orca-help"', out)
        self.assertNotIn('<p class="orca-help"', out)
        self.assertLess(out.index("orca-help"), out.index("orca-error"))
        self.assertLess(out.index("orca-error"), out.index("<input"))

    def test_field_kinds(self):
        f = self.form()
        self.assertIn("(optional)", self.render("{% orca_field f.note %}", f=f))
        self.assertIn('<span class="orca-required" aria-hidden="true">*</span>', self.render("{% orca_field f.name %}", f=f))
        self.assertIn("orca-textarea", self.render("{% orca_field f.note %}", f=f))
        radios = self.render("{% orca_field f.kind %}", f=f)
        self.assertIn("<fieldset", radios)
        self.assertIn("orca-radio__dot", radios)
        self.assertIn('role="switch"', self.render("{% orca_field f.on switch=True %}", f=f))
        self.assertIn('type="date"', self.render("{% orca_field f.day %}", f=f))

    def test_textarea_defaults_to_three_rows_without_mutating_widget(self):
        from django import forms

        class F(forms.Form):
            note = forms.CharField(widget=forms.Textarea)
            custom_note = forms.CharField(widget=forms.Textarea(attrs={"rows": 5}))

        f = F()
        default_attrs = dict(f.fields["note"].widget.attrs)
        self.assertIn('rows="3"', self.render("{% orca_field f.note %}", f=f))
        self.assertEqual(f.fields["note"].widget.attrs, default_attrs)
        self.assertIn('rows="5"', self.render("{% orca_field f.custom_note %}", f=f))
        self.assertEqual(f.fields["custom_note"].widget.attrs["rows"], 5)

    def test_form_errors_summary(self):
        f = self.form({"kind": "z"})
        out = self.render("{% orca_form_errors f %}", f=f)
        self.assertIn("fields need attention", out)
        self.assertIn('href="#id_name"', out)

    def test_page_window(self):
        from orca.components import page_window

        self.assertEqual(page_window(7, 16), [1, None, 6, 7, 8, None, 16])
        self.assertEqual(page_window(1, 5), [1, 2, 3, 4, 5])
        self.assertEqual(page_window(2, 9), [1, 2, 3, 4, None, 9])
        self.assertEqual(page_window(3, 7), [1, 2, 3, 4, 5, 6, 7])

    def test_pagination_keeps_query(self):
        from django.core.paginator import Paginator
        from django.test import RequestFactory

        request = RequestFactory().get("/videos/", {"site": "north", "page": "3"})
        page = Paginator(list(range(100)), 10).page(3)
        out = self.render('{% orca_pagination page noun="videos" %}', page=page, request=request)
        self.assertIn("site=north&amp;page=4", out)
        self.assertIn('aria-current="page"', out)
        self.assertIn("Showing 21–30 of 100 videos", out)

    def test_mini_calendar(self):
        from django.utils import translation

        src = '{% orca_mini_calendar "2026-11-01" selected="2026-11-12" today="2026-11-06" url="/d/{date}" events="2026-11-04" %}'
        out = self.render(src)
        self.assertIn('href="/d/2026-11-12"', out)
        self.assertIn('aria-current="date"', out)
        self.assertIn("has events", out)
        # Weeks start on the locale's first day: Sunday in English, Monday in French.
        self.assertEqual(re.search(r'href="/d/([\d-]+)"', out).group(1), "2026-11-01")
        with translation.override("fr"):
            self.assertEqual(re.search(r'href="/d/([\d-]+)"', self.render(src)).group(1), "2026-10-26")

    def test_messages(self):
        from django.contrib.messages.storage.base import Message
        from django.contrib.messages import constants

        out = self.render("{% orca_messages %}", messages=[Message(constants.SUCCESS, "Saved"), Message(constants.ERROR, "Failed")])
        self.assertIn("orca-alert--positive", out)
        self.assertIn('role="alert"', out)

    def test_charts(self):
        spark = self.render('{% orca_sparkline "1,3,2,5" %}')
        self.assertIn('role="img"', spark)
        self.assertEqual(json.loads(html_lib.unescape(re.search(r'data-orca-chart="([^"]+)"', spark).group(1)))["values"], [1, 3, 2, 5])
        self.assertEqual(self.render('{% orca_sparkline "4" %}'), "")
        donut = self.render('{% orca_donut "A:3, B:1" total_label="Visitors" %}')
        self.assertIn("A 75%, B 25%", donut)
        self.assertIn("data-orca-chart=", donut)
        self.assertIn(">4<", donut)
        self.assertIn("1,200", self.render('{% orca_donut "A:1200, B:300" %}'))


class PatternTagTests(SimpleTestCase):
    def render(self, src, **ctx):
        return Template("{% load orca %}" + src).render(Context(ctx))

    def test_chart_kinds_render_a_chartjs_canvas_legend_and_data_table(self):
        from orca.samples import SAMPLE

        data = {"bar": "visitors_week", "line": "visitors_hours", "area": "visitors_hours", "pie": "by_entrance",
                "doughnut": "by_entrance", "scatter": "dwell_vs_visits", "bubble": "sites_bubble",
                "radar": "site_scores", "polar": "alerts_by_type"}
        for kind, key in data.items():
            with self.subTest(kind=kind):
                html = self.render(f'{{% orca_chart "{kind}" d title="T" %}}', d=SAMPLE[key])
                self.assertIn(f"orca-chart-frame--{kind}", html)
                spec = json.loads(html_lib.unescape(re.search(r'data-orca-chart="([^"]+)"', html).group(1)))
                self.assertEqual(spec["kind"], kind)
                self.assertTrue(spec["series"] and all(s_["values"] for s_ in spec["series"]))
                self.assertIn('<canvas class="orca-chart" role="img" aria-label="T: ', html)
                self.assertIn("<table", html)
                self.assertNotIn("nan", html.lower().replace("nant", ""))

    def test_chart_accepts_string_data_and_stacking(self):
        html = self.render('{% orca_chart "bar" "labels=Mon,Tue | A=1,2 | B=3,4" stacked=True %}')
        self.assertIn("Mon", html)
        spec = json.loads(html_lib.unescape(re.search(r'data-orca-chart="([^"]+)"', html).group(1)))
        self.assertTrue(spec["stacked"])
        self.assertEqual([s_["values"] for s_ in spec["series"]], [[1, 2], [3, 4]])

    def test_code_font_and_highlighter_are_vendored(self):
        self.assertTrue((ROOT / "orca/static/orca/fonts/JetBrainsMono-Latin-Variable.woff2").exists())
        self.assertIn('font-family: "JetBrains Mono"', CSS)
        self.assertTrue(compute_brand({}).css["light"]["--orca-font-mono"].startswith('"JetBrains Mono"'))
        hl = (ROOT / "orca/static/orca/vendor/highlight.min.js").read_text()
        self.assertIn("Highlight.js v11", hl)
        self.assertIn('registerLanguage("django"', hl)
        self.assertIn("vendor/highlight.min.js", (ROOT / "orca/static/orca/js/orca.js").read_text())

    def test_sans_font_is_vendored_and_default(self):
        for name in ("GoogleSansFlex-Latin-Variable.woff2", "GoogleSansFlex-LatinExt-Variable.woff2",
                     "GoogleSansFlex-Latin-Italic-Variable.woff2", "GoogleSansFlex-LatinExt-Italic-Variable.woff2"):
            self.assertTrue((ROOT / "orca/static/orca/fonts" / name).exists(), name)
        self.assertIn('font-family: "Google Sans Flex"', CSS)
        self.assertTrue(compute_brand({}).css["light"]["--orca-font-sans"].startswith('"Google Sans Flex"'))

    def test_chartjs_is_vendored_and_loaded_on_demand(self):
        self.assertTrue((ROOT / "orca/static/orca/vendor/chart.umd.js").read_text().startswith("/*!\n * Chart.js v4"))
        js = (ROOT / "orca/static/orca/js/orca.js").read_text()
        self.assertIn('vendor/chart.umd.js', js)
        self.assertIn('canvas[data-orca-chart]', js)

    def test_month_calendar_places_events_and_holidays(self):
        from orca.samples import SAMPLE

        html = self.render('{% orca_month_calendar e month="2026-11" today="2026-11-06" holidays=h %}', e=SAMPLE["events"], h=SAMPLE["holidays"])
        self.assertIn("Weekly review", html)
        self.assertIn("Armistice Day", html)
        self.assertIn("orca-month-view", html)

    def test_week_view_positions_overlaps_side_by_side(self):
        events = [{"title": "A", "start": "2026-11-06T10:00", "end": "2026-11-06T11:30"},
                  {"title": "B", "start": "2026-11-06T10:30", "end": "2026-11-06T11:00"}]
        html = self.render('{% orca_week_view e start="2026-11-06" days=1 today="2026-11-06" now="2026-11-06T10:40" start_hour=8 end_hour=18 %}', e=events)
        widths = re.findall(r"width: ([0-9.]+)%", html)
        self.assertTrue(widths and all(abs(float(w) - 50) < 0.01 for w in widths), widths)
        self.assertIn("orca-timegrid__now", html)

    def test_agenda_and_year_views(self):
        from orca.samples import SAMPLE

        agenda = self.render('{% orca_agenda e start="2026-11-02" days=7 today="2026-11-06" %}', e=SAMPLE["events"])
        self.assertIn("Delivery window", agenda)
        self.assertNotIn("Go-live rehearsal", agenda)  # outside the 7 days
        year = self.render('{% orca_year_view year=2026 events=e today="2026-11-06" %}', e=SAMPLE["events"])
        self.assertEqual(year.count("orca-mini-calendar\""), 12)

    def test_email_frame_inlines_hex_colours(self):
        from django.template.loader import render_to_string

        html = render_to_string("orca/email/base.html", {"title": "Hello", "paragraphs": ["One."], "action_url": "https://x.test/", "action_label": "Open"})
        self.assertNotIn("var(--", html)
        self.assertRegex(html, r"background:#[0-9a-f]{6}")
        self.assertIn("https://x.test/", html)
        preview = self.render('{% orca_email_preview title="Hi" %}')
        self.assertIn("<iframe", preview)
        self.assertIn("sandbox", preview)


class TemplateLevelTests(SimpleTestCase):
    """Level 4: layouts, generic and page-type templates, structural layouts and slots."""

    def blocks_of(self, name, seen=None):
        """Every block name a template offers, following its extends chain."""
        from django.template.loader import get_template

        src = get_template(name).template.source
        found = set(re.findall(r"{%\s*block\s+([a-z_]+)", src))
        parent = re.search(r'{%\s*extends\s+"([^"]+)"', src)
        return found | (self.blocks_of(parent.group(1)) if parent else set())

    def test_every_preview_renders_a_whole_page_with_real_classes(self):
        for el in registry.all_elements("template"):
            if not el.preview:
                continue
            with self.subTest(el=el.id):
                res = self.client.get(reverse("orca:preview", args=[el.id]))
                self.assertEqual(res.status_code, 200)
                html = res.content.decode()
                self.assertIn("<!doctype html>", html.lower())
                for cls in re.findall(r'class="([^"]*)"', html):
                    for name in re.findall(r"\borca-[a-z0-9_-]+", cls):
                        self.assertTrue(name in CSS_CLASSES, f"{el.id}: preview uses unknown class {name}")
                for btn in re.findall(r"<button\b[^>]*>", html):
                    self.assertIn("type=", btn, f"{el.id}: button without type")
                for img in re.findall(r"<img\b[^>]*>", html):
                    self.assertIn("alt=", img, f"{el.id}: img without alt")
                self.assertEqual(html.count('id="main"'), 1 if el.id != "email-layout" else 0, f"{el.id}: one main landmark")

    def test_documented_blocks_exist_in_the_template(self):
        for el in registry.all_elements("template"):
            if el.template:
                with self.subTest(el=el.id):
                    missing = set(el.blocks) - self.blocks_of(el.template)
                    self.assertEqual(missing, set(), f"{el.id}: blocks not in {el.template}")

    def test_every_slot_exists_in_the_layouts(self):
        offered = set()
        for name in ("orca/layouts/app.html", "orca/layouts/marketing.html", "orca/layouts/docs.html", "orca/generic/list.html",
                     "orca/generic/detail.html", "orca/layouts/simple_data.html"):
            offered |= self.blocks_of(name)
        for el in registry.all_elements("template"):
            if el.category == "page-blocks":
                self.assertIn(el.blocks[0], offered, f"{el.id}: no layout offers block {el.blocks[0]}")

    def test_error_500_renders_without_a_request(self):
        from django.template.loader import render_to_string

        html = render_to_string("orca/errors/500.html")
        self.assertIn("Something went wrong", html)
        self.assertIn("orca-error-layout", html)

    def test_orca_value_filter(self):
        from orca.templatetags.orca import orca_object_url, orca_value

        class Obj:
            name = "Gate 1"
            active = False
            note = None

            def get_status_display(self):
                return "Online"

        self.assertEqual(orca_value(Obj(), "name"), "Gate 1")
        self.assertEqual(orca_value(Obj(), "status"), "Online")
        self.assertEqual(orca_value(Obj(), "active"), "No")
        self.assertEqual(orca_value(Obj(), "note"), "\u2014")
        self.assertEqual(orca_value({"a": True}, "a"), "Yes")
        self.assertEqual(orca_object_url({"pk": 1}, "#"), "#")
        self.assertEqual(orca_object_url({"pk": 1}, "no-such-url"), "")

    def test_scheduler_and_gantt_positions(self):
        from orca import calendar_views as cv

        sched = cv.scheduler_context([{"name": "Ada Lovelace", "bookings": [{"title": "A", "start": "2026-11-06T10:00", "end": "2026-11-06T11:00"}]}], 8, 18)
        b = sched["rows"][0]["bookings"][0]
        self.assertEqual((b["left"], b["width"]), (20.0, 10.0))
        self.assertEqual(sched["rows"][0]["initials"], "AL")
        g = cv.gantt_context([{"label": "T", "start": "2026-11-02", "end": "2026-11-03"}], start="2026-11-02", days=7, today="2026-11-06")
        self.assertAlmostEqual(g["rows"][0]["width"], 2 / 7 * 100, places=2)
        self.assertIsNotNone(g["today_at"])

    def test_mixin_fills_generic_context(self):
        from types import SimpleNamespace

        from django.views.generic.base import ContextMixin

        from orca.mixins import OrcaPageMixin

        class Field:
            verbose_name = "video name"
            choices = None

        class Meta:
            verbose_name, verbose_name_plural = "video", "videos"

            def get_field(self, name):
                if name == "name":
                    return Field()
                raise LookupError(name)

        class V(OrcaPageMixin, ContextMixin):
            model = SimpleNamespace(_meta=Meta())
            list_columns = ["name", ("Counted today", "today"), "last_seen"]
            create_url_name = "orca:home"

        ctx = V().get_context_data()
        self.assertEqual(ctx["model_name_plural"], "videos")
        self.assertEqual([c["label"] for c in ctx["columns"]], ["Video name", "Counted today", "Last seen"])
        self.assertEqual(ctx["create_url"], reverse("orca:home"))


class ServerCodeTests(SimpleTestCase):
    DATA_TAGS = ("orca_chart", "orca_month_calendar", "orca_week_view", "orca_agenda", "orca_year_view", "orca_scheduler",
                 "orca_gantt", "orca_field", "orca_form_errors", "orca_messages", "orca_pagination", "orca_mini_calendar",
                 "orca_sparkline", "orca_donut", "orca_email_preview")
    POSTS_BACK = ("data-orca-board", "data-orca-zone-editor", "data-orca-richtext", "data-orca-add-row", "data-orca-file-list",
                  "data-orca-autosubmit")

    def test_every_element_that_needs_the_server_documents_it(self):
        missing = []
        for el in registry.all_elements():
            text = " ".join(h for _, h in el.example_list()) + " ".join(el.how)
            needs = any(t in text for t in self.DATA_TAGS + self.POSTS_BACK) or el.context
            if needs and not el.server:
                missing.append(el.id)
        self.assertEqual(missing, [], "elements that read data or post back need server code")

    def test_server_code_compiles_and_its_django_and_orca_imports_exist(self):
        import ast

        for el in registry.all_elements():
            for title, code in el.server:
                with self.subTest(el=el.id, snippet=title):
                    tree = ast.parse(code)
                    imports = [n for n in ast.walk(tree) if isinstance(n, (ast.Import, ast.ImportFrom))
                               and (getattr(n, "module", "") or n.names[0].name).split(".")[0] in ("django", "orca")]
                    for node in imports:
                        try:
                            exec(compile(ast.Module(body=[node], type_ignores=[]), f"<{el.id}>", "exec"), {})
                        except RuntimeError as exc:  # a contrib app the test settings do not install
                            import importlib.util

                            self.assertIn("INSTALLED_APPS", str(exc))
                            self.assertIsNotNone(importlib.util.find_spec(node.module), node.module)

    def test_element_page_and_markdown_show_it(self):
        res = self.client.get(reverse("orca:element", args=["generic-list"]))
        self.assertContains(res, "Server code")
        self.assertContains(res, 'data-orca-highlight="python"')
        self.assertContains(res, "class VideoList(VideoPages, ListView):")
        from orca.catalogue.render import element_markdown

        md = element_markdown(registry.get("bar-chart"))
        self.assertIn("### Server code", md)
        self.assertIn("```python", md)


class TypographyTests(SimpleTestCase):
    def test_type_tokens_use_weights_from_400_to_700(self):
        specifications = [scale.value for scale in tokens.TYPE if scale.name.startswith(("type-", "weight-"))]
        specifications.extend(value for name, value in tokens.DENSE.items() if name.startswith("type-"))

        for specification in specifications:
            match = re.match(r"(?:italic\s+)?(\d+)(?:\s|$)", specification)
            with self.subTest(specification=specification):
                self.assertIsNotNone(match, "type and weight tokens start with a font weight")
                if match:
                    self.assertGreaterEqual(int(match.group(1)), 400)
                    self.assertLessEqual(int(match.group(1)), 700)

    def test_base_enables_optical_sizing_and_disables_synthetic_styles(self):
        orca_css = (ROOT / "orca/static/orca/css/orca.css").read_text()
        body = re.search(r"(?s)\bbody\s*\{([^}]*)\}", orca_css).group(1)

        self.assertRegex(body, r"font-optical-sizing:\s*auto")
        self.assertRegex(body, r"font-synthesis:\s*none")

    def test_stylesheets_do_not_use_unapproved_or_thin_font_weights(self):
        css = re.sub(r"/\*.*?\*/", "", CSS, flags=re.S)
        css = re.sub(r"@font-face\s*\{[^}]*\}", "", css, flags=re.S)
        font_declarations = re.findall(r"(?m)\bfont(?:-weight)?\s*:\s*([^;{}]+)", css)

        for declaration in font_declarations:
            with self.subTest(declaration=declaration):
                self.assertNotRegex(declaration, r"(?<!\d)(?:100|180|275|300|550)(?!\d)")


class StatCardTests(SimpleTestCase):
    def test_stat_cards_have_no_border(self):
        rules = [(selector, declarations) for selector, declarations in re.findall(r"([^{}]+)\{([^{}]*)\}", CSS)
                 if ".orca-stat-card" in selector]
        self.assertTrue(rules)
        for selector, declarations in rules:
            with self.subTest(selector=selector.strip()):
                self.assertNotIn("border", declarations)

    def test_templates_render_the_descriptive_icon_of_each_stat(self):
        from django.template.loader import render_to_string

        stats = [{"label": "Visitors today", "value": "12,480", "icon": "user"}, {"label": "Inside now", "value": "1,204"}]
        for name, key in (("orca/layouts/dashboard.html", "stats"), ("orca/layouts/home.html", "stats"),
                          ("orca/generic/parent_base.html", "parent_stats")):
            with self.subTest(template=name):
                html = render_to_string(name, {key: stats, "title": "T"})
                self.assertEqual(html.count('class="orca-stat-card__icon" aria-hidden="true"'), 1)


class LintTests(SimpleTestCase):
    def test_lint_finds_problems(self):
        with tempfile.TemporaryDirectory() as d:
            bad = Path(d, "bad.html")
            bad.write_text(
                '<div style="color: #ff0000"><button class="orca-icon-button">x</button><img src="a.png">'
                '<span class="orca-buton"></span></div>\n<style>:root { --orca-text: red; --orca-brand: #123456; }</style>\n'
            )
            out = io.StringIO()
            with self.assertRaises(SystemExit):
                call_command("orca_lint", str(bad), stdout=out, stderr=io.StringIO())
            text = out.getvalue()
            for needle in ("hard-coded colour", "without type", "without aria-label", "without alt", "orca-buton", "--orca-text is not a brand token"):
                self.assertIn(needle, text)
            self.assertNotIn("--orca-brand is not", text)

    def test_lint_passes_clean_file(self):
        with tempfile.TemporaryDirectory() as d:
            good = Path(d, "good.html")
            good.write_text('<button class="orca-button orca-button--primary" type="submit">Save image</button>\n')
            out = io.StringIO()
            call_command("orca_lint", str(good), stdout=out)
            self.assertIn("No ORCA problems", out.getvalue())


class BuildAndCliTests(SimpleTestCase):
    def test_generated_files_are_up_to_date(self):
        stale = [str(p) for p, text in build.outputs().items() if not p.exists() or p.read_text(encoding="utf-8") != text]
        self.assertEqual(stale, [], "run `python -m orca build`")

    def test_cli_show(self):
        res = subprocess.run([sys.executable, "-m", "orca", "show", "button"], capture_output=True, text=True, cwd=ROOT)
        self.assertEqual(res.returncode, 0)
        self.assertNotIn("### Why", res.stdout)
        self.assertLess(res.stdout.index("### General description"), res.stdout.index("### When to use"))
        self.assertIn("### When to use", res.stdout)
        self.assertIn("### How to use", res.stdout)

    def test_cli_list_omits_removed_button_capabilities(self):
        res = subprocess.run([sys.executable, "-m", "orca", "list"], capture_output=True, text=True, cwd=ROOT)
        self.assertEqual(res.returncode, 0)
        for element_id in ("email-button", "toggle-button", "email-fallback"):
            with self.subTest(element=element_id):
                self.assertNotIn(element_id, res.stdout)


class ExampleFormatTests(SimpleTestCase):
    def test_one_element_per_line_and_no_blank_lines(self):
        from orca.catalogue.format import format_example

        out = format_example('<label class="x"><input type="checkbox"><span>On</span></label>\n\n\n<p>a <code>b</code> c</p>')
        self.assertEqual(out, '<label class="x">\n  <input type="checkbox">\n  <span>On</span>\n</label>\n<p>a <code>b</code> c</p>')

    def test_a_line_breaks_after_every_django_tag(self):
        from orca.catalogue.format import format_example

        out = format_example('{% block a %}<button type="button">{% icon "copy" %}Copy</button>{% endblock %}')
        self.assertEqual(out, '{% block a %}\n  <button type="button">\n    {% icon "copy" %}\n    Copy\n  </button>\n{% endblock %}')

    def test_only_whitespace_changes_in_every_example(self):
        for el in registry.all_elements():
            for title, html in el.examples:
                shown = dict(el.example_list())[title] if len(el.examples) == len(dict(el.examples)) else None
                if shown is not None:
                    self.assertEqual(re.sub(r"\s+", "", shown), re.sub(r"\s+", "", html), el.id)
                    self.assertNotIn("\n\n", shown, el.id)
