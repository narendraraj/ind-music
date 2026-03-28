---
name: Music project task
about: Track progress on a feature or chore for the ind-music project
labels: backlog
assignees: ''
---

## Summary
<!-- What is the goal of this issue? Keep it short. -->

## Background
<!-- Why is this needed? Reference the plan, metadata work, or link to docs/project-plan.md if helpful. -->

## Scope
- [ ] Define the data/UX needed
- [ ] Implement the backend + frontend updates as required
- [ ] Add or update tests (pytest + coverage)
- [ ] Document any config/docker updates

## Acceptance Criteria
- [ ] Clear definition of done (models, APIs, UI behavior, etc.)
- [ ] Reproducible verification steps
- [ ] Tests added/updated and passing with `coverage run -m pytest --fail-under=50`

## Testing
- [ ] `pytest`
- [ ] `coverage run -m pytest`
- [ ] `docker compose up` (if infrastructure changes are included)

## Role assignments (optional)
- Planner/Manager: @naren (updates the plan + issues)
- Developer: @dubay (codes the solution)
- Tester: @dubay (runs automated tests)

## Notes
<!-- Add any clarifications, links, or external tasks (e.g., MusicBrainz crawler, audio conversions, etc.) -->
