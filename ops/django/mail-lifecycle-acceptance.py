"""Operator-run disposable SQLite account lifecycle; no production DB or routes."""
import os
import secrets
import tempfile
from getpass import getpass
from pathlib import Path
from urllib.parse import urlsplit

os.environ["DCH_AUTH_SYNTHETIC_ONLY"] = "1"
os.environ["DJANGO_SETTINGS_MODULE"] = "dch_auth.settings"
os.environ.pop("DCH_AUTH_TEST_DB", None)
os.environ.pop("GITHUB_ACTIONS", None)

import django
from django.conf import settings

def route(prompt, prefix):
    raw = urlsplit(getpass(prompt))
    if raw.scheme != "https" or raw.netloc != "testserver" or not raw.path.startswith(prefix) or raw.query or raw.fragment:
        raise RuntimeError("Unexpected disposable test URL")
    return raw.path

def main():
    recipient = os.environ["DCH_MAIL_TEST_RECIPIENT"]
    if recipient.count("@") != 1 or any(c in recipient for c in "\r\n,; "):
        raise RuntimeError("Single recipient required")
    with tempfile.TemporaryDirectory(prefix="dchai-mail-lifecycle-") as directory:
        settings.DATABASES = {"default": {"ENGINE": "django.db.backends.sqlite3",
                                          "NAME": str(Path(directory) / "fixture.sqlite3")}}
        settings.SECRET_KEY = secrets.token_urlsafe(64)
        settings.DCH_SYNTHETIC_SIGNUP = True
        settings.EMAIL_BACKEND = "dch_auth.mail_relay.UnixRelayBackend"
        settings.DCH_MAIL_RELAY_SOCKET = "/run/dchai-mail-acceptance/relay.sock"
        settings.DEFAULT_FROM_EMAIL = "noreply@auth.dchai.ru"
        django.setup()
        from django.core.management import call_command
        from django.contrib.auth import get_user_model
        from django.test import Client
        from django.urls import reverse
        from allauth.account.models import EmailAddress
        from django.db import connections
        try:
            call_command("migrate", verbosity=0, interactive=False)
            client = Client()
            pw = "Aa9!" + secrets.token_urlsafe(28)
            new = "Bb8!" + secrets.token_urlsafe(28)
            client.post(reverse("account_signup"), {"email": recipient,"password1":pw,"password2":pw}, secure=True)
            user = get_user_model().objects.get(email=recipient)
            address = EmailAddress.objects.get(user=user)
            assert not address.verified
            assert client.get(reverse("cabinet"),secure=True).status_code == 403
            print("SIGNUP_AND_UNVERIFIED_DENIAL=PASS",flush=True)
            confirm = route("Paste received confirmation URL (hidden): ","/accounts/confirm-email/")
            client.get(confirm,secure=True)
            address.refresh_from_db()
            assert not address.verified
            client.post(confirm,secure=True)
            address.refresh_from_db()
            assert address.verified
            client.logout()
            client.post(reverse("account_login"),{"login":recipient,"password":pw},secure=True)
            assert client.get(reverse("cabinet"),secure=True).status_code == 200
            print("EMAIL_CONFIRMATION_AND_LOGIN=PASS",flush=True)
            client.post(reverse("account_logout"),secure=True)
            assert client.get(reverse("cabinet"),secure=True).status_code == 403
            assert client.post(reverse("account_reset_password"),{"email":recipient},secure=True).status_code == 302
            reset = route("Paste received password reset URL (hidden): ","/accounts/password/reset/key/")
            response = client.get(reset,secure=True)
            assert response.status_code == 302
            client.post(response["Location"],{"password1":new,"password2":new},secure=True)
            user.refresh_from_db()
            assert user.check_password(new) and not user.check_password(pw)
            replay=Client()
            response=replay.get(reset,secure=True)
            replay.post(response["Location"] if response.status_code==302 else reset,
                        {"password1":pw,"password2":pw},secure=True)
            user.refresh_from_db()
            assert user.check_password(new)
            client.logout()
            client.post(reverse("account_login"),{"login":recipient,"password":new},secure=True)
            assert client.get(reverse("cabinet"),secure=True).status_code == 200
            client.post(reverse("account_logout"),secure=True)
            assert client.get(reverse("cabinet"),secure=True).status_code == 403
            print("PASSWORD_RESET_REPLAY_LOGOUT=PASS",flush=True)
        finally:
            connections.close_all()
    print("DISPOSABLE_DATABASE_CLEANUP=PASS")

if __name__ == "__main__":
    main()
