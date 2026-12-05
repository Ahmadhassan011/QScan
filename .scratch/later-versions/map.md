# Later versions: deferred decisions

Decisions and work raised while grilling the project brief (`docs/brief/Project.pdf`) and deliberately deferred to a later version. Each one is a ticket under `issues/`. None are dropped; all are required by or suggested in the brief.

## Settled for v1

- Interface: desktop app built with PySide6 (no separate CLI).
- Input: image files and folders only; video excluded.
- Vocabulary: see `GLOSSARY.md` (Capture, Page, Scan, Scan Mode, Document, Invalid Input, Detection Failure).
- Page detection in v1: a simple automatic detector, plus manual corner adjustment on every Page. The choice of method is still ticket 02.
- Detection Failure: use the whole image's corners as the Page, flag it for manual adjustment, report it, and continue the batch.
- Scan Mode: one default per Document, which the user can override per Scan.
- Page order: natural filename order, with two-Page Captures giving left then right; the user can reorder by dragging before export.
- Export: only to a separate output folder the user picks, which must not be the Captures' folder. Existing files are never overwritten; new names get a suffix.
- Formats: JPG, PNG, BMP, TIFF and WEBP, with EXIF rotation applied. Anything else is an Invalid Input, reported while the batch continues. No HEIC in v1.
- Enhancement in v1: all four mandatory steps (shadow and uneven-lighting removal, noise reduction, contrast, sharpening), each with one straightforward method. Comparing alternatives is ticket 02.
- Rotation and skew in v1: small leftover skew fixed automatically, plus manual 90° rotate buttons. Automatic 90°/180° orientation detection is ticket 03.
- PDF: each Scan keeps its own natural size at 300 DPI, with no fitting to A4 or Letter.
- Needs Review: the state of a Page the user must look at before export (see `GLOSSARY.md`).
- Responsiveness: processing runs in a background thread, with a progress bar and cancel.
- Workflow: detect-then-render. Pages are detected first, the user reviews them on downscaled previews, and full-resolution Scans are rendered only on export.
- Manual corner editing: four handles dragged on the preview, a magnifier while dragging, a "Reset to detected" button, and a live preview of the corrected Scan.
- Scan file format: PNG for Black-and-White and Grayscale, JPEG at quality 95 for Colour. The PDF embeds the same image data, assembled with img2pdf so nothing is re-encoded.
- Failure report: a panel in the window lists each Invalid Input, Detection Failure and Needs Review Page with its reason. The same list is written to `report.txt` in the output folder on export.
- Tooling: `uv` with `pyproject.toml` and Python 3.12. Dependencies are PySide6, OpenCV, NumPy, scikit-image and img2pdf. The processing pipeline has `pytest` tests that run on small synthetic images.
- Deliverables in the repo: `README.md` (installing and running the app), `samples/` (input and output pairs) and `DISCLOSURE.md` (third-party code, pretrained models and AI help), which is kept up to date as work goes on.
- Architecture: the processing pipeline is a plain Python package that never imports PySide6, and the GUI sits on top of it.

## Deferred

- [01 Video input](issues/01-video-input.md)
- [02 Pipeline strategy and baseline comparison](issues/02-pipeline-strategy.md)
- [03 Advanced features](issues/03-advanced-features.md)
- [04 Validation set and ground truth](issues/04-validation-set.md)
