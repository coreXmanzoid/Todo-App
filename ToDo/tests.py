from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse


class AuthViewTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username="demo",
            password="secret123",
            first_name="Demo",
        )

    def test_index_page_renders_for_logged_in_user(self):
        self.client.force_login(self.user)

        response = self.client.get(reverse("index"))

        self.assertEqual(response.status_code, 200)
