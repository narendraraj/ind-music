# Requirements for ind-music

## Objective
Capture clean, rich metadata for Indian movie MP3s, expose it via a Django 5.5 LTS web app, and present a dashboard-driven experience with Tailwind + Alpine.js. Automate ingestion, corrections, and playback preparation while keeping the workflow reproducible via Docker + Celery.

## Functional requirements
1. **Metadata ingestion (Phase 1):** Read every MP3 and LRC in `music/`, capture embedded tags, normalize keys, and store placeholders for missing values. Track file paths, confidence levels, and cover art availability (use embedded art if present, placeholders otherwise).
2. **Metadata correction (Phase 2):** Rank candidate metadata updates using AI/crawler signals, human review, and a score-based fallback before writing sanitized tags back to the MP3 files and DB.
3. **Data model:** Support songs, artists, movies, composers, languages, genres, and flexible key/value metadata (composer style, playback actor, mood, era). Record relationships (song → movie/artist/composer) and tracking fields (status, last_updated, external IDs for MusicBrainz/Wikipedia).
4. **Dashboard:** Provide Spotify-like cards/tiles showing artwork, album info, artists, and song metadata details. Dashboards live in Django templates with Alpine.js interactivity and Tailwind styling.
5. **Player preview (later):** HTML5 audio playback for each song, with controls surfaced in the dashboard.
6. **Testing:** Use `pytest` + `coverage`, enforcing a minimum 50% coverage target. Tests should cover models, ingestion logic, Celery tasks, and templates where possible.
7. **CI/automation:** Docker Compose orchestrates `web`, `db` (Postgres 13), `worker` (Celery), and any broker (Redis/RabbitMQ). `.github/workflows/test.yml` runs tests and coverage.
8. **Issue tracking:** Use `.github/ISSUE_TEMPLATE/music-task.md` to create structured issues for every work item (planner/developer/tester roles defined there).

## Non-functional requirements
- **Dockerized stack:** Requires Docker and Docker Compose (v2+) installed locally. Services must spin up via `docker-compose up --build` and expose expected ports.
- **Per-app context:** Each Django app has its own `templates/<app>/`, `static/<app>/` (JS/Tailwind), and any JS modules should live within the app directory to reduce cross-app token/reference noise.
- **Data locality:** Music files live at `music/` inside the repo to let ingestion commands use relative paths without extra config.
- **Reusability:** Celery + management commands should be idempotent to support repeated runs and future bulk processing.
- **Observability:** Logs should report missing fields, ingestion results, and ranking confidence so humans can audit automated updates.

## Constraints & dependencies
- PostgreSQL 13 in Docker with a persistent volume (aligns with the "PostgreSQL 3" requirement).
- Celery worker + broker (Redis or RabbitMQ) in Docker; tasks will be stubbed for Phase 1 and expanded later.
- Tailwind CSS + Alpine.js for the frontend; minimal JS bundling required (no heavy frameworks) to keep tokens/complexity low.
- Optional future dependencies: musicbrainzngs, Wikipedia crawler libraries, speech-to-text/transcription service (Phases 2+).

## Monitoring & context strategy
- Keep documentation (`docs/project-plan.md`, `docs/requirements.md`, `docs/architecture.md`) evergreen so we can reference them instead of rehashing context in each turn.
- Use `docs/issue-backlog.md` (see next) to record approved work and link to GitHub issues; refer back to it whenever you're unsure what state the project is in.
- When referencing context in conversation, point to the specific doc section to reduce token usage and avoid repeating long descriptions.
