"""QScan processing package. Its public face is the Session; it never imports PySide6."""

from .model import Capture, ExportResult, Page
from .session import Session

__all__ = ["Capture", "ExportResult", "Page", "Session"]
