# Coding standards

Judgement calls for the reviewer. Mechanical rules live in tooling instead (`pyproject.toml`:
ruff, including the PySide6 ban in `src/qscan/`; mypy; pytest), run by `.githooks/pre-commit` and CI.

## Tests

- **Normalisation hides nothing the spec names.** When a test resizes, thresholds or crops output
  before comparing it, check that the step cannot mask a property the spec cares about. Example:
  resizing a Scan to the flat Page's size before comparing hides distorted proportions, so
  proportions need their own assertion.
- **Every test was seen red.** Each new public `Session` behaviour in the diff has a test that was
  observed failing before the code made it pass. The commit message says how (a red run, or a
  deliberate break of the code that made the test fail). Flag a behaviour whose test only ever ran green.

## Vocabulary

- **Identifiers use `GLOSSARY.md` terms** (Capture, Page, Scan, ...) and avoid its listed synonyms:
  class, function, variable and test names, and docstrings.
- **On-screen GUI text may use plain words** ("image", "photo") where a glossary term would mean
  nothing to a user.
