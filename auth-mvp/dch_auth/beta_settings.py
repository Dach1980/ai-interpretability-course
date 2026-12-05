"""Opt-in restricted beta candidate. Never use for public signup."""
from .production_settings import *
from django.core.exceptions import ImproperlyConfigured
from django.core.validators import validate_email
import json

if os.environ.get("DCH_AUTH_BETA") != "1":
    raise ImproperlyConfigured("Explicit beta gate required")
# Operator-provisioned accounts only; no signup, email-change or admin routes.
raw = (Path(credential_dir) / "django-beta-allowlist").read_text(encoding="utf-8")
addresses = json.loads(raw)
if not isinstance(addresses, list) or not 1 <= len(addresses) <= 10:
    raise ImproperlyConfigured("Invalid beta allowlist")
for email in addresses:
    validate_email(email)
DCH_BETA_EMAILS = frozenset(email.casefold() for email in addresses)
ROOT_URLCONF = "dch_auth.beta_urls"
ACCOUNT_SIGNUP_ENABLED = False
DCH_STUDENT_PREVIEW = True
DCH_SYNTHETIC_LESSON_UIDS = frozenset(
    row["uid"] for row in json.loads(
        (Path(__file__).resolve().parents[1] / "learner/student_catalog.json").read_text(encoding="utf-8")
    )["lessons"]
)
# Mail stays closed unless the operator explicitly enables the accepted relay.
if os.environ.get("DCH_BETA_MAIL") == "1":
    EMAIL_BACKEND = "dch_auth.mail_relay.UnixRelayBackend"
    DCH_MAIL_RELAY_SOCKET = "/run/dchai-mail-beta/relay.sock"
    DEFAULT_FROM_EMAIL = "noreply@auth.dchai.ru"
    ACCOUNT_EMAIL_SUBJECT_PREFIX = "[DCH School AI] "
# Preserve explicit security limits and add password reset throttling.
ACCOUNT_RATE_LIMITS = {**ACCOUNT_RATE_LIMITS, "reset_password": "5/m/ip,3/h/key"}
LOGIN_URL = "account_login"
LOGIN_REDIRECT_URL = "/student-preview/"
ACCOUNT_LOGOUT_REDIRECT_URL = "/student-preview/"
