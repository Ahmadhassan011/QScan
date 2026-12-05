"""Drive the QScan window without a display and save screenshots, to see the GUI working.

    QT_QPA_PLATFORM=offscreen uv run python scripts/gui_smoke.py [--image PATH ...] [--out DIR]

Opens the images (default: a folder of two synthetic Captures from
tests/synthetic.py plus two Invalid Inputs), saves `open.png` of the window,
exports to DIR/export, and saves `export.png`.
File dialogs are replaced so nothing waits for input, and an error dialog
ends the script with a non-zero exit, so CI fails instead of hanging.
"""

import argparse
import sys
import tempfile
from pathlib import Path
from unittest import mock

from PySide6.QtWidgets import QApplication, QFileDialog, QMessageBox

from qscan_gui.app import MainWindow

ROOT = Path(__file__).resolve().parent.parent


def _fail_on_dialog(_parent, title: str, text: str, *args, **kwargs) -> None:
    raise SystemExit(f"{title}: {text}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--image", type=Path, nargs="+", help="Captures to open (default: a synthetic folder)")
    parser.add_argument("--out", type=Path, default=Path(tempfile.mkdtemp(prefix="qscan-smoke-")))
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)

    folder = args.out / "captures"
    if args.image is None:
        sys.path.insert(0, str(ROOT / "tests"))
        from synthetic import warped_page_capture

        folder.mkdir(exist_ok=True)
        warped_page_capture(folder / "desk2.png")
        warped_page_capture(folder / "desk10.jpg")
        (folder / "notes.txt").write_text("not an image")
        (folder / "broken.png").write_bytes(b"not a PNG")

    for dialog in ("critical", "warning", "information", "question"):
        setattr(QMessageBox, dialog, staticmethod(_fail_on_dialog))
    app = QApplication([])
    window = MainWindow()
    window.resize(1000, 750)
    window.show()
    app.processEvents()

    if args.image is None:
        with mock.patch.object(QFileDialog, "getExistingDirectory", return_value=str(folder)):
            window.open_folder()
    else:
        with mock.patch.object(QFileDialog, "getOpenFileNames", return_value=([str(p) for p in args.image], "")):
            window.open_files()
    app.processEvents()
    window.grab().save(str(args.out / "open.png"))

    with mock.patch.object(QFileDialog, "getExistingDirectory", return_value=str(args.out / "export")):
        window.export()
    app.processEvents()
    window.grab().save(str(args.out / "export.png"))

    print(f"status: {window.status.text()}")
    print(f"problems: {window.failure_panel.count()}, report: {(args.out / 'export' / 'report.txt').read_text()!r}")
    print(f"screenshots: {args.out / 'open.png'}, {args.out / 'export.png'}")


if __name__ == "__main__":
    main()
