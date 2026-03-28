# Issue backlog for ind-music

Before writing code, these issues should be opened via the `.github/ISSUE_TEMPLATE/music-task.md` form. Each issue should reference the relevant doc (requirements, architecture, plan) and assign the planner/manager/developer/tester roles where appropriate.

## Phase 0 — Planning & context
1. **Draft requirements & architecture docs**
   - Summary: Create `docs/requirements.md` and `docs/architecture.md` capturing stack requirements, docker needs, per-app JS/template ownership, and ingestion workflow.
   - Status: ✅ (already in repo). Use this issue to track future updates or clarifications.

2. **Approve workspace layout and tooling**
   - Summary: Ensure the `src/` Django project structure exists, Docker Compose is installed, and per-app JS/templates are tracked.
   - Acceptance: `src/` contains Django settings, and each app has dedicated template/JS directories (initial scaffolding may be empty but documented).

## Phase 1 — Foundations
3. **Bootstrap Django stack**
   - Summary: Initialize Django 5.2 project under `src/`, configure Docker Compose (Postgres 14 + Celery broker), and confirm migrations run inside containers.
   - Acceptance: Web + DB + worker services start, `python manage.py check` inside container passes.

4. **Define metadata models**
   - Summary: Implement models for Song, Artist, Movie, Language, Genre, Composer, Lyrics (optional), and a flexible MetadataField table. Include cover art/placeholder handling and status/confidence fields.
   - Acceptance: Models migrated, admin can create sample records.

5. **Phase 1 ingestion pipeline**
   - Summary: Build management command/Celery task to scan `music/`, parse tags, record missing keys, and persist placeholder rows with status `raw`.
   - Acceptance: Running the job populates DB, prints missing metadata summary, and is safe to rerun.

6. **Frontend dashboard shell**
   - Summary: Create Django template(s) with Tailwind + Alpine.js cards/tiles for songs/artists/albums, showing artwork (or placeholder) and key chips.
   - Acceptance: Template renders sample data; no runtime JS errors; uses per-app static assets.

7. **Testing pipeline (TDD start)**
   - Summary: Configure `pytest` + coverage (≥50%), write tests for models and ingestion command, and integrate coverage target into CI.
   - Acceptance: `pytest` passes in Docker, coverage report meets threshold.

8. **GitHub automation**
   - Summary: Add `.github/workflows/test.yml` running tests + coverage, ensure the issue template is used for new tasks.
   - Acceptance: Workflow triggers on pushes/PRs, issues get created using the template.

## Phase 2 — Intelligence & enrichment (future)
9. **AI ranking & correction system**
   - Summary: Design ranking/confidence scoring for metadata corrections, stub Celery tasks to import crawler data and write back to files.
   - Acceptance: Documented scoring approach; pipeline stub exists.

10. **Metadata enrichment crawler**
    - Summary: Build MusicBrainz/Wikipedia crawler + transcript search workflow to update DB and MP3 tags.
    - Acceptance: Automated job can fetch candidate metadata and store it with confidence scores.

11. **Player & transcription pipeline**
    - Summary: Add transcription support (MP3->WAV->text), searchable transcripts, and audio player integration in the dashboard.
    - Acceptance: Player displays wave/time info; transcripts searchable per song.

12. **Automation & roles**
    - Summary: Scripts or GitHub Actions that emulate planner/manager/developer/tester behaviors (status reports, test runs, issue updates).
    - Acceptance: At least one script/action exists per role and is referenced in docs.

## Phase 3 — TDD & UI polish (next)
13. **Ingestion ranking tests**
    - Summary: Extend pytest fixtures to cover confidence thresholds, metadata updates, and simulated crawler/AI corrections.
    - Acceptance: Tests fail until ranking stubs exist, then pass with coverage reported.

14. **Dashboard interaction upgrades**
    - Summary: Enhance the Tailwind/Alpine dashboard with a missing-metadata detail panel, confidence badges, and a lightweight audio preview/player component.
    - Acceptance: Template + Alpine logic render the new controls, and UI tests cover their presence.

15. **Automation & CI enforcement**
    - Summary: Add Makefile/GitHub Action steps that run `coverage run -m pytest` on every push/PR, enforcing the ≥50% threshold.
    - Acceptance: CI artifacts show coverage, and future PRs gate on the target.
