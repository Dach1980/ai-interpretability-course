"""Explicit opt-in SMTP transport; never imported by closed settings."""
from copy import copy
import json
from django.core.mail.backends.smtp import EmailBackend
from django.conf import settings
from .mail_config import smtp_settings


def unisender_settings(username, credential_directory):
    config = smtp_settings("smtp.go2.unisender.ru", 587,
                           "noreply@auth.dchai.ru", username, credential_directory)
    config.update(EMAIL_BACKEND="dch_auth.unisender.TransactionalBackend")
    return config


class TransactionalBackend(EmailBackend):
    def send_messages(self, email_messages):
        prepared = []
        for original in email_messages or []:
            message = copy(original)
            message.extra_headers = {
                key: value for key, value in original.extra_headers.items()
                if key.lower() != "x-unisender-go"
            }
            options = {"track_links": 0, "track_read": 0}
            if getattr(settings, "DCH_UNISENDER_SKIP_UNSUBSCRIBE_APPROVED", False) is True:
                options["skip_unsubscribe"] = 1
            message.extra_headers["X-UNISENDER-GO"] = json.dumps(options)
            prepared.append(message)
        return super().send_messages(prepared)
