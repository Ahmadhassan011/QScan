"""Loading Captures from files and folders. Internal: the Session is the public seam."""

import re
from collections.abc import Iterable
from pathlib import Path

import cv2
import numpy as np

from .model import Capture, InvalidInput, LoadResult

SUPPORTED_EXTENSIONS = frozenset({".jpg", ".jpeg", ".png", ".bmp", ".tiff", ".tif", ".webp"})


def natural_key(path: Path) -> tuple[list[int | str], str]:
    """Sort key for natural filename order: `img2` before `img10`, case ignored.

    The full path breaks ties between equal names in different folders.
    """
    # re.split with a capturing group alternates text and digits, starting with
    # text, so two keys always compare str with str and int with int.
    parts = re.split(r"(\d+)", path.name)
    key: list[int | str] = [int(part) if i % 2 else part.casefold() for i, part in enumerate(parts)]
    return key, str(path)


def _expand(paths: Iterable[str | Path]) -> tuple[list[Path], list[InvalidInput]]:
    """Each folder becomes the files directly inside it; duplicates are dropped.

    A folder that cannot be listed becomes an Invalid Input.
    """
    expanded: dict[Path, Path] = {}
    unreadable = []
    for path in map(Path, paths):
        if path.is_dir():
            try:
                members = [p for p in path.iterdir() if p.is_file()]
            except OSError as error:
                unreadable.append(InvalidInput(path, f"Cannot open the folder ({error.strerror or error})"))
                continue
        else:
            members = [path]
        for member in members:
            expanded.setdefault(member.resolve(), member)
    return list(expanded.values()), unreadable


def _read(path: Path) -> Capture | InvalidInput:
    """Decode one file as a Capture, applying its EXIF orientation, or explain why not."""
    if not path.exists():
        return InvalidInput(path, "File not found")
    if path.suffix.lower() not in SUPPORTED_EXTENSIONS:
        return InvalidInput(path, f"Unsupported file type '{path.suffix or '(none)'}'")
    try:
        data = np.fromfile(path, np.uint8)  # imdecode, unlike imread, accepts non-ASCII paths
    except OSError as error:
        return InvalidInput(path, f"Cannot open the file ({error.strerror or error})")
    try:
        # IMREAD_COLOR applies the EXIF orientation for every supported format.
        image = cv2.imdecode(data, cv2.IMREAD_COLOR) if data.size else None
    except cv2.error:
        image = None
    if image is None:
        return InvalidInput(path, "Cannot be read as an image (the file is empty, corrupt or not an image)")
    return Capture(path=path, image=image)


def load_captures(paths: Iterable[str | Path]) -> LoadResult:
    files, invalid_inputs = _expand(paths)
    captures = []
    for path in files:
        item = _read(path)
        if isinstance(item, Capture):
            captures.append(item)
        else:
            invalid_inputs.append(item)
    captures.sort(key=lambda capture: natural_key(capture.path))
    invalid_inputs.sort(key=lambda invalid_input: natural_key(invalid_input.path))
    return LoadResult(captures=captures, invalid_inputs=invalid_inputs)
