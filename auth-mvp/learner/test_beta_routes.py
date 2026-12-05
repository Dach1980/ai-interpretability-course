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
