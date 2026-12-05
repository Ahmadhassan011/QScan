import subprocess
import sys

import cv2
import numpy as np
import pytest

from pdf_inspect import page_sizes_pt
from qscan import Session
from synthetic import mixed_capture_folder, warped_page_capture

CORNER_TOLERANCE_PX = 8


def test_detects_page_corners_on_cluttered_background(tmp_path):
    capture = warped_page_capture(tmp_path / "desk.jpg")
    session = Session()
    session.load([capture.path])

    (page,) = session.detect()

    assert not page.needs_review
    assert np.abs(page.corners - capture.corners).max() <= CORNER_TOLERANCE_PX


def test_export_writes_grayscale_scan_and_one_page_pdf_at_300_dpi(tmp_path):
    capture = warped_page_capture(tmp_path / "desk.jpg")
    out = tmp_path / "out"
    session = Session()
    session.load([capture.path])
    session.detect()

    result = session.export(out)

    (scan_path,) = result.scan_paths
    assert scan_path.parent == out and scan_path.suffix == ".png"
    scan = cv2.imread(str(scan_path), cv2.IMREAD_UNCHANGED)
    assert scan.ndim == 2  # Grayscale: one channel

    # Corrected for perspective: once scaled to the flat Page's size, the Scan
    # matches the Page that was warped into the Capture.
    flat = cv2.cvtColor(capture.page, cv2.COLOR_BGR2GRAY)
    scaled = cv2.resize(scan, (flat.shape[1], flat.shape[0]), interpolation=cv2.INTER_AREA)
    assert np.mean(np.abs(scaled.astype(int) - flat.astype(int))) < 12

    assert result.pdf_path.parent == out and result.pdf_path.suffix == ".pdf"
    h, w = scan.shape
    (page_size,) = page_sizes_pt(result.pdf_path)
    assert page_size == pytest.approx((w * 72 / 300, h * 72 / 300), abs=0.01)


def test_preview_is_a_downscaled_scan_within_max_size(tmp_path):
    capture = warped_page_capture(tmp_path / "desk.jpg")
    session = Session()
    session.load([capture.path])
    (page,) = session.detect()

    preview = session.preview(page, max_size=300)
    full = session.preview(page, max_size=100_000)

    assert 295 <= max(preview.shape[:2]) <= 300
    assert preview.shape[1] / preview.shape[0] == pytest.approx(full.shape[1] / full.shape[0], rel=0.02)


def test_processing_package_never_imports_pyside6():
    code = "import sys, qscan; print('PySide6' in sys.modules)"
    result = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, check=True)
    assert result.stdout.strip() == "False"


def test_export_of_several_captures_writes_every_scan_a_page_per_scan_and_a_report_of_invalid_inputs(tmp_path):
    session = Session()
    session.load([mixed_capture_folder(tmp_path / "captures")])
    session.detect()

    result = session.export(tmp_path / "out")

    assert [p.name for p in result.scan_paths] == ["desk2.png", "desk10.png"]
    assert all(p.exists() for p in result.scan_paths)
    sizes = [cv2.imread(str(p), cv2.IMREAD_UNCHANGED).shape for p in result.scan_paths]
    expected = [pytest.approx((w * 72 / 300, h * 72 / 300), abs=0.01) for h, w in sizes]
    assert page_sizes_pt(result.pdf_path) == expected
    assert result.report_path == tmp_path / "out" / "report.txt"
    lines = result.report_path.read_text().splitlines()
    assert len(lines) == 2
    assert lines[0].startswith("broken.png: Invalid Input: ")
    assert lines[1].startswith("notes.txt: Invalid Input: ") and ".txt" in lines[1]


def test_captures_with_the_same_name_export_to_separate_numbered_scans(tmp_path):
    first, second = tmp_path / "a", tmp_path / "b"
    first.mkdir()
    second.mkdir()
    warped_page_capture(first / "desk.jpg")
    warped_page_capture(second / "desk.png")
    session = Session()
    session.load([first, second])
    session.detect()

    result = session.export(tmp_path / "out")

    assert [p.name for p in result.scan_paths] == ["desk.png", "desk-2.png"]
    assert all(p.exists() for p in result.scan_paths)
    assert len(page_sizes_pt(result.pdf_path)) == 2


def test_export_writes_an_empty_report_when_nothing_failed(tmp_path):
    capture = warped_page_capture(tmp_path / "desk.jpg")
    session = Session()
    session.load([capture.path])
    session.detect()

    result = session.export(tmp_path / "out")

    assert result.report_path.read_text() == ""


def test_export_with_only_invalid_inputs_writes_the_report_and_no_pdf(tmp_path):
    (tmp_path / "notes.txt").write_text("not an image")
    out = tmp_path / "out"
    session = Session()
    session.load([tmp_path / "notes.txt"])
    session.detect()

    result = session.export(out)

    assert result.scan_paths == [] and result.pdf_path is None
    assert sorted(p.name for p in out.iterdir()) == ["report.txt"]
    assert result.report_path.read_text().startswith("notes.txt: Invalid Input: ")


def test_export_to_a_captures_folder_is_refused_and_the_capture_is_untouched(tmp_path):
    capture = warped_page_capture(tmp_path / "desk.png")
    original = capture.path.read_bytes()
    session = Session()
    session.load([capture.path])
    session.detect()

    with pytest.raises(ValueError, match="folder"):
        session.export(tmp_path)

    assert capture.path.read_bytes() == original
    assert sorted(p.name for p in tmp_path.iterdir()) == ["desk.png"]
