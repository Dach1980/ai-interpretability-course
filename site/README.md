# AI Research DCH School — website

Статическая начальная версия сайта находится в каталоге `site/`.

## Локальный просмотр

Откройте `index.html` в браузере. Для корректной работы относительных ссылок можно запустить простой локальный HTTP-сервер из корня репозитория:

```bash
python -m http.server 8000 --directory site
```

Затем откройте `http://localhost:8000`.

## Публикация

Workflow `.github/workflows/pages.yml` публикует содержимое каталога `site/` в GitHub Pages при изменении сайта в ветке `main`. В настройках репозитория GitHub Pages должен быть выбран источник **GitHub Actions**.

## Структура

- `index.html` — главная страница.
- `tracks/understanding-ai.html` — Track A.
- `tracks/inside-ai.html` — Track B.
- `tracks/building-with-ai.html` — Track C.
- `assets/logo.svg` — точная копия DCH logo из `Dach1980/cherkashin_ai_site`.
- `styles/main.css` — общая дизайн-система и адаптивные стили.
- `scripts/main.js` — мобильная навигация.

Это статический MVP. Регистрация, личный кабинет, платежи и закрытый контент пока не реализованы.
