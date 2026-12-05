import json
import tempfile
from pathlib import Path
from unittest.mock import patch

from django.core.mail import EmailMessage
from django.test import SimpleTestCase, override_settings
from dch_auth.unisender import TransactionalBackend, unisender_settings


class UnisenderTests(SimpleTestCase):
    def test_fixed_tls_transport_and_credential(self):
        with tempfile.TemporaryDirectory() as directory:
            Path(directory, "django-smtp-password").write_text("fixture-only")
            config = unisender_settings("fixture-user", directory)
        self.assertEqual(config["EMAIL_HOST"], "smtp.go2.unisender.ru")
        self.assertEqual(config["EMAIL_PORT"], 587)
        self.assertTrue(config["EMAIL_USE_TLS"])
        self.assertFalse(config["EMAIL_USE_SSL"])
        self.assertEqual(config["DEFAULT_FROM_EMAIL"], "noreply@auth.dchai.ru")
        self.assertEqual(config["EMAIL_HOST_PASSWORD"], "fixture-only")

    @override_settings(DCH_UNISENDER_SKIP_UNSUBSCRIBE_APPROVED=False)
    def test_tracking_disabled_without_mutating_original(self):
        message = EmailMessage("fixture", "body", to=["fixture@example.invalid"],
                               headers={"x-unisender-go": '{"track_links":1}'})
        with patch("django.core.mail.backends.smtp.EmailBackend.send_messages", return_value=1) as send:
            self.assertEqual(TransactionalBackend().send_messages([message]), 1)
        sent = send.call_args.args[0][0]
        self.assertEqual(json.loads(sent.extra_headers["X-UNISENDER-GO"]),
                         {"track_links": 0, "track_read": 0})
        self.assertNotIn("x-unisender-go", sent.extra_headers)
        self.assertIn("x-unisender-go", message.extra_headers)

    @override_settings(DCH_UNISENDER_SKIP_UNSUBSCRIBE_APPROVED=True)
    def test_unsubscribe_override_requires_explicit_approval(self):
        with patch("django.core.mail.backends.smtp.EmailBackend.send_messages", return_value=1) as send:
            TransactionalBackend().send_messages([EmailMessage("fixture", "body")])
        sent = send.call_args.args[0][0]
        self.assertEqual(json.loads(sent.extra_headers["X-UNISENDER-GO"])["skip_unsubscribe"], 1)
