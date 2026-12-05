# Real account launch gates

Production currently exposes only closed student-preview. Do not replace URLconf or enable signup until all gates pass.

1. Select SMTP provider and verify sender/domain, encrypted transport, credential storage via systemd (never commit secrets), outbound network isolation policy, real delivery to operator-controlled inbox.
2. Separate launch settings: secure cookies, mandatory email verification, POST confirmation and logout, password validators, reset timeout, shared Redis rate limits, verified trusted proxy header, no admin exposure. Reuse allauth; never implement custom password storage.
3. Full lifecycle tests: signup, verification, password reset token expiry/replay, login/logout, cross-user isolation, anonymous write denial, abuse limits, SMTP outage and closed-by-default behavior.
4. Review privacy notice, consent, retention/deletion, backups and restore; approve legal and operational requirements before collecting real data.
5. Stage invitation-only acceptance with explicit operator authorization, then public registration only after documented go/no-go. Preserve open lessons and rollback to current closed route.

References: https://docs.allauth.org/en/latest/account/configuration.html and https://docs.allauth.org/en/latest/account/rate_limits.html

## Beget SMTP candidate
Official provider docs: https://beget.com/ru/kb/how-to/mail/obshhie-svedeniya and https://beget.com/ru/kb/manual/pochta. Use smtp.beget.com:465 implicit TLS, full mailbox username; proposed noreply@dchai.ru only after operator confirms mailbox exists and service entitlement. Do not assume STARTTLS 587 supported by Beget. Verify DNS and authenticated delivery, sender authorization, recipient receipt, and outbound restrictions in an isolated test before modifying production. Password supplied locally through systemd credential, never chat or git. Closed production mail backend and URLconf remain unchanged.
