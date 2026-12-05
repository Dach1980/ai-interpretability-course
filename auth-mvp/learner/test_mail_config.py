import tempfile
from pathlib import Path
from django.test import SimpleTestCase
from dch_auth.mail_config import smtp_settings

class MailConfigTests(SimpleTestCase):
    def test_encrypted_transport_and_external_credential(self):
        with tempfile.TemporaryDirectory() as tmp:
            Path(tmp, "django-smtp-password").write_text("synthetic-secret\n")
            for port in (465, 587):
                settings = smtp_settings("smtp.example.invalid", port, "school@example.invalid", "school", tmp)
                self.assertEqual(settings["EMAIL_USE_TLS"], port == 587)
                self.assertEqual(settings["EMAIL_USE_SSL"], port == 465)
                self.assertEqual(settings["EMAIL_HOST_PASSWORD"], "synthetic-secret")
            with self.assertRaises(ValueError):
                smtp_settings("smtp.example.invalid", 25, "school@example.invalid", "school", tmp)
    def test_missing_credential_fails_closed(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(FileNotFoundError):
                smtp_settings("smtp.example.invalid", 587, "school@example.invalid", "school", tmp)
