from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from accounts.models import Profile


class AccountsViewsTest(TestCase):
    def test_register_creates_user_and_profile(self):
        response = self.client.post(
            reverse("accounts:register"),
            {
                "first_name": "Nima",
                "last_name": "Tech",
                "username": "nimatech",
                "email": "nima@example.com",
                "password1": "StrongPass123!",
                "password2": "StrongPass123!",
            },
        )
        self.assertEqual(response.status_code, 302)
        user = User.objects.get(username="nimatech")
        self.assertTrue(Profile.objects.filter(user=user).exists())

    def test_login_and_post_only_logout(self):
        User.objects.create_user(username="bob", password="StrongPass123!")

        bad_resp = self.client.post(
            reverse("accounts:login"),
            {"username": "bob", "password": "wrong"},
        )
        self.assertEqual(bad_resp.status_code, 200)
        self.assertContains(bad_resp, "Invalid username or password.")

        ok_resp = self.client.post(
            reverse("accounts:login"),
            {"username": "bob", "password": "StrongPass123!"},
        )
        self.assertEqual(ok_resp.status_code, 302)

        # GET logout is rejected (405 Method Not Allowed)
        self.assertEqual(self.client.get(reverse("accounts:logout")).status_code, 405)
        self.assertEqual(self.client.post(reverse("accounts:logout")).status_code, 302)

    def test_edit_profile_requires_login_and_updates_fields(self):
        url = reverse("accounts:edit")
        self.assertEqual(self.client.get(url).status_code, 302)

        user = User.objects.create_user(username="maya", password="StrongPass123!")
        self.client.login(username="maya", password="StrongPass123!")
        resp = self.client.post(
            url,
            {
                "first_name": "Maya",
                "last_name": "Lin",
                "email": "maya@example.com",
                "bio": "Backend engineer",
            },
        )
        self.assertEqual(resp.status_code, 302)
        user.refresh_from_db()
        self.assertEqual(user.first_name, "Maya")
        self.assertEqual(user.profile.bio, "Backend engineer")
