from django.test import Client, TestCase
from django.urls import reverse


class SecurityHeadersTests(TestCase):
    def setUp(self):
        self.client = Client()

    def test_headers_on_login_https(self):
        resp = self.client.get(reverse("login"), secure=True)

        self.assertIn("Strict-Transport-Security", resp.headers)
        self.assertIn("X-Content-Type-Options", resp.headers)
        self.assertIn("X-Frame-Options", resp.headers)
        self.assertIn("Content-Security-Policy", resp.headers)

        self.assertTrue(
            resp.headers["Strict-Transport-Security"].startswith("max-age=")
        )
        self.assertEqual(resp.headers["X-Content-Type-Options"], "nosniff")
        self.assertIn(resp.headers["X-Frame-Options"], ["DENY", "SAMEORIGIN"])
        self.assertIn("'self'", resp.headers["Content-Security-Policy"])

    def test_headers_on_signup_https(self):
        resp = self.client.get(reverse("signup"), secure=True)
        self.assertIn("Content-Security-Policy", resp.headers)
