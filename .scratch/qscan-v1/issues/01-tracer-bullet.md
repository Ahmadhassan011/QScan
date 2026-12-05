# 01: Tracer bullet: one Capture to one Scan and a PDF

**What to build:** Set up the project and the thinnest complete path through it. In a minimal PySide6 window, the user opens one image, the app detects the Page with a simple automatic detector, corrects the perspective, and on export writes a Grayscale Scan as PNG and a one-page PDF of the Document at 300 DPI to a chosen output folder. The processing lives in a plain Python package, with no dependency on PySide6, behind the session interface (load, detect, preview, export) described in the spec (`.scratch/qscan-v1/spec.md`).

**Blocked by:** None (can start immediately)

**Status:** ready-for-agent

- [x] The project is managed with `uv`, `pyproject.toml` and Python 3.12; dependencies are PySide6, OpenCV, NumPy, scikit-image and img2pdf, with pytest as a development dependency
- [x] The processing package exposes the session interface and never imports PySide6
- [x] Opening one JPG or PNG in the window shows the Capture with the detected Page's corners drawn on it
- [x] Export writes one Grayscale PNG Scan, corrected for perspective, and one PDF whose single page is the Scan's natural size at 300 DPI
- [x] A session test builds a synthetic Page warped by a known homography onto a cluttered background, then checks that the detected corners are within tolerance of the ground truth and that the exported Scan and PDF exist with the expected properties
- [x] `README.md` has setup and run instructions, and `DISCLOSURE.md` exists listing the dependencies used
