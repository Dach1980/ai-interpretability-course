from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import Mock
from django.test import SimpleTestCase
from django.core.mail.backends.smtp import EmailBackend
from dch_auth.mail_config import smtp_settings
from dch_auth.mail_relay import build_backend, deliver

class BegetMailTests(SimpleTestCase):
    def test_transport_and_sender(self):
        with TemporaryDirectory() as directory:
            Path(directory, "django-beget-smtp-password").write_text("fixture-only")
            config = smtp_settings("smtp.beget.com", 465, "noreply@dchai.ru",
                                   "noreply@dchai.ru", directory,
                                   credential_name="django-beget-smtp-password")
            backend = build_backend(config)
            self.assertIs(type(backend), EmailBackend)
            self.assertTrue(backend.use_ssl)
            self.assertFalse(backend.use_tls)
            self.assertEqual(backend.username, "noreply@dchai.ru")
            mock = Mock()
            mock.send_messages.return_value = 1
            deliver({"subject": "Confirm", "body": "fixture", "to": ["student@example.invalid"]},
                    None, mock, config["DEFAULT_FROM_EMAIL"])
            email = mock.send_messages.call_args.args[0][0]
            self.assertEqual(email.from_email, "noreply@dchai.ru")
            self.assertNotIn("X-UNISENDER-GO", email.extra_headers)
