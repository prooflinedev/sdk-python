"""Bounded export pages, with their original text and continuation metadata."""

from __future__ import annotations

import json
import re
from dataclasses import dataclass, fields
from datetime import UTC, datetime, timedelta, timezone
from typing import Any, Literal

import httpx2

from ._csv import parse_csv
from ._transport import MAX_RESPONSE_BYTES, ProoflineError

ExportDataset = Literal["reviews", "finding_outcomes", "finding_validations", "spend", "findings"]
ExportFormat = Literal["csv", "ndjson"]

# Version 2 of the finding datasets adds code-lane rows. Version 1 stays accepted from servers
# that have not moved to version 2.
_VERSIONS: dict[str, tuple[str, ...]] = {"findings": ("1", "2"), "finding_validations": ("1", "2")}

# The export API reads a window of at most 31 days.
EXPORT_WINDOW = timedelta(days=31)
# RFC 3339 date-time with a required offset. Fractions stop at microseconds so every window
# boundary is exact in datetime arithmetic; the fields are parsed here rather than by
# datetime.fromisoformat, which also accepts ISO 8601 forms the export API does not.
_RFC3339 = re.compile(
    r"(\d{4})-(\d{2})-(\d{2})[Tt](\d{2}):(\d{2}):(\d{2})(?:\.(\d{1,6}))?"
    r"(?:([Zz])|([+-])(\d{2}):(\d{2}))",
    re.ASCII,
)


@dataclass(frozen=True)
class ExportPage:
    format: ExportFormat
    text: str
    rows: list[dict[str, Any]]
    version: int
    settled_until: str
    next_cursor: str | None


@dataclass(frozen=True)
class ExportWindow:
    """One request window [from_time, to_time) of an export range, as sent to the API."""

    from_time: str
    to_time: str


@dataclass(frozen=True)
class ExportRangePage(ExportPage):
    """An export page and the window of the range it was read from."""

    window: ExportWindow


def _instant(value: object, name: str) -> datetime:
    match = _RFC3339.fullmatch(value) if isinstance(value, str) else None
    try:
        if match is None:
            raise ValueError
        year, month, day, hour, minute, second = (int(part) for part in match.groups()[:6])
        microsecond = int(match[7].ljust(6, "0")) if match[7] else 0
        offset = timedelta(0)
        if not match[8]:
            if int(match[11]) > 59:
                raise ValueError
            offset = timedelta(hours=int(match[10]), minutes=int(match[11]))
            if match[9] == "-":
                offset = -offset
        instant = datetime(
            year, month, day, hour, minute, second, microsecond, tzinfo=timezone(offset)
        )
        return instant.astimezone(UTC)
    except (ValueError, OverflowError):
        raise ValueError(
            f"{name} must be an RFC 3339 date-time with an offset, such as "
            "2026-10-01T00:00:00Z, with at most microsecond precision."
        ) from None


def _utc_text(instant: datetime) -> str:
    timespec = "microseconds" if instant.microsecond else "seconds"
    return instant.isoformat(timespec=timespec).replace("+00:00", "Z")


def export_windows(
    dataset: str, from_time: str, to_time: str, max_windows: int
) -> tuple[ExportWindow, ...]:
    """Split [from_time, to_time) into consecutive windows the export API accepts.

    Every window but the last spans exactly 31 days. The first window starts at from_time and
    the last ends at to_time, both exactly as written; each boundary between windows is one UTC
    string used as one window's end and the next window's start, so no instant is read twice or
    skipped.
    """
    if dataset == "finding_outcomes":
        # Its rows are groups counted over the whole request window, so groups read from
        # separate windows are not totals for the range.
        raise ValueError(
            "finding_outcomes groups rows per window and cannot be split into a range; "
            "read one window of at most 31 days with iter_export_pages."
        )
    if (
        isinstance(max_windows, bool)
        or not isinstance(max_windows, int)
        or not 1 <= max_windows <= 1_000
    ):
        raise ValueError("Export ranges require max_windows 1..1000.")
    start = _instant(from_time, "from_time")
    end = _instant(to_time, "to_time")
    if end <= start:
        raise ValueError("to_time must be later than from_time.")
    needed = -((start - end) // EXPORT_WINDOW)
    if needed > max_windows:
        raise ValueError(
            f"The export range needs {needed} windows of 31 days, more than "
            f"max_windows={max_windows}."
        )
    windows: list[ExportWindow] = []
    window_from = from_time
    for index in range(1, needed):
        boundary = _utc_text(start + index * EXPORT_WINDOW)
        windows.append(ExportWindow(window_from, boundary))
        window_from = boundary
    windows.append(ExportWindow(window_from, to_time))
    return tuple(windows)


def range_page(page: ExportPage, window: ExportWindow) -> ExportRangePage:
    values = {field.name: getattr(page, field.name) for field in fields(ExportPage)}
    return ExportRangePage(**values, window=window)


def decode_export(
    response: httpx2.Response, format: ExportFormat, dataset: ExportDataset
) -> ExportPage:
    try:
        if len(response.content) > MAX_RESPONSE_BYTES:
            raise ValueError
        media = "text/csv" if format == "csv" else "application/x-ndjson"
        version = response.headers.get("x-proofline-export-version")
        if response.headers.get("content-type", "").split(";")[0].strip().lower() != media or (
            version not in _VERSIONS.get(dataset, ("1",))
        ):
            raise ValueError
        horizon = response.headers["x-proofline-export-settled-until"]
        if datetime.fromisoformat(horizon.replace("Z", "+00:00")).tzinfo is None:
            raise ValueError
        text = response.content.decode("utf-8")
        if format == "csv":
            records = parse_csv(text)
            columns = records.pop(0)
            if len(set(columns)) != len(columns) or any(
                len(row) != len(columns) for row in records
            ):
                raise ValueError
            rows = [dict(zip(columns, row, strict=True)) for row in records]
        else:
            rows = [json.loads(line) for line in text.split("\n") if line.strip()]
        if any(
            not isinstance(row, dict) or str(row.get("dataset_version")) != version for row in rows
        ):
            raise ValueError
        return ExportPage(
            format,
            text,
            rows,
            int(version),
            horizon,
            response.headers.get("x-proofline-export-next-cursor"),
        )
    except (ValueError, KeyError, IndexError, UnicodeError):
        raise ProoflineError(
            response.status_code,
            "urn:proofline:sdk:invalid-response",
            "The export body or metadata is invalid.",
        ) from None
