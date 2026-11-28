# DCH Auth — synthetic MVP
Private test-only scaffold. Uses Django 5.2.19 LTS and django-allauth 65.23.0; no custom crypto or real email sending. No production settings, WSGI, deployment, PostgreSQL connection or Supabase migration. Signup is closed server-side by default; tests override only in memory. All emails use example.invalid and locmem. No real account data. Django's default username is internal; email is login method. Prototype progress API is limited to two synthetic catalog UIDs, uses authenticated verified-email account, ignores no caller-supplied owner (rejects unknown fields), and has CSRF checks. Not a complete registration flow or consent record.

Run locally in this directory with Python 3.12 and isolated venv:
```bash
python -m pip install -r requirements.txt
DCH_AUTH_SYNTHETIC_ONLY=1 python manage.py check
DCH_AUTH_SYNTHETIC_ONLY=1 python manage.py test -v 2
```

Before production: verify final dependency lock and vulnerability audit, PostgreSQL and TLS, real approved consent/legal documents and evidence, server-side launch gate, email delivery/authentication/SPF/DKIM/DMARC, token expiration/replay/reset/logout, persistent shared cache and reverse-proxy rate limiting, backup/restore, admin MFA, deletion/retention, actual UID catalog contract, RU/EN/ZH frontend, security review. No billing or service activation authorized. Never expose this test configuration or use it for real users.
