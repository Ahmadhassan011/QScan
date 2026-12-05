"""Synthetic Captures generated for tests: a Page warped onto a cluttered background."""

from dataclasses import dataclass
from pathlib import Path

import cv2
import numpy as np

PAGE_W, PAGE_H = 850, 1100


@dataclass
class SyntheticCapture:
    path: Path
    corners: np.ndarray  # ground-truth Page corners in Capture pixels: TL, TR, BR, BL
    page: np.ndarray  # the flat Page before warping, BGR


def _flat_page_image() -> np.ndarray:
    rng = np.random.default_rng(1)
    page = np.full((PAGE_H, PAGE_W, 3), 245, np.uint8)
    for y in range(120, PAGE_H - 100, 45):
        x = 80
        while x < PAGE_W - 120:
            w = int(rng.integers(30, 110))
            cv2.rectangle(page, (x, y), (x + w, y + 14), (30, 30, 30), -1)
            x += w + int(rng.integers(15, 30))
    return page


def _cluttered_background(h: int, w: int) -> np.ndarray:
    rng = np.random.default_rng(2)
    bg = np.empty((h, w, 3), np.uint8)
    bg[:] = (60, 85, 110)  # wooden-desk brown (BGR)
    noise = rng.normal(0, 12, (h, w, 1))
    bg = np.clip(bg + noise, 0, 255).astype(np.uint8)
    for _ in range(25):
        x, y = int(rng.integers(0, w)), int(rng.integers(0, h))
        colour = tuple(int(c) for c in rng.integers(0, 200, 3))
        cv2.circle(bg, (x, y), int(rng.integers(10, 60)), colour, -1)
        cv2.line(bg, (x, y), (int(rng.integers(0, w)), int(rng.integers(0, h))), colour, 3)
    return bg


def warped_page_capture(path: Path) -> SyntheticCapture:
    """Write a Capture of a white text Page warped by a known homography onto clutter."""
    h, w = 1200, 1600
    corners = np.float32([[420, 110], [1180, 170], [1230, 1090], [350, 1040]])
    src = np.float32([[0, 0], [PAGE_W - 1, 0], [PAGE_W - 1, PAGE_H - 1], [0, PAGE_H - 1]])
    homography = cv2.getPerspectiveTransform(src, corners)
    image = _cluttered_background(h, w)
    page = _flat_page_image()
    warped = cv2.warpPerspective(page, homography, (w, h))
    mask = cv2.warpPerspective(np.full((PAGE_H, PAGE_W), 255, np.uint8), homography, (w, h))
    image[mask > 0] = warped[mask > 0]
    cv2.imwrite(str(path), image)
    return SyntheticCapture(path=path, corners=corners, page=page)


def mixed_capture_folder(folder: Path) -> Path:
    """Fill `folder` with two Captures (desk2.png, desk10.jpg) and two Invalid Inputs (broken.png, notes.txt)."""
    folder.mkdir(parents=True, exist_ok=True)
    warped_page_capture(folder / "desk2.png")
    warped_page_capture(folder / "desk10.jpg")
    (folder / "notes.txt").write_text("not an image")
    (folder / "broken.png").write_bytes(b"not a PNG")
    return folder
