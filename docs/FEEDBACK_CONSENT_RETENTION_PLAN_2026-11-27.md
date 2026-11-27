# Feedback consent and retention — implementation plan (2026-11-27)

Status: proposed, not approved for production. Public PR: https://github.com/Dach1980/ai-research-dch-school/pull/15

## Server contract
Current VPS backend accepts feedback and ignores unknown JSON keys. Before frontend deployment, archive exact server.mjs/send-mail.py/systemd unit from VPS (exclude env, credentials, database). Back up SQLite via SQLite backup API. Add nullable consent_version, consent_at, closed_at columns through transactional migration; existing test rows must not be retroactively marked as consented. Require consent === true and an explicitly approved version on all new submissions, validate before insertion, record server UTC time and version in the same INSERT. Do not treat draft version as approved. Keep versioned consent text. No raw IP in consent record unless separately justified.

## Retention proposal — approval required
90 days after case closure; 30 days for technical logs and backup copies, subject to approval. Current backend has no closed_at or authenticated closure workflow. Do not delete based merely on creation date or mail_status. Implement authorized closure, explicit UTC closed_at, legal hold and withdrawal handling. Pending and failed mail items require review before deletion. Define maximum open-case review interval and separate mailbox copy removal; automated SQLite deletion alone cannot satisfy whole-system deletion.
Implement dry-run count-only purge reporting; after approval enable scheduled service with transaction, bounded batches, cutoff and legal-hold checks. Restrict service to DCH data directory; do not touch Family Tour. Plan secure_delete/WAL checkpoint and backup expiry, and confirm mailbox and provider retention. No automatic deletion enabled until approved.

## Acceptance
Missing/false/unknown consent rejected with no insertion; approved consent recorded atomically; existing records unchanged; concurrent requests; rollback and restore; retention boundary tests, open and held cases preserved, withdrawal handling, deletion of eligible closed rows and mailbox/backup process verified. Test only synthetic data. Full CI and public browser-to-Mail.ru acceptance required.

## Publication blockers
Operator identity/status/address; legal basis and exact approved consent text; verified providers and Supabase region; approved retention and actual operational procedures; server migration; green full CI. Public form on Beget still uses old release. GitHub Pages fallback must direct to canonical site or approved contact without silently transferring data. No secrets in repos. SSL automatic renewal remains a separate task.
