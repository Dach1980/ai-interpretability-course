"""Isolated acceptance and beta relay: allowlisted mailboxes, Unix socket only."""
import json
import logging
import smtplib
import socket
import socketserver
from django.conf import settings
from django.core.mail import EmailMessage
from django.core.mail.backends.base import BaseEmailBackend
from django.core.mail.backends.smtp import EmailBackend
from .unisender import TransactionalBackend

MAX_BYTES = 65536


def deliver(payload, recipient, backend, sender="noreply@auth.dchai.ru"):
    allowed = {recipient.casefold()} if isinstance(recipient, str) else recipient
    if not isinstance(payload, dict) or set(payload) != {"subject", "body", "to"}:
        raise ValueError("Recipient or payload rejected")
    targets = payload["to"]
    if not isinstance(targets, list) or len(targets) != 1 or not isinstance(targets[0], str) or (allowed is not None and targets[0].casefold() not in allowed):
        raise ValueError("Recipient or payload rejected")
    recipient = targets[0]
    from django.core.validators import validate_email
    validate_email(recipient)
    if any(c in recipient for c in "\r\n,; "):
        raise ValueError("Invalid recipient")
    if not all(isinstance(payload[k], str) for k in ("subject", "body")):
        raise ValueError("Invalid message")
    if "\n" in payload["subject"] or "\r" in payload["subject"]:
        raise ValueError("Invalid subject")
    message = EmailMessage(payload["subject"], payload["body"],
                           from_email=sender, to=[recipient])
    if backend.send_messages([message]) != 1:
        raise RuntimeError("Delivery not accepted")


class RelayHandler(socketserver.StreamRequestHandler):
    def handle(self):
        self.request.settimeout(15)
        try:
            raw = self.rfile.readline(MAX_BYTES + 1)
            if len(raw) > MAX_BYTES or not raw.endswith(b"\n"):
                raise ValueError("Invalid frame")
            deliver(json.loads(raw), self.server.recipient, self.server.backend,
                    getattr(self.server, "sender", "noreply@auth.dchai.ru"))
            self.wfile.write(b"OK\n")
        except Exception as exc:
            code = exc.smtp_code if isinstance(exc, smtplib.SMTPResponseException) else None
            logging.getLogger(__name__).warning("Mail relay failure type=%s smtp_code=%s", type(exc).__name__, code)
            self.wfile.write(b"ERROR\n")


class UnixRelayBackend(BaseEmailBackend):
    def send_messages(self, email_messages):
        count = 0
        for msg in email_messages or []:
            if msg.cc or msg.bcc or msg.attachments or getattr(msg, "alternatives", []) or msg.reply_to:
                raise ValueError("Only plain transactional messages supported")
            raw = (json.dumps({"subject": msg.subject, "body": msg.body, "to": msg.to}) + "\n").encode()
            if len(raw) > MAX_BYTES:
                raise ValueError("Message too large")
            with socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as conn:
                conn.settimeout(20)
                conn.connect(settings.DCH_MAIL_RELAY_SOCKET)
                conn.sendall(raw)
                with conn.makefile("rb") as response:
                    if response.readline(16) != b"OK\n":
                        raise RuntimeError("Mail relay rejected message")
            count += 1
        return count


def serve(socket_path, recipient, smtp_config):
    # Caller is a dedicated foreground systemd process with a protected runtime directory.
    backend = build_backend(smtp_config)
    with socketserver.UnixStreamServer(socket_path, RelayHandler) as server:
        server.recipient = recipient
        server.backend = backend
        server.sender = smtp_config["DEFAULT_FROM_EMAIL"]
        server.serve_forever()


def build_backend(smtp_config):
    backend_class = {"dch_auth.unisender.TransactionalBackend": TransactionalBackend,
                     "django.core.mail.backends.smtp.EmailBackend": EmailBackend}[smtp_config["EMAIL_BACKEND"]]
    return backend_class(host=smtp_config["EMAIL_HOST"],
        port=smtp_config["EMAIL_PORT"], username=smtp_config["EMAIL_HOST_USER"],
        password=smtp_config["EMAIL_HOST_PASSWORD"], use_tls=smtp_config["EMAIL_USE_TLS"],
        use_ssl=smtp_config["EMAIL_USE_SSL"], timeout=10)
