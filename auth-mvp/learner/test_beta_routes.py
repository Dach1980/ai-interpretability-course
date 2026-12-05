from django.test import SimpleTestCase, override_settings
from django.urls import resolve, Resolver404, reverse

@override_settings(ROOT_URLCONF="dch_auth.beta_urls")
class BetaRouteTests(SimpleTestCase):
    def test_only_expected_routes(self):
        for name in ("account_login","account_logout","account_reset_password","student_preview","student_preview_update"):
            self.assertEqual(resolve(reverse(name)).url_name, name)
        for path in ("/accounts/signup/","/accounts/email/","/admin/","/learner/"):
            with self.assertRaises(Resolver404):
                resolve(path)

from django.test import TestCase
from django.contrib.auth import get_user_model
from allauth.account.models import EmailAddress

@override_settings(ROOT_URLCONF="dch_auth.beta_urls", DCH_STUDENT_PREVIEW=True,
                   DCH_BETA_EMAILS=frozenset({"invited@example.invalid"}),
                   ACCOUNT_SIGNUP_ENABLED=False)
class BetaAccessTests(TestCase):
    def test_verified_noninvite_denied_and_invite_can_read(self):
        for email in ("invited@example.invalid","other@example.invalid"):
            user=get_user_model().objects.create_user(username=email,email=email,password="Only-test-12345!")
            EmailAddress.objects.create(user=user,email=email,primary=True,verified=True)
            self.client.force_login(user)
            expected=200 if email.startswith("invited") else 403
            self.assertEqual(self.client.get(reverse("student_preview"),secure=True).status_code,expected)
            if expected==403:
                self.assertEqual(self.client.post(reverse("student_preview_update"),{"lesson_uid":"les-a-0001","completed":"true"},secure=True).status_code,403)
