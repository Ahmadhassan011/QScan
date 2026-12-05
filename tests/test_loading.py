"""Loading Captures: files and folders, formats, EXIF rotation and Invalid Inputs."""

import os
from pathlib import Path

import cv2
import numpy as np
import pytest
from PIL import Image

from qscan import Session

EXIF_ORIENTATION = 0x0112


def marked_image(width: int = 80, height: int = 40) -> np.ndarray:
    """A small grey BGR image with a white square in its top-left corner."""
    image = np.full((height, width, 3), 90, np.uint8)
    image[:10, :10] = 255
    return image


def write_image(path: Path) -> Path:
    assert cv2.imwrite(str(path), marked_image())
    return path


def names(items) -> list[str]:
    return [item.path.name for item in items]


def test_a_folder_loads_its_images_in_natural_order_and_ignores_subfolders(tmp_path):
    for name in ["img10.png", "img2.png", "img1.png", "IMG3.png"]:
        write_image(tmp_path / name)
    (tmp_path / "sub").mkdir()
    write_image(tmp_path / "sub" / "img0.png")

    result = Session().load([tmp_path])

    assert names(result.captures) == ["img1.png", "img2.png", "IMG3.png", "img10.png"]
    assert result.invalid_inputs == []


def test_files_and_folders_together_load_in_natural_order(tmp_path):
    folder = tmp_path / "folder"
    folder.mkdir()
    write_image(folder / "page11.png")
    write_image(folder / "page9.png")
    single = write_image(tmp_path / "page10.png")

    session = Session()
    result = session.load([single, folder])

    assert names(result.captures) == ["page9.png", "page10.png", "page11.png"]
    assert session.captures == result.captures


def test_the_same_file_given_twice_loads_once(tmp_path):
    image = write_image(tmp_path / "desk.png")

    result = Session().load([image, tmp_path])

    assert names(result.captures) == ["desk.png"]


@pytest.mark.parametrize("extension", [".jpg", ".jpeg", ".JPG", ".png", ".bmp", ".tiff", ".tif", ".webp"])
def test_each_supported_format_loads(tmp_path, extension):
    path = write_image(tmp_path / f"capture{extension}")

    result = Session().load([path])

    (capture,) = result.captures
    assert capture.size == (80, 40)
    assert capture.image.ndim == 3 and capture.image.dtype == np.uint8


@pytest.mark.parametrize("extension", [".jpg", ".png", ".webp", ".tiff"])
def test_an_exif_rotated_capture_loads_upright(tmp_path, extension):
    stored = marked_image()  # white square top-left as stored
    exif = Image.Exif()
    exif[EXIF_ORIENTATION] = 6  # display = stored turned 90° clockwise
    path = tmp_path / f"phone{extension}"
    Image.fromarray(stored).save(path, exif=exif)

    (capture,) = Session().load([path]).captures

    assert capture.size == (40, 80)
    # Turned clockwise, the stored top-left corner is shown top-right.
    assert capture.image[:8, -8:].mean() > 200
    assert capture.image[:8, :8].mean() < 150


def test_unsupported_and_corrupt_files_become_invalid_inputs_and_the_rest_load(tmp_path):
    write_image(tmp_path / "a-good.png")
    write_image(tmp_path / "z-good.jpg")
    (tmp_path / "notes.txt").write_text("not an image")
    (tmp_path / "broken.jpg").write_bytes(b"\xff\xd8\xff garbage that is not a JPEG")
    (tmp_path / "empty.png").write_bytes(b"")
    missing = tmp_path / "elsewhere" / "missing.png"

    result = Session().load([tmp_path, missing])

    assert names(result.captures) == ["a-good.png", "z-good.jpg"]
    reasons = {item.path.name: item.reason for item in result.invalid_inputs}
    assert names(result.invalid_inputs) == ["broken.jpg", "empty.png", "missing.png", "notes.txt"]
    assert ".txt" in reasons["notes.txt"]
    assert "read" in reasons["broken.jpg"].lower()
    assert "read" in reasons["empty.png"].lower()
    assert "not found" in reasons["missing.png"].lower()


def test_only_invalid_inputs_load_no_captures(tmp_path):
    (tmp_path / "notes.txt").write_text("not an image")

    session = Session()
    result = session.load([tmp_path])

    assert result.captures == [] and session.captures == []
    assert names(session.invalid_inputs) == ["notes.txt"]


@pytest.mark.skipif(os.geteuid() == 0, reason="root can read any folder")
def test_an_unreadable_folder_becomes_an_invalid_input_and_the_rest_load(tmp_path):
    locked = tmp_path / "locked"
    locked.mkdir()
    write_image(locked / "hidden.png")
    good = write_image(tmp_path / "good.png")
    locked.chmod(0)
    try:
        result = Session().load([locked, good])
    finally:
        locked.chmod(0o755)

    assert names(result.captures) == ["good.png"]
    (invalid,) = result.invalid_inputs
    assert invalid.path == locked and "folder" in invalid.reason.lower()
