# ind-music project plan

## Summary
- **Goal:** Build a Django 5.2 LTS-powered catalog for Indian movie MP3s with clean metadata, Celery-backed ingestion, and a Tailwind/Alpine.js dashboard inspired by Spotify’s cards/tiles.

## Workspace layout
- The Django project lives in a directory named `src/` at the repository root (no extra nested `src` folders). Django apps live under `src/apps/` (or similar) and each app owns its templates, static/JS assets, and Tailwind components to keep concerns isolated.
- JavaScript (Alpine.js or small JS modules) and template files belong to the app they serve—shop the app’s `templates/<app>/` and `static/<app>/` directories. This keeps thanks limited to relevant contexts and aids future per-app bundling.
- Docker, Docker Compose, and the PostgreSQL/Celery services are defined at repo root so the entire stack can boot from `docker-compose up` (install Docker & Compose if not already on your machine).
- **Phase 1 (current focus):** Document the domain, map the metadata keys, and design a Django data model plus ingestion scaffolding that can read the files under `/home/clawdbot/nas/dev/ind-music/music`. No code runs until the plan and issue backlog are agreed.
- **Future phases:** Metadata enrichment (MusicBrainz/Wikipedia crawler), AI-assisted ranking/correction workflows, audio->wav+transcription pipeline, searching by transcripts, tagging the MP3 files themselves, player UI, and automation of roles (planner/manager/developer/tester) in CI/automation scripts. These phases will include staged updates where initial metadata captures inform bulk updates, followed by human-in-the-loop verification and automated crawling.

## Resources & Assumptions
- **Repository:** `git@github.com:narendraraj/ind-music.git` (cloned via HTTPS as the workspace will eventually mirror this). Working directory: `/home/clawdbot/nas/dev/ind-music`.
- **Sample data:** `~/nas/dev/ind-music/music/` contains MP3 + LRC files for Indian movie songs (moved in-repo so the ingestion command can scan relative paths); tags are inaccurate and need normalization.
- **Stack:** Django 5.2 LTS, PostgreSQL 14 (dockerized), Celery for background bulk ingestion, Tailwind CSS + Alpine.js for the dashboard, Pytest + Coverage (≥50%) for TDD.
- **Automation:** GitHub issues + issue templates (under `.github/ISSUE_TEMPLATE`), Docker Compose for services, and `.github/workflows` for CI.

## Architecture overview

### Backend (Django)
- Create a Django project (5.2) with a dedicated app (e.g., `songs`).
- Configure settings to talk to PostgreSQL 14 (via Docker Compose service) and Celery (RabbitMQ/Redis placeholder).
- Expose management commands/Celery tasks to scan directories, parse MP3 metadata, and persist Song/Artist/Album records.
- Build admin/editor views to inspect raw vs. cleaned metadata so future enrichment (MusicBrainz/Wikipedia) can run safely.

### Data model (metadata-first)
- Core entities: `Song`, `Artist`, `Movie`, `Album`, `Composer`, `Lyricist`, `Language`, `Genre`, `Tag`.
- Store the raw file path, detected tags, a `metadata_status` enum (raw/parsed/confirmed), and pointers to future enrichment sources (wiki_url, musicbrainz_id).
- Keep spaces for Indian-specific descriptors: regional language (Tamil, Telugu, Malayalam, Kannada, Hindi, etc.), film composer, singer(s), recording year (often same as movie release), and additional attributes (dance type, playback actor, era, mood).
- Provide a `MetadataField`/`SongMetadata` table to store key/value pairs for new/unknown fields until the canonical model is expanded.
- Track normalized `genre` vs. `subgenre` (e.g., playback singer vs. composer) for filtering in the UI.

### Ingestion pipeline
- Phase 1: local ingestion job (management command + Celery task stub) that walks `/home/clawdbot/nas/dev/ind-music/music`, collects file names + basic tags, notes which keys are absent, and persists placeholder rows keyed by file path.
- Phase 2: AI-assisted ranking/correction workflow that reprocesses files, updates the database with confirmed metadata, and writes sanitized tags back to the MP3 files. This includes crawler data (MusicBrainz/Wikipedia), transcript search results, and human-in-the-loop verification when confidence is low. The ingestion job should be idempotent so multiple passes are safe.
- Use Celery (`app.tasks.ingest_mp3s`) to allow future bulk jobs for larger data sets, even though Phase 1 will just scan the test directory.

### Frontend & Experience
- Base Django template(s) augmented with Alpine.js + Tailwind CSS.
- Dashboard with card/tile layout similar to Spotify (artist/album cards with cover art, playing cues, and metadata tiles). Cover art should default to artwork embedded in the MP3; if missing, fall back to a placeholder so the UI never looks empty.
- Each card shows title, artist, movie, genre, and a clipped description; a details section lists composers/singers/mood with clickable chips.
- Provide a “Library” grid, a “Now Exploring” spotlight card, and a metadata inspector panel for individual songs.
- Later: integrate a lightweight audio player component (HTML5 + JS) and filtering/search tied to Django views.

### Testing & TDD
- Use `pytest` + `pytest-django` for backend tests with a coverage target of **≥50%**.
- Start with model/ingestion tests (ensuring files produce expected placeholders) and expand to view/template + Celery tests.
- Frontend tests can be manual/visual for now; unit tests for Alpine components when feasible.
- Automate coverage reporting (e.g., `coverage run -m pytest && coverage report --fail-under=50`).

