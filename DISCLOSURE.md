# Disclosure

What QScan is built on, and the help used to build it. Updated as dependencies and help are added.

## Third-party libraries

| Library | Used for | Licence |
| --- | --- | --- |
| [PySide6](https://doc.qt.io/qtforpython-6/) | Desktop GUI | LGPL-3.0 |
| [OpenCV](https://opencv.org/) (`opencv-python-headless`) | Image I/O, Page detection, perspective correction | Apache-2.0 |
| [NumPy](https://numpy.org/) | Image arrays | BSD-3-Clause |
| [scikit-image](https://scikit-image.org/) | Image processing (declared for later enhancement stages; not yet used in code) | BSD-3-Clause |
| [img2pdf](https://gitlab.mister-muffin.de/josch/img2pdf) | Lossless PDF assembly from the Scans | LGPL-3.0 |
| [pytest](https://pytest.org/) | Tests (development only) | MIT |
| [Pillow](https://python-pillow.org/) | Writing EXIF-tagged test images (development only; also a transitive runtime dependency of img2pdf) | MIT-CMU |
| [Ruff](https://docs.astral.sh/ruff/) | Linting (development only) | MIT |
| [mypy](https://mypy-lang.org/) | Type checking (development only) | MIT |

Transitive dependencies (for example SciPy and pikepdf) are pulled in by the libraries
above; `uv.lock` pins the exact versions.

## Third-party code and pretrained models

No third-party source code is copied into the project. No pretrained models are used.

## AI assistance

Claude Code (Anthropic) helped write the code, tests and documentation, working from the
project's spec and tickets in `.scratch/qscan-v1/`.
