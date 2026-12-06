# PROJECT CURRENT STATE — DCH School

Snapshot 28.11.2026, following owner instruction to maintain durable reports. Always verify live GitHub and exact heads before acting.

## Start here
- [Permanent working-memory protocol](PROJECT_WORKING_MEMORY.md)
- [Latest audit — publication and PostgreSQL](audits/2026-11-28-public-launch-postgres.md)
- [Zero Extra Cost architecture](ZERO_EXTRA_COST_ARCHITECTURE_2026-11-28.md)
- [Beget support reply](BEGET_SUPPORT_RESPONSE_2026-11-28.md)
- [Public launch phase 2](PUBLIC_LAUNCH_PHASE_2_2026-11-28.md)
- [Public launch roadmap](PUBLIC_LAUNCH_SEO_2026-11-28.md)
- [Personal data audit](PERSONAL_DATA_AUDIT_2026-11-27.md)
- [VPS handoff](BEGET_VPS_HANDOFF_2026-11-26.md)
- [Historical project handoff](PROJECT_HANDOVER_2026-11-25.md)

## Repositories
- Public: https://github.com/Dach1980/ai-research-dch-school — public site dchai.ru; main 94d75608b44eb5df4a8168614342f64c76a7d132 at inspection; PR14 merged; PR16 candidate 0054e6b3dbc7c9bfb17b27b51faca04e75e659b6; PR15 draft pending feedback/legal gate.
- Private: https://github.com/Dach1980/ai-interpretability-course — documentation, auth MVP PR1 candidate 2c716e1ed5e813b430f40eabfdd7bb0055c875c2. Signup closed. No paid services or actual data migration.
- Canonical program 4 tracks/167 planned lessons; latest verified catalog snapshot 54 open published lesson triplets (Track A); actual public availability separate. SEO candidate 184 URLs including 10 track pages, 9 news, 3 homepages.

## Next action
Read latest audit, check exact-head CI (public PR16 and private PR1), obtain read-only VPS outputs from operator (command in audit); identify live origin before publication. Do not assume hosting migration. No production changes or DNS changes. New work sessions must update this file and append audit evidence. Keep originals of Beget PDFs outside the repo as appropriate; do not discard files that are only in chat.

## Latest verified test checkpoint
Private auth PR1: exact head 2c716e1, run 46095805076 SUCCESS, SQLite 7/7 and PostgreSQL 16 7/7. Production remains disabled. Public PR16: Beget/SVG green, full CI pending at last inspection. Recheck before merging. See dated audit addendum.

## Checkpoint 2026-11-30 (supersedes prior pending CI and origin assumptions)
See [live origin audit](audits/2026-11-30-vps-live-origin-seo.md). Workstation SSH restored; observed dchai.ru DNS points to Beget and HTTPS / responds 200, robots/sitemap 404. No psql or TCP 5432 found. Public PR16 exact head 0054e6b: 4/4 CI green. Remaining next action: retrieve missing read-only resource/service/active release evidence and prepare Beget rollback/release; no production writes yet.

## VPS capacity checkpoint 2026-11-30
[Resource and active release audit](audits/2026-11-30-vps-capacity.md): RAM available 1.5 GiB of 1.9 GiB, disk available 7.1G, swap used 108 MiB of 2 GiB; active release 20261126-8cf0cf3-public. Preliminary local PostgreSQL feasibility positive, no load test or installation. Next verify active release/vhost/rollback baseline and stage SEO release; no DNS change or new paid services.

## SEO release checkpoint 2026-11-30
PR16 merged to public main 7ffe26ed29bca435b55b9d7462de81d337ed6802. Its Git tree exactly matches verified CI build commit 34d9a2ad02553b86d109c61ec5028be43173952a. Candidate staged on VPS /root/dchai-seo-stage-15243208353, 480/480, 184 sitemap URLs, manifest SHA256 4cad6cdca95b96fd408e11d4ba8e47b9776dcc68ce1feda40bb38410f4c21ba7. Current still 20261126-8cf0cf3-public, 478/478 Git and HTTP/HTTPS; baseline manifest digest 5a4251ad599b23a59ab45386d20d57e53b9f9b96c6dfe8714944ab2d72495c10. Next prepare candidate in releases without switching, then controlled rollback-capable activation. See capacity audit addenda. No PostgreSQL install, signup or paid services.

## Latest checkpoint — SEO live 2026-11-30
**SEO_DEPLOYMENT=PASS**, operator-confirmed active release `/var/www/dchai/releases/20261130-34d9a2a-public`, 480/480 local HTTP and public HTTPS. PR16 merged, main 7ffe26e, exact tree verified. Baseline retained. [Production release report](SEO_PRODUCTION_RELEASE_2026-11-30.md) supersedes previous staging status. Next verify public indexing headers and Family Tour smoke, then submit sitemap through owner accounts and run read-only PostgreSQL preflight. Registration stays closed. No added cost. Permanent CI deploy and offsite backup still pending.

## Final SEO HTTP checkpoint — 2026-11-30
Owner confirms sitemap HTTP 200 XML 184 URLs, public home HTTP 200 without X-Robots-Tag, local preview noindex/nofollow, Family Tour home HTTPS 200. See production release report addendum. SEO deployment accepted at transport/header level; indexing and console submission unverified. Next local PostgreSQL read-only package/service/capacity preflight; no install or real signup until reviewed. Zero Extra Cost.

## PostgreSQL preflight checkpoint — 2026-11-30
[Preflight audit](audits/2026-11-30-postgresql-preflight.md): post-SEO available RAM 1.4 GiB and disk 7.1G, swap 108 MiB used. Package inventory/candidate and apt simulation results not supplied; retrieve these before installation. No PostgreSQL installation confirmed; no new costs or signup activation.

## PostgreSQL runtime checkpoint — 2026-11-30
Installed PostgreSQL 16.15, cluster 16/main online. Operator confirms data_checksums on, max_connections 20, effective_cache_size 512 MiB, listen_addresses empty and no TCP 5432 listener. See [PostgreSQL audit](audits/2026-11-30-postgresql-preflight.md). Next inspect effective HBA/roles/OS identities, config backup and shared VPS health, then create isolated school database and scoped roles. No application DB, learner data, production Django connection or registration activation yet. Zero Extra Cost.

## PostgreSQL isolated database checkpoint — 2026-11-30
Operator confirms dch_school created with dch_owner ownership, ALLOW_CONNECTIONS=false, PUBLIC privileges revoked. Four restricted roles dch_owner/dch_migrate/dch_app/dch_backup created NOLOGIN. See [PostgreSQL audit](audits/2026-11-30-postgresql-preflight.md). Next create dedicated OS service identities after collision checks, then scoped peer rules and least-privilege access tests. No production Django, real learner data or registration. No new paid service.

## PostgreSQL privilege acceptance checkpoint — 2026-11-30
Operator confirms 7/7 authentication tests and 14/14 object privilege tests passed (21 total), synthetic probe dropped. dch_school local Unix socket only; three dedicated locked Linux identities and matching peer LOGIN roles; dch_owner NOLOGIN, migration explicit SET ROLE. See [PostgreSQL audit](audits/2026-11-30-postgresql-preflight.md). Next actual pg_dump with restricted backup role and synthetic fixture, isolated restore, automation/retention, independent backups, Django integration. No production auth, real learner data or registration. Zero Extra Cost.

## PostgreSQL backup/restore acceptance checkpoint — 2026-11-30
Restricted dch_backup pg_dump and SHA256 passed; isolated synthetic restore passed rows/sequence/owner/table grants comparisons, test restore DB removed. Source synthetic public.dch_backup_probe remains pending cleanup. Archive /var/backups/dchai/pg-probe-13Yd2feA/dch_school.dump. See [PostgreSQL audit](audits/2026-11-30-postgresql-preflight.md). Next clean fixture, inspect storage/permissions, implement and validate automated local backups and retention; independent encrypted backup and global configuration/role recovery remain open. No real learner data or production Django, signup remains closed. Zero Extra Cost.

## PostgreSQL backup automation checkpoint — 2026-11-30
Manual local backup, repeat/idempotency and concurrent lock tests passed; isolated daily/weekly retention and checksum corruption tests passed. Candidate systemd service/timer saved under ops/postgresql; next operator install, verify service and enable timer at 19:00 UTC. Timer not yet deployed. Same-day snapshot reuse and per-directory retention scope documented; fresh pre-migration backup procedure, independent encrypted off-VPS backup and full recovery of roles/config still pending. No production Django, real data or registration. See [audit](audits/2026-11-30-postgresql-preflight.md). Zero Extra Cost.

