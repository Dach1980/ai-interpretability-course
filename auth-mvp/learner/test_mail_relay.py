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

    def test_actual_unix_socket_roundtrip(self):
        import socketserver
        import tempfile
        import threading
        from pathlib import Path
        from django.core.mail import EmailMessage
        from django.test import override_settings
        from dch_auth.mail_relay import RelayHandler, UnixRelayBackend
        with tempfile.TemporaryDirectory() as directory:
            path = str(Path(directory) / "relay.sock")
            with socketserver.UnixStreamServer(path, RelayHandler) as server:
                server.recipient = "owner@example.invalid"
                server.backend = Mock()
                server.backend.send_messages.return_value = 1
                thread = threading.Thread(target=server.serve_forever, daemon=True)
                thread.start()
                try:
                    with override_settings(DCH_MAIL_RELAY_SOCKET=path):
                        relay = UnixRelayBackend()
                        self.assertEqual(relay.send_messages([EmailMessage("Confirm", "test", to=[server.recipient])]), 1)
                        with self.assertRaises(RuntimeError):
                            relay.send_messages([EmailMessage("Confirm", "test", to=["other@example.invalid"])])
                    self.assertEqual(server.backend.send_messages.call_count, 1)
                finally:
                    server.shutdown()
                    thread.join()

    def test_beta_allowlist(self):
        backend = Mock()
        backend.send_messages.return_value = 1
        allowed = frozenset({"one@example.invalid", "two@example.invalid"})
        for address in allowed:
            deliver({"subject": "Reset", "body": "fixture", "to": [address]}, allowed, backend)
        for targets in (["three@example.invalid"], list(allowed), [], "one@example.invalid", [None]):
            with self.assertRaises(ValueError):
                deliver({"subject": "Reset", "body": "fixture", "to": targets}, allowed, backend)
        self.assertEqual(backend.send_messages.call_count, 2)
