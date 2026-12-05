"""Foreground relay launched only by an explicit acceptance service."""
import os
from pathlib import Path

def main():
    if os.environ.get("DCH_MAIL_ACCEPTANCE") != "1":
        raise RuntimeError("Acceptance only")
    os.environ["DCH_AUTH_SYNTHETIC_ONLY"] = "1"
    os.environ["DJANGO_SETTINGS_MODULE"] = "dch_auth.settings"
    import django
    django.setup()
    from .unisender import unisender_settings
    from .mail_relay import serve
    directory = Path(os.environ["RUNTIME_DIRECTORY"])
    if directory != Path("/run/dchai-mail-acceptance"):
        raise RuntimeError("Unexpected runtime directory")
    recipient = os.environ["DCH_MAIL_TEST_RECIPIENT"]
    if not recipient or any(c in recipient for c in "\r\n,; ") or recipient.count("@") != 1:
        raise RuntimeError("Single recipient required")
    os.umask(0o007)
    serve(str(directory / "relay.sock"), recipient,
          unisender_settings(os.environ["DCH_SMTP_USERNAME"], os.environ["CREDENTIALS_DIRECTORY"]))

if __name__ == "__main__":
    main()