## PostgreSQL local backup deployment checkpoint — 2026-11-30
Operator confirms BACKUP_AUTOMATION_DEPLOYED=PASS: manual systemd service success, timer enabled/active, next 2026-11-30 19:00 UTC (Dec 1 05:00 Khabarovsk). Scheduled invocation not yet observed. Local backup and synthetic restore accepted; independent encrypted backup, fresh pre-migration snapshots and role/config recovery pending. PostgreSQL 16.15 socket-only, checksums on, 20 connections, dch_school isolated, 21 authentication/privilege checks passed. Next review private auth prototype and plan isolated synthetic-only Django deployment; public signup remains closed. See [audit](audits/2026-11-30-postgresql-preflight.md). Zero Extra Cost.

## Django VPS integration audit checkpoint — 2026-11-30
Reviewed exact private draft PR1 head 2c716e1 and both CI jobs successful. Existing prototype intentionally non-deployable; preserve test guards, prepare separate synthetic VPS integration settings and explicit owner role for migrations, runtime peer identity dch_app. See [Django integration audit](audits/2026-11-30-django-vps-integration.md). Next read-only Python/venv/path preflight, then candidate configuration and fresh pre-migration backup. No deployment, real email, public signup or paid services.

## Django environment checkpoint — 2026-11-30
Python 3.12.3 isolated venv /opt/dchai-auth/venvs/20261130-auth-v1 created, write protection verified at root, both HTTPS homepages 200. Seven pinned packages installed, pip check PASS. Version inventory at ops/django/requirements-vps-20261130.txt; vulnerability review and hash-verified reproducibility pending. Next vulnerability audit, separate synthetic settings and fresh pre-migration backup. No source deployment, schema migrations, public route or real data. See [Django audit](audits/2026-11-30-django-vps-integration.md). Zero Extra Cost.

## Django dependency security checkpoint — 2026-11-30
Eight installed packages checked via OSV, zero records; FINAL_SECURITY_AUDIT=PASS. pip upgraded to 26.3 in dedicated venv only, app pins and system pip unchanged. Next separate VPS synthetic integration settings and direct Python/psycopg socket/role verification, fresh backup before migrations. No application deployment or real data; signup remains closed. See [Django audit](audits/2026-11-30-django-vps-integration.md). Zero Extra Cost.

## Psycopg VPS connectivity checkpoint — 2026-11-30
Operator confirms PYTHON_POSTGRESQL_INTEGRATION=PASS for three dedicated identities and explicit migration SET ROLE dch_owner. Next separate synthetic Django settings and controlled source deployment, fresh backup before migrations. No schema changes or public signup. See [Django audit](audits/2026-11-30-django-vps-integration.md). Zero Extra Cost.

## Django candidate CI and fresh backup checkpoint — 2026-11-30
PR1 candidate 3d120ff76b8cc49b26df952bae2c366d1ffd8ffa CI run 46360650717 success, 10/10 tests per backend, 20 executions. Operator confirms Django assume_role source support and fresh pre-migration archive /var/backups/dchai/pre-migration-6G8C6gpp/dch_school.dump checksum/list PASS. Exact 17-file manifest ops/django/auth-vps-source-3d120ff.json. Next download exact private commit archive and SCP, validate source before local-only Django check/migration plan; no migration or public registration yet. See [audit](audits/2026-11-30-django-vps-integration.md). Zero Extra Cost.

## Verified Django source prepared — 2026-11-30
Operator confirms DJANGO_SOURCE_VERIFICATION=PASS, 17/17 exact Git blobs, release /opt/dchai-auth/releases/20261130-3d120ff. DOS ZIP metadata false positive corrected; no active service or schema changes. Next protected synthetic secret, filesystem checks, actual Django database identity and read-only migration plan. Fresh backup /var/backups/dchai/pre-migration-6G8C6gpp/dch_school.dump. See [audit](audits/2026-11-30-django-vps-integration.md). Zero Extra Cost.

## Django VPS preflight passed — 2026-11-30
Operator confirms DJANGO_VPS_PREFLIGHT=PASS: release access checks, root-only synthetic secret, Django system checks for dch_app and dch_migrate, actual database identity including assume_role dch_owner. Next inspect migration plan read-only and verify unchanged empty schema and fresh backup. No migrations or active HTTP service. See [audit](audits/2026-11-30-django-vps-integration.md). Zero Extra Cost.

## Initial migration plan reviewed — 2026-11-30
Owner confirms empty dch_school, backup checksum OK and 25 planned forward migrations (2 contenttypes, 12 auth, 9 account, 1 learner, 1 sessions). No applied migrations. Separate one-time guarded operation ops/django/initial-migration-20261130.py prepared for owner execution after backup check; original vps_manage.py remains read-only. Next validate actual migration history, ownership, runtime and backup grants and synthetic smoke tests. No public registration, real data or paid service. See audit.

## Initial Django migrations applied — 2026-11-30
Operator confirms DJANGO_INITIAL_MIGRATION=PASS, APPLIED_MIGRATIONS=25, TABLE_OWNERS=PASS, REAL_USERS=0. Schema now exists in dch_school; no public service or registration. Next actual table/sequence privilege inventory and least privilege tightening, synthetic integration smoke tests, post-migration backup, then local-only service. Do not rerun initial migration. See [audit](audits/2026-11-30-django-vps-integration.md). Zero Extra Cost.

## Actual Django table permissions inventoried — 2026-11-30
12 tables, 11 sequences owned by dch_owner; app broad CRUD, backup read-only on tables, 25 migrations, zero users/progress. Proposed transactional reduction in ops/django/synthetic-runtime-grants-20261130.sql; not applied yet. Next execute guarded grants change, test runtime and backup including negative cases, fresh post-migration archive. No public registration. See audit.

## Django runtime grants tightened — 2026-11-30
Operator confirms COMMIT and DJANGO_PERMISSION_HARDENING=PASS. App CRUD 5/12 tables, read-only 7/12, USAGE 4/11 sequences; backup read-only grants verified. Explicit future write grants required. Next actual negative SQL tests and rollback-only synthetic Django smoke, fresh post-migration backup, local-only service. Production auth-user column privileges and account deletion still unresolved; no public signup. See audit.

## Runtime SQL permissions verified — 2026-12-01
Operator confirms DJANGO_RUNTIME_PERMISSION_TESTS=PASS 22/22 (7 allowed, 15 denied exact SQLSTATE 42501). Next rollback-only synthetic VPS smoke under dch_app using six existing tests; operational script ops/django/synthetic-vps-smoke-20261201.py prepared. Account deletion excluded pending grants design; no public signup, real mail or real users. Fresh post-migration archive pending. See audit.

## VPS synthetic smoke 5/6 — 2026-12-01
Five tests PASS; lifecycle test failed before confirmation because regenerated timestamped HMAC link differed from actual locmem email link. Rollback zero rows, signup closed PASS. Fixed test only in draft PR1 b0b9ed55ba9c7fb92f83084bb0f13b9f4946d768; CI and VPS rerun pending. Preserve existing release; do not rerun migrations. Next verify CI and repeat smoke with corrected actual email URL. See audit.

## Confirmation test fix CI accepted — 2026-12-01
Run 46586625167 success, 10/10 per backend including corrected lifecycle test. Exact commit b0b9ed55ba9c7fb92f83084bb0f13b9f4946d768, only learner/tests.py changed in 17-file app inventory. New manifest ops/django/auth-vps-source-b0b9ed5.json. Next separate verified test-only release and rollback-only VPS smoke; no migration or public registration. See audit.

## Corrected Django test release prepared — 2026-12-01
Operator confirms DJANGO_TEST_UPDATE=PASS, all 17 files verified, one changed test, prior release unchanged. New release /opt/dchai-auth/releases/20261201-b0b9ed5. Next six rollback-only VPS smoke tests, then fresh post-migration archive if accepted. No migration, public registration or HTTP activation. See audit.

## VPS synthetic smoke accepted — 2026-12-01
DJANGO_VPS_SMOKE=PASS, 6/6 tests in 2.742s on corrected b0b9ed5 release, SYNTHETIC_ROWS_REMAIN=0, SIGNUP_CLOSED=PASS. In-process Django tests with actual PostgreSQL and reduced grants, no network/SMTP test. Next fresh independent post-migration backup and restore verification, then audited Gunicorn and local-only systemd service. Account deletion, sensitive user-column grants, production legal/security gates unresolved. No public signup. See audit.

## Fresh post-migration archive created — 2026-12-01
POST_MIGRATION_BACKUP=PASS, 12 TABLE DATA entries, 86K, SHA256 OK, root-only archive /var/backups/dchai/post-migration-wYvyKiP3/dch_school.dump. Next isolated restore verification, then audited Gunicorn and local-only systemd. No public signup. See audit. Zero Extra Cost.

