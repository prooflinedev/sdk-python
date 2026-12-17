"""Bounded export pages, with their original text and continuation metadata."""

from __future__ import annotations

import json
import re
from dataclasses import dataclass
from typing import Any, Literal

import httpx2

from ._csv import parse_csv
from ._transport import MAX_RESPONSE_BYTES, ProoflineError

ExportDataset = Literal["reviews", "finding_outcomes", "finding_validations", "spend", "findings"]
ExportFormat = Literal["csv", "ndjson"]

# Version 2 of the finding datasets adds code-lane rows. Version 1 stays accepted from servers
# that have not moved to version 2.
_VERSIONS: dict[str, tuple[str, ...]] = {"findings": ("1", "2"), "finding_validations": ("1", "2")}

# RFC3339 calendar-date form only: YYYY-MM-DDTHH:MM:SS[.fraction](Z|[+-]HH:MM).
_SETTLED_HORIZON = re.compile(
    r"(?P<year>[0-9]{4})-(?P<month>[0-9]{2})-(?P<day>[0-9]{2})[Tt]"
    r"(?P<hour>[0-9]{2}):(?P<minute>[0-9]{2}):(?P<second>[0-9]{2})"
    r"(?:\.[0-9]+)?"
    r"(?:[Zz]|[+-](?P<offset_hour>[0-9]{2}):(?P<offset_minute>[0-9]{2}))"
)


def _validate_settled_horizon(value: str) -> None:
    """Validate the supported RFC3339 calendar-date form for a settled horizon.

    Leap seconds (second 60) remain unsupported by the existing parser. RFC3339 permits
    them, but the API contract does not say whether this current cutoff can include one.
    The original value is preserved unchanged.
    """
    match = _SETTLED_HORIZON.fullmatch(value)
    if match is None:
        raise ValueError("Invalid export settled horizon.")

    year, month, day = (int(match[name]) for name in ("year", "month", "day"))
    hour, minute, second = (int(match[name]) for name in ("hour", "minute", "second"))
    leap_year = year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)
    month_days = (31, 29 if leap_year else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)
    if not 1 <= month <= 12 or not 1 <= day <= month_days[month - 1]:
        raise ValueError("Invalid export settled horizon.")
    if hour > 23 or minute > 59 or second > 59:
        raise ValueError("Invalid export settled horizon.")
    offset_hour = match["offset_hour"]
    offset_minute = match["offset_minute"]
    if offset_hour is not None and (int(offset_hour) > 23 or int(offset_minute) > 59):
        raise ValueError("Invalid export settled horizon.")


@dataclass(frozen=True)
class ExportPage:
    format: ExportFormat
    text: str
    rows: list[dict[str, Any]]
    version: int
    settled_until: str
    next_cursor: str | None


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
        _validate_settled_horizon(horizon)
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
