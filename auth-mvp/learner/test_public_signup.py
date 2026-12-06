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
        address.verified = True
        address.save(update_fields=["verified"])
        self.assertTemplateUsed(self.client.get(url, secure=True), "learner/beta_dashboard.html")
        self.assertEqual(self.client.post(reverse("student_preview_update"), {
            "operation":"profile", "first_name":"Student"
        }, secure=True).status_code, 302)
        self.assertEqual(self.client.get("/admin/", secure=True).status_code, 404)
