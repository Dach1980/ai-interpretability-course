# PROJECT CURRENT STATE — DCH School

Snapshot 28.11.2026, following owner instruction to maintain durable reports. Always verify live GitHub and exact heads before acting.

## Start here
- [Permanent working-memory protocol](PROJECT_WORKING_MEMORY.md)
- [Latest audit — publication and PostgreSQL](audits/2026-11-28-public-launch-postgres.md)
- [Zero Extra Cost architecture](ZERO_EXTRA_COST_ARCHITECTURE_2026-11-28.md)
- [Beget support reply](BEGET_SUPPORT_RESPONSE_2026-11-28.md)
- [Public launch phase 2](PUBLIC_LAUNCH_PHASE_2_2026-11-28.md)
- [Public launch roadmap](PUBLIC_LAUNCH_SEO_2026-11-28.md)
- [Personal data audit](PERSONAL_DATA_AUDIT_2026-11-27.md)
- [VPS handoff](BEGET_VPS_HANDOFF_2026-11-26.md)
- [Historical project handoff](PROJECT_HANDOVER_2026-11-25.md)

## Repositories
- Public: https://github.com/Dach1980/ai-research-dch-school — public site dchai.ru; main 94d75608b44eb5df4a8168614342f64c76a7d132 at inspection; PR14 merged; PR16 candidate 0054e6b3dbc7c9bfb17b27b51faca04e75e659b6; PR15 draft pending feedback/legal gate.
- Private: https://github.com/Dach1980/ai-interpretability-course — documentation, auth MVP PR1 candidate 2c716e1ed5e813b430f40eabfdd7bb0055c875c2. Signup closed. No paid services or actual data migration.
- Canonical program 4 tracks/167 planned lessons; latest verified catalog snapshot 54 open published lesson triplets (Track A); actual public availability separate. SEO candidate 184 URLs including 10 track pages, 9 news, 3 homepages.

## Next action
Read latest audit, check exact-head CI (public PR16 and private PR1), obtain read-only VPS outputs from operator (command in audit); identify live origin before publication. Do not assume hosting migration. No production changes or DNS changes. New work sessions must update this file and append audit evidence. Keep originals of Beget PDFs outside the repo as appropriate; do not discard files that are only in chat.

## Latest verified test checkpoint
Private auth PR1: exact head 2c716e1, run 46095805076 SUCCESS, SQLite 7/7 and PostgreSQL 16 7/7. Production remains disabled. Public PR16: Beget/SVG green, full CI pending at last inspection. Recheck before merging. See dated audit addendum.

## Checkpoint 2026-11-30 (supersedes prior pending CI and origin assumptions)
See [live origin audit](audits/2026-11-30-vps-live-origin-seo.md). Workstation SSH restored; observed dchai.ru DNS points to Beget and HTTPS / responds 200, robots/sitemap 404. No psql or TCP 5432 found. Public PR16 exact head 0054e6b: 4/4 CI green. Remaining next action: retrieve missing read-only resource/service/active release evidence and prepare Beget rollback/release; no production writes yet.

## VPS capacity checkpoint 2026-11-30
[Resource and active release audit](audits/2026-11-30-vps-capacity.md): RAM available 1.5 GiB of 1.9 GiB, disk available 7.1G, swap used 108 MiB of 2 GiB; active release 20261126-8cf0cf3-public. Preliminary local PostgreSQL feasibility positive, no load test or installation. Next verify active release/vhost/rollback baseline and stage SEO release; no DNS change or new paid services.

## SEO release checkpoint 2026-11-30
PR16 merged to public main 7ffe26ed29bca435b55b9d7462de81d337ed6802. Its Git tree exactly matches verified CI build commit 34d9a2ad02553b86d109c61ec5028be43173952a. Candidate staged on VPS /root/dchai-seo-stage-15243208353, 480/480, 184 sitemap URLs, manifest SHA256 4cad6cdca95b96fd408e11d4ba8e47b9776dcc68ce1feda40bb38410f4c21ba7. Current still 20261126-8cf0cf3-public, 478/478 Git and HTTP/HTTPS; baseline manifest digest 5a4251ad599b23a59ab45386d20d57e53b9f9b96c6dfe8714944ab2d72495c10. Next prepare candidate in releases without switching, then controlled rollback-capable activation. See capacity audit addenda. No PostgreSQL install, signup or paid services.

