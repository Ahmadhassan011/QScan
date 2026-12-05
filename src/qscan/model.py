"""Domain objects returned by the session. Vocabulary follows GLOSSARY.md."""

from dataclasses import dataclass, field
from pathlib import Path

import numpy as np


@dataclass(eq=False)
class Capture:
    """One input photograph. Its file is never modified."""

    path: Path
    image: np.ndarray = field(repr=False)  # BGR, uint8

    @property
    def size(self) -> tuple[int, int]:
        """(width, height) in pixels."""
        h, w = self.image.shape[:2]
        return w, h


@dataclass(eq=False)
class Page:
    """One physical sheet located inside a Capture.

    `corners` are in Capture pixel coordinates, ordered top-left, top-right,
    bottom-right, bottom-left, as a float32 array of shape (4, 2).
    """

    capture: Capture
    corners: np.ndarray
    needs_review: bool = False
    reason: str = ""


@dataclass
class InvalidInput:
    """A file supplied as a Capture that cannot be read as an image, and why."""

    path: Path
    reason: str


@dataclass
class LoadResult:
    """The Captures loaded, in natural filename order, and the Invalid Inputs skipped."""

    captures: list[Capture]
    invalid_inputs: list[InvalidInput]


@dataclass
class ExportResult:
    scan_paths: list[Path]
    pdf_path: Path | None  # None when there were no Pages to put in a Document
    report_path: Path
