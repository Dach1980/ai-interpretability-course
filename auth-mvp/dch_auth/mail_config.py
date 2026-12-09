"""Validate future SMTP settings; never activates mail in closed production."""
import re
from pathlib import Path

def smtp_settings(host, port, sender, username, credential_directory, *, credential_name="django-smtp-password"):
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9.-]*", host) or "." not in host:
        raise ValueError("SMTP hostname required")
    if port not in (465, 587):
        raise ValueError("Encrypted SMTP port required")
    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", sender) or not username:
        raise ValueError("Sender and username required")
    credential = Path(credential_directory) / credential_name
    password = credential.read_text(encoding="utf-8").rstrip("\r\n")
    if not password or "\n" in password or "\r" in password:
        raise ValueError("Invalid SMTP credential")
    return dict(EMAIL_BACKEND="django.core.mail.backends.smtp.EmailBackend",
                EMAIL_HOST=host, EMAIL_PORT=port, EMAIL_HOST_USER=username,
                EMAIL_HOST_PASSWORD=password, EMAIL_USE_TLS=port == 587,
                EMAIL_USE_SSL=port == 465, EMAIL_TIMEOUT=10,
                DEFAULT_FROM_EMAIL=sender)
