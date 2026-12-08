"""Closed-public candidate; never use the synthetic settings or credential."""
import os
import pwd
from pathlib import Path

if os.environ.get("DCH_AUTH_PRODUCTION") != "1":
    raise RuntimeError("Explicit production profile required")
if any(os.environ.get(key) for key in ("DCH_AUTH_SYNTHETIC_ONLY", "DCH_AUTH_VPS_INTEGRATION", "DCH_AUTH_TEST_DB", "GITHUB_ACTIONS", "DCH_AUTH_SECRET_KEY")):
    raise RuntimeError("Synthetic/CI environment forbidden")
if pwd.getpwuid(os.geteuid()).pw_name != "dch_app":
    raise RuntimeError("Dedicated runtime identity required")
credential_dir = os.environ.get("CREDENTIALS_DIRECTORY")
if not credential_dir:
    raise RuntimeError("systemd production credential required")
SECRET_KEY = (Path(credential_dir) / "django-production-secret").read_text().strip()
if len(SECRET_KEY) < 50 or SECRET_KEY == "test-only-not-a-production-secret":
    raise RuntimeError("Invalid production secret")

DEBUG = False
ALLOWED_HOSTS = ["dchai.ru"]
ROOT_URLCONF = "dch_auth.production_urls"
INSTALLED_APPS = [
    "django.contrib.auth", "django.contrib.contenttypes", "django.contrib.sessions",
    "django.contrib.messages", "allauth", "allauth.account", "learner",
]
MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "allauth.account.middleware.AccountMiddleware",
]
TEMPLATES = [{"BACKEND": "django.template.backends.django.DjangoTemplates",
              "DIRS": [Path(__file__).resolve().parents[1] / "learner" / "templates"], "APP_DIRS": True, "OPTIONS": {"context_processors": [
                  "django.template.context_processors.request",
                  "django.contrib.auth.context_processors.auth",
                  "django.contrib.messages.context_processors.messages",
              ]}}]
DATABASES = {"default": {"ENGINE": "django.db.backends.postgresql",
    "NAME": "dch_school", "USER": "dch_app", "HOST": "/var/run/postgresql",
    "PORT": "5432", "PASSWORD": "", "CONN_MAX_AGE": 0,
    "OPTIONS": {"connect_timeout": 5}}}
CACHES = {"default": {"BACKEND": "django.core.cache.backends.redis.RedisCache",
    "LOCATION": "unix:///run/dchai-redis/redis.sock",
    "KEY_PREFIX": "dchai-production-v1", "TIMEOUT": 300,
    "OPTIONS": {"socket_connect_timeout": 2, "socket_timeout": 2}}}

AUTHENTICATION_BACKENDS = ["allauth.account.auth_backends.AuthenticationBackend"]
ACCOUNT_ADAPTER = "dch_auth.adapter.ClosedByDefaultAdapter"
ACCOUNT_LOGIN_METHODS = {"email"}
ACCOUNT_SIGNUP_FIELDS = ["email*", "password1*", "password2*"]
ACCOUNT_EMAIL_VERIFICATION = "mandatory"
ACCOUNT_EMAIL_CONFIRMATION_EXPIRE_DAYS = 1
ACCOUNT_CONFIRM_EMAIL_ON_GET = False
ACCOUNT_LOGIN_ON_EMAIL_CONFIRMATION = False
ACCOUNT_UNIQUE_EMAIL = True
ACCOUNT_PREVENT_ENUMERATION = True
ACCOUNT_RATE_LIMITS = {"signup": "5/m/ip", "login_failed": "5/m/ip,5/5m/key"}
ALLAUTH_TRUSTED_CLIENT_IP_HEADER = "X-Real-IP"
ALLAUTH_TRUSTED_PROXY_COUNT = 0
LOGIN_URL = "/student-preview/"
LOGIN_REDIRECT_URL = "/student-preview/"
SESSION_COOKIE_NAME = "dchai_student_session"
SESSION_COOKIE_HTTPONLY = True
SESSION_COOKIE_SECURE = True
SESSION_COOKIE_SAMESITE = "Lax"
CSRF_COOKIE_NAME = "dchai_student_csrf"
CSRF_COOKIE_SECURE = True
CSRF_COOKIE_SAMESITE = "Lax"
CSRF_TRUSTED_ORIGINS = ["https://dchai.ru"]
SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
USE_X_FORWARDED_HOST = False
SECURE_SSL_REDIRECT = True
SECURE_CONTENT_TYPE_NOSNIFF = True
SECURE_REFERRER_POLICY = "same-origin"
X_FRAME_OPTIONS = "DENY"
# HSTS is a separate vhost-wide decision, not enabled by this candidate.
SECURE_HSTS_SECONDS = 0
EMAIL_BACKEND = "dch_auth.closed_mail.ClosedMailBackend"
DCH_SYNTHETIC_SIGNUP = False
DCH_STUDENT_PREVIEW = False
DCH_SYNTHETIC_LESSON_UIDS = set()
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
LANGUAGE_CODE = "ru"
USE_TZ = True

