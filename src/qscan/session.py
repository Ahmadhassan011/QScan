"""The session: the only public face of the processing package.

It follows the user's workflow: load Captures, detect their Pages, preview
Scans, and export the Document. It never imports PySide6.
"""

from collections.abc import Iterable
from pathlib import Path

import cv2
import img2pdf
import numpy as np

from ._detect import detect_page
from ._render import render_scan
from .model import Capture, ExportResult, Page

PDF_DPI = 300
PDF_NAME = "document.pdf"


def _whole_image_corners(capture: Capture) -> np.ndarray:
    w, h = capture.size
    return np.array([[0, 0], [w - 1, 0], [w - 1, h - 1], [0, h - 1]], np.float32)


class Session:
    def __init__(self) -> None:
        self.captures: list[Capture] = []
        self.pages: list[Page] = []

    def load(self, paths: Iterable[str | Path]) -> list[Capture]:
        """Read each file as a Capture. Raises ValueError for a file that is not an image."""
        captures = []
        for path in map(Path, paths):
            image = cv2.imread(str(path), cv2.IMREAD_COLOR)
            if image is None:
                raise ValueError(f"Cannot read {path.name} as an image")
            captures.append(Capture(path=path, image=image))
        self.captures = captures
        self.pages = []
        return captures

    def detect(self) -> list[Page]:
        """Locate one Page in each loaded Capture."""
        pages = []
        for capture in self.captures:
            corners = detect_page(capture.image)
            if corners is None:
                pages.append(
                    Page(capture, _whole_image_corners(capture), needs_review=True, reason="Detection Failure")
                )
            else:
                pages.append(Page(capture, corners))
        self.pages = pages
        return pages

    def preview(self, page: Page, max_size: int) -> np.ndarray:
        """A Scan of `page` rendered no larger than `max_size` on its longest side."""
        return render_scan(page.capture.image, page.corners, max_size)

    def export(self, output_dir: str | Path) -> ExportResult:
        """Write each Scan as PNG and the Document as one PDF at 300 DPI into `output_dir`.

        Raises ValueError if `output_dir` is the folder of any Capture, so that
        outputs can never overwrite or mix with the originals.
        """
        output_dir = Path(output_dir)
        for capture in self.captures:
            if output_dir.resolve() == capture.path.parent.resolve():
                raise ValueError(f"The output folder must not be the folder of {capture.path.name}")
        output_dir.mkdir(parents=True, exist_ok=True)
        scan_paths = []
        for page in self.pages:
            scan = render_scan(page.capture.image, page.corners)
            scan_path = output_dir / f"{page.capture.path.stem}.png"
            if not cv2.imwrite(str(scan_path), scan):
                raise OSError(f"Could not write {scan_path}")
            scan_paths.append(scan_path)
        pdf_path = output_dir / PDF_NAME
        layout = img2pdf.get_fixed_dpi_layout_fun((PDF_DPI, PDF_DPI))
        pdf_path.write_bytes(img2pdf.convert([str(p) for p in scan_paths], layout_fun=layout))
        return ExportResult(scan_paths=scan_paths, pdf_path=pdf_path)