## Post-migration restore accepted — 2026-12-01
POST_MIGRATION_RESTORE_TEST=PASS; archive checksum, isolated restore, normalized SQL dump comparison and probe removal passed. Next Gunicorn dependency audit and local-only service. Full VPS recovery and offsite storage remain pending; public signup closed. See audit. Zero Extra Cost. Owner prefers concise one-command workflow without repeated full checklists.

## Gunicorn installed — 2026-12-01
Operator confirms GUNICORN_INSTALLATION=PASS, version 27.0.1, PyPI hash checked, OSV zero records and pip check clean. Local-only systemd candidate ops/django/dchai-auth-synthetic.service and ops/django/dchai_wsgi.py prepared, not deployed or started. Next install/verify unit and start manually, test Unix socket and no public listener, then review enabling. No public signup or Nginx changes. See audit.

## Synthetic systemd configuration prepared — 2026-12-01
SYSTEMD_CONFIGURATION=PASS; service not started. Gunicorn exact hash lock saved in ops/django/requirements-gunicorn-20261201.lock. Next controlled manual start and local socket HTTP smoke, isolation verification; no public routing or boot enable yet. See audit.

## First local Django service start passed — 2026-12-01
DJANGO_LOCAL_SERVICE=PASS, active Gunicorn, anonymous cabinet HTTP403, memory 53071872 bytes, dch_app, PrivateNetwork=yes, AF_UNIX, disabled at boot. Next actual isolation, socket access denial, closed signup and both site health checks. No public registration or Nginx route. See audit.

## Local Gunicorn isolation verified — 2026-12-01
Master dch_app, CapEff=0, NoNewPrivs=1, Seccomp=2, private network namespace, socket and directory 0700, traversal denied for dchai/familytour/www-data; both public homepages HTTP200. Individual checks passed; final marker not included. Next controlled restart and local HTTP acceptance checks, including actual signup POST with CSRF and zero rows. No public routing, real signup or boot enable. See audit.

## Local Django HTTP acceptance — 2026-12-01
Observed expected closed signup GET200, valid-CSRF signup POST403 generic Forbidden, missing-CSRF POST403 explicit CSRF error, valid-CSRF anonymous progress POST403 verified_account_required. Prior restart/login/anonymous cabinet checks passed. Local HTTP test scope accepted; final database counts and worker isolation check pending. Synthetic systemd unit manually active, disabled at boot. No public registration, HTTPS routing or production readiness claim. See audit. Next finalize local service checkpoint and review publication gates.

## Local Django integration checkpoint — 2026-12-01
Final auth_user/learner_progress counts 0|0. Local synthetic HTTP and earlier database tests accepted within scope; VPS 1.3 GiB available RAM and 6.7G disk free. Next stop disabled synthetic unit and verify socket removal, check scheduled PostgreSQL backup run, then design website cabinet integration without opening registration. Production legal/security/SMTP/HTTPS and account deletion gates remain. Zero Extra Cost. See audit.

## Local synthetic server stage closed — 2026-12-01
Operator confirms dchai-auth-synthetic.service inactive and disabled; scheduled PostgreSQL backup service Result=success, ExecMainStatus=0. Local integration accepted within tested scope, zero users/progress, source and configuration retained. Next inspect actual public site and prepare cabinet UI integration with closed registration; no public routing until review. Production legal/security/SMTP/HTTPS and independent backup remain pending. See audit. Zero Extra Cost.

## Cabinet frontend source review — 2026-12-01
Public main 7ffe26ed29bca435b55b9d7462de81d337ed6802 inspected. Legacy Supabase auth is shared with admin; no wholesale replacement. Auth form default GET risk on JS failure identified from source (no actual leak evidence). RU/EN/ZH student flow must preserve existing public lessons and separate admin; next targeted fail-closed frontend PR and same-origin private Django integration. Plan docs/DCH_CABINET_INTEGRATION_2026-12-01.md. No public changes or new costs.

## Student cabinet UI draft — 2026-12-01
Public draft PR17 https://github.com/Dach1980/ai-research-dch-school/pull/17, head b28288405b1dd9193fd8f77c6826b26578ad82e4. Standalone RU/EN/ZH demo cabinet, open catalogue 54/54 eligible, in-memory progress/bookmarks, fail-closed legacy auth forms, free-lesson invitation updated. Ten changed files, no lesson HTML or admin code changes. CI 46593680137 and 46593680062 running; not deployed, registration closed. Next check CI, legacy admin regression, private Django connection. See docs/DCH_CABINET_INTEGRATION_2026-12-01.md. No paid services.

## Django cabinet connection candidate — 2026-12-01
Public PR17 first four browser tests passed (validate job 142457428302); full catalog pending at inspection. Added mocked legacy admin login/role test public head 795f955, CI 46594628349/46594628339 pending. Private PR1 head cdc77c4 adds gated server-rendered RU/EN/ZH cabinet using verified Django session, CSRF and existing PostgreSQL progress API; 54 catalog items, only 2 writable synthetic UIDs; default disabled, 5 new tests. CI 46594547768 pending. No production changes. Next verify exact new CI, then isolated local browser/VPS integration. See docs/DCH_CABINET_INTEGRATION_2026-12-01.md.

## Browser acceptance checkpoint — 2026-12-01
Private cdc77c4 CI 46594547768 success, SQLite 15/15 and PostgreSQL 15/15. Public 795f955 mocked admin test step passed, full CI pending. Supabase dch-school INACTIVE confirmed through connector, actual admin verification blocked, no reactivation. Private PR1 new head 153fa63 adds two explicit Chromium LiveServer tests; CI 46595199761 queued, browser results not yet verified. No VPS changes. Next inspect CI and prepare isolated verified VPS release after success; public registration closed. See cabinet integration audit.

## Deployment gate — browser harness failure fixed, retest pending — 2026-12-01
CI 46595199761 failed in Chromium harness before browser interaction: SynchronousOnlyOperation caused by Playwright asyncio lifecycle. Both normal suites 15/15 passed (2 intentional browser skips). Private PR1 head 67f4649 fixes test lifecycle without disabling Django safety. New exact CI not yet listed at initial check. Public catalog 46594628339 passed, full Pages CI still running. VPS deployment blocked until successful CI; no server changes, registration closed. See cabinet integration audit.

## Cabinet and lesson checkpoint — 2026-12-04
Private PR1 merged 811503a8f2552e817235996d227013c9908ad0c0 after non-overlapping main sync fa7083e76f5bef0ca3866bcb9cff9e1f2ad95acb, CI 47264693845 SUCCESS both jobs including 2 Chromium scenarios. 23 tested source/workflow blobs preserved; main changes documentation/ops only, compare behind=0. Source manifest ops/django/auth-vps-source-fa7083e.json pins 22 auth-mvp blobs. Cross-repo public PR17 795f955 catalog vs private student_catalog verified 54/54 UIDs/code/title_i18n/url_i18n equal; public CI green. Static demo distinct from server-rendered Django same-origin cabinet; no real route yet, no VPS access or production mutation this turn. Public PR18 review commit 7f82b88be850d0168e1d6219b392d8b90c306eaa: fitted RandomForest exact marginal Shapley 240 train/120 test/32 background, MAE 0.40413208, residual 8.88e-16; three canonical noindex review pages, five shared SVG figures, 14 glossary items/12 quiz questions, catalog v3 validation and JS syntax/structural gate passed locally. Local Chromium unavailable (wrapper binary absent); CI browser check added, not yet verified. Not published; source/visual acceptance and managed Beget deployment remain. Next verify CI, operator read-only VPS baseline and isolated release, then controlled integration; preserve signup disabled and no real data. Zero Extra Cost.

### SHAP fitted-model update
Public PR18 latest 282cf1aa8dcc4b00caecb2dc827bf93db7f969b7 adds actual SHAP 0.54.1 TreeExplainer interventional cross-check against exact marginal enumeration; maximum discrepancy 1.21496738e-7 (threshold 1e-5), four actual plots generated locally. Versions numpy 2.3.5 / sklearn 1.8.0 / matplotlib 3.10.8. Primary NeurIPS 2017 and SHAP API/beeswarm/waterfall docs checked. 6212 static links, zero failures. CI and manual visual acceptance pending; remains review/noindex, not public. Local Chromium missing underlying binary. No VPS changes.

### VPS operator baseline — 2026-12-04
Operator reports dchai-auth-synthetic inactive/disabled; PostgreSQL and nginx active; current /var/www/dchai/releases/20261130-34d9a2a-public; root 14G, 7.0G used, 6.6G free, 52%. Public lesson exact head 282cf1a catalog CI 47265621341 success and SVG audit 47265621126 success; Pages CI 47265621171 still running at check. Next prepare exact private fa7083e archive via authenticated GitHub download and verify against 22-file manifest before staging; do not start/enable service or alter production routing. No VPS change.

