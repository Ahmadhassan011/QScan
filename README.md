# QScan

Quality in every page.

A desktop document scanner. It turns a photograph of a document (a **Capture**) into a clean,
perspective-corrected **Scan** and a PDF of the **Document**. Vocabulary follows
[`GLOSSARY.md`](GLOSSARY.md).

## Setup

QScan uses [uv](https://docs.astral.sh/uv/) and Python 3.12.

```bash
uv sync            # creates .venv with Python 3.12 and installs all dependencies
```

uv downloads Python 3.12 itself if it isn't installed.

## Run

```bash
uv run qscan
```

1. Click **Open image…** and choose a JPG or PNG photograph of a document.
2. QScan detects the Page and draws its four corners on the Capture (green; orange means
   **Needs Review**, when no Page was found and the whole image is used).
3. Click **Export…** and choose an output folder. QScan writes a Grayscale PNG Scan, corrected
   for perspective, and `document.pdf`, whose page is the Scan's natural size at 300 DPI.

Your original photograph is only read, never modified. Export refuses an output folder that
holds the photograph, so a Scan can never overwrite it.

## Tests and checks

```bash
uv run pytest                                      # tests only
uv run ruff check && uv run mypy && uv run pytest  # everything CI runs
git config core.hooksPath .githooks                # once per clone: run the checks before each commit
```

To see the window without a display: `QT_QPA_PLATFORM=offscreen uv run python scripts/gui_smoke.py`.

The tests drive the processing package's session interface (load, detect, preview, export) on
synthetic Captures generated on the fly; there are no stored test images.

## Layout

- `src/qscan/`: the processing package (OpenCV, NumPy, scikit-image, img2pdf). Its public face is
  `qscan.Session`. It never imports PySide6, so it can run headless.
- `src/qscan_gui/`: the PySide6 window on top of it.
- `tests/`: session tests and synthetic fixtures.
