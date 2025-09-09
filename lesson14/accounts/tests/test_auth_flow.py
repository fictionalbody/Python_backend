from django.contrib.auth import get_user_model
from django.test import Client, TestCase
from django.urls import reverse

User = get_user_model()


class AuthFlowTests(TestCase):
    def setUp(self):
        self.client = Client()

    def test_signup_sets_username_to_email(self):
        email = "user@example.com"
        resp = self.client.post(
            reverse("signup"),
            {
                "email": email,
                "password1": "VeryStrongPassw0rd!",
                "password2": "VeryStrongPassw0rd!",
            },
            secure=True,
        )
        self.assertEqual(resp.status_code, 302)
        u = User.objects.get(email=email)
        self.assertEqual(u.username, email)

    def test_login_with_email(self):
        email = "login@example.com"
        user = User.objects.create_user(username=email, email=email)
        user.set_password("AnotherStrongPassw0rd!")
        user.save()

        resp = self.client.post(
            reverse("login"),
            {
                "email": email,
                "password": "AnotherStrongPassw0rd!",
            },
            secure=True,
        )
        self.assertEqual(resp.status_code, 302)
        self.assertIn("sessionid", resp.cookies)
