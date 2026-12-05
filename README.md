# QScan

Quality in every page.

A desktop document scanner. It turns photographs of documents (**Captures**) into clean,
perspective-corrected **Scans** and one PDF of the **Document**. Vocabulary follows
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

1. Click **Open images…** to choose one or more photographs, or **Open folder…** to take every
   file directly inside a folder (subfolders are not searched). JPG/JPEG, PNG, BMP, TIFF/TIF and
   WEBP are accepted, and the rotation a phone stores in a photo's EXIF data is applied. Images
   are listed in natural filename order (`img2` before `img10`).
2. QScan detects the Page in each image. Select one in the list to see its four corners drawn on
   it (green; orange means **Needs Review**, when no Page was found and the whole image is used).
3. Any file that can't be read as an image (an unsupported type, or a corrupt or empty file),
   and any folder that can't be opened, is skipped as an **Invalid Input**, and the **Problems** panel lists it with the reason. The other
   images still load.
4. Click **Export…** and choose an output folder. QScan writes one Grayscale PNG Scan per image,
   corrected for perspective; `document.pdf`, with one page per Scan at its natural size at
   300 DPI; and `report.txt`, listing the same problems as the panel, one per line. If no image
   loaded, only `report.txt` is written.

Your original photographs are only read, never modified. Export refuses an output folder that
holds any of them, so a Scan can never overwrite one.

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
