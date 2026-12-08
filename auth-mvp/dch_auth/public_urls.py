"""Public student routes, with account administration excluded."""
from django.urls import include, path
from allauth.account import urls as account_urls
from learner.student_preview import session_identity
from .beta_urls import urlpatterns as beta_patterns

_ALLOWED = {"account_signup", "account_confirm_email", "account_email_verification_sent"}
urlpatterns = [path("accounts/session/", session_identity), *beta_patterns, path("accounts/", include(
    [p for p in account_urls.urlpatterns if getattr(p, "name", None) in _ALLOWED]
))]
