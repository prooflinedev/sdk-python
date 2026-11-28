"""Read local coverage reports safely and validate them before upload."""

from __future__ import annotations

import json
import os
import re
import stat
from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path

from ._generated.models.coverage_upload_request import CoverageUploadRequest
from ._generated.models.uploaded_report import UploadedReport

MAX_REPORTS = 50
MAX_BODY_BYTES = 30 * 1024 * 1024
_COMMIT_SHA_RE = re.compile(r"\A[0-9a-f]{40}\Z")


@dataclass(frozen=True)
class CoverageFile:
    """A coverage report on disk paired with an optional uploaded report name."""

    path: str | os.PathLike[str]
    name: str | None = None


def _validate_report_name(name: str) -> str:
    segments = name.split("/")
    if (
        not name
        or "\\" in name
        or "\0" in name
        or ":" in segments[0]
        or any(segment in ("", ".", "..") for segment in segments)
    ):
        raise ValueError(f"Coverage report name {name!r} must be a relative path inside root.")
    return name


def _default_report_name(candidate: Path, base_root: Path) -> str:
    # Check both lexical containment (for absent paths) and resolved realpath (symlinks).
    lexical = Path(os.path.abspath(candidate))
    if not lexical.is_relative_to(base_root):
        raise ValueError(
            f"Coverage report name {str(candidate)!r} must be a relative path inside root."
        )
    if candidate.exists() or candidate.is_symlink():
        resolved = candidate.resolve()
        if not resolved.is_relative_to(base_root):
            raise ValueError(
                f"Coverage report name {str(candidate)!r} must be a relative path inside root."
            )
    return _validate_report_name(lexical.relative_to(base_root).as_posix())


def read_coverage_files(
    tested_sha: str,
    files: Sequence[str | os.PathLike[str] | CoverageFile],
    *,
    root: str | os.PathLike[str] | None = None,
) -> CoverageUploadRequest:
    """Read coverage files from disk into an upload request without altering bytes.

    Validates the commit SHA, 1..50 report count, relative POSIX report names,
    unique names, regular files, UTF-8 decoding (keeping BOM and CRLF verbatim),
    and the 30 MiB serialized JSON limit before sending any request.
    """
    if not isinstance(tested_sha, str) or not _COMMIT_SHA_RE.fullmatch(tested_sha):
        raise ValueError("tested_sha must be a full 40-character lowercase commit SHA.")
    if isinstance(files, (str, bytes, os.PathLike)) or not isinstance(files, Sequence):
        raise TypeError("files must be a sequence of report paths or CoverageFile entries.")
    if not 1 <= len(files) <= MAX_REPORTS:
        raise ValueError(f"Upload 1 to {MAX_REPORTS} coverage reports.")

    base_root = (Path.cwd() if root is None else Path(root)).resolve()
    planned: list[tuple[Path, str]] = []
    for entry in files:
        if isinstance(entry, CoverageFile):
            raw_path = Path(entry.path)
            candidate = raw_path if raw_path.is_absolute() else base_root / raw_path
            if entry.name is not None:
                if not isinstance(entry.name, str):
                    raise TypeError("CoverageFile.name must be a string when set.")
                name = _validate_report_name(entry.name)
            else:
                name = _default_report_name(candidate, base_root)
        elif isinstance(entry, (str, os.PathLike)):
            raw_path = Path(entry)
            candidate = raw_path if raw_path.is_absolute() else base_root / raw_path
            name = _default_report_name(candidate, base_root)
        else:
            raise TypeError("Each entry in files must be a path or CoverageFile.")
        planned.append((candidate, name))

    seen_names: set[str] = set()
    for _, name in planned:
        if name in seen_names:
            raise ValueError("Coverage report names must be unique.")
        seen_names.add(name)

    total_bytes = 0
    for file_path, name in planned:
        file_stat = file_path.stat()
        if not stat.S_ISREG(file_stat.st_mode):
            raise ValueError(f"Coverage report {name} must be a regular file.")
        total_bytes += file_stat.st_size
        if total_bytes > MAX_BODY_BYTES:
            raise ValueError("Coverage reports exceed the 30 MiB upload limit.")

    reports: list[UploadedReport] = []
    for file_path, name in planned:
        raw = file_path.read_bytes()
        try:
            content = raw.decode("utf-8")
        except UnicodeDecodeError as error:
            raise ValueError(f"Coverage report {name} is not UTF-8 text.") from error
        reports.append(UploadedReport(name=name, content=content))

    request = CoverageUploadRequest(tested_sha=tested_sha, reports=reports)
    if len(json.dumps(request.to_dict()).encode("utf-8")) > MAX_BODY_BYTES:
        raise ValueError("Coverage reports exceed the 30 MiB upload limit.")
    return request
