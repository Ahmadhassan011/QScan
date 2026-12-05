"""Minimal QScan window: open one Capture, see its detected Page, export the Scan and PDF."""

import sys

import numpy as np
from PySide6.QtCore import QPointF, Qt
from PySide6.QtGui import QColor, QImage, QPainter, QPen, QPixmap, QPolygonF
from PySide6.QtWidgets import (
    QApplication,
    QFileDialog,
    QHBoxLayout,
    QLabel,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from qscan import Page, Session

IMAGE_FILTER = "Images (*.jpg *.jpeg *.png *.JPG *.JPEG *.PNG)"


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
        super().__init__("Open an image to begin")
        self.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.setMinimumSize(640, 480)
        self._page: Page | None = None

    def show_page(self, page: Page) -> None:
        self._page = page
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

        open_button = QPushButton("Open image…")
        open_button.clicked.connect(self.open_capture)
        self.export_button = QPushButton("Export…")
        self.export_button.setEnabled(False)
        self.export_button.clicked.connect(self.export)
        self.status = QLabel()
        self.view = CaptureView()

        buttons = QHBoxLayout()
        buttons.addWidget(open_button)
        buttons.addWidget(self.export_button)
        buttons.addStretch()
        layout = QVBoxLayout()
        layout.addLayout(buttons)
        layout.addWidget(self.view, stretch=1)
        layout.addWidget(self.status)
        central = QWidget()
        central.setLayout(layout)
        self.setCentralWidget(central)

    def open_capture(self) -> None:
        path, _ = QFileDialog.getOpenFileName(self, "Open image", "", IMAGE_FILTER)
        if not path:
            return
        try:
            self.session.load([path])
        except ValueError as error:
            QMessageBox.warning(self, "Invalid Input", str(error))
            return
        (page,) = self.session.detect()
        self.view.show_page(page)
        self.status.setText(f"Needs Review: {page.reason}" if page.needs_review else "Page detected")
        self.export_button.setEnabled(True)

    def export(self) -> None:
        folder = QFileDialog.getExistingDirectory(self, "Choose output folder")
        if not folder:
            return
        try:
            result = self.session.export(folder)
        except (OSError, ValueError) as error:
            QMessageBox.critical(self, "Export failed", str(error))
            return
        names = ", ".join(p.name for p in [*result.scan_paths, result.pdf_path])
        self.status.setText(f"Exported {names} to {folder}")


def main() -> None:
    app = QApplication(sys.argv)
    window = MainWindow()
    window.resize(1000, 750)
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
