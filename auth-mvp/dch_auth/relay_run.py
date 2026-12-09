"""Foreground relay launched only by an explicit acceptance service."""
import os
from pathlib import Path

def main():
    acceptance = os.environ.get("DCH_MAIL_ACCEPTANCE") == "1"
    beta = os.environ.get("DCH_MAIL_BETA") == "1"
    public = os.environ.get("DCH_MAIL_PUBLIC") == "1"
    if sum((acceptance, beta, public)) != 1:
        raise RuntimeError("Exactly one explicit relay profile required")
    os.environ["DCH_AUTH_SYNTHETIC_ONLY"] = "1"
    os.environ["DJANGO_SETTINGS_MODULE"] = "dch_auth.settings"
    import django
    django.setup()
    from .unisender import unisender_settings
    from .mail_config import smtp_settings
    from .mail_relay import serve
    directory = Path(os.environ["RUNTIME_DIRECTORY"])
    if directory != Path("/run/dchai-mail-acceptance" if acceptance else "/run/dchai-mail-beta"):
        raise RuntimeError("Unexpected runtime directory")
    if acceptance:
        recipient = os.environ["DCH_MAIL_TEST_RECIPIENT"]
        if not recipient or any(c in recipient for c in "\r\n,; ") or recipient.count("@") != 1:
            raise RuntimeError("Single recipient required")
    elif public:
        recipient = None
    else:
        import json
        from django.core.validators import validate_email
        addresses = json.loads((Path(os.environ["CREDENTIALS_DIRECTORY"]) / "django-beta-allowlist").read_text())
        if not isinstance(addresses, list) or not 1 <= len(addresses) <= 10:
            raise RuntimeError("Invalid beta allowlist")
        for address in addresses:
            validate_email(address)
        recipient = frozenset(address.casefold() for address in addresses)
    os.umask(0o007)
    provider = os.environ.get("DCH_MAIL_PROVIDER", "unisender")
    if provider == "beget":
        config = smtp_settings("smtp.beget.com", 465, "noreply@dchai.ru",
                               "noreply@dchai.ru", os.environ["CREDENTIALS_DIRECTORY"],
                               credential_name="django-beget-smtp-password")
    elif provider == "unisender":
        config = unisender_settings(os.environ["DCH_SMTP_USERNAME"], os.environ["CREDENTIALS_DIRECTORY"])
    else:
        raise RuntimeError("Unknown mail provider")
    serve(str(directory / "relay.sock"), recipient, config)

if __name__ == "__main__":
    main()
