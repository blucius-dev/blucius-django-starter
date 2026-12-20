from django.test import TestCase
from django.urls import reverse


class HomepageTests(TestCase):

    def test_homepage_returns_successful_response(self):
        response = self.client.get(reverse("core:home"))

        self.assertEqual(response.status_code, 200)

    def test_homepage_uses_correct_template(self):
        response = self.client.get(reverse("core:home"))

        self.assertTemplateUsed(response, "core/home.html")

    def test_homepage_displays_project_name(self):
        response = self.client.get(reverse("core:home"))

        self.assertContains(response, "Welcome to __PROJECT_NAME__")