### Verified source staged — 2026-12-04
Operator confirms ZIP integrity, 22/22 Git blob hashes match fa7083e, and DJANGO_RELEASE_STAGED=PASS at /opt/dchai-auth/releases/20261204-fa7083e. No activation reported. Next verify dedicated identity access, existing runtime wrapper/unit paths and disabled state before preparing isolated candidate runtime. No database migration, public routing or registration.

### Isolated candidate runtime — 2026-12-04
Operator confirms source access, pip check clean; separate dchai-auth-candidate unit and runtime prepared, systemd verification PASS, disabled at boot, PrivateNetwork=yes, AF_UNIX only. Gunicorn 27.0.1 master/worker running, socket and directory 0700 dch_app, memory 65.8M; auxiliary control server warning read-only /nonexistent, not resolved. HTTP login/signup 200 and preview 404 with default gate; candidate-only WSGI wrapper opt-in (backup retained), restarted active, anonymous /student-preview/ HTTP403 as expected. No public route, migration or signup activation. Next rollback-only synthetic PostgreSQL cabinet functionality test under dch_app; do not use Django test runner against live DB. Public acceptance still pending.

### VPS cabinet functionality acceptance — 2026-12-04
Operator confirms rollback-only four StudentPreviewTests on VPS PostgreSQL as dch_app: Ran 4 tests in 3.051s, OK, SYNTHETIC_ROWS_REMAIN=0, DJANGO_CABINET_VPS_TESTS=PASS. Verified anonymous/unverified denial, RU/EN/ZH catalog and write scope, persistence/filter/owner isolation, actual allauth test-client login/session/logout and CSRF. In-process test-client scope, not authenticated Gunicorn HTTP or public HTTPS. Candidate service last observed active/disabled; next confirm socket isolation, live site health and zero rows, then stop candidate; public route and registration remain closed pending launch gates. Gunicorn auxiliary control server warning remains open.

### Candidate isolation and live-site health — 2026-12-04
Operator confirms candidate/nginx/PostgreSQL/familytour all active, candidate disabled at boot, socket and directory both 0700 dch_app:dch_app, dchai.ru and familytourdv.ru HTTPS HTTP200. Candidate isolation local acceptance within verified scope; stop candidate and verify socket removed before separate public integration design. Lesson PR18 exact 282cf1a all three workflows success (47265621341, 47265621171, 47265621126); no publication confirmed. Gunicorn auxiliary warning remains; no public routing, no registration opened.

### Isolated candidate acceptance closed — 2026-12-04
Operator confirms ActiveState=inactive, UnitFileState=disabled, ISOLATED_ACCEPTANCE_COMPLETE=PASS, socket removed. Verified release and candidate configuration retained. Next inspect only relevant Nginx vhost routes and design separate reviewed HTTPS service profile; do not expose synthetic service, alter existing sites, or open signup. All public promotion gates remain separate.

### Nginx route audit — 2026-12-04
Operator nginx -t PASS. School canonical HTTPS vhost dchai-public serves /var/www/dchai/current, exact /api/feedback -> 127.0.0.1:3002 and /api/ prefix separate; local previews 8080/8082 (feedback preview 3003). Family Tour independent HTTPS proxy 3001, preview 8081; search subdomain separate. No Django proxy route currently observed. Next read-only verify Nginx worker identity, existing socket-sharing group and candidate preview port availability; design separate local reverse-proxy acceptance before public routing. Never loosen candidate's 0700 socket or expose synthetic service. No production modifications.

### Local reverse-proxy preview — 2026-12-04
Operator confirms nginx worker www-data, port 8083 free, distinct preview service prepared (dch_app:www-data, PrivateNetwork=yes, AF_UNIX, disabled). Initial start failed because --worker-tmp-dir retained previous candidate path; corrected only proxy preview unit, restarted active. Socket dir 0750 and socket 0770, both dch_app:www-data. www-data direct Unix-socket HTTP login/signup 200, student preview 403. Next separate loopback-only Nginx vhost with explicit allowlist; no public route or real signup, no changes to production vhosts.

### Nginx loopback reverse-proxy acceptance — 2026-12-04
Operator reports nginx -t and reload PASS, nginx active. Loopback 127.0.0.1:8083 through dedicated proxy socket: login 200, closed signup page 200, anonymous cabinet 403, /admin/ and / 404. Next verify bind, noindex, negative CSRF POST and public health; authenticated HTTPS and production settings still pending. No public routes modified or registration opened.

### Loopback Origin/CSRF acceptance — 2026-12-04
Operator confirms 8083 loopback-only, noindex/no-store shown on HEAD 405 (GET previously 403), missing-CSRF POST 403, both production sites HTTPS200. Fixed preview proxy Host localhost:8083; valid-CSRF anonymous POST 403 with verified_account_required, CSRF_ORIGIN_VALIDATION=PASS, ANONYMOUS_WRITE_BLOCKED=PASS. Next authenticated local HTTP with uniquely synthetic fixture and explicit targeted cleanup; no registration or real data. Public integration remains gated.

### Reverse proxy login defect — 2026-12-04
Actual synthetic HTTP E2E login POST403, targeted cleanup PASS and all five tables zero; invalid-account diagnostic also generic 403. Operator source and independently inspected django-allauth 65.23.0 wheel show get_client_ip rejects missing IP; default trusted proxy count 0, Unix socket has no remote IP, Nginx sets X-Real-IP from $remote_addr. Configure ALLAUTH_TRUSTED_CLIENT_IP_HEADER='X-Real-IP' only in separate proxy preview wrapper; retain rate limits, CSRF, signup closed, private network and Nginx overwrite. This is a strong source-based hypothesis pending retest; no public change. Official allauth rate-limits documentation confirms setting and shared-cache production requirement.

### Full loopback Nginx–Django–PostgreSQL E2E accepted — 2026-12-04
Operator confirms trusted IP runtime active/disabled, private network, dch_app:www-data, dedicated wrapper. After ALLAUTH_TRUSTED_CLIENT_IP_HEADER='X-Real-IP' correction, real local HTTP synthetic login, cabinet access, 54 lesson rows, PostgreSQL progress and bookmark, logout/revocation all PASS; targeted cleanup leaves [0,0,0,0,0] and NGINX_DJANGO_POSTGRESQL_E2E=PASS. This confirms previous 403 resolved by proxy-only IP configuration; rate limits/CSRF unchanged. Local HTTP test client manually carries cookies; not public HTTPS/browser deployment. Next close local preview, verify sites, prepare separately reviewed production settings/route and rate-limit cache; do not expose synthetic runtime. Owner requests always provide complete commands, never refer to earlier snippets.

### Local reverse-proxy stage closed — 2026-12-04
Operator confirms two nginx syntax checks PASS, proxy preview inactive/disabled, 8083 free, dchai.ru and familytourdv.ru HTTPS200. Local E2E fully accepted and closed. Preserve verified source and disabled preview config; do not reactivate for public traffic. Next separate production closed-signup profile and controlled HTTPS routing; security, shared cache, account deletion and legal/SMTP gates remain. Owner commands must always be complete.

### Production resource preflight — 2026-12-04
Operator reports 1 vCPU, 1.9 GiB RAM total/1.4 GiB available, swap 81 MiB/2 GiB, disk 6.6G free of 14G (52%), load 0.00/0.00/0.00. No redis/valkey/memcached unit listed; 8083 absent, PostgreSQL TCP absent, local existing listeners retained. Recommend initial one Gunicorn worker under existing memory cap and a dedicated socket-only bounded cache for shared rate-limits, subject to apt package/dependency simulation and security review. No new paid service; no production capacity or load guarantee. Next read-only OS, package and install-simulation check.

### Redis package simulation — 2026-12-04
Operator Ubuntu 24.04.5 LTS, redis-server candidate 5:7.0.15-1ubuntu0.24.04.5, Redis not installed. apt simulation installs 5 new packages (libatomic1, libjemalloc2, liblzf1, redis-tools, redis-server), zero upgrades/removals. Valkey and memcached also available. Selected Redis for dedicated local shared rate-limit cache, no auto-start until socket-only config verified, no public listener, bounded memory/noeviction. Official Redis security and eviction docs checked. Next install exact simulated package using temporary policy-rc.d guard only if absent, leave disabled. No service installation yet.

### Dedicated Redis runtime — 2026-12-04
Operator confirms Redis package installed, default service inactive/disabled, TCP6379 closed. Dedicated dchai-redis.conf/service created; initial startup permission denied on /etc/redis/dchai-cache.conf due Group=dch_app; fixed SupplementaryGroups=redis, skipped reset-failed on unloaded unit, restarted active. User=redis, Group=dch_app, supplementary redis, runtime 0750 and Unix socket 0770 redis:dch_app, dch_app PING=PONG. Next verify effective port/memory/noeviction/persistence, denied unrelated users, then install pinned Python Redis client and shared-cache tests. No public route or signup.

