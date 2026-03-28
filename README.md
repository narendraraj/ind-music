# ind-music

Indian movie music catalog and metadata manager built with Django 5.2 LTS, Celery, and Tailwind/Alpine.js. Designed to ingest MP3/LRC assets from `music/`, normalize metadata, and present a Spotify-inspired dashboard.

## Getting started
1. Copy `.env.example` to `.env` and adjust secrets.
2. Run `docker compose up --build` to start Postgres 14, Redis, Django, and Celery.
3. Use `make migrate` (or `docker compose run web python manage.py migrate`) to prepare the database.
4. Add MP3/LRC files to `music/` (ignored by git for local use) and run `python manage.py ingest_music` once the app is bootstrapped.

## Structure
- `src/`: Django project package with settings, URLs, Celery app, and apps such as `songs`.
- `music/`: local sample assets (not committed).
- `docs/`: project plan, requirements, architecture, and issue backlog.
- `.github/ISSUE_TEMPLATE/music-task.md`: issue template for structured entries.
