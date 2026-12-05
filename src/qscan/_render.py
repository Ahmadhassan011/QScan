"""Rendering a Page into a Scan. Internal stages, not part of the public seam."""

import cv2
import numpy as np


def scan_size(corners: np.ndarray) -> tuple[int, int]:
    """(width, height) of the Scan rendered from the quadrilateral `corners` (TL, TR, BR, BL)."""
    tl, tr, br, bl = corners
    width = round(max(np.linalg.norm(tr - tl), np.linalg.norm(br - bl)))
    height = round(max(np.linalg.norm(bl - tl), np.linalg.norm(br - tr)))
    return width, height


def warp_perspective(image: np.ndarray, corners: np.ndarray) -> np.ndarray:
    """Map the quadrilateral `corners` (TL, TR, BR, BL) to an upright rectangle."""
    width, height = scan_size(corners)
    dst = np.array([[0, 0], [width - 1, 0], [width - 1, height - 1], [0, height - 1]], np.float32)
    matrix = cv2.getPerspectiveTransform(np.asarray(corners, np.float32), dst)
    return cv2.warpPerspective(image, matrix, (width, height), flags=cv2.INTER_CUBIC)


def to_grayscale(image: np.ndarray) -> np.ndarray:
    return cv2.cvtColor(image, cv2.COLOR_BGR2GRAY) if image.ndim == 3 else image


def render_scan(image: np.ndarray, corners: np.ndarray, max_size: int | None = None) -> np.ndarray:
    """Render a Grayscale Scan of the Page bounded by `corners`.

    With `max_size`, the Capture is downscaled first so that the Scan's longest
    side is at most `max_size`, and the full-resolution warp is never computed.
    """
    if max_size is not None:
        scale = max_size / max(scan_size(corners))
        if scale < 1:
            image = cv2.resize(image, None, fx=scale, fy=scale, interpolation=cv2.INTER_AREA)
            corners = corners * scale
    return to_grayscale(warp_perspective(image, corners))
