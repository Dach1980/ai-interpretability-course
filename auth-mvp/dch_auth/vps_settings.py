"""Local synthetic VPS integration. Not production settings."""
import os
import pwd

if os.environ.get("DCH_AUTH_SYNTHETIC_ONLY") != "1" or os.environ.get("DCH_AUTH_VPS_INTEGRATION") != "1":
    raise RuntimeError("Explicit local synthetic VPS integration required")
if os.environ.get("DCH_AUTH_TEST_DB") or os.environ.get("GITHUB_ACTIONS"):
    raise RuntimeError("CI database configuration is not allowed here")

from .settings import *

role = pwd.getpwuid(os.geteuid()).pw_name
if role not in {"dch_app", "dch_migrate"}:
    raise RuntimeError("Dedicated service identity required")

SECRET_KEY = os.environ.get("DCH_AUTH_SECRET_KEY", "")
if len(SECRET_KEY) < 50 or SECRET_KEY == "test-only-not-a-production-secret":
    raise RuntimeError("Separate local secret key required")

DEBUG = False
ALLOWED_HOSTS = ["localhost", "127.0.0.1", "testserver"]
DCH_SYNTHETIC_SIGNUP = False
EMAIL_BACKEND = "django.core.mail.backends.locmem.EmailBackend"
DATABASES = {"default": {
    "ENGINE": "django.db.backends.postgresql",
    "NAME": "dch_school",
    "USER": role,
    "HOST": "/var/run/postgresql",
    "PORT": "5432",
    "PASSWORD": "",
    "CONN_MAX_AGE": 0,
    "OPTIONS": {"connect_timeout": 5},
}}
if role == "dch_migrate":
    DATABASES["default"]["OPTIONS"]["assume_role"] = "dch_owner"
