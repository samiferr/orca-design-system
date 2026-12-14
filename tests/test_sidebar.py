import re
from pathlib import Path

from django.template.loader import get_template
from django.test import SimpleTestCase
from django.urls import reverse

ROOT = Path(__file__).resolve().parent.parent
CSS = (ROOT / "orca/static/orca/css/patterns.css").read_text()


class SidebarTests(SimpleTestCase):
    def render(self, template_name, **context):
        return get_template(template_name).render(context)

    def assert_sidebar_toggle(self, html):
        self.assertIn('id="orca-sidebar"', html)
        self.assertIn('data-collapsed="false"', html)
        self.assertIn(
            '<button class="orca-icon-button orca-sidebar__toggle" type="button" '
            'aria-controls="orca-sidebar" aria-expanded="true" '
            'aria-label="Collapse navigation" data-orca-sidebar-toggle>',
            html,
        )

    def test_app_layout_has_collapse_toggle(self):
        html = self.render("orca/layouts/app.html", title="Home", nav=[])

        self.assert_sidebar_toggle(html)

    def test_reusable_docs_layout_has_collapse_toggle(self):
        html = self.render(
            "orca/layouts/docs.html",
            title="Guide",
            docs_nav=[{"label": "Guide", "items": []}],
        )

        self.assert_sidebar_toggle(html)

    def test_documentation_site_has_collapse_toggle(self):
        html = self.client.get(reverse("orca:index")).content.decode()

        self.assert_sidebar_toggle(html)

    def test_sidebar_has_no_page_divider(self):
        sidebar_rule = re.search(r"\.orca-sidebar \{([^}]*)\}", CSS).group(1)

        self.assertIn("box-shadow: none", sidebar_rule)

    def test_collapsed_tree_preview_does_not_open_for_sidebar_controls(self):
        self.assertIn(".orca-docs-sidebar__tools", CSS)
        self.assertIn(":has(.orca-nav-tree:hover, .orca-nav-tree :focus-visible)", CSS)
        self.assertIn("var(--orca-shadow-dragged)", CSS)
        self.assertNotIn(":not(:hover, :has(:focus-visible))", CSS)