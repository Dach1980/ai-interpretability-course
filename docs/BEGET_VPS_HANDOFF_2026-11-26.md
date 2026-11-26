# Beget VPS — handoff 2026-11-26 (internal)
## Decision and inventory
Shared initial VPS for Family Tour and test deployment of AI Research DCH School. SPB, Decorous Yana, Ubuntu 24.04, 1 CPU, 2 GB RAM, 15 GB NVMe, 1 Gbit/s, IPv4 82.202.131.147, IPv6 subnet 2a04:bac0:1000:429::/64, root login. Tariff 510 + 150 = 660 RUB/month; panel indicated temporary suspension of billing. No private network. File manager enabled. Upgrade if measurements justify it. No passwords or private keys in Git.
## Evidence and blocker
User created VPS; status running. VNC shows text Ubuntu login; pasting password unsuccessful. Public host key file /etc/ssh/ssh_host_ed25519_key.pub was supplied; Windows displayed ED25519 SHA256:BK3bx9ky5t4KAOnC97LIzF1GRtIt6T0pAdooDSsy9DA and accepted it. First SSH connection closed immediately after known_hosts entry; subsequent ssh -vvv timed out (Windows error 10060). Test-NetConnection -ComputerName 82.202.131.147 -Port 22: TcpTestSucceeded=False, PingSucceeded=False, Ethernet; VPN disabled. Panel banner says infrastructure is undergoing recovery. Cause not confirmed. No server-side setup, reboot, password reset, DNS or hosting migration performed. VNC and file manager accessible; successful root login not established.
## Support letter — user confirms sent 2026-11-26, awaiting response
**Недоступен SSH на новом VPS**

Добрый день!

26.11.2026 создал новый виртуальный сервер.

Параметры сервера:
- Название: Decorous Yana.
- Регион: Санкт-Петербург.
- IP: 82.202.131.147.
- ОС: Ubuntu 24.04.
- Конфигурация: 1 CPU, 2 ГБ RAM, 15 ГБ NVMe.

При первоначальном подключении по SSH сервер предоставил ключ ED25519, однако после подтверждения ключа соединение было закрыто.

Повторные попытки подключения завершаются ошибкой:

ssh: connect to host 82.202.131.147 port 22: Connection timed out

Дополнительная диагностика:
- TcpTestSucceeded: False.
- PingSucceeded: False.
- VPN отключён.
- Сервер в панели управления имеет статус «Запущен».
- VNC-консоль доступна.

Прошу:

1. Проверить сетевую доступность VPS.
2. Проверить доступность порта 22 и работу службы SSH.
3. Проверить наличие ограничений или блокировок входящих соединений.
4. Сообщить, связана ли проблема с текущим восстановлением инфраструктуры Beget.
5. При возможности восстановить доступ по SSH.

Спасибо!
## Resume after support response
Repeat TCP probe, verify host fingerprint independently if changed, connect via SSH, inspect OS/resources/SSH logs, add dedicated admin and key auth, verify second session before hardening root/password access; firewall, swap if needed, Nginx, HTTPS, separate service directories/users, GitHub deployment, offsite backups. Proposed paths /var/www/family-tour-beget/, /var/www/ai-research-dch-school/, /opt/dch/, /var/backups/dch/ (not created). Test site separately before any migration. Keep dchai.ru on GitHub Pages and Supabase unchanged; no production DNS changes without separate decision and rollback plan. Continue lesson production and site improvements independently while VPS is blocked.

