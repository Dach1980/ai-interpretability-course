# Real account launch gates

Production currently exposes only closed student-preview. Do not replace URLconf or enable signup until all gates pass.

1. Select SMTP provider and verify sender/domain, encrypted transport, credential storage via systemd (never commit secrets), outbound network isolation policy, real delivery to operator-controlled inbox.
2. Separate launch settings: secure cookies, mandatory email verification, POST confirmation and logout, password validators, reset timeout, shared Redis rate limits, verified trusted proxy header, no admin exposure. Reuse allauth; never implement custom password storage.
3. Full lifecycle tests: signup, verification, password reset token expiry/replay, login/logout, cross-user isolation, anonymous write denial, abuse limits, SMTP outage and closed-by-default behavior.
4. Review privacy notice, consent, retention/deletion, backups and restore; approve legal and operational requirements before collecting real data.
5. Stage invitation-only acceptance with explicit operator authorization, then public registration only after documented go/no-go. Preserve open lessons and rollback to current closed route.

References: https://docs.allauth.org/en/latest/account/configuration.html and https://docs.allauth.org/en/latest/account/rate_limits.html

## Beget SMTP candidate (superseded — historical)
Official provider docs: https://beget.com/ru/kb/how-to/mail/obshhie-svedeniya and https://beget.com/ru/kb/manual/pochta. Use smtp.beget.com:465 implicit TLS, full mailbox username; proposed noreply@dchai.ru only after operator confirms mailbox exists and service entitlement. Do not assume STARTTLS 587 supported by Beget. Verify DNS and authenticated delivery, sender authorization, recipient receipt, and outbound restrictions in an isolated test before modifying production. Password supplied locally through systemd credential, never chat or git. Closed production mail backend and URLconf remain unchanged.


### Unisender Go SMTP transport acceptance — 2026-12-05
Operator confirmed verified sender subdomain auth.dchai.ru and DKIM in Unisender Go; Reg.ru DNS already configured. Supersedes Beget mailbox candidate. Rotated exposed credential; new key entered only on VPS. SMTP_DNS=PASS, SMTP_TLS=PASS (TLSv1.3), SMTP_AUTHENTICATION=PASS, SMTP_MESSAGE_ACCEPTED=PASS, SMTP_CREDENTIAL_SAVED=PASS, SMTP_TRANSPORT_TEST=PASS. smtp.go2.unisender.ru:587 STARTTLS; root-only credential file /etc/dchai-auth/unisender-smtp.key. Recipient inbox delivery not yet confirmed. nginx, PostgreSQL, dedicated Redis and Django production active. No public registration or production mail integration enabled. Preserve existing network isolation; next confirm recipient delivery and implement isolated full account lifecycle including password reset, without opening registration. Public PR20 head 44e40f4: SVG workflow success, catalog and Beget workflows failed; diagnose before visual acceptance or publication.


### SMTP inbox delivery confirmed — 2026-12-05
Operator supplied received Gmail Inbox message, subject DCH School AI — SMTP test, sender noreply@auth.dchai.ru, with expected VPS test body. SMTP end-to-end delivery accepted (not a full Django lifecycle test). Provider appended unsubscribe footer; transactional auth messages need separate review of tracking/unsubscribe behavior and delivery of verification/reset links. Do not record recipient-specific unsubscribe token or credentials. Production registration remains closed; next isolated Django integration and lifecycle acceptance.


## Immediate launch decision — 2026-12-05
Priority is a minimal invitation-only student cabinet before public signup. Real registration/verification/login in disposable SQLite passed; reset mail accepted/sent but not delivered after 20+ min, operator stopped relay. No live reset/replay accepted. Production remains closed. Require a successful reset lifecycle, actual production-like PostgreSQL/Redis and proxy/browser acceptance with scoped roles, protected routes, privacy/retention and backup/restore review, explicit operator go/no-go before invitation-only launch. Account deletion grants and real DB write permissions must be verified. Prefer existing allauth, no custom password mechanism. Distinguish optional cosmetic template improvements from delivery reliability and security gates. Do not open public signup merely because transport authenticates. Production mail relay needs restricted egress and reliable failure handling; current acceptance relay is not production-ready.
