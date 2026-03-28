# Architecture overview for ind-music

## High-level components
1. **Django project (src/)**
   - Contains `src/settings.py`, `src/urls.py`, and `src/wsgi.py`/`asgi.py` for running the web server and Celery app.
   - Organize per-app directories (`src/apps/songs`, `src/apps/dashboard`, etc.) each with their own templates, static/JS assets, and Tailwind component files.
   - Backend exposes: models, serializers (if needed later), management commands, Celery tasks, and template views for the dashboard.

2. **Data ingestion & Celery pipeline**
   - Management commands (e.g., `python manage.py ingest_music`) + Celery tasks scan `music/`, read tags, and persist each record.
   - Each ingestion run records missing metadata fields, embedded artwork status, and writes a `metadata_status` flag (e.g., `raw`, `queued`, `confirmed`).
   - Future ranking tasks (Phase 2) aggregate AI/crawler signals, decide on corrections via scoring, and push updates back to both the DB and the MP3 tag stores.

3. **PostgreSQL + Celery broker**
   - Docker Compose defines `db` (Postgres 13) and `broker` (Redis or RabbitMQ) services with volumes.
   - Celery (`worker`) uses the broker and points to Django settings for task discovery.
   - Database migrations and test fixtures run via `docker-compose run web python manage.py migrate` or similar.

4. **Frontend dashboard**
   - HTML templates use Tailwind CSS for layout, with Alpine.js for interactivity (cards, hover states, filter toggles).
   - Cards display song artwork, artist/composer info, metadata chips (language, genre, era), and a quick-play control.
   - Each Django app holds its own template + JS file to keep scope limited and caching predictable.

5. **Infrastructure & automation**
   - `docker-compose.yml` controls the stack, while `Makefile` or scripts (e.g., `scripts/docker.sh`) wrap common commands.
   - `.github/workflows/test.yml` runs `pytest` and coverage; future workflows can handle CD, linting, or issue creation.
   - `.github/ISSUE_TEMPLATE/music-task.md` standardizes issue creation.

## Simple architecture diagram
```
           +-----------------------+
           |   Docker Compose      |
           |  +---------------+    |
           |  |   web (Django)|    |
           |  |   src/ apps   |    |
           |  +---------------+    |
           |  |   worker (Cel.)|   |
           |  +---------------+    |
           |  |   db (Postgres)|   |
           |  +---------------+    |
           |  |   broker (Redis)|  |
           +-----------------------+
                    |      |      |
          +---------+      |      +--------+
          |                |               |
    +------------+   +----------+   +---------------+
    | music/     |   | Celery   |   | Dashboard UI  |
    | (MP3 files)|   | tasks    |   | (Tailwind +   |
    | + LRCs     |   | ranking  |   |  Alpine)      |
    +------------+   +----------+   +---------------+
          |                |               |
          +----- Ingest & ------------> Render Cards
                Tag read                    + Stats
```

## Data model notes
- Central `Song` model connects to `Artist`, `Movie`, `Composer`, and `Language`.
- `MetadataField` stores `key`, `value`, `source`, `confidence`, and `song` relations for flexible fields we discover later.
- `AlbumArt` (or inline field) references embedded cover art + fallback placeholder.
- `CorrectionJob`/`RankingScore` tables (later) record automated update attempts and instructor approvals.

## Project context management & token strategy
- Keep each app's context localized by storing docs/notes beside its code (e.g., `src/apps/songs/README.md`).
- Reference the shared documentation (`docs/project-plan.md`, `docs/requirements.md`, `docs/architecture.md`) in conversations instead of repeating long descriptions. This keeps the chat token usage low while maintaining a common knowledge base.
- When summarizing work, cite doc sections and refer to `docs/issue-backlog.md` (created next) so future turns can jump directly to the item without re-narrating the entire scope.
