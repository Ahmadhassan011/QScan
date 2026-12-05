"""v1 Page detector: the largest convex quadrilateral among the Capture's contours.

Internal: ticket 02 of later-versions replaces it. Returns corners or None, and
never raises on a readable Capture.
"""

import cv2
import numpy as np

_WORK_SIZE = 1000  # longest side, in pixels, that detection runs at
_MIN_AREA_FRACTION = 0.15


def order_corners(points: np.ndarray) -> np.ndarray:
    """Order four points as top-left, top-right, bottom-right, bottom-left."""
    pts = np.asarray(points, np.float32).reshape(4, 2)
    s = pts.sum(axis=1)
    d = pts[:, 1] - pts[:, 0]
    return np.array([pts[s.argmin()], pts[d.argmin()], pts[s.argmax()], pts[d.argmax()]], np.float32)


def _candidate_masks(gray: np.ndarray) -> list[np.ndarray]:
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)
    kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (7, 7))
    _, bright = cv2.threshold(blurred, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    # Opening removes thin clutter (lines, small objects) touching the Page;
    # closing fills the Page's dark text so its outline is one solid region.
    bright = cv2.morphologyEx(bright, cv2.MORPH_CLOSE, kernel, iterations=2)
    bright = cv2.morphologyEx(bright, cv2.MORPH_OPEN, kernel, iterations=2)
    edges = cv2.dilate(cv2.Canny(blurred, 50, 150), kernel)
    return [bright, edges]


def _best_quad(mask: np.ndarray, min_area: float) -> np.ndarray | None:
    contours, _ = cv2.findContours(mask, cv2.RETR_LIST, cv2.CHAIN_APPROX_SIMPLE)
    best, best_area = None, min_area
    for contour in contours:
        hull = cv2.convexHull(contour)
        quad = cv2.approxPolyDP(hull, 0.02 * cv2.arcLength(hull, True), True)
        if len(quad) != 4:
            continue
        area = cv2.contourArea(quad)
        if area > best_area:
            best, best_area = quad, area
    return best


def detect_page(image: np.ndarray) -> np.ndarray | None:
    """Return the Page's corners in image pixels, or None if no Page is found."""
    h, w = image.shape[:2]
    scale = min(1.0, _WORK_SIZE / max(h, w))
    small = cv2.resize(image, None, fx=scale, fy=scale, interpolation=cv2.INTER_AREA)
    gray = cv2.cvtColor(small, cv2.COLOR_BGR2GRAY) if small.ndim == 3 else small
    min_area = _MIN_AREA_FRACTION * gray.shape[0] * gray.shape[1]
    for mask in _candidate_masks(gray):
        quad = _best_quad(mask, min_area)
        if quad is not None:
            return order_corners(quad / scale)
    return None
