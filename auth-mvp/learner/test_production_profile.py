"""Tests inspect the candidate without opening real database/cache connections."""
import os
import runpy
import tempfile
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch
from django.test import SimpleTestCase, Client, override_settings
from dch_auth.closed_mail import ClosedMailBackend

class ProductionProfileTests(SimpleTestCase):
    def load(self, changes=None, role="dch_app"):
        with tempfile.TemporaryDirectory() as directory:
            (Path(directory) / "django-production-secret").write_text("synthetic-inspection-only-" * 4)
            env = {"DCH_AUTH_PRODUCTION": "1", "CREDENTIALS_DIRECTORY": directory}
            if changes:
                env.update(changes)
            with patch.dict(os.environ, env, clear=True), patch("pwd.getpwuid", return_value=SimpleNamespace(pw_name=role)):
                return runpy.run_module("dch_auth.production_settings")
    def test_closed_profile(self):
        s = self.load()
        self.assertFalse(s["DEBUG"])
        self.assertFalse(s["DCH_SYNTHETIC_SIGNUP"])
        self.assertFalse(s["DCH_STUDENT_PREVIEW"])
        self.assertEqual(s["DCH_SYNTHETIC_LESSON_UIDS"], set())
        self.assertEqual(s["ALLOWED_HOSTS"], ["dchai.ru"])
        self.assertEqual(s["CACHES"]["default"]["LOCATION"], "unix:///run/dchai-redis/redis.sock")
        self.assertEqual(s["ALLAUTH_TRUSTED_CLIENT_IP_HEADER"], "X-Real-IP")
        self.assertTrue(s["SESSION_COOKIE_SECURE"] and s["CSRF_COOKIE_SECURE"])
        self.assertEqual(s["DATABASES"]["default"]["USER"], "dch_app")
    def test_fail_closed_environment(self):
        for change in ({"DCH_AUTH_PRODUCTION": "0"}, {"DCH_AUTH_SYNTHETIC_ONLY": "1"}, {"GITHUB_ACTIONS": "true"}, {"DCH_AUTH_SECRET_KEY": "test"}):
            with self.assertRaises(RuntimeError):
                self.load(change)
        with self.assertRaises(RuntimeError):
            self.load(role="root")
    def test_mail_disabled(self):
        with self.assertRaises(RuntimeError):
            ClosedMailBackend().send_messages([object()])
    @override_settings(ROOT_URLCONF="dch_auth.production_urls")
    def test_closed_routes(self):
        c = Client()
        for locale in ("ru", "en", "zh"):
            response = c.get("/student-preview/", {"lang": locale})
            self.assertEqual(response.status_code, 200)
            self.assertIn("noindex", response["X-Robots-Tag"])
            self.assertContains(response, "<html lang=\"" + locale + "\"")
        for path in ("/accounts/login/", "/accounts/signup/", "/student-preview/update/", "/admin/"):
            self.assertEqual(c.get(path).status_code, 404)
            self.assertEqual(c.post(path).status_code, 404)
        self.assertEqual(c.post("/student-preview/").status_code, 405)