### Redis isolation/memory preflight — 2026-12-04
Operator confirms used_memory_human=426.04K, maxmemory_human=64.00M, www-data and familytour denied, REDIS_TCP_PORT=CLOSED. CONFIG GET excerpt omitted, so effective port/persistence/eviction still to be verified individually. Next inspect exact settings and dependency inventory; install Redis Python client in isolated production venv, not the accepted synthetic venv. No public route or registration.

### Redis effective settings accepted — 2026-12-04
Operator confirms port=0, maxmemory=67108864, noeviction, appendonly=no, save empty; MemoryCurrent=2891776, active/disabled. Python redis client absent in accepted synthetic venv. Next inventory installed pins and select/audit compatible Redis Python client; create separate production venv, do not mutate existing synthetic runtime. No public routing or signup.

### Production Python environment created — 2026-12-04
Operator reports OSV 0 findings for original ten pins; production venv /opt/dchai-auth/venvs/20261204-production-v1 created via guarded command including PyJWT OSV and SHA256 wheel verification (final PASS supplied, individual hash lines not supplied). pip check clean, Django 5.2.19, Redis client 5.3.1, PyJWT 2.15.1. Old synthetic venv unchanged by command. Next obtain nonsecret requirements.lock and verify shared Django RedisCache via two separate processes using unique expiring key, then production-profile code/CI. No public routing or registration.

### Shared RedisCache cross-process acceptance — 2026-12-04
Operator confirms first-process write, second-process read, atomic add rejection, increment and targeted cleanup all PASS, DJANGO_REDIS_SHARED_CACHE=PASS. Next exercise actual allauth login_failed policy (5/m/ip and 5/5m/key) across two independent processes with isolated key prefix, verify sixth request 429 and cleanup. No database writes or public routing.

### Allauth shared-cache rate limiting accepted — 2026-12-04
Operator confirms attempts 1–5 allowed across two independent processes, sixth HTTP429, cross-process limit and cleanup PASS. Actual Allauth login_failed policy with isolated prefix, no production database writes. Separate production closed-profile draft created ffce957fded9247cbb714889b770c80badf19d93, independent credential and Redis prefix, canonical HTTPS, no actual account routes or outbound email; only closed informative cabinet route. CI pending; no VPS changes. Full live learner access still needs separate release/security/legal/SMTP gates.

### Closed production profile merged — 2026-12-04
Operator supplied all 11 wheel SHA256 pins; saved ops/django/requirements-production-20261204.lock commit 00135c3. PR2 CI 47331907368 PASS including four new profile tests, synced main (only docs/lock) at 88f9fc4, repeat CI 47332337079 PASS, merged fdcc0c4. Manifest ops/django/auth-vps-source-88f9fc4.json pins 26 source files, 22 previously accepted blobs unchanged. Next download exact 88f9fc4 archive, stage verified source and distinct closed profile service; no authentication routes, no real registration or public activation yet. User wants full commands.

### Production source staged — 2026-12-04
Operator confirms ZIP integrity and 26/26 Git blobs match 88f9fc4; PRODUCTION_RELEASE_STAGED=PASS at /opt/dchai-auth/releases/20261204-88f9fc4-production. Next create separate root-only production secret and dedicated service with LoadCredential; keep closed routes, no public activation. No existing release/source or production database modification reported.

### Closed production service local acceptance — 2026-12-04
Operator confirms separate production secret created root:root 0600, source readable, dedicated production unit prepared, PRODUCTION_LOCAL_ACCEPTANCE=PASS. Socket directory 0750 and socket 0770 dch_app:www-data; closed page RU/EN/ZH HTTP200 through Unix socket with canonical Host/HTTPS header; login/signup/update/admin 404. No public routing yet. Next verify headers, no cookies, HTTPS redirect and exact existing Nginx vhost before narrow route with rollback. Actual user accounts/registration remain closed; no migration or real data.

### Public closed-route activation attempt — 2026-12-04
Operator verified direct production socket security headers (200, noindex/no-store/DENY/nosniff/same-origin) and HTTP->HTTPS 301; both sites 200 before change. Exact public /student-preview/ Nginx location inserted, syntax passed and reload requested, public ru request returned 404, automatic rollback completed and nginx -t passed. Public integration NOT accepted. Next compare actual DNS/HTTPS origin and local resolved vhost, confirm restored config and service; inspect only relevant sanitized logs. No open registration or broader routing.

### Production closed public route active — 2026-12-04
Operator confirms retry with readiness polling: initial local 404, second attempt 200, LOCAL_NGINX_ROUTE=PASS; public HTTPS /student-preview/?lang=ru/en/zh all 200, dchai.ru and familytourdv.ru 200, PRODUCTION_PUBLIC_ROUTE=PASS. Confirms reload readiness delay; rollback backup /root/dchai-public-before-django-20261204.conf retained. Exact GET-only route strips Cookie/Authorization/request body; no login, signup or progress exposed by Django. Next verify public GET headers, no Set-Cookie, closed text and POST denial, then enable dedicated production/Redis services if accepted; real accounts remain blocked. No broader routes or DNS changes.

### Closed public HTTPS security acceptance — 2026-12-04
Operator confirms public GET 200, noindex, no-store, nosniff, DENY, no-referrer (existing Nginx policy), no Set-Cookie, registration closed text, POST 403; Django production, dedicated Redis, nginx, PostgreSQL and Family Tour all active. PUBLIC_SECURITY_ACCEPTANCE=PASS. Only informational route, not real login or registration. Next enable dedicated production and Redis services without restart, verify default Redis stays disabled and both sites healthy; reboot recovery not yet exercised. No broader public routing.

### Closed production autostart — 2026-12-04
Operator confirms dchai-redis and dchai-auth-production enabled, all five relevant services active, default redis-server inactive/disabled, dchai.ru root and closed cabinet plus familytourdv.ru HTTP200, PRODUCTION_AUTOSTART=PASS. No reboot performed. Closed public profile operational; real student auth remains unavailable. Next navbar/student-facing linkage without changing legacy admin and visual acceptance of lesson PR18; account/SMTP/legal/security gates remain. No DNS change or real registration.

### Public frontend closed-cabinet linkage candidate — 2026-12-04
Public PR17 updated at 37b2bbb6fc73ee0697450f0727ad502b436e1ff8: shared account-ui public learner navigation links canonical /student-preview/?lang=ru/en/zh, no public Supabase SDK login link; legacy /auth/, /admin/, /account/index.html behavior retained. New Chromium home locale navigation test; existing mocked admin gate retained. CI pending, no frontend release or VPS change. Closed Django route remains live and autostart verified. User-facing auth/registration remains unavailable.

### Follow-up CI audit — 2026-12-04
Public PR17 head 37b2bbb: Pages validation job and isolated Supabase migration job passed, including Chromium student cabinet navigation and fail-closed legacy forms; full catalog workflow runs 47335532948 and 47335532999 still in progress. PR18 head 282cf1a: catalog, Pages and SVG theme workflows all completed successfully (47265621341, 47265621171, 47265621126). Both PRs remain open drafts and mergeable. Manual visual acceptance and Beget deployment not confirmed; no change to public routes, registration or VPS in this check.

### Final frontend CI confirmation — 2026-12-04
PR17 head 37b2bbb: both workflows 47335532948 and 47335532999 completed success. PR18 head 282cf1a: all three workflows remain success. Both PRs open drafts, mergeable, not merged. Frontend Beget deployment and PR18 manual visual acceptance remain pending. No production changes performed in this status check.

### Frontend merged and visual evidence pipeline — 2026-12-04
Public PR17 successfully squash merged at 10d8e25a9c0491433a01b5ad862c157328d0dc43 after two successful exact-head workflows. Main account-ui.js verified canonical Django preview link; 11 changed files, no VPS changes. Main push Pages run 47338046437 in progress. Beget source candidate is exact main SHA; release provenance and artifact verification still required before activation. PR18 previous 3 green workflows lacked lesson-1022 screenshots. Added 18 full-page screenshot captures and artifact upload in draft branch commits c714468 and b63325e; new runs 47338167767, 47338167730, 47338167641 pending. Local Chromium wrapper lacks executable; no manual visual acceptance claimed. Registration closed.

### Main CI and lesson evidence outcome — 2026-12-04
Main 10d8e25 run 47338046437: PostgreSQL, frontend, catalog validation all success (10/10, 49/49, 94/94); deployment failed at Configure Pages, Get Pages site Not Found; no Pages artifact upload or deployment. Beget deployment remains separate and unverified. PR18 b63325e all three workflows success; catalog 96/96; screenshot artifact lesson-1022-visual-evidence ID 15842502442, 32631752 bytes. Manual inspection not yet performed. No VPS changes or registration opening during check.

