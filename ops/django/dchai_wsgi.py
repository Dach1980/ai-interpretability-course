"""Synthetic-only WSGI entry point. No public routing."""
import os
import sys
from pathlib import Path

sys.path.insert(0, "/opt/dchai-auth/releases/20261201-b0b9ed5")
os.environ["DJANGO_SETTINGS_MODULE"] = "dch_auth.vps_settings"
credential = Path(os.environ["CREDENTIALS_DIRECTORY"]) / "django-secret"
os.environ["DCH_AUTH_SECRET_KEY"] = credential.read_text().strip()

from django.core.wsgi import get_wsgi_application

application = get_wsgi_application()
