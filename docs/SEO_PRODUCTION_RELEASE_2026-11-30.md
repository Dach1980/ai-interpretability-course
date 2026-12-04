# DCH School — production SEO release, 2026-11-30

## Confirmed operator evidence
Owner supplied VPS terminal output:
```
NEW_RELEASE_ACTIVATED
HTTP_CHECK=http://127.0.0.1:8080
VERIFIED_FILES=480
HTTP_CHECK=https://dchai.ru
VERIFIED_FILES=480
ROLLBACK_REQUIRED=False
ACTIVE_RELEASE=/var/www/dchai/releases/20261130-34d9a2a-public
SEO_DEPLOYMENT=PASS
```
The operator's activation script verified both manifests and file sets before activation, switched current atomically, then checked SHA256 and HTTP 200 on all 480 files at each origin and root index bytes. Output confirms success. No rollback required. Not independently executed by assistant; no browser JS, external search-engine indexing, production auth or actual failure rollback after this activation tested.

## Provenance and recovery
- Public PR16 merged to main 7ffe26ed29bca435b55b9d7462de81d337ed6802; exact source tree 43a390fdfc0043ae2cfc84686a7ece40302e7aee matches CI synthetic merge 34d9a2ad02553b86d109c61ec5028be43173952a.
- Artifact ID 15243208353, run 46095765979; zip SHA256 677f8a864bbbc22d2064f910d3e031503654e8c8eff433b5e6fd8a68e6df54c8. CI 480 files / 6664 HTML references / zero failures. Exact archive checked on Windows and VPS.
- Active release /var/www/dchai/releases/20261130-34d9a2a-public; manifest /var/www/dchai/manifests/20261130-34d9a2a-public.json SHA256 4cad6cdca95b96fd408e11d4ba8e47b9776dcc68ce1feda40bb38410f4c21ba7. 184 sitemap URLs, robots sitemap reference confirmed in staging; served bytes verified.
- Previous release /var/www/dchai/releases/20261126-8cf0cf3-public remains available; manifest /var/www/dchai/manifests/20261126-8cf0cf3-public.json SHA256 5a4251ad599b23a59ab45386d20d57e53b9f9b96c6dfe8714944ab2d72495c10. Prior 478/478 Git bytes, local HTTP and HTTPS.
- Rollback, if needed: under operator-controlled DCH deployment lock, verify prior manifest digest and all 478 files, atomically restore current symlink to exact old path, verify all served bytes on both origins, document result. No deletion of either release. Manifest is not an independent backup.
- No DNS change, nginx restart, permission broadening or additional paid services performed by the activation procedure. Family Tour not targeted; independent post-release Family Tour health check still pending.

## Remaining gates
1. Inspect production robots and sitemap response headers/content, representative SEO metadata and indexability (noindex pages and preview isolation). Check separate Family Tour HTTPS smoke. Submit sitemap via owner-authenticated Google Search Console and Yandex Webmaster; indexing status not yet verified. Main GitHub Pages workflow is separate from Beget production.
2. Permanent least-privilege CI deployment operator, protected artifact provenance, independent backups and restore drill remain outstanding. Manual privileged release only; actual failure rollback in CI tested, not induced on production.
3. PostgreSQL: preflight installed packages, services, socket/listeners, apt simulation, resources and backups before local installation. Existing capacity 1.5 GiB RAM available, 7.1G disk available at prior check; no new DB service purchased. Protect Family Tour and keep port 5432 nonpublic. Auth prototype 7/7 SQLite and 7/7 PostgreSQL CI; not production.
4. Verify provider SMTP terms, legal documents and applicable regulator notification, real signup gating and all acceptance criteria. Public registration must remain closed pending review. Zero Extra Cost policy.

## Post-release HTTP header acceptance — 2026-11-30 01:34:56 UTC

Owner-provided SSH output confirms public sitemap HTTP 200, Content-Type text/xml, 73246 bytes, 184 loc entries; public home HTTP 200, 12307 bytes. Neither response shows X-Robots-Tag. Public responses include nosniff, DENY framing, no-referrer and disabled camera/microphone/geolocation. Local preview HTTP 200 with X-Robots-Tag: noindex, nofollow. Family Tour home HTTPS HTTP 200, 4773 bytes; this confirms home availability only, not booking/database/email workflows. The supplied excerpt does not contain robots.txt body (previous stage reference and served-byte checks already passed). No claim of search engine indexing, all-page meta robots correctness or external geographic accessibility. Next: owner submit sitemap in verified Search Console/Yandex Webmaster accounts; read-only PostgreSQL preflight on VPS, then assess package installation scope and isolation; no paid services or registration activation. No direct server action by assistant.
