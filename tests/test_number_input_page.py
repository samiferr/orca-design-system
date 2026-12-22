from django.test import SimpleTestCase
from django.urls import reverse


class NumberInputPageTests(SimpleTestCase):
    def test_stepper_buttons_use_outlined_icon_button_style(self):
        response = self.client.get(reverse("orca:element", args=["number-input"]))

        self.assertEqual(response.status_code, 200)
        html = response.content.decode()
        self.assertEqual(html.count('class="orca-icon-button orca-icon-button--outlined"'), 2)
        self.assertIn('aria-label="Decrease zone capacity" data-orca-step="-1"', html)
        self.assertIn('aria-label="Increase zone capacity" data-orca-step="1"', html)