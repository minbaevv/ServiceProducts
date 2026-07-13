# Product Catalog Service — деплой (Docker + nginx)

Самостоятельный Django REST сервис (категории, товары, изображения) в Docker:
gunicorn + nginx.

## Запуск

```bash
docker compose up -d --build
```

- Приложение: http://localhost:8002/
- Swagger: http://localhost:8002/docs/
- ReDoc:   http://localhost:8002/redoc/
- Admin:   http://localhost:8002/admin/

## Команды

```bash
docker compose logs -f
docker compose exec web python manage.py createsuperuser
docker compose down          # остановить
docker compose down -v       # + удалить тома (БД/медиа)
```

## Что внутри

- `Dockerfile` — образ с Python 3.12 + gunicorn.
- `docker-compose.yml` — 2 контейнера: `web` (gunicorn) и `nginx` (порт 8002).
  Миграции и сборка статики запускаются в блоке `command:` сервиса `web`
  (`migrate` + `collectstatic` + `gunicorn`).
- `nginx/` — reverse proxy + раздача static/media.
- Данные (SQLite + загруженные файлы) хранятся в docker volumes.

⚠и́ Перед боевым деплоем поменяй `SECRET_KEY` в файле `.env`.
