"""Drive the QScan window without a display and save screenshots, to see the GUI working.

    QT_QPA_PLATFORM=offscreen uv run python scripts/gui_smoke.py [--image PATH] [--out DIR]

Opens the image (default: a synthetic Capture from tests/synthetic.py), saves
`open.png` of the window, exports to DIR/export, and saves `export.png`.
File dialogs are replaced so nothing waits for input.
"""

import argparse
import sys
import tempfile
from pathlib import Path
from unittest import mock

from PySide6.QtWidgets import QApplication, QFileDialog

from qscan_gui.app import MainWindow

ROOT = Path(__file__).resolve().parent.parent


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--image", type=Path, help="Capture to open (default: synthetic)")
    parser.add_argument("--out", type=Path, default=Path(tempfile.mkdtemp(prefix="qscan-smoke-")))
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)

    image = args.image
    if image is None:
        sys.path.insert(0, str(ROOT / "tests"))
        from synthetic import warped_page_capture

        image = warped_page_capture(args.out / "synthetic.png").path

    app = QApplication([])
    window = MainWindow()
    window.resize(1000, 750)
    window.show()
    app.processEvents()

    with mock.patch.object(QFileDialog, "getOpenFileName", return_value=(str(image), "")):
        window.open_capture()
    app.processEvents()
    window.grab().save(str(args.out / "open.png"))

    with mock.patch.object(QFileDialog, "getExistingDirectory", return_value=str(args.out / "export")):
        window.export()
    app.processEvents()
    window.grab().save(str(args.out / "export.png"))

    print(f"status: {window.status.text()}")
    print(f"screenshots: {args.out / 'open.png'}, {args.out / 'export.png'}")


if __name__ == "__main__":
    main()
