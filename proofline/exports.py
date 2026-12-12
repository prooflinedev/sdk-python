"""Bounded export pages, with their original text and continuation metadata."""

from __future__ import annotations

import json
import re
from dataclasses import dataclass
from datetime import datetime
from typing import Any, Literal

import httpx2

from ._csv import parse_csv
from ._transport import MAX_RESPONSE_BYTES, ProoflineError

ExportDataset = Literal["reviews", "finding_outcomes", "finding_validations", "spend", "findings"]
ExportFormat = Literal["csv", "ndjson"]

# Version 2 of the finding datasets adds code-lane rows. Version 1 stays accepted from servers
# that have not moved to version 2.
_VERSIONS: dict[str, tuple[str, ...]] = {"findings": ("1", "2"), "finding_validations": ("1", "2")}

# RFC3339 calendar-date form only: YYYY-MM-DDTHH:MM:SS[.fffffffff](Z|[+-]HH:MM)
# ISO week dates, compact format, missing seconds, offset seconds, and
# space separators are rejected.
_SETTLED_HORIZON = re.compile(
    r"^[0-9]{4}-[0-9]{2}-[0-9]{2}[Tt]"
    r"[0-9]{2}:[0-9]{2}:[0-9]{2}(?:\.[0-9]+)?"
    r"(?:[Zz]|[+-](?:[01][0-9]|2[0-3]):[0-5][0-9])$"
)


def _validate_settled_horizon(value: str) -> None:
    """Validate that the export settled horizon is a strict RFC3339 timestamp.

    Raises ValueError if the value does not match the documented RFC3339 calendar-date
    form with explicit timezone (Z or ±HH:MM). The original string is preserved unchanged
    for valid responses; this function only validates syntax and calendar/time values.
    """
    if _SETTLED_HORIZON.fullmatch(value) is None:
        raise ValueError("Invalid export settled horizon.")
    # Normalize Z/z to +00:00 for fromisoformat, which doesn't accept Z.
    normalized = value[:-1] + "+00:00" if value.endswith(("Z", "z")) else value
    parsed = datetime.fromisoformat(normalized)
    if parsed.tzinfo is None:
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