### Beget packaging and lesson visual review — 2026-12-04
Public main f4f7418271b1f4ca15980c173328d26a000b2af8 replaces Pages deployment job with Beget allowlisted release build, verify, manifest SHA256, local HTTP, disposable activation/rollback and artifact upload; no VPS activation. Push run 47342030222 in progress. Downloaded PR18 artifact 15842502442, confirmed 18 PNGs, visually reviewed all full-page thumbnails and RU mobile chart detail. Mobile wide charts intentionally scroll but lack visible guidance; added localized hint, focusable viewport and mobile scrolling assertions in PR18 head 4ea6d84552f1e70f54d757be8b774565fa34bc12. Retest and renewed visual acceptance pending. No registration opening, domain or VPS changes.

### Beget candidate and visual acceptance — 2026-12-05
Main f4f7418 run 47342030222 success, package job 145076628498 all steps passed; downloaded artifact 15847580808 ZIP integrity passed, exact 483 public files and hashes verified, release.json SHA256 64c907d5261b3993609dc91d157567b968095dc935487a40ac5832ae566726f7 matches trusted CI log. PR18 4ea6d84 all three workflows success; downloaded artifact 15846048708, 18 screenshots inspected in contact sheets plus RU mobile detail, localized scroll hint visible and mobile scroll tests passed. Visual acceptance of draft layout passed; charts still intentionally horizontally scroll on mobile. Lesson remains review/unpublished; Beget candidate does not include lesson PR18. VPS unchanged, registration closed.

### Lesson 10.2.2 publication candidate — 2026-12-05
Following visual acceptance at 4ea6d84, PR18 branch head 07e8d292b7d9de1d79139adcb10d3004bfaef3bb changes only lesson les-a-0186 to published/published, removes noindex from three locale pages, adds three sitemap entries with alternates; catalog now 55 published. Final workflows 47433767646, 47433767644, 47433767358 pending. No merge or deployment yet; combine frontend and lesson in one verified Beget release after final gates. VPS and closed registration unchanged.

### Lesson 10.2.2 merged — 2026-12-05
PR18 exact head 07e8d29 all three final workflows success; marked ready and squash merged as 5ae6820fb4ad4fbe6032634fca272c5b5105c262. Main catalog verified 55 published, lesson 10.2.2 published in source. Combined Beget artifact awaits main push CI; actual VPS publication not performed; registration closed.

### Combined Beget release accepted — 2026-12-05
Main 5ae6820fb4ad4fbe6032634fca272c5b5105c262 runs 47435536670 and 47435536673 completed success. Artifact 15896520633 downloaded and ZIP integrity, exact 491 public file hashes, three lesson 10.2.2 pages and frontend canonical Django link verified. Manifest SHA256 967711bc41a62446fb155a13c6fbf075c9d350dd12031886689b8996c1352d09; CI log match true. No VPS activation; next operator stages and verifies before cutover; registration stays closed.

### Combined production deployment — 2026-12-05
Operator confirmed PRE_SWITCH_VERIFICATION=PASS, RELEASE_SWITCH=PASS, NGINX_FILES_VERIFIED=491/491, lesson 10.2.2 RU/EN/ZH public HTTP200, dchai.ru root, student-preview and familytourdv.ru HTTP200, COMBINED_DEPLOYMENT=PASS. Active /var/www/dchai/releases/20261205-5ae6820-public; rollback /var/www/dchai/releases/20261130-34d9a2a-public retained. Source 5ae6820; 55 published lessons in deployed catalog. Django/Redis/PostgreSQL/Nginx configuration unchanged; registration remains closed by deployment scope. Next reconcile Django cabinet catalog (previously 54) before real account rollout, and lesson 10.2.3.

### Catalog reconciliation and next lesson — 2026-12-05
Private PR3 head 58bf0c5 syncs 55 published/open lessons from deployed public 5ae6820, existing 54 entries unchanged, updates count/browser tests. Production route still closed; synthetic write scope only two lessons; real account rollout requires separate staged gates. Public PR19 head 8070365 contains RU/EN/ZH authoring draft 10.2.3 and locally executed exact two-feature lab (additivity, dependence and background sensitivity PASS), references Aas 2021 and Janzing 2020. Canonical pages, diagrams, quiz, fitted lab, visual gates pending. No VPS changes or registration opening.

### Catalog merge, synthetic progress and HTML review — 2026-12-05
Private PR3 merged 65b96fb (55 entries). PR4 head fb5e9ac derives synthetic write allowlist from catalog, updates localized scope text, tests all 55 progress/bookmark writes and ownership; production URLconf unchanged. Public PR19 head b637308 contains three canonical review/noindex HTML pages, exact lab download, nine sections, sources, initial glossary/self-check and review catalog UID les-a-0187. Diagrams, complete glossary/quiz, fitted experiment and dedicated browser acceptance still required. No VPS changes or registration opening.

### Synthetic progress and lesson review CI — 2026-12-05
Private PR4 b78b896 run 47441672993 success after correcting browser form count to 110. Public PR19 b637308 all three workflows success (47441607520, 47441607515, 47441607526). Both remain open drafts and mergeable. Lesson 10.2.3 still review, dedicated visual acceptance, diagrams, glossary, quiz and fitted model extension pending. No VPS changes.

### Full synthetic cabinet merged; lesson enrichment — 2026-12-05
Private PR4 squash merged at 067d67f30e0f9e3ce496e92ae8acfcea12d73131 after exact-head green CI. Production remains closed and unchanged. Public PR19 head db241f859effe930deab94cdcf174b2ca6fa3f38 adds fitted RandomForest exact marginal attribution experiment (320 train/160 test, MAE .107534, prediction 1.818289 unchanged, A attribution 1.427084 to -.120242), 12 localized glossary terms, 12 scored questions, two shared SVG comparisons, 18 browser configurations and screenshot artifact pipeline. Local fitted lab executed successfully. Final CI and visual acceptance pending; lesson remains review/noindex. No VPS changes.

### Lesson visual contrast fix and Django candidate packaging — 2026-12-05
PR19 db241f8 all three workflows passed; artifact 15899922894 downloaded, 18 PNGs verified and reviewed. Light-theme lab code had dark text on dark background; scoped CSS and computed color regression test added, head 334b012a4bc59df2727eeb8747b84e57849d5240, renewed visual acceptance required before publication. Private main 29256599f368374d937b234c9906e8655736bd6a adds push CI and exact tracked auth-mvp source artifact with manifest hash logged, gated by PostgreSQL/SQLite/Chromium tests. No VPS changes or registration opening. Await exact-head CI and artifact verification before operator deployment.

### Verified Django source candidate — 2026-12-05
Main 29256599f368374d937b234c9906e8655736bd6a run 47447330220 completed success; 12/12 SQLite/Chromium, 14/14 PostgreSQL, 6/6 packaging steps. Artifact 15901625531 ZIP and exact 26 file hashes independently verified; release.json SHA256 845edbab90dee6db4386b4f29293f731a9d8d27229c02906c5d72c3e776eb927 matches CI packaging log. Catalog 55, production URLconf remains only closed student-preview. PR19 334b012 SVG success, remaining workflows 47447355277 and 47447355275 in progress; renewed screenshots unavailable. No VPS changes.

### Django production deployment — 2026-12-05
Operator confirmed source 2925659 verified 26/26, SQLite 13/13 and independent Unix-socket PostgreSQL 13/13, temporary cluster cleanup PASS. Production switched to /opt/dchai-auth/runtime/20261205-2925659-production; rollback /opt/dchai-auth/runtime/20261204-88f9fc4-production, backup /root/dchai-production-backup.NmrGlaRh. Initial restart readiness HTTP502 resolved; subsequent root, RU/EN/ZH closed preview and Family Tour HTTP200; noindex/no-store/no-cookie and anonymous POST denial PASS. All four services active; production enabled. DJANGO_PRODUCTION_DEPLOYMENT=PASS. No real account launch. PostgreSQL TCP and production HBA restrictions unchanged; catalog 55. Prior failed test attempts due TCP/HBA and privileged diagnostic query, resolved using independent cluster.

### Lesson 10.2.3 publication candidate after contrast acceptance — 2026-12-05
PR19 334b012 all three workflows passed. Downloaded artifact 15901805090, 18 PNGs verified and reviewed; RU light desktop lab detail confirms corrected contrast, computed-color tests passed across configurations. Promoted only les-a-0187 to published/published in PR branch, removed noindex from 3 locales, added sitemap entries. Head ec37db30a1499eae2ba41b210bff8410b24d31c1 final CI pending, not merged or deployed. Django production remains closed with catalog 55; sync to 56 after frontend publication.