## Latest checkpoint — SEO live 2026-11-30
**SEO_DEPLOYMENT=PASS**, operator-confirmed active release `/var/www/dchai/releases/20261130-34d9a2a-public`, 480/480 local HTTP and public HTTPS. PR16 merged, main 7ffe26e, exact tree verified. Baseline retained. [Production release report](SEO_PRODUCTION_RELEASE_2026-11-30.md) supersedes previous staging status. Next verify public indexing headers and Family Tour smoke, then submit sitemap through owner accounts and run read-only PostgreSQL preflight. Registration stays closed. No added cost. Permanent CI deploy and offsite backup still pending.

## Final SEO HTTP checkpoint — 2026-11-30
Owner confirms sitemap HTTP 200 XML 184 URLs, public home HTTP 200 without X-Robots-Tag, local preview noindex/nofollow, Family Tour home HTTPS 200. See production release report addendum. SEO deployment accepted at transport/header level; indexing and console submission unverified. Next local PostgreSQL read-only package/service/capacity preflight; no install or real signup until reviewed. Zero Extra Cost.

## Учебный журнал «ИИ-агенты» — 30.11.2026

В приватной ветке `education/netology-ai-agents` от `41e370a33ad80dbc9c6f0e5d70254c9f27136d49` создан [учебный журнал Нетологии](../study/netology-ai-agents/README.md). В коммите `53583bd47158a8b8ce09a05280005876b91b697d` зафиксированы восемь модулей по трём скриншотам программы. Последний модуль отведён под итоговое задание. Идеи для авторского трека DCH School ведутся в журнале.

Публичный `main` сверён на `7ffe26ed29bca435b55b9d7462de81d337ed6802`, прежний публичный учебный шаблон — на `12fb9b34e537acb3ff34ef22cacabeef1285e42f`. Работа ограничена приватной веткой. Следующий учебный шаг — добавить первый конспект в соответствующий модуль. Проверка касается файлов и ссылок журнала. CI и развёртывание к этому этапу не относятся.

### Модуль 3 — 30.11.2026

В [оглавлении модуля 3](../study/netology-ai-agents/modules/03-agent-task-design/README.md) зафиксированы три блока и девять пунктов по скриншоту программы Нетологии. Даты открытия отмечены для трёх позиций, где они указаны в программе. В коммите `fc9d8eed2f93c2a9a27a93d1c13ba24f4f7ae39c` добавлена схема имён конспектов и записи по итоговому тесту. Следующий шаг — заполнить конспекты по материалам занятий.

### Занятие 3.1.2 — 30.11.2026

В [конспекте](../study/netology-ai-agents/modules/03-agent-task-design/lessons/02-solving-tasks-with-neural-networks.md) разобраны пять вложений Нетологии. Зафиксированы расхождение в схеме ответа сложного промпта и ограничения интерпретации Chain-of-Thought. Разбор сохранён в коммите `124087276545477fe0b56486f12a14191a5bb3db`. В [журнале идей](../study/netology-ai-agents/site-track/README.md) добавлена концепция лабораторной с синтетическим CSV и эталонными расчётами. Эксперимент предстоит провести. Следующий учебный шаг — получить условие и данные самостоятельной работы «Анализ данных с помощью ИИ».

### Разборы материалов Нетологии — 30.11.2026

Оценки материалов и перспективы переработки для DCH School ведутся в [отдельной папке](../study/netology-ai-agents/netology-material-review/README.md). Туда перенесены [разбор пяти материалов занятия 3.1.2 и концепция лабораторной](../study/netology-ai-agents/netology-material-review/03-01-02-solving-tasks-with-neural-networks.md). В конспекте занятия сохранены учебные выводы и ссылка на разбор. Следующая контрольная точка — получение условия и исходных данных самостоятельной работы.

### Самостоятельная работа по занятию 3.1.2 — 30.11.2026

[Анализ данных с помощью ИИ](../study/netology-ai-agents/modules/03-agent-task-design/practice/02-product-review-analysis/README.md) выполнен на предоставленном CSV из 500 отзывов. Сохранены промпт, три уточнения по результатам работы с данными, выводы и воспроизводимый скрипт. Частоты проверены отдельным расчётом в SQLite. Анализ выполнен в текущем диалоге с ChatGPT. Точки подтверждения проверены как сценарий. Отдельный интерактивный прогон и отправка в Нетологию не выполнялись. [Обновлён раздел о переработке для школы](../study/netology-ai-agents/netology-material-review/03-01-02-solving-tasks-with-neural-networks.md).

### Разбор занятий 3.1.3 и 3.1.4 — 06.12.2026

