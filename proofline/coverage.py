"""Read coverage report files from disk into a validated upload request."""

from __future__ import annotations

import errno
import json
import os
import stat
from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path, PureWindowsPath
from string import hexdigits
from typing import TypeAlias

from ._generated.models.coverage_upload_request import CoverageUploadRequest
from ._generated.models.uploaded_report import UploadedReport

MAX_REPORTS = 50
MAX_BODY_BYTES = 30 * 1024 * 1024

CoveragePath: TypeAlias = str | os.PathLike[str]


@dataclass(frozen=True, slots=True)
class CoverageFile:
    """A coverage report path on disk with an optional server-recorded name."""

    path: CoveragePath
    name: str | None = None


CoverageFileInput: TypeAlias = CoveragePath | CoverageFile


@dataclass(frozen=True, slots=True)
class _PreparedFile:
    raw_path: str
    logical_path: Path
    name: str


@dataclass(frozen=True, slots=True)
class _PreparedCoverageUpload:
    tested_sha: str
    logical_root: Path
    files: tuple[_PreparedFile, ...]


def _path_text(value: object, label: str) -> str:
    if not isinstance(value, (str, os.PathLike)):
        raise TypeError(f"{label} must be a str or os.PathLike[str].")
    raw = os.fspath(value)
    if not isinstance(raw, str):
        raise TypeError(f"{label} must be a str path, not bytes.")
    if "\x00" in raw:
        raise ValueError(f"{label} cannot contain NUL bytes.")
    return raw


def _within_root(target: Path, root: Path) -> bool:
    return target != root and target.is_relative_to(root)


def _report_name(name: str) -> str:
    segments = name.split("/")
    windows = PureWindowsPath(name)
    if (
        not name
        or "\x00" in name
        or "\\" in name
        or os.path.isabs(name)
        or windows.is_absolute()
        or windows.drive != ""
        or any(segment in ("", ".", "..") for segment in segments)
    ):
        raise ValueError(
            f"Coverage report name {name!r} must be a relative POSIX path inside root."
        )
    return name


def _prepare_coverage_files(
    tested_sha: str,
    files: Sequence[CoverageFileInput],
    *,
    root: CoveragePath | None = None,
) -> _PreparedCoverageUpload:
    if (
        not isinstance(tested_sha, str)
        or len(tested_sha) != 40
        or any(character not in hexdigits for character in tested_sha)
    ):
        raise ValueError("tested_sha must be a full 40-character hexadecimal commit SHA.")
    if isinstance(files, (str, bytes, bytearray, memoryview, os.PathLike)) or not isinstance(
        files, Sequence
    ):
        raise TypeError("files must be a sequence of report paths or CoverageFile entries.")
    entries = tuple(files)
    if not 1 <= len(entries) <= MAX_REPORTS:
        raise ValueError(f"Upload 1 to {MAX_REPORTS} coverage reports.")

    root_text = os.getcwd() if root is None else _path_text(root, "root")
    logical_root = Path(os.path.abspath(root_text))

    prepared: list[_PreparedFile] = []
    seen_names: set[str] = set()
    for entry in entries:
        if isinstance(entry, CoverageFile):
            raw_path = _path_text(entry.path, "CoverageFile.path")
            if entry.name is not None and not isinstance(entry.name, str):
                raise TypeError("CoverageFile.name must be a str or None.")
            explicit_name = entry.name
        else:
            raw_path = _path_text(entry, "files entry")
            explicit_name = None

        if not raw_path:
            raise ValueError("Coverage report path must be inside root.")
        logical_path = Path(os.path.abspath(os.path.join(logical_root, raw_path)))
        if not _within_root(logical_path, logical_root):
            raise ValueError(f"Coverage report path {raw_path!r} must be inside root.")

        default_name = logical_path.relative_to(logical_root).as_posix()
        name = _report_name(explicit_name if explicit_name is not None else default_name)
        if name in seen_names:
            raise ValueError(f"Coverage report names must be unique; {name!r} is duplicated.")
        seen_names.add(name)
        prepared.append(_PreparedFile(raw_path=raw_path, logical_path=logical_path, name=name))

    return _PreparedCoverageUpload(
        tested_sha=tested_sha,
        logical_root=logical_root,
        files=tuple(prepared),
    )


