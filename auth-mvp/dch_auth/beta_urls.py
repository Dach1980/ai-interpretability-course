"""Restricted account routes for a future operator-provisioned beta."""
from django.urls import include, path
from allauth.account import urls as account_urls
from allauth.account.views import LoginView
from learner import student_preview

_ALLOWED = {
    "account_logout", "account_reset_password",
    "account_reset_password_done", "account_reset_password_from_key",
    "account_reset_password_from_key_done",
}
urlpatterns = [
    path("student-preview/", student_preview.student_preview, name="student_preview"),
    path("student-preview/update/", student_preview.student_preview_update, name="student_preview_update"),
    path("accounts/login/", LoginView.as_view(template_name="learner/beta_login.html"), name="account_login"),
    path("accounts/", include([p for p in account_urls.urlpatterns if getattr(p, "name", None) in _ALLOWED])),
]
