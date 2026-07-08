from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse


class AuthApiTests(TestCase):
    def test_register_endpoint_creates_user(self):
        response = self.client.post(
            reverse("register"),
            {"username": "demo", "email": "demo@example.com", "password": "secret123"},
            content_type="application/json",
        )

        self.assertEqual(response.status_code, 201)
        self.assertTrue(User.objects.filter(username="demo").exists())

    def test_login_endpoint_accepts_valid_credentials(self):
        User.objects.create_user(username="demo", email="demo@example.com", password="secret123")

        response = self.client.post(
            reverse("login"),
            {"username": "demo", "password": "secret123"},
            content_type="application/json",
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["username"], "demo")