### Lesson 10.2.3 merged — 2026-12-05
PR19 ec37db3 all three publication workflows success (47454967943, 47454967917, 47454968027); squash merged f45463b09ca63b0b2fa091834d5c1d03a28100a8. Main Beget package pending; actual frontend remains 55 until deployment. Django production remains closed; no real registration enabled.

### Account launch readiness started — 2026-12-05
Private draft PR5 e7eecbf adds synthetic password reset request and CSRF tests, docs/AUTH_LAUNCH_GATES.md covering SMTP choice, systemd credentials, TLS, proxy, rate limits, privacy and invitation-only gates. Production URLconf and signup remain closed; no SMTP service configured. Public main f45463b packaging run 47462800422 still in progress; no artifact yet, no VPS changes.

### Frontend release and password recovery CI — 2026-12-05
Public main f45463b both workflows completed success (47462800422,47462800163), artifact 15908347520 independently verified 498/498 file hashes, manifest SHA256 9474ccc007eaf2b616c065b4b700a9072fe340250e529de5b1df898821457205 matches CI log; 56 published catalog entries and 3 lesson 10.2.3 pages verified. Private PR5 e7eecbf run 47463186238 success SQLite/Chromium and PostgreSQL, synthetic password reset request/CSRF tests only; real SMTP and full token lifecycle pending. No VPS changes; await operator deployment; registration closed.

### Lesson 10.2.3 production publication — 2026-12-05
Operator confirmed FRONTEND_DEPLOYMENT=PASS for f45463b, archive/local HTTP/Nginx exact hashes 498/498, RU/EN/ZH lesson HTTP200, 56 published catalog entries, root/closed cabinet/Family Tour HTTP200, all four services active and registration closed. Active /var/www/dchai/releases/20261205-f45463b-public; rollback /var/www/dchai/releases/20261205-5ae6820-public. Django runtime unchanged (55 catalog entries); reconcile to 56 and continue account launch readiness PR5, SMTP and password lifecycle. No real registration opened.

### Catalog 56, mail readiness and rule lesson — 2026-12-05
Private PR5 merged a44a744. Private draft PR6 553290e syncs exact deployed public f45463b catalog (56, old 55 unchanged), updates cabinet tests and adds isolated SMTP config validator with credential file and TLS/SSL selection; no production mail or signup enabled. Public draft PR20 57561b6 adds RU/EN/ZH rule-based explanations and executed RandomForest surrogate lab (300 held-out, fidelity .8933, accuracy .8367, black-box .9100; local leaf 10% coverage/.5667 fidelity). Canonical UI and publication gates pending. No VPS changes.

### Catalog/mail and rule lesson CI — 2026-12-05
Private PR6 553290e run 47465706143 success (SQLite/Chromium 12/12, PostgreSQL 14/14). Public PR20 57561b6 workflows 47465808397 and 47465808379 success; authoring draft only, no dedicated lesson UI or visual acceptance. Both unmerged drafts. SMTP provider/credentials/real delivery not configured; production registration closed. No VPS changes.

### Catalog merge, Beget SMTP preparation and rule lesson UI — 2026-12-05
Private PR6 merged 8a2fc55 after green CI. Official Beget docs specify smtp.beget.com:465 TLS, full mailbox login; proposed noreply@dchai.ru requires operator mailbox/entitlement confirmation, no credential or mail sent. Public PR20 head 44e40f4 adds three review/noindex HTML pages, theme/module/lesson UID les-a-0188, 12 localized glossary terms and quiz questions, two shared SVG comparisons, downloadable lab, 18 browser configurations and screenshot artifact CI. Tests/visual acceptance pending. VPS unchanged and registration closed.


### Unisender Go SMTP transport acceptance — 2026-12-05
Operator confirmed verified sender subdomain auth.dchai.ru and DKIM in Unisender Go; Reg.ru DNS already configured. Supersedes Beget mailbox candidate. Rotated exposed credential; new key entered only on VPS. SMTP_DNS=PASS, SMTP_TLS=PASS (TLSv1.3), SMTP_AUTHENTICATION=PASS, SMTP_MESSAGE_ACCEPTED=PASS, SMTP_CREDENTIAL_SAVED=PASS, SMTP_TRANSPORT_TEST=PASS. smtp.go2.unisender.ru:587 STARTTLS; root-only credential file /etc/dchai-auth/unisender-smtp.key. Recipient inbox delivery not yet confirmed. nginx, PostgreSQL, dedicated Redis and Django production active. No public registration or production mail integration enabled. Preserve existing network isolation; next confirm recipient delivery and implement isolated full account lifecycle including password reset, without opening registration. Public PR20 head 44e40f4: SVG workflow success, catalog and Beget workflows failed; diagnose before visual acceptance or publication.


### SMTP inbox delivery confirmed — 2026-12-05
Operator supplied received Gmail Inbox message, subject DCH School AI — SMTP test, sender noreply@auth.dchai.ru, with expected VPS test body. SMTP end-to-end delivery accepted (not a full Django lifecycle test). Provider appended unsubscribe footer; transactional auth messages need separate review of tracking/unsubscribe behavior and delivery of verification/reset links. Do not record recipient-specific unsubscribe token or credentials. Production registration remains closed; next isolated Django integration and lifecycle acceptance.


### Content-depth remediation and account candidate — 2026-12-05
Live browser audit of 10.2.3 confirmed text renders but each theory section had only one paragraph; RU quiz question seven malformed due delimiter in formula. Public PR21 babedac expands all nine sections to 27 paragraphs per locale and fixes question. PR20 updated JS and Python catalog hierarchy expectations (11 Track A themes, 42 modules), expanded nine rule-lesson sections to 18 paragraphs per locale; head 22d10ab. Both require exact-head CI and visual acceptance before combined Beget deployment. Private PR7 exact-head CI success and squash merged 7fc64ee; real mail worker and isolated live lifecycle remain pending. Production unchanged, registration closed.


### Visual acceptance and publication candidate — 2026-12-05
Public PR21 babedac all three CI workflows passed, artifact 15928750316 digest verified and 18 screenshots reviewed with detailed RU desktop/mobile crops. Squash merged 66c96285b913400d0162fceea3556845dd22b5b9. PR20 22d10ab all three CI workflows passed; artifact 15927894770 digest verified, 18 screenshots reviewed plus RU desktop/mobile crops. Promoted only les-a-0188 to published, removed locale noindex and added three sitemap URLs. Final publication head 14828e3a805444b2f60104cb018eb34238063751 awaits CI; no merge or combined Beget artifact yet. VPS unchanged and registration closed.


### Combined frontend production deployment — 2026-12-05
Operator confirmed COMBINED_FRONTEND_DEPLOYMENT=PASS for public main 2bbd8e671e1be07223d4bfd6e6fad73a296861b0 (PR20 and PR21 merged). Main CI workflows 47511686462 and 47511686466 success; artifact 15929408328 ZIP SHA256 0cb23df06dc4b2aa94e8181854f23e919f9085368d1daa6221bbc6dcad4306bc, manifest SHA256 65a0ed4bc231a3dfb0a8acc75616a09af8be134b2c0217cb7d536f3302eddd49. Archive, manifest, local HTTP and Nginx exact hashes 504/504 passed. Expanded 10.2.3 (27 theory paragraphs per locale) and new 11.1.1 (18 per locale) six public pages HTTP200; published catalog 57. Active /var/www/dchai/releases/20261205-2bbd8e6-public; rollback /var/www/dchai/releases/20261205-f45463b-public. Nginx, PostgreSQL, Redis, Django active; both sites and closed cabinet HTTP200; login/signup/update HTTP404. No database or Django update in this frontend cutover. Next reconcile backend catalog to 57 and implement isolated outbound mail component/full account acceptance; educational next 11.1.2 Anchors. Registration remains closed.


### Catalog 57 and isolated mail acceptance candidate; Anchors — 2026-12-05
Private PR8 7d8c090 syncs deployed public catalog 57 (prior 56 rows identical), updates preview/browser counts, adds bounded Unix-socket relay with fixed sender and single operator recipient, mocked rejection/failure tests. Not deployed: actual dedicated service, credential, socket permissions, end-to-end delivery and disposable lifecycle pending; synchronous relay not durable queue. Public PR22 6fbcddb contains original RU/EN/ZH editorial draft and locally executed exact finite population demonstration (tau .7 selects coverage .5 precision .75; tau .9 coverage .25 precision 1; shifted precision .875), diagram specs. Canonical HTML, assessment, browser and publishing gates pending. Production unchanged and signup closed.


