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


@dataclass(frozen=True)
class ExportPage:
    format: ExportFormat
    text: str
    rows: list[dict[str, Any]]
    version: int
    settled_until: str
    next_cursor: str | None


@dataclass
class SpendSummary:
    """Spend export totals and the first page's frozen settlement horizon."""

    settled_until: str
    debits: int = 0
    microcredits: int = 0
    plan_microcredits: int = 0
    free_review_microcredits: int = 0
    organization_microcredits: int = 0
    own_key_microcredits: int = 0

    @property
    def charged_microcredits(self) -> int:
        """Credit spend after subtracting the reported own-key tariff equivalent."""
        return self.microcredits - self.own_key_microcredits

    @classmethod
    def _from_first_page(cls, page: ExportPage) -> SpendSummary:
        summary = cls(settled_until=page.settled_until)
        summary._add_page(page)
        return summary

    def _add_page(self, page: ExportPage) -> None:
        if _horizon_key(self.settled_until) != _horizon_key(page.settled_until):
            raise ProoflineError(
                0,
                "urn:proofline:sdk:invalid-pagination",
                "The spend export's settlement horizon changed between pages.",
            )
        for row in page.rows:
            self.debits += _spend_integer(row, "debits")
            self.microcredits += _spend_integer(row, "microcredits")
            self.plan_microcredits += _spend_integer(row, "plan_microcredits", 0)
            self.free_review_microcredits += _spend_integer(row, "free_review_microcredits", 0)
            self.organization_microcredits += _spend_integer(row, "organization_microcredits", 0)
            self.own_key_microcredits += _spend_integer(row, "own_key_microcredits", 0)


def _horizon_key(horizon: str) -> tuple[datetime, str]:
    # datetime compares offsets but truncates fractional seconds after the sixth digit.
    remainder = re.search(r"[.,]\d{6}(\d+)", horizon)
    return datetime.fromisoformat(horizon), remainder[1].rstrip("0") if remainder else ""


def _spend_integer(row: dict[str, Any], field: str, default: int | None = None) -> int:
    value = row.get(field, default)
    if type(value) is not int:
        raise ProoflineError(
            200, "urn:proofline:sdk:invalid-response", f"The spend export requires integer {field}."
        )
    return value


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