### Infrastructure & Tooling (Docker + CI)
- `docker-compose.yml` defines services: `web` (Django), `db` (Postgres 14), `worker` (Celery), and optionally `redis`/`rabbitmq` for Celery broker.
- Use Docker volumes for Postgres data (aligns with requirement to use docker volume). Provide a `Makefile` or script for starting/stopping services.
- `.github/workflows/test.yml` runs `pytest` + coverage on pushes/PRs; later add code formatting/linting.
- `.github/ISSUE_TEMPLATE/music-task.md` to standardize new issues (summary, acceptance criteria, testing steps, automation role assignments).

### Automation roles
- Create scripts to act as roles (planner, developer, tester) by generating TODO lists, running tests, or posting statuses (e.g., `scripts/plan.sh`, `scripts/test.sh`).
- Use GitHub issues/automations to assign each role an owner and track progress.

## Current status
- Django 5.2 + PostgreSQL 14 + Celery stack bootstrapped in Docker; `docker compose up --build` builds the images, `migrate`/`ingest_music` populate the Postgres schema, and the ingestion command now sanitizes MP3 tags without crashing.
- Dashboard view renders live `Song` data with language stats, stat tiles, and Alpine-powered missing-tag toggles; the template gracefully handles absent data and is wired to the placeholder `music/` folder.
- Pytest suite covers models, ingestion command, and the dashboard view; `docker compose run web coverage run -m pytest` now runs inside the container and produces coverage output (no more “no tests ran”).
- New UI + TDD effort is focused on ingestion/ranking tests, UI interactions (missing-tag panel + audio preview), and automation around coverage/CI.

## Issue backlog (draft)
1. **Document metadata strategy** (`issue/metadata-keylist`)
   - Record MP3 tag patterns, identify Indian-specific metadata keys (language, composer, lyricist, era, mood, film vs devotional), and decide how to interpret or normalize them.
   - Output: a Markdown file with key/value maps and a `MetadataField` schema proposal, plus notes on how Phase 1 vs Phase 2 data flows will work.
   - Acceptance: file exists, reviewed, and referenced in later implementation.

2. **Bootstrap Django + PostgreSQL/Celery stack** (`issue/bootstrap-stack`)
   - Init Django 5.5 project, configure Docker Compose with Postgres 13 + Celery backend, ensure migrations run.
   - Acceptance: `docker-compose up --build` spins up services, backend responds on local port, DB accessible.

3. **Create metadata models** (`issue/model-song-metadata`)
   - Implement Django models for Song, Artist, Movie, Composer, Language, Genre, plus flexible key/value table.
   - Acceptance: models cover metadata needs, migrations created, admin displays records.

4. **Phase 1 ingestion: capture existing tags** (`issue/ingest-mp3-files`)
   - Management command/Celery task reads `/home/clawdbot/nas/dev/ind-music/music`, records each file in DB with raw filename, embedded tags, and missing keys.
   - Acceptance: running the command populates placeholder rows, logs missing metadata keys, is safe to rerun, and prepares the data for ranking.

5. **Phase 2 ingestion: ranking & corrections** (`issue/ingest-ranking`)
   - Design scoring/ranking logic for automated data corrections (AI/heuristic), integrate crawler outputs, and plan how to sanitize MP3 tags after confirmation.
   - Acceptance: documentation or stub pipeline exists describing the ranking system, confidence thresholds, and update hooks for writing back to MP3 files. Actual implementation follows in later sprints.

6. **Setup dashboard shell** (`issue/dashboard-shell`)
   - Create Django template with Tailwind/Alpine layout for cards/tiles, sample data placeholders, and links for metadata details.
   - Acceptance: template renders without JS errors, matches requested layout inspiration, uses embedded art/placeholders.

7. **Establish TDD pipeline** (`issue/tdd-pipeline`)
   - Configure `pytest`, coverage requirement (≥50%), and write initial tests covering model + ingestion logic.
   - Acceptance: `pytest` passes locally, coverage report meets threshold.

8. **Add GitHub automation & issue template** (`issue/github-automation`)
   - Create `.github/workflows/test.yml` and `.github/ISSUE_TEMPLATE/music-task.md` per earlier constraints.
   - Acceptance: Workflow triggers on PR/push, template is available when creating issues.

## Clarifications needed
- Confirm additional metadata fields (language variants, composer/lyricist combos, playback actor, era, mood) beyond title/artist/movie.
- Do you want to track cover art files separately, or derive them from MP3 metadata/sidecar files? (Current plan uses embedded art with placeholders.)
- Are there specific languages/regional genres we must prioritize (Tamil, Telugu, Malayalam, Kannada, Kannada) vs. general inclusivity?
- Should the ingestion job store LRC (lyrics) or only MP3 metadata for now?
- How should we represent future crawler data (MusicBrainz/Wikipedia) — is there a preferred schema for linking external IDs?
- Any naming conventions for automation roles (planner/manager/developer/tester) you want reflected in scripts or issue tags?
- Do you want an explicit “phase 1: read tags and populate placeholders, phase 2: apply ranked corrections + tag updates” description documented elsewhere?

Once you confirm the plan/issues/clarifications, I can (1) populate the issue templates and GitHub issues accordingly, (2) start wiring up the Django project structure, and (3) proceed with the first implementation task only after your approval. Let me know if anything should change before we move forward.