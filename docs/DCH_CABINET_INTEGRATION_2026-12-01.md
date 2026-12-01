# DCH School — cabinet integration, 2026-12-01

## Verified baseline
Public main 7ffe26ed29bca435b55b9d7462de81d337ed6802, exact source inspected: auth/index.html, account/index.html, auth/callback.html, scripts/auth.js, account.js, account-ui.js, auth-callback.js, admin-auth.js, supabase-config.js, docs/architecture/AUTHENTICATION_AND_ACCESS_CONTROL.md.
Private synthetic Django service stopped, disabled; PostgreSQL schema and tested source retained. No public backend route. Legacy Supabase public config remains populated and registrationEnabled=false is only a browser gate. Actual Supabase service status and server signup policy not verified in this step.
## Findings
- Legacy auth.js and callback dynamically import Supabase from esm.sh; account.js and account-ui.js also use the browser session. Admin gate explicitly links to auth/index.html?next=... and relies on Supabase role table and management scripts. Do not remove config globally or switch admin auth implicitly.
- auth/index.html form lacks method/action and starts with enabled submit/input fields; if JS fails before attaching handler, default browser GET submission could put named email/password in URL. This is a source-derived risk, not evidence that any actual credentials leaked. Immediate mitigation in a separate reviewed PR: method POST, disabled controls until successful JS initialization, no public student credential collection; preserve legitimate admin flow separately only after reviewing all entrypoints. Callback recovery form should also fail closed. No direct production modifications during analysis.
- Existing architecture document describes historical two-public-chapter gated-content plan; this conflicts with current open static school policy. Preserve all currently published free lessons without account gating. No payment or protected content rollout in this stage.
- Existing account UI is Russian only; auth localization RU/EN/ZH already exists. Reuse styling, theme, locale; replace provider-specific student logic rather than duplicate all layout.
## Planned work, ordered
1. Inspect remaining reader/admin/session consumers and actual current public UI behavior; inventory dependencies and safe transition. Prepare draft PR for fail-closed legacy form behavior; verify CI and preview before merge/deploy. Do not break administrative access.
2. Build same-origin Django student integration in private draft PR, separate from old administrator flow. Use Django session cookie HttpOnly/Secure, CSRF, explicit allowlisted paths, no browser token storage, no raw password in URL/log. Backend authoritative verified-email state. Keep signup closed by default.
3. RU/EN/ZH student cabinet UI, published catalogue UID mapping, progress/bookmarks; free lessons remain accessible. Test no-JS, offline, CSRF, isolation and language/theme.
4. Local/private preview only; reverse proxy path mapping and socket access design must preserve Family Tour and existing public static routes. Never expose the synthetic service directly. Separate reviewed service profile for real operation.
5. Before real registration: legal documents and consent records, notification status, email deliverability, abuse controls/shared rate limits, deletion and auth_user privilege review, independent encrypted recovery, HTTPS verification, real-service acceptance, explicit launch approval.
## Costs and boundaries
No additional paid service. No changes to public repository or VPS in this inspection; no secrets or real user data. Existing source audit is not browser/production runtime proof.
