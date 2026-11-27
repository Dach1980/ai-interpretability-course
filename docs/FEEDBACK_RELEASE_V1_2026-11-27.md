# Feedback v1 release record — 2026-11-27

Public PR: https://github.com/Dach1980/ai-research-dch-school/pull/15
Candidate head: a6d7588dee1b83a688dee0965e18e645b006d40c
Consent identifier: feedback-2026-11-27-v1 (candidate only).

## Verified by operator terminal output
- SQLite backup and three nullable consent/closure fields added; existing test row preserved.
- Candidate backend at /var/backups/dchai/pre-consent-20261127T062917Z/server-candidate.mjs; syntax and isolated acceptance 6/6 passed using synthetic-test-v1 and mock SMTP.
- /opt/dchai/feedback/retention.py installed with matching Git blob d2716a4e51b41c49745436535b20ff4efd6422d6; 7/7 synthetic tests passed.
- dchai-feedback-retention.timer enabled, daily 04:00 Asia/Vladivostok; first dry-run affected=0. No automatic deletion enabled.
- Both public sites HTTP 200 TLS verify 0; production feedback backend unchanged.

## Before activating v1
1. Finalize and approve exact consent and policy, verify operator address requirements and actual providers/locations. Do not equate version number with approval.
2. Confirm regulator notification obligations and account processing separately. Do not claim Supabase region or localization without evidence.
3. Establish mailbox and backup lifecycle: track feedback ID in mailbox; on closure record UTC date; delete eligible copies including sent/trash and applicable backups, subject to legal holds and withdrawal rules. Define and verify provider retention and backup expiry. Do not expose mailbox credentials.
4. Verify current source and candidate hashes, preserve current config and database securely, use FEEDBACK_CONSENT_VERSION=feedback-2026-11-27-v1 only after approval. Keep secrets out of Git and terminal output.
5. Verify full CI for exact final head; merge and build allowlisted artifact from exact commit; verify staged files; atomically switch release with rollback. Confirm actual HTTPS form submission and Mail.ru delivery with synthetic content.
6. Retention timer currently dry-run only. Do not claim whole-system automatic deletion. Implement and verify withdrawal handling, mailbox and backup procedures; then decide when to enable destructive mode.

Do not modify Family Tour, Supabase or PR14 as part of this deployment. Current public release remains the old mailto form.
