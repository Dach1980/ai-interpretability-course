# DCH School — Public Launch & SEO (2026-11-28)

## Status and scope
Public main baseline 7a9323b16514149c8885aafcda6c4ea4b9256a60. Canonical target 4 tracks / 167 lessons; working catalog 54 open published lesson triplets, 185 records; do not infer live availability from catalog. Public PR16 (9851c9466b6d9698fdee33e80acddfce2316378b): SEO foundation, 174 sitemap URLs, homepage metadata, six legacy canonicals corrected, noindex service pages, generator and CI check, Beget manifest. Initial Beget package and SVG CI success; full CI not yet confirmed. PR14 head dea5b462cf2a41f81bda20bf09eb288cfb14eee2 adds trusted expected commit and manifest digest, staged recheck and full baseline restoration checks; CI pending. PR15 remains gated by privacy/feedback approvals; overlaps PR16 legal/privacy.html. No merge, DNS changes, VPS writes, new data collection or registration activation. Live browsing not independently confirmed.

## 1 — SEO acceptance
- Verify exact-head CI and generated sitemap; review canonical warnings on all included pages. Add reciprocal HTML hreflang, metadata, structured data and static discoverability for remaining lessons and track landings after catalog parity. Avoid indexing aliases/drafts/preview; noindex is not access control.
- Preserve canonical dchai.ru, old URL mapping and UIDs; reconcile PR14/15/16; identify real production origin before deploying. Test robots/sitemap and published URLs, Lighthouse/mobile/accessibility, Search Console and Yandex Webmaster ownership and indexing. No invented measurements or search rankings.

## 2 — Beget
- Audit read-only actual Nginx vhost, TLS, root/current symlink, services, disk/RAM/swap, firewall, account permissions, backups and release inventory; do not touch Family Tour.
- Compare exact committed manifest to VPS release; bootstrap verified baseline manifest from trusted artifact, not blindly from current files. Pin root and local production-vhost verification (scripts presently use test port 8080). Create least-privilege deploy identity; independent CI provenance/digest, protected workflow and trusted artifact download; avoid root and shared write access. Verify full rollback, concurrent activation, lock, bounded retained releases, restore backup; approve retention separately. PR14 is local candidate, not installed.
- Feedback: preserve public pause until final consent/policy, legal basis, provider facts, mailbox/backup retention and closure/withdrawal workflow are approved; run synthetic end-to-end checks; do not activate destructive cleanup.

## 3 — Personal data
References: PERSONAL_DATA_AUDIT_2026-11-27.md, FEEDBACK_RELEASE_V1_2026-11-27.md, FEEDBACK_CONSENT_RETENTION_PLAN_2026-11-27.md.
- Confirm actual operator status/address/contact and whether notification was submitted, receipt/status and exact purposes. Do not invent processing start dates or assert compliance. Check official 152-FZ and RKN requirements with qualified review; record feedback, account access, security logs and optional marketing separately.
- Confirm Russian hosting/database/backup/mail locations, processor contracts, cross-border transfers, retention, withdrawal/deletion and security controls. No production signup in foreign inactive Supabase. Registration flag false is UI-only; verify provider-side signup denial separately without creating a real user.
- Publish approved policy, terms, separate consent where applicable and versioned evidence. No blanket dissemination consent for private accounts. No advertising by default.

## 4 — Accounts MVP architecture proposal (not approved)
Managed Russian PostgreSQL + mature maintained authentication component on isolated DCH API, same-origin HTTPS after hosting decision. Compare Beget managed DB and alternative Russian service, costs, data residency and backup terms, supported authentication stack, email provider, operational burden. PostgreSQL alone is not auth. Do not provision paid services or custom crypto.
- Minimal account: email, optional display name, locale, generated user ID. No public profiles, dates of birth or payment data in MVP. Password hash using mature auth library, secure HttpOnly/SameSite cookies, CSRF, rate limits, email verification, single-use expiring reset tokens, session revocation, neutral errors, admin MFA and role isolation. No plaintext secrets in Git or logs.
- Model accounts/progress/bookmarks/consent events/security audit with immutable lesson UID references, row ownership, least privilege and migrations. Maintain existing public lessons without login. Local/synthetic fixture before staging; no migration of real Supabase users until lawful source/export/retention plan verified.
- User cabinet: resume last lesson, cross-device progress, bookmarks, quiz results, profile/delete account. Keep payments/certificates out of MVP. Existing JS local storage progress migration opt-in with validation.
- Feature disabled on both frontend and server until launch gates; separate registration and feedback. Do not introduce external calls on public lessons unnecessarily.

## 5 — Release acceptance
Required: exact-head green CI, staged artifact and rollback verified; TLS and smoke for all public URLs; approved legal documents and applicable notification; Russian processing and backups verified; new synthetic signup, duplicate/invalid email, expiry/replay, reset, logout/session expiry, rate limit, CSRF, cross-account isolation, admin privileges, deletion/withdrawal, backup restore, RU/EN/ZH and mobile tests; owner approves go-live. Publish only then. Monitor non-sensitive aggregate errors and availability; rollback flag and server signup together.
