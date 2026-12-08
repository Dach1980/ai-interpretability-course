# Privacy & Compliance 1.0 — контрольная точка 2026-12-08

Статус: кандидат, production не изменён. Уведомление РКН №100533052 отправлено по сообщению оператора, реестр не проверен. Не приостанавливать работающие формы по решению оператора.

## Проверки VPS (вывод оператора)
Node 24.20.0, синтаксис обоих серверов PASS; SQLite quick_check ok, consent_version, consent_at, closed_at существуют; свободно 6.3 GB. Все четыре URL HTTP 200. Кандидат /var/backups/dchai/pre-consent-20261127T062917Z/server-candidate.mjs SHA256 07cf5f037260e2871fa75031e90393ace34f524ae58fc367b3a88e31da94a042. Diff содержит только обязательную проверку true и версии, присвоение серверной версии и INSERT consent_version/consent_at. Служба dchai-feedback.service, EnvironmentFile /etc/dchai/feedback.env; текущий API /opt/dchai/feedback/server.mjs. Не раскрывать содержимое env.

## Версии
Frontend PR24 head 993ed94a13af20c603c8ff64995f6bae0f5035b1 (повторный CI необходим), Django PR18 исходный head c25e3d2a850e23d00d382ae414796b826e10d78f (CI59 PASS до этого документа). Версия consent 2026-12-v1 в обеих формах. Точные публичные тексты:
- privacy.html: Git blob 68808a5ad682cf942094ef45af486bf7aba0b119
- student-consent.html: Git blob 187cacf98ef8cce56824f97897123729437b8da2
- feedback-consent.html: Git blob 4ce485a69eb19f1cbfcb43bb04f0f2e42eae9320
- user-agreement.html: Git blob 5e832394185ec6eb9589a6aaef1c908c85aac622

## Gate
Утвердить фактические условия Beget, Unisender Go и Mail.ru (поручения, локализация, копии, сроки, трансграничная передача), редакции документов и сроки хранения; утверждение не подменять отправкой уведомления. Сверить версию с действующими текстами. Не проставлять согласия старым пользователям задним числом. Не включать автоматическое удаление без проверки жизненного цикла почты и копий.

## Cutover
После green CI и утверждения: merge обоих PR, получить архивы exact main SHA, проверить SHA256 и состав; резервные копии PostgreSQL, SQLite backup API, исходников и настроек root-only; additive миграция Django; staged frontend + Django + feedback candidate с FEEDBACK_CONSENT_VERSION=2026-12-v1. Переключить согласованно, проверить HTTP, reject missing/false/stale consent без записи, принять synthetic valid consent с записью версии и UTC и доставкой, проверить вход/регистрацию и FamilyTour. Откат к предыдущим исходникам и конфигурации при сбое; не восстанавливать БД поверх новых записей автоматически. Проверить retained records и не трогать FamilyTour.
