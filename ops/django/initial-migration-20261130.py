"""One-time controlled initial migration, local synthetic VPS only.
Run from the verified release as dch_migrate with the synthetic flags
and secret supplied by root; check fresh backup separately beforehand.
Not a replacement for the deliberately read-only vps_manage.py.
"""
import os
import pwd

if pwd.getpwuid(os.geteuid()).pw_name != "dch_migrate":
    raise SystemExit("WRONG_OS_IDENTITY")
os.environ["DJANGO_SETTINGS_MODULE"] = "dch_auth.vps_settings"

import django
django.setup()
from django.db import connection
from django.db.migrations.executor import MigrationExecutor
from django.core.management import call_command

expected = {
    "contenttypes": [
        "0001_initial", "0002_remove_content_type_name",
    ],
    "auth": [
        "0001_initial", "0002_alter_permission_name_max_length",
        "0003_alter_user_email_max_length", "0004_alter_user_username_opts",
        "0005_alter_user_last_login_null", "0006_require_contenttypes_0002",
        "0007_alter_validators_add_error_messages",
        "0008_alter_user_username_max_length",
        "0009_alter_user_last_name_max_length", "0010_alter_group_name_max_length",
        "0011_update_proxy_permissions", "0012_alter_user_first_name_max_length",
    ],
    "account": [
        "0001_initial", "0002_email_max_length",
        "0003_alter_emailaddress_create_unique_verified_email",
        "0004_alter_emailaddress_drop_unique_email",
        "0005_emailaddress_idx_upper_email", "0006_emailaddress_lower",
        "0007_emailaddress_idx_email",
        "0008_emailaddress_unique_primary_email_fixup",
        "0009_emailaddress_unique_primary_email",
    ],
    "learner": ["0001_initial"],
    "sessions": ["0001_initial"],
}
approved = {(app, name) for app, names in expected.items() for name in names}
with connection.cursor() as cur:
    cur.execute("SELECT session_user, current_user, current_database()")
    if cur.fetchone() != ("dch_migrate", "dch_owner", "dch_school"):
        raise SystemExit("DATABASE_IDENTITY_MISMATCH")
    cur.execute("SELECT pg_try_advisory_lock(763519, 20261130)")
    if cur.fetchone() != (True,):
        raise SystemExit("MIGRATION_LOCK_BUSY")
    cur.execute("SELECT count(*) FROM pg_tables WHERE schemaname NOT IN ('pg_catalog','information_schema')")
    if cur.fetchone() != (0,):
        raise SystemExit("DATABASE_NOT_EMPTY")

executor = MigrationExecutor(connection)
plan = executor.migration_plan(executor.loader.graph.leaf_nodes())
if any(backwards for _, backwards in plan):
    raise SystemExit("REVERSE_MIGRATION_FORBIDDEN")
actual = {(m.app_label, m.name) for m, _ in plan}
if actual != approved or len(plan) != len(approved):
    raise SystemExit("MIGRATION_PLAN_CHANGED")
print(f"APPROVED_MIGRATIONS={len(plan)}", flush=True)

call_command("migrate", interactive=False, verbosity=1)

executor = MigrationExecutor(connection)
if executor.migration_plan(executor.loader.graph.leaf_nodes()):
    raise SystemExit("MIGRATIONS_REMAIN")
with connection.cursor() as cur:
    cur.execute("SELECT app, name FROM django_migrations")
    if set(cur.fetchall()) != approved:
        raise SystemExit("MIGRATION_HISTORY_MISMATCH")
    cur.execute("SELECT count(*) FROM pg_tables WHERE schemaname='public' AND tableowner <> 'dch_owner'")
    if cur.fetchone() != (0,):
        raise SystemExit("TABLE_OWNER_MISMATCH")
    cur.execute("SELECT count(*) FROM auth_user")
    if cur.fetchone() != (0,):
        raise SystemExit("UNEXPECTED_USERS")
print("APPLIED_MIGRATIONS=25")
print("TABLE_OWNERS=PASS")
print("REAL_USERS=0")
print("DJANGO_INITIAL_MIGRATION=PASS")