Сохранены 11 исходных DOCX, конспекты, [опись с SHA-256](../study/netology-ai-agents/modules/03-agent-task-design/lessons/sources/README.md), практикум с эталоном, квиз и два внутренних разбора: [стратегический промптинг](../study/netology-ai-agents/netology-material-review/03-01-03-strategic-prompting.md) и [ассистенты и агенты](../study/netology-ai-agents/netology-material-review/03-01-04-assistants-and-agents.md). По скриншоту оба занятия завершены, практикум принят. Индивидуальная работа и балл квиза отсутствуют в архиве. Вступление 3.1.4 отдельно отсутствует. Для школы зафиксированы концепции сквозной инженерной лабораторной, FAQ с источниками, сравнения четырёх архитектур и ограничений инструментов. Практические испытания предстоят. Публичный main на момент чтения `5709ea7d20fb12b00babd20df65cee7882326d3c`, приватный main `2bd691cd5152c41df50a6e187c3696807493546a`, учебная ветка до изменений `5fc885f02dba5e47362dd8ac3c1db6d52b8da66a`. Production и CI не относятся к учебному этапу, затрат нет. Следующий шаг курса — 3.2.1 либо очередные материалы пользователя.

### Занятия 3.2.1 и 3.2.2 — 06.12.2026

[Опись](../study/netology-ai-agents/modules/03-agent-task-design/lessons/sources/README-03-02.md): 11 файлов, 10 уникальных. Девять сохранены без изменения, 23 слайда большой презентации n8n в компактной визуальной копии; оригинал сохранён в исходном RAR, ссылка и SHA-256 в описи. Оба занятия завершены, самостоятельная работа принята по скриншоту. Анализ и перспективы [3.2.1](../study/netology-ai-agents/netology-material-review/03-02-01-designing-an-agent.md), [3.2.2](../study/netology-ai-agents/netology-material-review/03-02-02-agent-environment.md). Выявлено расхождение инструкции и ожидаемых категорий в Albato. Практические проверки сервисов и production не выполнялись. Следующее занятие программы 3.2.3.


## 2026-12-19 · Учебная ветка Нетологии

[Модуль 4](../study/netology-ai-agents/modules/04-agent-architecture/README.md) — материалы четырёх занятий, решение 02.03 для размещения в облаке и проект 04.03. Следующий шаг — запуск трёх примеров в n8n с LLM и Google Sheets. [Оценка и план лабораторной](../study/netology-ai-agents/netology-material-review/04-agent-architecture.md). Сайт не менялся.

## 2026-12-19 · Авторская программа ИИ-агентов

[План 0.1](../study/netology-ai-agents/site-track/curriculum.md) · [Аудит](audits/2026-12-19-agent-curriculum.md). 02.03 отправлена на проверку, оценка ожидается. 04.03 требует запуска. Для школы первым предложен пилот 04.04 на синтетическом комплекте. Уроки пока в плане.

## 19.12.2026 · Практика 04.03

[Комплект](../study/netology-ai-agents/modules/04-agent-architecture/practice/04.03/README.md) и [результаты стенда](audits/2026-12-19-n8n-0403.md). Следующий шаг — проверить Docker Desktop у Дмитрия. Реальные интеграции ожидают настройки.

## 19.12.2026 · Завершение 04.03

[Сквозной запуск](audits/2026-12-19-0403-live.md) подтверждён, отчёт готов к сдаче. 19.12.2026 Дмитрий подтвердил отправку 04.03 на проверку. Ожидается оценка.

## 19.12.2026 · Практикум по автоматизации

[План десяти уроков](../study/netology-ai-agents/site-track/n8n-lm-studio.md) · [Аудит](audits/2026-12-19-n8n-practicum.md). Следующий эксперимент — повторная доставка обращения.

## 20.12.2026 · Модуль 4 завершён

Обе практики зачтены. [Отзывы](../study/netology-ai-agents/modules/04-agent-architecture/feedback.md) · [Шаблоны](../study/netology-ai-agents/site-track/templates/feedback/README.md) · [Аудит](audits/2026-12-20-feedback.md). Следующий эксперимент — ветка Invalid.

## 20.12.2026 · ИИ-агенты

[AGENTS-01](../study/netology-ai-agents/site-track/skydive-ai-agents-01.md) подготовлено для передачи. Реализация и публикация не выполнялись. [Аудит](audits/2026-12-20-skydive-ai-agents.md).

[20.12.2026 · Карта AGIN-10, наличие материалов и предложения DCH](../study/netology-ai-agents/netology-material-review/course-map.md)

[20.12.2026 · Макет курса и UI-01](audits/2026-12-20-agents-preview.md). Следующий материал — 01.01. Презентации достаточны, видео не блокирует разработку.
