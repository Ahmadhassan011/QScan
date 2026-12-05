## Agent skills

### Issue tracker

Issues live as local markdown files under `.scratch/<feature>/`. See `docs/agents/issue-tracker.md`.

### Triage labels

Uses the five default triage labels, recorded as a `Status:` line in each issue file. See `docs/agents/triage-labels.md`.

### Domain docs

Single-context: one `GLOSSARY.md` and `docs/adr/` at the repo root. See `docs/agents/domain.md`.

## Working on QScan

- **Checks**: `uv run ruff check && uv run mypy && uv run pytest -q`, the same set the pre-commit hook and CI run.
- **Seeing the GUI**: `QT_QPA_PLATFORM=offscreen uv run python scripts/gui_smoke.py` opens a synthetic Capture, exports it, and saves window screenshots.
- **Review**: judgement-call rules for the reviewer live in `CODING_STANDARDS.md`.
