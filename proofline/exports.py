"""Bounded export pages, with their original text and continuation metadata."""

from __future__ import annotations

import json
import re
from dataclasses import dataclass
from datetime import datetime
from io import StringIO
from typing import Any, Literal

import httpx2

from ._csv import MAX_CSV_RECORDS, parse_csv
from ._transport import MAX_RESPONSE_BYTES, ProoflineError

ExportDataset = Literal["reviews", "finding_outcomes", "finding_validations", "spend", "findings"]
ExportFormat = Literal["csv", "ndjson"]
ExportGroupBy = Literal["repository", "environment", "risk_domain", "severity", "subject_kind"]

# Version 2 of the finding datasets adds code-lane rows. Version 1 stays accepted from servers
# that have not moved to version 2.
_VERSIONS: dict[str, tuple[str, ...]] = {"findings": ("1", "2"), "finding_validations": ("1", "2")}
MAX_EXPORT_ROWS = MAX_CSV_RECORDS - 1

# RFC3339 only: a calendar date, a time, and an explicit offset. ISO week dates
# (2026-W50-4T00:00:00Z) and other ISO 8601 forms are not accepted here.
_RFC3339 = re.compile(
    r"\d{4}-\d{2}-\d{2}[Tt]\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:[Zz]|[+-](?:[01]\d|2[0-3]):[0-5]\d)",
    re.ASCII,
)
_NAIVE_INSTANT = re.compile(r"\d{4}-\d{2}-\d{2}[Tt]\d{2}:\d{2}:\d{2}(?:\.\d+)?", re.ASCII)
_FRACTION = re.compile(r"\.(\d+)", re.ASCII)

# The server refuses a longer cursor.
_MAX_CURSOR_BYTES = 8_192


def _parse_export_instant(value: str, name: str) -> tuple[datetime, int]:
    if (
        not isinstance(value, str)
        or len(value) > 64
        or not (_RFC3339.fullmatch(value) or _NAIVE_INSTANT.fullmatch(value))
    ):
        raise ValueError(f"Export {name} must be an RFC3339 timestamp.")
    if _NAIVE_INSTANT.fullmatch(value):
        raise ValueError(f"Export {name} must include a timezone.")
    # datetime keeps only microseconds. Carry the remaining nanoseconds
    # separately so window comparisons stay exact.
    fraction = _FRACTION.search(value)
    digits = fraction.group(1) if fraction else ""
    extra = int(digits[6:9].ljust(3, "0")) if len(digits) > 6 else 0
    parsable = value
    if fraction is not None and len(digits) > 6:
        parsable = f"{value[: fraction.start()]}.{digits[:6]}{value[fraction.end() :]}"
    try:
        instant = datetime.fromisoformat(parsable.replace("z", "Z").replace("Z", "+00:00"))
    except ValueError:
        raise ValueError(f"Export {name} must be an RFC3339 timestamp.") from None
    return instant, extra


def _export_cursor(cursor: object) -> None:
    # The message never repeats the cursor, which is signed server state.
    if (
        not isinstance(cursor, str)
        or not cursor
        or any(ord(character) <= 0x20 or ord(character) == 0x7F for character in cursor)
        or len(cursor.encode("utf-8")) > _MAX_CURSOR_BYTES
    ):
        raise ValueError(
            "Export cursor must be a non-empty string of at most 8192 bytes "
            "without whitespace or control characters."
        )


@dataclass(frozen=True)
class ExportPage:
    format: ExportFormat
    text: str
    rows: list[dict[str, Any]]
    version: int
    settled_until: str
    next_cursor: str | None


def _refuse_constant(literal: str) -> None:
    # json.loads accepts bare NaN, Infinity and -Infinity, which are not JSON.
    raise ValueError(f"{literal} is not valid JSON.")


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
        _parse_export_instant(horizon, "settled-until")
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
            rows = []
            for line in StringIO(text):
                if not line.strip():
                    continue
                if len(rows) >= MAX_EXPORT_ROWS:
                    raise ValueError("NDJSON export has too many rows.")
                rows.append(json.loads(line, parse_constant=_refuse_constant))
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
