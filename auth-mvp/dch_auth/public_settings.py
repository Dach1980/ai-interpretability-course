"""Explicit public student profile; closed by default."""
from .beta_settings import *

if os.environ.get("DCH_AUTH_PUBLIC_SIGNUP") != "1" or os.environ.get("DCH_BETA_MAIL") != "1":
    raise ImproperlyConfigured("Public signup requires explicit activation and mail relay")

DCH_PUBLIC_SIGNUP = True
DCH_BETA_EMAILS = None
ACCOUNT_SIGNUP_ENABLED = True
ROOT_URLCONF = "dch_auth.public_urls"
ACCOUNT_RATE_LIMITS = {**ACCOUNT_RATE_LIMITS, "signup": "3/m/ip,10/h/ip"}
PASSWORD_RESET_TIMEOUT = 3600
AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator", "OPTIONS": {"min_length": 12}},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
]

ACCOUNT_FORMS = {"signup": "dch_auth.legal_forms.ConsentSignupForm"}

DCH_REQUIRE_LEGAL_ACCEPTANCE = True
