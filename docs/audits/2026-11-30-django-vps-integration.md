# Django VPS integration audit — 2026-11-30

## Verified source and CI
Private PR #1 is open/draft; head 2c716e1ed5e813b430f40eabfdd7bb0055c875c2, branch feature/auth-mvp-2026-11-28. Reviewed settings.py, manage.py, adapter.py, urls.py, learner models/views/tests, requirements files, README and auth-mvp-ci.yml at exact head. GitHub run 46095805076 jobs test 140826752405 and postgres 140826752651 both completed success on exact head; seven distinct scenarios on each backend (14 executions). No new CI run performed in this audit. Private main before audit 7c11608a2067662be14e92a6c0ce2f5b74557c52; draft branch must not replace newer main documentation.

## Current implementation and limits
- Django==5.2.19, django-allauth==65.23.0, psycopg[binary]==3.3.9 pins; transitive dependency lock/security audit not established by these pins.
- Synthetic settings require DCH_AUTH_SYNTHETIC_ONLY=1; SQLite memory or fixed disposable TCP PostgreSQL fixture only with GITHUB_ACTIONS=true. manage.py only permits test/check/makemigrations. No WSGI or production deployment settings.
- ClosedByDefaultAdapter denies signup unless test setting overridden. Locmem email and example.invalid fixtures. Mandatory confirmation; email confirmation GET does not change verification, POST does; login/logout tested. Password reset timeout configured but full reset/expiry/replay not tested.
- Progress model unique user/lesson UID, completed/bookmarked, cascade on account deletion; JSON cabinet/POST progress scoped to verified primary email and authenticated user; CSRF and unknown-field checks; only two synthetic lesson UIDs. No actual frontend or consent ledger.
- Current rate limit overrides only signup/login_failed; cache and proxy behavior under multiple workers not verified. Do not equate synthetic tests with security acceptance.

## VPS integration design (proposed, not deployed)
1. Read-only preflight Python 3.12/venv/apt inventory and isolated /opt/dchai-auth path, verify no conflict. No existing dchai or Family Tour environment changes.
2. Keep test settings and CI guard intact. Separate explicitly synthetic VPS settings/entrypoint, hard-coded Unix socket /var/run/postgresql and database dch_school; choose fixed role based on dedicated OS identity, no arbitrary DSN, no database password. Migrations use dch_migrate and explicit SET ROLE dch_owner on each connection; runtime dch_app never owner. Validate session_user/current_user and DB identity before migrations. Runtime cannot create test DB; CI test runner stays separate.
3. Before any migration, create unique fresh restricted-role pg_dump and verify checksum/restore procedure, because daily backups reuse existing same-day snapshot. Existing timer unchanged. Document independent encrypted off-VPS recovery and role/config recovery as remaining release gate.
4. Isolated root-owned immutable source and venv, separate writable runtime location if needed. No production secret in Git. Synthetic local-only check/migrate plan first, then reviewed migrations, inspect all table/sequence owners and ACL; compare runtime/backup access. No real emails, no learner data, no public Nginx route, no signup. Synthetic data lifecycle cleanup after tests.
5. Gunicorn/systemd only after local integration succeeds, using private Unix socket or loopback, no public route until security/legal gates approved. Actual catalog integration and multilingual UI separate. Final production dependency audit, consent/privacy/retention, mail delivery, password reset/replay, rate limits, backup recovery required.

## Next operator command
Read-only Python and venv package check, path collision check and available disk. Use concise output. No installation or server changes authorized in this step. Zero extra cost; no new paid service. Assistant has no direct SSH.
