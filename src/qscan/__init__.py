"""QScan processing package. Its public face is the Session; it never imports PySide6."""

from ._load import SUPPORTED_EXTENSIONS
from .model import Capture, ExportResult, InvalidInput, LoadResult, Page
from .session import Session

__all__ = ["SUPPORTED_EXTENSIONS", "Capture", "ExportResult", "InvalidInput", "LoadResult", "Page", "Session"]