def _read_regular_file(path: Path, name: str, remaining_budget: int) -> bytes:
    flags = (
        os.O_RDONLY
        | getattr(os, "O_BINARY", 0)
        | getattr(os, "O_NONBLOCK", 0)
        | getattr(os, "O_NOFOLLOW", 0)
    )
    fd = os.open(path, flags)
    try:
        info = os.fstat(fd)
        if stat.S_ISDIR(info.st_mode):
            raise IsADirectoryError(errno.EISDIR, os.strerror(errno.EISDIR), str(path))
        if not stat.S_ISREG(info.st_mode):
            raise ValueError(f"Coverage report {name!r} must be a regular file.")
        if info.st_size > remaining_budget:
            raise ValueError("Coverage reports exceed the 30 MiB upload limit.")
        chunks: list[bytes] = []
        total = 0
        while True:
            chunk = os.read(fd, min(65_536, remaining_budget - total + 1))
            if not chunk:
                break
            total += len(chunk)
            if total > remaining_budget:
                raise ValueError("Coverage reports exceed the 30 MiB upload limit.")
            chunks.append(chunk)
        return b"".join(chunks)
    finally:
        os.close(fd)


def _read_prepared_coverage_files(prepared: _PreparedCoverageUpload) -> CoverageUploadRequest:
    real_root = Path(os.path.realpath(prepared.logical_root, strict=True))
    if not real_root.is_dir():
        raise NotADirectoryError(
            errno.ENOTDIR, os.strerror(errno.ENOTDIR), str(prepared.logical_root)
        )

    resolved_files: list[tuple[_PreparedFile, Path]] = []
    for item in prepared.files:
        real_path = Path(os.path.realpath(item.logical_path, strict=True))
        if not _within_root(real_path, real_root):
            raise ValueError(f"Coverage report path {item.raw_path!r} must be inside root.")
        resolved_files.append((item, real_path))

    # Report bytes alone can exceed the 30 MiB body limit; bound reads on open descriptors
    # so oversized or non-regular files fail before allocating full buffers.
    remaining_budget = MAX_BODY_BYTES
    reports: list[UploadedReport] = []
    for item, real_path in resolved_files:
        raw = _read_regular_file(real_path, item.name, remaining_budget)
        remaining_budget -= len(raw)
        try:
            # Strict UTF-8 keeps a leading BOM intact so content matches the written file.
            content = raw.decode("utf-8")
        except UnicodeDecodeError:
            raise ValueError(f"Coverage report {item.name!r} is not UTF-8 text.") from None
        reports.append(UploadedReport(name=item.name, content=content))

    request = CoverageUploadRequest(tested_sha=prepared.tested_sha, reports=reports)
    # Match httpx2's compact UTF-8 JSON encoding used by upload_coverage_reports.
    wire = json.dumps(
        request.to_dict(),
        ensure_ascii=False,
        separators=(",", ":"),
        allow_nan=False,
    ).encode("utf-8")
    if len(wire) > MAX_BODY_BYTES:
        raise ValueError("Coverage reports exceed the 30 MiB upload limit.")
    return request


def read_coverage_files(
    tested_sha: str,
    files: Sequence[CoverageFileInput],
    *,
    root: CoveragePath | None = None,
) -> CoverageUploadRequest:
    """Read coverage reports from disk into a validated upload request.

    Each report defaults its recorded name to its POSIX path relative to ``root``
    (the current working directory when omitted), unless wrapped in ``CoverageFile``
    with an explicit ``name``. Refuses abbreviated SHAs, counts outside 1..50,
    duplicate or escaping paths and names, non-regular or non-UTF-8 files, and
    serialized JSON bodies exceeding 30 MiB with ``ValueError`` before any network
    call. Filesystem errors such as missing files propagate unchanged as ``OSError``.
    """
    prepared = _prepare_coverage_files(tested_sha, files, root=root)
    return _read_prepared_coverage_files(prepared)
