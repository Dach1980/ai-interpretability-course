"""Synthetic rollback-only smoke using the six existing supported GateTests.
Run under dch_app from verified release; never use Django's test runner on dch_school.
"""
import os
import unittest

os.environ["DJANGO_SETTINGS_MODULE"] = "dch_auth.vps_settings"

import django
django.setup()
from django.conf import settings
from django.db import connection, transaction
from django.test.utils import setup_test_environment, teardown_test_environment
from learner.tests import GateTests

tables = ("auth_user", "account_emailaddress", "account_emailconfirmation",
          "django_session", "learner_progress")
def counts():
    with connection.cursor() as cur:
        return [count(cur, table) for table in tables]

def count(cur, table):
    cur.execute("SELECT count(*) FROM public." + table)
    return cur.fetchone()[0]

with connection.cursor() as cur:
    cur.execute("SELECT session_user, current_user, current_database()")
    if cur.fetchone() != ("dch_app", "dch_app", "dch_school"):
        raise SystemExit("DATABASE_IDENTITY_MISMATCH")
if settings.DCH_SYNTHETIC_SIGNUP or not settings.EMAIL_BACKEND.endswith("locmem.EmailBackend"):
    raise SystemExit("UNSAFE_SETTINGS")
if any(counts()):
    raise SystemExit("DATABASE_NOT_EMPTY")

names = (
    "test_registration_closed_server_side",
    "test_synthetic_signup_requires_confirmation",
    "test_anonymous_and_unverified_cannot_read_or_write",
    "test_verified_owner_isolation_and_idempotent_updates",
    "test_csrf_required_for_progress",
    "test_confirm_email_then_login_and_logout",
)

setup_test_environment()
try:
    with transaction.atomic():
        result = unittest.TextTestRunner(verbosity=2).run(
            unittest.TestSuite(GateTests(name) for name in names))
        transaction.set_rollback(True)
finally:
    teardown_test_environment()

if any(counts()):
    raise SystemExit("SYNTHETIC_ROWS_REMAIN")
if settings.DCH_SYNTHETIC_SIGNUP:
    raise SystemExit("SIGNUP_GATE_NOT_RESTORED")
print("SYNTHETIC_ROWS_REMAIN=0")
print("SIGNUP_CLOSED=PASS")
if not result.wasSuccessful() or result.testsRun != len(names):
    raise SystemExit("DJANGO_VPS_SMOKE=FAIL")
print("DJANGO_VPS_SMOKE=PASS")
