"""Non-deployable test settings. No real mail, production databases or secrets."""
import os
from pathlib import Path
if os.environ.get("DCH_AUTH_SYNTHETIC_ONLY") != "1":
    raise RuntimeError("Synthetic test environment only")
SECRET_KEY = "test-only-not-a-production-secret"
DEBUG = False
ALLOWED_HOSTS = ["testserver", "localhost"]
ROOT_URLCONF = "dch_auth.urls"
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
TEMPLATES = [{
    "BACKEND": "django.template.backends.django.DjangoTemplates",
    "DIRS": [Path(__file__).resolve().parents[1] / "learner" / "templates"], "APP_DIRS": True, "OPTIONS": {"context_processors": [
        "django.template.context_processors.request",
        "django.contrib.auth.context_processors.auth",
        "django.contrib.messages.context_processors.messages",
    ]},
}]
AUTHENTICATION_BACKENDS = ["allauth.account.auth_backends.AuthenticationBackend"]
DATABASES = {"default": {"ENGINE": "django.db.backends.sqlite3", "NAME": ":memory:"}}
# A disposable PostgreSQL fixture is permitted only on the explicit CI path.
# No production DSN, hostname, password or database can be supplied here.
if os.environ.get("DCH_AUTH_TEST_DB") == "postgresql":
    if os.environ.get("GITHUB_ACTIONS") != "true":
        raise RuntimeError("PostgreSQL fixture is restricted to GitHub Actions")
    DATABASES = {"default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": "dch_auth_synthetic",
        "USER": "dch_auth_ci",
        "PASSWORD": "synthetic-ci-only-password",
        "HOST": "127.0.0.1",
        "PORT": "5432",
        "TEST": {"NAME": "test_dch_auth_synthetic"},
    }}
elif os.environ.get("DCH_AUTH_TEST_DB") not in (None, "", "sqlite"):
    raise RuntimeError("Unknown synthetic database backend")

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
EMAIL_BACKEND = "django.core.mail.backends.locmem.EmailBackend"
DEFAULT_FROM_EMAIL = "school@example.invalid"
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
LOGIN_URL = "account_login"
LOGIN_REDIRECT_URL = "/learner/"
SESSION_COOKIE_HTTPONLY = True
SESSION_COOKIE_SECURE = True
SESSION_COOKIE_SAMESITE = "Lax"
CSRF_COOKIE_SECURE = True
SECURE_CONTENT_TYPE_NOSNIFF = True
PASSWORD_RESET_TIMEOUT = 3600
AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator", "OPTIONS": {"min_length": 12}},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
]
DCH_SYNTHETIC_SIGNUP = False
# Only the isolated synthetic profile imports this allowlist.
import json
from pathlib import Path
DCH_SYNTHETIC_LESSON_UIDS = frozenset(
    item["uid"] for item in json.loads(
        (Path(__file__).resolve().parents[1] / "learner" / "student_catalog.json").read_text(encoding="utf-8")
    )["lessons"]
)
USE_TZ = True
LANGUAGE_CODE = "ru"

# Student cabinet integration is opt-in in synthetic tests only.
DCH_STUDENT_PREVIEW = False
