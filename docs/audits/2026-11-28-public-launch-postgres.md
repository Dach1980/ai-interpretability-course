# Аудит публикации и подготовки PostgreSQL — 28.11.2026

## Scope и доказательства
Public main до текущего пакета: 94d75608b44eb5df4a8168614342f64c76a7d132. PR14 merged. PR15 draft (feedback, правовая приёмка отдельно). SEO PR16 previous head 590c2f511f0e3b16f2cc6aacfc0603fb8877c579: 4/4 CI success. Private auth PR1 previous head 121faf00f2213c312c3ae815b57e5032c39abd11: synthetic CI 46093728705 success. Новый принцип владельца: не подключать дополнительные платные сервисы; ZERO_EXTRA_COST_ARCHITECTURE_2026-11-28.md.

## Production incident
Run 46093658839 failed in deploy-pages; validate, catalog and Supabase migration jobs passed. Upload succeeded, REST saw artifact ID 15243035585, deploy-pages reported six artifacts and no named github-pages. Root cause not proven; candidate mitigation, no deployment success claimed. External read-only fetch for dchai.ru, robots.txt, sitemap.xml and public DNS failed. Actual production origin (Beget or Pages), current release and live SEO remain unverified. Do not infer publication from CI.

## Changes
Public PR16 head 0054e6b3dbc7c9bfb17b27b51faca04e75e659b6 synchronizes merged PR14 (six paths) with SEO candidate; unique Pages artifact name per run/attempt, exact name metadata check, SHA-256 live verification of sitemap URLs plus robots.txt. Public incident report: docs/management/PAGES_DEPLOY_INCIDENT_2026-11-28.md. At checkpoint Beget 46095765979 and SVG 46095765923 SUCCESS; Pages 46095765948 and catalog 46095765968 in progress. PR CI skips actual deployment.

Private PR1 head 2c716e1ed5e813b430f40eabfdd7bb0055c875c2: synthetic PostgreSQL 16 in GitHub CI, separate non-superuser test role, fixed local test database and synthetic credentials, no production DSN; psycopg 3.3.9 pinned; email confirm/login/logout lifecycle and DB uniqueness/deletion cascade tests. Run 46095805076 queued at checkpoint. No installation on VPS, no live mail.

## Findings and blockers
- P0: actual production origin and deployed release unverified; do not activate release blindly. Complete exact-head CI and reconcile main; verify read-only DNS, vhost, manifests, release identity, backups/rollback.
- P0: shared VPS capacity and legal launch gates unverified. Beget's location letter applies to the specific existing VPS; policy/contract analysis and mailbox data-processing terms still needed. Registration remains closed.
- P1: Pages artifact discovery candidate not proven in a live deployment.
- P1: PostgreSQL CI and expanded tests pending; existing synthetic SQLite test run was green, not proof of new tests.
- P1: free SMTP option, external email delivery, quota and data location unverified. No paid plans.
- P1: Search Console/Yandex ownership and sitemap submission pending production HTTP verification and account access.

## Operator read-only VPS inspection (first next action)
On an already authenticated VPS SSH session:
```bash
printf '\n===== RESOURCES =====\n'
uptime; free -h; swapon --show; df -h / /var; df -i /
printf '\n===== SERVICE STATES =====\n'
for service in nginx postgresql familytour dchai-feedback; do printf '%s: ' "$service"; systemctl is-active "$service" || true; done
printf '\n===== DCH RELEASE =====\n'
readlink -f /var/www/dchai/current
du -sh /var/www/dchai/releases /var/backups/dchai 2>/dev/null || true
printf '\n===== PUBLIC HTTP HEADERS =====\n'
for path in / /robots.txt /sitemap.xml; do
  curl -sS -I --max-time 15 "https://dchai.ru$path" | grep -Ei '^(HTTP/|server:|content-type:|x-robots-tag:|location:|last-modified:)' || true
done
printf '\n===== PUBLIC DNS =====\n'
getent ahostsv4 dchai.ru | awk '{print $1}' | sort -u
printf '\n===== LOCAL POSTGRES =====\n'
command -v psql || true
ss -ltn | awk 'NR==1 || $4 ~ /:5432$/'
```
Read-only. No password, environment file, Nginx full config, DB rows or private key output. Return only non-sensitive output; redact identifiers if needed. Confirm current host, service inventory and release before deciding on install. Commands not executed by assistant.

## Next
1. Exact-head green CI and actual origin. Review combined PR16, merge only when safe; publish through confirmed active origin (if Beget, operator-approved artifact from exact commit, verified digest and baseline rollback manifest), test all 184 URLs. No DNS changes.
2. Inspect VPS, capacity and Family Tour dependencies before PostgreSQL install. Keep DB socket/local only; separate owner/migration and runtime roles, non-superuser; production runtime NOCREATEDB; backups and restore to isolated test DB.
3. Verify included Beget/Mail.ru SMTP terms; no live data until approved. Local/synthetic tests first.
4. Prepare actual approved legal pages and versioned consent where applicable; confirm notification status, service providers, retention and deletion; no activation until acceptance.

## Дополнение — подтверждённая приёмка синтетической авторизации

GitHub Actions run [46095805076](https://github.com/Dach1980/ai-interpretability-course/actions/runs/46095805076) on exact head 2c716e1ed5e813b430f40eabfdd7bb0055c875c2: SUCCESS. SQLite job 140826752405: 7/7 PASS; PostgreSQL 16 job 140826752651: 7/7 PASS. Both logs confirm database migrations, Django system check (0 issues), confirmation/login/logout and uniqueness/deletion cascade tests. Total 14 test executions, 7 distinct scenarios across two backends. This supersedes the pending-auth-CI status above; no VPS or production registration, external SMTP, retention or legal acceptance tested. Public PR16 Beget and SVG green; other exact-head CI still in progress at last inspection.
