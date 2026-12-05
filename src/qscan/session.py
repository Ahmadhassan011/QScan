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
from ._load import load_captures
from ._render import render_scan
from .model import Capture, ExportResult, InvalidInput, LoadResult, Page

PDF_DPI = 300
PDF_NAME = "document.pdf"
REPORT_NAME = "report.txt"


def _whole_image_corners(capture: Capture) -> np.ndarray:
    w, h = capture.size
    return np.array([[0, 0], [w - 1, 0], [w - 1, h - 1], [0, h - 1]], np.float32)


def _scan_names(pages: list[Page]) -> list[str]:
    """One file name per Scan, from its Capture's name; a repeated name gets a numeric suffix."""
    names: list[str] = []
    for page in pages:
        stem = page.capture.path.stem
        name, suffix = f"{stem}.png", 1
        while name in names:
            suffix += 1
            name = f"{stem}-{suffix}.png"
        names.append(name)
    return names


def _report_line(invalid_input: InvalidInput) -> str:
    return f"{invalid_input.path.name}: Invalid Input: {invalid_input.reason}"


class Session:
    def __init__(self) -> None:
        self.captures: list[Capture] = []
        self.invalid_inputs: list[InvalidInput] = []
        self.pages: list[Page] = []

    def load(self, paths: Iterable[str | Path]) -> LoadResult:
        """Read files, and the files directly inside folders, as Captures in natural filename order.

        A file that is unsupported or cannot be decoded becomes an Invalid Input
        with a reason, and the rest still load. EXIF orientation is applied.
        Replaces anything loaded before.
        """
        result = load_captures(paths)
        self.captures = result.captures
        self.invalid_inputs = result.invalid_inputs
        self.pages = []
        return result

    def report_lines(self) -> list[str]:
        """The problems found in the loaded files, one line each, as written to report.txt."""
        return [_report_line(item) for item in self.invalid_inputs]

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
        """Write each Scan as PNG, the Document as one PDF at 300 DPI, and report.txt into `output_dir`.

        With no Pages, only report.txt is written. Raises ValueError if `output_dir`
        is the folder of any Capture, so that outputs can never overwrite or mix
        with the originals.
        """
        output_dir = Path(output_dir)
        for capture in self.captures:
            if output_dir.resolve() == capture.path.parent.resolve():
                raise ValueError(f"The output folder must not be the folder of {capture.path.name}")
        output_dir.mkdir(parents=True, exist_ok=True)
        scan_paths = []
        for page, name in zip(self.pages, _scan_names(self.pages), strict=True):
            scan = render_scan(page.capture.image, page.corners)
            scan_path = output_dir / name
            if not cv2.imwrite(str(scan_path), scan):
                raise OSError(f"Could not write {scan_path}")
            scan_paths.append(scan_path)
        pdf_path = None
        if scan_paths:
            pdf_path = output_dir / PDF_NAME
            layout = img2pdf.get_fixed_dpi_layout_fun((PDF_DPI, PDF_DPI))
            pdf_path.write_bytes(img2pdf.convert([str(p) for p in scan_paths], layout_fun=layout))
        report_path = output_dir / REPORT_NAME
        report_path.write_text("".join(f"{line}\n" for line in self.report_lines()), encoding="utf-8")
        return ExportResult(scan_paths=scan_paths, pdf_path=pdf_path, report_path=report_path)