### Mail acceptance harness and Anchors browser gates — 2026-12-05
Private PR8 merged 17b3c8b after successful CI. Private PR9 initial 748e596 CI passed; further head 9920472 adds disposable SQLite real-email lifecycle harness (operator inputs received testserver links without echo), actual Unix socket mock-SMTP roundtrip and rejection test. Service example requires verified VPS paths, isolated identity and egress policy; no installation or real sending yet. Public PR22 head fc3be6c adds three review/noindex HTML pages with 18 theory paragraphs each, exact lab, shared SVG, threshold interaction, 12 questions and 18-configuration browser CI/artifact. New CI pending. Production unchanged, 57 lessons, signup closed.


### Verified mail candidate and Anchors correction — 2026-12-05
Private PR9 9920472 CI success, merged 98e2a43c10ed158e12a8e3d69dec6259502cf577. Main run 47515955672 success; artifact 15931260498 independently verified ZIP SHA256 56562084dbefeaf7fc4263b1f68000c2a92d8967da9699916b0f568edc00d3a7, manifest SHA256 257f578c674a7178f5ba4ef43941ec935086fdca8596f0be16b3d7a89a6ac338, exact 33 files, catalog 57. Lifecycle harness under ops/django outside CI artifact needs separate provenance verification. No VPS deployment. Public PR22 fc3be6c catalog and Beget failed at all 18 browser configs: canonical glossary cards absent (0 vs 8). Fixed actual renderGlossary invocation in dbf519318b1f602d20c4fb28f41e8ddbb675fc61; renewed CI/visual evidence pending. Registration closed, live frontend unchanged.


### Isolated mail relay VPS startup — 2026-12-05
Operator confirmed MAIL_ACCEPTANCE_PREFLIGHT=PASS and ISOLATED_MAIL_SERVICE_STARTED=PASS; source 98e2a43 verified 33/33 staged /opt/dchai-auth/releases/20261205-98e2a43-mail/auth-mvp. Actual venv /opt/dchai-auth/venvs/20261204-production-v1/bin/python. Dedicated dch_mail:dch_app, runtime 0750/socket 0770; dch_app access and invalid payload denial PASS, www-data denied. Unit active/static, AF_INET/AF_UNIX, IPAddressDeny any, allow three resolved SMTP IPv4 and loopback; not port-restricted. SMTP key root:root 0600 via LoadCredential. No actual mail sent by relay yet. Production services active, both domains and preview HTTP200, Django production unchanged. Next disposable lifecycle with actual inbox links; stop acceptance relay afterwards. Harness exact source SHA256 896acec46ef16677f1dad4473283f092215869416d66fbda4effbee325df3aba.


### Isolated SMTP DNS correction — 2026-12-05
First disposable lifecycle failed at signup mail relay generic ERROR; cleanup stopped service. Diagnostic with identical network restrictions confirmed DNS gaierror -2; host resolver uses external nameservers outside allowlist. Operator verified service-specific /etc/dchai-auth/mail-acceptance.hosts bound read-only to /etc/hosts through test-service drop-in; DNS, TCP, TLSv1.3, SMTP authentication all PASS. SMTP_DNS_FIX=PASS, ISOLATED_MAIL_SERVICE_READY=PASS. IP deny any/allow three SMTP IPv4 plus loopback unchanged, not port-restricted; hostname TLS verification preserved. Global DNS and production unchanged; both domains and preview HTTP200, four production services active. Real lifecycle still pending; repeat exact harness and stop relay afterwards. PR10 diagnostic logging candidate 17476ac pending.


### Partial real-mail lifecycle acceptance — 2026-12-05
Operator confirmed SIGNUP_AND_UNVERIFIED_DENIAL=PASS and EMAIL_CONFIRMATION_AND_LOGIN=PASS. Confirmation arrived in Gmail and was consumed in disposable SQLite harness. Reset mail job 1xZoj7-00HH6o-iBnQ at 12:18:53 UTC accepted/sent by Unisender, no delivered event or Gmail message after >20 min; nondelivery report zero, cause unknown. Operator interrupted and confirmed acceptance service inactive. Temporary database cleanup not independently confirmed; password replacement/replay not accepted live. Production registration remains closed. Next investigate job with provider and repeat controlled lifecycle, without changing working DNS/credentials.


### Anchors visual acceptance and publication candidate — 2026-12-05
Public PR22 dbf5193 all three workflows success (47517214188,47517214258,47517214221). Artifact 15931503411 ZIP SHA256 verified, 18 screenshots reviewed in contact sheet plus RU desktop/mobile crops. Promoted les-a-0189 to published in PR, removed three noindex tags and appended localized sitemap entries; final head 91c250c0f22f421fff2d792662608bacd3a8b4d4 awaiting final CI. No merge or VPS deployment yet. Operator awaiting Unisender support on reset delivery; no SMTP or production changes.


### Counterfactual lesson draft — 2026-12-05
Canonical curriculum confirms remaining Track A 11.2.1 Counterfactual explanations and 11.2.2 Feasibility and plausibility. Public PR23 head 10f66b1 adds original RU/EN/ZH draft, finite-grid lab executed successfully (equal weights cost 2, weighted and locked feature cost 3), primary references Wachter et al. and Karimi et al. HTML/assessment/browser gates pending. PR22 publication CI still running. Real password reset delivery remains blocked pending provider reply; no VPS or SMTP changes.


### Student cabinet launch priority — 2026-12-05
Operator asks to finish student cabinet rollout. PR10 sanitized relay diagnostics CI success merged 78ceb3e; public PR22 Anchors final three CI success merged 5709ea7. Main Beget artifact pending. Private PR11 head 8befcb1 adds confirmation/logout CSRF and GET logout safety regressions plus minimum invitation-only launch gates. Public PR23 draft CI green; HTML not yet created. Real reset delivery unresolved with provider; production remains closed. Prioritize invitation-only production-like acceptance after reset, secure mail service, database grants, proxy/security and privacy/backup gates; defer cosmetic enhancements. No VPS changes.


### Restricted beta candidate — 2026-12-05
Operator requests fewer larger steps and completing cabinet launch. Private PR11 exact CI success merged 5b0bea4. Private draft PR12 31664a7 introduces explicit beta profile, narrow account routes, operator-provisioned verified email allowlist (max 10), read/write allowlist enforcement and tests. Signup and mail backend remain closed; not yet deployable. Need real reset delivery, mail production policy and failure handling, actual DB grants, proxy/browser acceptance, privacy/backup review and operator go/no-go before beta; no public signup. Three milestones: candidate, combined VPS acceptance, controlled launch. No VPS changes.


### Beta consolidation — 2026-12-05
PR12 exact-head 31664a7 CI success, squash merged e2a523ea323393ffb81f6ed68b9b81300f2c2b08. New draft PR13 head 87f9263 tests restricted actual login/reset routes, progress and logout, corrects LOGIN_REDIRECT_URL, localizes beta cabinet notices; synthetic mail only in test, beta settings still closed mail. Production unchanged. Before rollout require actual reset delivery and production mail integration, database/proxy/privacy/backup acceptance. Public Anchors main packaging still running. Operator prefers three grouped milestones, no repetitive VPS steps.


### Provider reply and beta validation — 2026-12-06 (operator local time)
Operator supplied Unisender support reply and Gmail screenshot: reset email ultimately delivered at 23:25 local Dec 5 after 22:18:53 send (~66 min). Prior disposable environment stopped, so live token change/replay remains unverified. Provider did not identify exact delay; unsubscribe disable requires at least two weeks active sending plus review. Keep footer, no skip_unsubscribe until approved; do not generate artificial marketing traffic. Mandatory-message delivery after opt-out remains unresolved. PR13 exact CI success, merged 9a999c1bf08b7807fd46645650527a793e3b9220. Anchors main CI success. No VPS changes. Next controlled reset rerun and combined beta acceptance; no public signup.


### Restricted beta deployed — 2026-12-06
Operator confirmed BETA_TECHNICAL_DEPLOYMENT=PASS for 5a120a5, 36 source files and 58 lessons; PostgreSQL backup verified; owner account created with usable password and verified email, no staff or superuser privileges. Separate dchai-auth-beta and dchai-mail-beta active/enabled, nginx routes switched, public signup/email change closed, anonymous progress writes blocked, Django admin disabled, pre-existing static admin unchanged. Both websites HTTP 200. Operator confirmed real browser login and screenshot shows 58 lessons. Progress/bookmarks persistence and real password reset remain pending. PR15 f055ef3 adds branded beta login and password visibility control, not deployed yet. No credentials recorded.


## 2026-12-06 legal compliance candidate
RKN notification transmitted per owner; registry pending. Private PR18 adds signup consent form, evidence model and migration, tests (not yet executed). See [audit](audits/2026-12-06-legal-consent-implementation.md). Do not deploy until documents approved and public URLs, feedback server enforcement, existing-user consent, CI and migration permissions verified. Production stays unchanged.
