from django.core.mail.backends.base import BaseEmailBackend

class ClosedMailBackend(BaseEmailBackend):
    """Fail closed: the prelaunch profile cannot send email."""
    def send_messages(self, email_messages):
        if email_messages:
            raise RuntimeError("Email is disabled until SMTP launch approval")
        return 0

