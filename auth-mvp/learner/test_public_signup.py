import re
from django.test import TestCase, override_settings
from django.urls import reverse
from django.contrib.auth import get_user_model
from django.core import mail
from django.core.cache import cache
from allauth.account.models import EmailAddress

@override_settings(ROOT_URLCONF="dch_auth.public_urls", DCH_PUBLIC_SIGNUP=True,
                   DCH_BETA_EMAILS=None, DCH_STUDENT_PREVIEW=True,
                   LOGIN_REDIRECT_URL="/student-preview/")
class PublicSignupTests(TestCase):
    def test_signup_requires_verified_email(self):
        cache.clear()
        email = "new-student@example.invalid"
        password = "Synthetic-only-A9!moon"
        self.assertEqual(self.client.get(reverse("account_signup"), secure=True).status_code, 200)
        response = self.client.post(reverse("account_signup"), {
            "email": email, "password1": password, "password2": password
        }, secure=True)
        self.assertEqual(response.status_code, 302)
        user = get_user_model().objects.get(email=email)
        address = EmailAddress.objects.get(user=user)
        self.assertFalse(address.verified)
        self.assertEqual(len(mail.outbox), 1)
        self.client.force_login(user)
        url = reverse("student_preview")
        self.assertEqual(self.client.get(url, secure=True).status_code, 403)
        self.client.logout()
        route = re.findall(r"https://testserver(/accounts/confirm-email/[^/\s]+/)", mail.outbox[0].body)[0]
        self.client.get(route, secure=True)
        address.refresh_from_db()
        self.assertFalse(address.verified)
        self.client.post(route, secure=True)
        address.refresh_from_db()
        self.assertTrue(address.verified)
        self.client.logout()
        self.client.post(reverse("account_login"), {"login": email, "password": password}, secure=True)
        self.assertTemplateUsed(self.client.get(url, secure=True), "learner/beta_dashboard.html")
        self.assertEqual(self.client.post(reverse("student_preview_update"), {
            "operation":"profile", "first_name":"Student"
        }, secure=True).status_code, 302)
        self.assertEqual(self.client.get("/admin/", secure=True).status_code, 404)
        self.client.logout()
        self.client.post(reverse("account_reset_password"), {"email": email}, secure=True)
        route = re.findall(r"https://testserver(/accounts/password/reset/key/[^/\s]+/)", mail.outbox[-1].body)[0]
        response = self.client.get(route, secure=True)
        self.assertEqual(response.status_code, 302)
        new_password = "New-synthetic-A9!sunrise"
        self.client.post(response["Location"], {"password1":new_password,"password2":new_password}, secure=True)
        user.refresh_from_db()
        self.assertTrue(user.check_password(new_password))
