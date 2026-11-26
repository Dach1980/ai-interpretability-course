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
