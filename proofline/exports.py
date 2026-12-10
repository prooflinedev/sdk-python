"""Bounded export pages, with their original text and continuation metadata."""

from __future__ import annotations

import json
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


SPEND_FUNDING_FIELDS = (
    "free_review_microcredits",
    "organization_microcredits",
    "own_key_microcredits",
    "plan_microcredits",
)


@dataclass(frozen=True)
class SpendSummary:
    """Debit and microcredit totals summed across a bounded spend export.

    microcredits is the original total. own_key_microcredits is the tariff
    equivalent of work run on the organization's own provider key, which is not
    credit spend; credit_microcredits subtracts it. The four funding columns
    report what paid for the debits and add up to microcredits.
    """

    debits: int
    microcredits: int
    own_key_microcredits: int
    free_review_microcredits: int
    organization_microcredits: int
    plan_microcredits: int
    settled_until: str
    pages: int

    @property
    def credit_microcredits(self) -> int:
        """The total after subtracting the own-key equivalent."""
        return self.microcredits - self.own_key_microcredits


def _spend_amount(row: dict[str, Any], field: str) -> int:
    value = row.get(field, 0)
    if isinstance(value, bool) or not isinstance(value, int) or value < 0:
        raise ProoflineError(
            0, "urn:proofline:sdk:invalid-response", "The spend export row is invalid."
        )
    return value


class SpendAccumulator:
    """Sums spend rows page by page, refusing partial or unsettled totals."""

    def __init__(self) -> None:
        self.debits = 0
        self.microcredits = 0
        self.own_key_microcredits = 0
        self.free_review_microcredits = 0
        self.organization_microcredits = 0
        self.plan_microcredits = 0
        self.settled_until: str | None = None
        self.pages = 0

    def add_page(self, page: ExportPage) -> None:
        if page.format != "ndjson":
            raise ProoflineError(
                0,
                "urn:proofline:sdk:invalid-response",
                "A spend summary needs NDJSON export pages.",
            )
        if self.settled_until is None:
            self.settled_until = page.settled_until
        elif page.settled_until != self.settled_until:
            raise ProoflineError(
                0,
                "urn:proofline:sdk:unsettled-export",
                "The spend export's settlement cutoff changed between pages.",
            )
        self.pages += 1
        for row in page.rows:
            if not isinstance(row, dict):
                raise ProoflineError(
                    0, "urn:proofline:sdk:invalid-response", "The spend export row is invalid."
                )
            debits = _spend_amount(row, "debits")
            microcredits = _spend_amount(row, "microcredits")
            funding = {field: _spend_amount(row, field) for field in SPEND_FUNDING_FIELDS}
            if sum(funding.values()) != microcredits:
                raise ProoflineError(
                    0,
                    "urn:proofline:sdk:invalid-response",
                    "The spend export row's funding does not add up to its total.",
                )
            self.debits += debits
            self.microcredits += microcredits
            for field, amount in funding.items():
                setattr(self, field, getattr(self, field) + amount)

    def summary(self) -> SpendSummary:
        if self.settled_until is None:
            raise ProoflineError(
                0, "urn:proofline:sdk:invalid-response", "The spend export returned no page."
            )
        return SpendSummary(
            debits=self.debits,
            microcredits=self.microcredits,
            own_key_microcredits=self.own_key_microcredits,
            free_review_microcredits=self.free_review_microcredits,
            organization_microcredits=self.organization_microcredits,
            plan_microcredits=self.plan_microcredits,
            settled_until=self.settled_until,
            pages=self.pages,
        )
