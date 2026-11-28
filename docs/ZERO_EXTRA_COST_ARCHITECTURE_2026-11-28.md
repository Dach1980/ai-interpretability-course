# DCH School — Zero Extra Cost launch policy (2026-11-28)

Owner directive: prioritize free services at the initial stage, except necessary existing Beget infrastructure. This supersedes the earlier preference for managed PostgreSQL and paid Unisender Go in the launch roadmap. No new paid service, automatic paid trial conversion, or overage without explicit owner approval.

## Evidence from owner-supplied Beget documents
- Signed notification dated 27 Nov 2026 confirms the existing cloud service server is in Russia, DataLine data center, St Petersburg, ul. Zhukova 43, building 2. Applies to the specified existing cloud service on that date, not to separate DBaaS or backups. Cross-check actual service in panel before deployment. Do not copy account identifiers into public docs.
- Beget personal-data policy approved 04 May 2026: section 7.20 states Russian databases for collection of its users' personal data; sections 7.16 and 7.21 contemplate third-party processing and certain cross-border transfers. This is Beget's policy for its own users, not proof of our compliance or a processor agreement covering school learners. Verify contract/processor terms, backups and any transfer.
- BEGET_SUPPORT_RESPONSE_2026-11-28.md: support reply received, no longer awaiting it. Original PDFs remain in user chat; this record is a factual summary, not a copy of the PDFs.

## Architecture preference
- Existing Beget VPS, PostgreSQL from supported Ubuntu packages (no extra DBaaS subscription), Django/allauth, Nginx, systemd, Let's Encrypt. Keep DCH and Family Tour separate service users, directories, DB roles and credentials. Do not open PostgreSQL port to internet. Start with local Unix socket/least-privilege app role. No self-hosted Supabase stack at this stage.
- Existing VPS recorded as 1 CPU/2 GB RAM/15 GB NVMe with shared Family Tour workload, 2 GB swap. Current utilization and headroom unverified. Read-only audit first (RAM, disk, swap, services, load); test synthetic workload and measure both services before enabling actual accounts. No installation or VPS changes in this decision.
- Continue synthetic Django MVP PR1. Add PostgreSQL CI with disposable service container, no real data, no production deployment settings until reviewed. Use local test SMTP/mail backend, then provider-neutral SMTP adapter.
- Mail options: prefer existing Beget mailbox if included and transactional usage is allowed; existing Mail.ru SMTP was tested for feedback, not registration, and production automated-use terms, sending limits and provider data handling must be checked. Dedicated mailbox/credentials, TLS, no passwords in Git, SPF/DKIM/DMARC where applicable. RuSender API+SMTP free 100 messages/month or Haskimail free 100/month are alternatives for small beta, subject to moderation, data location, processing terms and no overage. Unisender Go default free 100/day only to verified own domains; external-recipient 6K trial 2 months then 800 RUB/month; not a sustainable free public-registration solution. No trial or account creation now. Use hard quota and alert; if mail quota exhausted suspend new signup safely rather than silently accepting unconfirmable accounts or buying capacity.
- SEO: free Search Console, Yandex Webmaster, Lighthouse/PageSpeed (public URLs only), custom sitemap/metadata scripts. No paid SEO tool. GitHub public standard CI free; private CI within quota, spending limit zero where supported, avoid secrets/real data in GitHub artifacts. Avoid self-hosted CI runner on shared production VPS.
- Local aggregate Nginx analytics without external trackers; minimize IP/URL logging, define retention and access. No advertising or third-party analytics at MVP.
- Backups: pg_dump + restic encrypted backups to existing owner-controlled storage in Russia; separate from same VPS and verify restore; verify legal terms and lifecycle before real data. Local snapshot alone is not disaster recovery. No free foreign cloud for actual personal data. Monitor disk/CPU/RAM/errors/mail quota locally. No paid monitoring.
- Budget target: 0 RUB additional monthly spend beyond existing Beget/domain costs, conditional on adequate resources and included mail/storage. Upgrade only on measured resource pressure, mail reliability/quota, security or recovery needs with explicit approval.

## Free tier sources (checked 2026-11-28)
- PostgreSQL license https://www.postgresql.org/about/licence/
- Beget mail https://beget.com/ru/kb/how-to/mail/obshhie-svedeniya ; free hosting only MySQL and restrictions https://beget.com/ru/rulesfree
- Mail external app https://help.mail.ru/mail/login/mailer/
- RuSender API+SMTP https://rusender.ru/pricing/
- Haskimail https://help.dashamail.ru/hc/haskimail/articles/1787570845-
- Unisender Go https://godocs.unisender.ru/get-started and https://go.unisender.ru/
- GitHub Actions https://docs.github.com/en/actions/concepts/billing-and-usage

## Launch gates
Continue SEO PR16 and diagnose Pages deploy failure independently; confirm production origin and release acceptance. Before real registration: verify Russian data storage and backup locations, legal documents and applicable RKN notification, provider processor terms, server-side signup gate, email delivery to external domains, rate limits, secure sessions, consent evidence where applicable, deletion/restore, cross-account isolation and actual capacity. Keep signup disabled on server and frontend until approved. No paid services, DNS changes, data migration, VPS writes or production activation performed in this record.
