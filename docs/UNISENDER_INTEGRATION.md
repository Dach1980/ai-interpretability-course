# Unisender transactional mail candidate (2026-12-05)

Transport and Gmail inbox delivery verified by operator. Closed production is unchanged.
The explicit configuration factory uses the confirmed SMTP host, STARTTLS 587, and a
systemd credential named django-smtp-password. Never expose the key in environment
dumps, logs or source. Production service currently has PrivateNetwork and AF_UNIX
only; do not relax it to activate SMTP. Design a dedicated restricted outbound relay
or worker before public account rollout. This candidate does not implement that worker.

The backend overrides per-message tracking to zero. Provider documentation:
https://godocs.unisender.ru/smtp-api . The skip_unsubscribe option requires provider
approval; keep disabled until confirmed. Verify real confirmation/reset links arrive
unchanged, and confirm required security messages are not suppressed by unsubscribe
state. Use only operator-controlled recipients for real acceptance, with a separate
disposable database and no public routes. Never use the production database for tests.

Remaining gates: CI, isolated real-mail lifecycle, reliable delivery/failure handling,
localized templates, account deletion/privacy, invitation-only acceptance and explicit
public rollout approval. Django production settings and URLs stay untouched.
