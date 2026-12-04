#!/usr/bin/env python3
"""Read-only integration gate; no migration execution or HTTP server."""
import os
import sys

allowed = {("check",), ("showmigrations",), ("migrate", "--plan")}
if tuple(sys.argv[1:]) not in allowed:
    raise SystemExit("Only check, showmigrations and migrate --plan permitted")

os.environ["DJANGO_SETTINGS_MODULE"] = "dch_auth.vps_settings"
import django
django.setup()
from django.db import connection
from django.core.management import execute_from_command_line

role = connection.settings_dict["USER"]
expected = "dch_owner" if role == "dch_migrate" else role
with connection.cursor() as cursor:
    cursor.execute("SELECT session_user, current_user, current_database()")
    if cursor.fetchone() != (role, expected, "dch_school"):
        raise SystemExit("DATABASE_IDENTITY_MISMATCH")
print(f"DATABASE_IDENTITY={role}/{expected}/dch_school")
execute_from_command_line(sys.argv)
