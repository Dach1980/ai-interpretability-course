import re
from django.test import TestCase, override_settings
from django.urls import reverse
from django.contrib.auth import get_user_model
from django.core import mail
from django.core.cache import cache
from allauth.account.models import EmailAddress
from learner.models import LegalAcceptance
from dch_auth.legal_forms import LEGAL_VERSION

@override_settings(ROOT_URLCONF="dch_auth.public_urls", DCH_PUBLIC_SIGNUP=True,
                   DCH_BETA_EMAILS=None, DCH_STUDENT_PREVIEW=True,
                   LOGIN_REDIRECT_URL="/student-preview/",
                   ACCOUNT_FORMS={"signup": "dch_auth.legal_forms.ConsentSignupForm"})
class PublicSignupTests(TestCase):
    def test_signup_requires_verified_email(self):
        cache.clear()
        email = "new-student@example.invalid"
        password = "Synthetic-only-A9!moon"
        response = self.client.get(reverse("account_signup"), secure=True)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "learner/auth_shell.html")
        self.assertContains(response, "Создайте аккаунт")
        response = self.client.post(reverse("account_signup"), {
            "email": email, "password1": password, "password2": password,
            "privacy_consent": "on", "user_agreement": "on", "legal_version": LEGAL_VERSION
        }, secure=True)
        self.assertEqual(response.status_code, 302)
        user = get_user_model().objects.get(email=email)
        self.assertEqual(LegalAcceptance.objects.filter(user=user, version=LEGAL_VERSION).count(), 2)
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

    def test_missing_or_stale_consent_rejected(self):
        cache.clear()
        data = {"email": "no-consent@example.invalid", "password1": "Synthetic-only-A9!moon", "password2": "Synthetic-only-A9!moon", "legal_version": LEGAL_VERSION}
        for extra in ({}, {"privacy_consent": "on"}, {"privacy_consent": "on", "user_agreement": "on", "legal_version": "stale"}):
            self.assertEqual(self.client.post(reverse("account_signup"), {**data, **extra}, secure=True).status_code, 200)
        self.assertFalse(get_user_model().objects.filter(email=data["email"]).exists())
        self.assertFalse(LegalAcceptance.objects.exists())