## Update 2026-11-26 20:07 (user local time)
User confirms VPS SSH access now works from home Windows PC. Another ChatGPT conversation (spouse's account) is finishing Beget server configuration; exact server-side changes, service state and support response not yet verified. Earlier SSH timeout is no longer the active blocker from the home PC. Existing ED25519 key is already authorized; do not generate or overwrite it. Local private key: `C:\Users\dchpo\.ssh\id_ed25519`; public key: `C:\Users\dchpo\.ssh\id_ed25519.pub`. Never commit or transmit private key contents. PowerShell connection: `ssh -o IdentitiesOnly=yes -i "$env:USERPROFILE\.ssh\id_ed25519" root@82.202.131.147`. Before configuring DCH School, coordinate with Family Tour and inspect existing users, SSH policy, firewall, Nginx configuration, listening ports, disk/RAM, swap, backups, domain/TLS and deployment directories read-only. Do not overwrite existing configuration or change production DNS. GitHub Pages remains production for dchai.ru until separately agreed and tested migration. Beget support response not reported.

## Shared VPS coordination — proposed architecture, 2026-11-26
Family Tour project proposes one existing workstation SSH key for personal administration, independent web roots, separate Unix users and permissions, shared Nginx with independent vhosts and TLS, isolated processes/data/backups where required. DCH School proposes `/var/www/dchai` rather than generic `/var/www/site2`; Family Tour `/var/www/familytour`. DCH is currently static HTML/CSS/JS with external Supabase Auth/database/access control, GitHub Actions CI and GitHub Pages production. No dedicated always-on app process or local DB required for initial static deployment. Python labs are educational downloads, not persistent server workloads. Proposed DCH layout: releases/, current symlink, optional shared/, /var/backups/dchai/; use atomic deployment of approved public build, rollback and separate least-privilege CI deployment credentials. Never serve private repo, Git metadata or credentials. Coordinate separate Nginx vhosts/TLS/logs/users; retain public-read web assets and restrict write permissions. Keep GitHub Pages and production DNS unchanged until staging checks incl. Supabase redirects/auth and migration approval. No installation or server change performed; directory naming, deployment pipeline and actual Family Tour dependencies await coordination/verification.


## Verified base infrastructure — 2026-11-26 (UTC 10:13–10:31)
Evidence: user-provided SSH terminal outputs and external browser test, not independent direct SSH access.
- Ubuntu 24.04.5 LTS, kernel 6.8.0-151-generic, hostname teavglbnlr. SSH key login confirmed, root/password policy unchanged. Fail2ban active.
- UFW enabled and active on startup, logging low, default deny incoming/allow outgoing, routed disabled. OpenSSH TCP 22, TCP 80 and 443 allowed IPv4/IPv6. Fresh second SSH login confirmed at 10:26:58 UTC.
- Created /swapfile with fallocate -l 2G, chmod 600, mkswap, swapon; /etc/fstab entry '/swapfile none swap sw 0 0' verified. /etc/sysctl.d/99-dch-swappiness.conf sets vm.swappiness = 10; live value verified. RAM 1.9 GiB, swap 2 GiB, disk available 9.1 GiB after swap before nginx install.
- apt update && apt install -y nginx; nginx/1.24.0 (Ubuntu), nginx -t successful, active/enabled, TCP 80 listening both families, local HTTP 200 and external browser Welcome to nginx confirmed. No TLS yet.
- System users created with useradd --system --user-group --no-create-home --home-dir /var/www/<name> --shell /usr/sbin/nologin: familytour UID 999 GID 988; dchai UID 997 GID 987. www-data UID/GID 33.
- Verified directories (owner:group mode):
  - /var/www/familytour and /var/www/familytour/releases root:familytour 0750
  - /var/www/dchai and /var/www/dchai/releases root:dchai 0755
  - /var/lib/familytour and /var/lib/familytour/uploads familytour:familytour 0750
  - /etc/familytour root:familytour 0750
  - /var/backups/familytour and /var/backups/dchai root:root 0700
  Created using install -d -o OWNER -g GROUP -m MODE PATH. Release code root-owned, app data writable by service account; Nginx will reverse proxy Family Tour and read DCH public static assets. Backup directories alone do not constitute backups.
- Base infrastructure checklist 12/12 complete according to user outputs. No app releases, current symlinks, Node runtime, vhosts, TLS, CI deploy, actual backups or DNS changes confirmed. Family Tour exact domain and DB/uploads source still unresolved.
- Next: audit Family Tour package.json, server/index.ts, db.ts, lockfile and security/runtime needs; choose compatible supported Node LTS and single systemd service (proposed). Verify permissions using runuser before deployment. Test DCH separately without switching production DNS. Root SSH/password policy not changed. Do not run destructive rollback or remove users/directories once data exists. For swap rollback, verify available RAM before swapoff, then remove exact fstab entry/config and swapfile only after successful deactivation. Keep existing SSH access when modifying firewall.


## Verified DCH private preview — 2026-11-26
Evidence: user SSH outputs and browser confirmation; GitHub PR/CI results, not direct SSH access.
- Permission checks 12/12 PASS. First source commit afc41d863fee0c05d5268b94cc8a258814103713, second 8cf0cf398468ea1e0cac5ff8648af063536ebe0a, PR #12 merged. Source directories /var/www/dchai/releases/20261126-afc41d8 and 20261126-8cf0cf3 (~22 MB each). Public directories have -public suffix, 478 files, 9.2 MB, root:dchai, directories 0755/files 0644. Second export reused first relative file manifest only for narrow patch; future releases must support added/deleted files.
- Runtime export: about account admin assets auth data feedback learning-map legal lessons news styles tracks, index.html/index-en.html/index-zh.html, scripts/*.js, ten referenced docs, templates/lesson-page-template.html, preview/lessons/b-1-1-1-ru.html. Excluded root .git .github tests supabase drafts archive reference and unused docs.
- Nginx preview config /etc/nginx/sites-available/dchai-preview enabled: listen 127.0.0.1:8080, server_name localhost, root /var/www/dchai/current, index index.html, try_files $uri $uri/ =404, deny dot paths, X-Robots-Tag noindex,nofollow and X-Content-Type-Options nosniff, separate preview logs. nginx -t PASS; local HTTP 200. Firewall unchanged. Browser via local Windows PowerShell SSH tunnel 127.0.0.1:18080 -> VPS 127.0.0.1:8080 confirmed.
- First smoke 31/31 PASS (26 HTTP 200, 5 protected paths 403/404). HTML audit 313 pages, 5864 local links, 5856 pass, 8 missing (5 template placeholders, 3 actual relative fallback links); 776 external links unverified.
- PR #12 fixes RU/EN/ZH legacy links lessons/a-1-1-3*.html, adds scripts/validate-internal-links.py and Pages CI step. Head 7ffb38e97b8b85652f12e8cc3318b6b4928cacb6; workflows 45804594371, 45804594229, 45804594314 all SUCCESS; deploy skipped on PR. Merged to main 8cf0cf398468ea1e0cac5ff8648af063536ebe0a; main files verified; live production Pages publication not independently confirmed.
- Second source validator 6173 links, zero failures (includes canonical domain, different scope). Public diff only three corrected HTML files. Atomic activation ln -s NEW current.next; mv -Tf current.next current; 8/8 HTTP byte comparisons PASS. Controlled rollback and restore 4/4 comparisons per version; Nginx active, no restart. Final current points to /var/www/dchai/releases/20261126-8cf0cf3-public.
- Full second public release HTTP/SHA-256 test: 478/478 PASS, zero failures. Transport integrity only, not JS execution or Supabase/RLS. Protected paths not separately repeated on second release.
- Next: reproducible allowlist exporter and staged artifact validation supporting additions/deletions, repeat protected paths, browser RU/EN/ZH and labs, Supabase auth/RLS without production writes, least-privilege CI deployment credentials, backup/restore, TLS, explicit DNS cutover/rollback approval. GitHub Pages remains canonical production until migration decision. No DNS, Supabase, root SSH policy changes. Family Tour runtime/data deployment pending.

## CI/CD packaging and local activation — 2026-11-26
- PR #13 merged after 3/3 successful workflows, main commit 7a9323b16514149c8885aafcda6c4ea4b9256a60. Artifact beget-preview ID 15110068212, workflow 45807690836, 3075690 bytes, SHA256 eddfaf100319a9a13665a7383e59d505d76a0682d101225bf1f9bbd36b0088e5. Staged links, hashes and local HTTP passed; exact comparison against VPS 478-file release pending.
- PR #14 opened on feature/beget-release-activation, head 4d250ff33cf657a1f60d577412752c76c4ce1b48. Adds local deploy/rollback scripts and isolated integration fixture with injected HTTP 503, no remote credentials. CI and security review pending. Do not install privileged scripts or grant SSH access before review. No VPS/DNS/Supabase changes; active preview still 8cf0cf3 per last SSH evidence. Production Pages publication after merge not verified.
