"""Minimal QScan window: open images or a folder, see each detected Page and any problems, export."""

import sys

import numpy as np
from PySide6.QtCore import QPointF, Qt
from PySide6.QtGui import QColor, QImage, QPainter, QPen, QPixmap, QPolygonF
from PySide6.QtWidgets import (
    QApplication,
    QFileDialog,
    QHBoxLayout,
    QLabel,
    QListWidget,
    QListWidgetItem,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from qscan import SUPPORTED_EXTENSIONS, Page, Session

# Qt's name filters are case-sensitive on Linux, so list both cases.
_EXTENSIONS = sorted(SUPPORTED_EXTENSIONS)
_PATTERNS = " ".join([f"*{ext}" for ext in _EXTENSIONS] + [f"*{ext.upper()}" for ext in _EXTENSIONS])
IMAGE_FILTER = f"Images ({_PATTERNS});;All files (*)"


def to_qimage(image: np.ndarray) -> QImage:
    """Copy a BGR or grayscale uint8 array into a QImage."""
    image = np.ascontiguousarray(image)
    h, w = image.shape[:2]
    if image.ndim == 2:
        return QImage(image.data, w, h, image.strides[0], QImage.Format.Format_Grayscale8).copy()
    return QImage(image.data, w, h, image.strides[0], QImage.Format.Format_BGR888).copy()


class CaptureView(QLabel):
    """Shows a Capture scaled to fit, with its Page's corners drawn on top."""

    def __init__(self) -> None:
        super().__init__("Open images or a folder to begin")
        self.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.setMinimumSize(640, 480)
        self._page: Page | None = None

    def show_page(self, page: Page | None) -> None:
        self._page = page
        if page is None:
            self.clear()
            self.setText("No image to show")
        else:
            self._redraw()

    def resizeEvent(self, event) -> None:  # noqa: N802 (Qt override)
        super().resizeEvent(event)
        self._redraw()

    def _redraw(self) -> None:
        if self._page is None:
            return
        pixmap = QPixmap.fromImage(to_qimage(self._page.capture.image))
        pixmap = pixmap.scaled(
            self.size(), Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation
        )
        scale = pixmap.width() / self._page.capture.size[0]
        corners = [QPointF(x * scale, y * scale) for x, y in self._page.corners]
        colour = QColor("orange") if self._page.needs_review else QColor("lime")
        painter = QPainter(pixmap)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.setPen(QPen(colour, 3))
        painter.drawPolygon(QPolygonF(corners))
        painter.setBrush(colour)
        for corner in corners:
            painter.drawEllipse(corner, 6, 6)
        painter.end()
        self.setPixmap(pixmap)


class MainWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("QScan")
        self.session = Session()

        open_files_button = QPushButton("Open images…")
        open_files_button.clicked.connect(self.open_files)
        open_folder_button = QPushButton("Open folder…")
        open_folder_button.clicked.connect(self.open_folder)
        self.export_button = QPushButton("Export…")
        self.export_button.setEnabled(False)
        self.export_button.clicked.connect(self.export)
        self.status = QLabel()
        self.view = CaptureView()
        self.page_list = QListWidget()
        self.page_list.setMaximumWidth(260)
        self.page_list.currentRowChanged.connect(self._show_page_at)
        self.problems_title = QLabel()
        self.problems_panel = QListWidget()
        self.problems_panel.setMaximumHeight(120)

        buttons = QHBoxLayout()
        buttons.addWidget(open_files_button)
        buttons.addWidget(open_folder_button)
        buttons.addWidget(self.export_button)
        buttons.addStretch()
        pages = QHBoxLayout()
        pages.addWidget(self.page_list)
        pages.addWidget(self.view, stretch=1)
        layout = QVBoxLayout()
        layout.addLayout(buttons)
        layout.addLayout(pages, stretch=1)
        layout.addWidget(self.problems_title)
        layout.addWidget(self.problems_panel)
        layout.addWidget(self.status)
        central = QWidget()
        central.setLayout(layout)
        self.setCentralWidget(central)
        self._show_problems()

    def open_files(self) -> None:
        paths, _ = QFileDialog.getOpenFileNames(self, "Open images", "", IMAGE_FILTER)
        if paths:
            self._load(paths)

    def open_folder(self) -> None:
        folder = QFileDialog.getExistingDirectory(self, "Open folder")
        if folder:
            self._load([folder])

    def _load(self, paths: list[str]) -> None:
        result = self.session.load(paths)
        pages = self.session.detect()
        self.page_list.clear()
        for page in pages:
            item = QListWidgetItem(page.capture.path.name)
            if page.needs_review:
                item.setForeground(QColor("darkorange"))
                item.setToolTip(f"Needs Review: {page.reason}")
            self.page_list.addItem(item)
        if pages:
            self.page_list.setCurrentRow(0)
        else:
            self.view.show_page(None)
        self._show_problems()
        self.export_button.setEnabled(bool(pages or result.invalid_inputs))
        skipped = f", {len(result.invalid_inputs)} skipped" if result.invalid_inputs else ""
        self.status.setText(f"Loaded {len(pages)} image(s){skipped}")

    def _show_page_at(self, row: int) -> None:
        if 0 <= row < len(self.session.pages):
            self.view.show_page(self.session.pages[row])

    def _show_problems(self) -> None:
        lines = self.session.report_lines()
        self.problems_panel.clear()
        self.problems_panel.addItems(lines)
        self.problems_title.setText(f"Problems ({len(lines)})" if lines else "Problems: none")

    def export(self) -> None:
        folder = QFileDialog.getExistingDirectory(self, "Choose output folder")
        if not folder:
            return
        try:
            result = self.session.export(folder)
        except (OSError, ValueError) as error:
            QMessageBox.critical(self, "Export failed", str(error))
            return
        written = [f"{len(result.scan_paths)} image(s)", result.report_path.name]
        if result.pdf_path is not None:
            written.insert(1, result.pdf_path.name)
        self.status.setText(f"Exported {', '.join(written)} to {folder}")


def main() -> None:
    app = QApplication(sys.argv)
    window = MainWindow()
    window.resize(1000, 750)
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
