from unittest.mock import Mock
from django.test import SimpleTestCase
from dch_auth.mail_relay import deliver


class RelayTests(SimpleTestCase):
    def test_allowlisted_single_mailbox(self):
        backend = Mock()
        backend.send_messages.return_value = 1
        deliver({"subject": "Confirm", "body": "fixture", "to": ["owner@example.invalid"]},
                "owner@example.invalid", backend)
        msg = backend.send_messages.call_args.args[0][0]
        self.assertEqual(msg.to, ["owner@example.invalid"])
        self.assertEqual(msg.from_email, "noreply@auth.dchai.ru")

    def test_other_recipients_and_header_injection_rejected(self):
        backend = Mock()
        for payload in (
            {"subject": "Confirm", "body": "fixture", "to": ["other@example.invalid"]},
            {"subject": "Confirm\nBcc: other@example.invalid", "body": "fixture", "to": ["owner@example.invalid"]},
            {"subject": "Confirm", "body": "fixture", "to": ["owner@example.invalid"], "bcc": []},
        ):
            with self.assertRaises(ValueError):
                deliver(payload, "owner@example.invalid", backend)
        backend.send_messages.assert_not_called()

    def test_failure_is_not_success(self):
        backend = Mock()
        backend.send_messages.return_value = 0
        with self.assertRaises(RuntimeError):
            deliver({"subject": "Confirm", "body": "fixture", "to": ["owner@example.invalid"]},
                    "owner@example.invalid", backend)
