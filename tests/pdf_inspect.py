"""Minimal reading of the uncompressed PDF structure that img2pdf writes."""

import re
from pathlib import Path


def page_sizes_pt(pdf_path: Path) -> list[tuple[float, float]]:
    """Width and height in points of each page's MediaBox, in page order."""
    data = pdf_path.read_bytes()
    boxes = re.findall(rb"/MediaBox\s*\[\s*0\s+0\s+([\d.]+)\s+([\d.]+)\s*\]", data)
    return [(float(w), float(h)) for w, h in boxes]
