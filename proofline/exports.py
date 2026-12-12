"""Bounded export pages, with their original text, continuation metadata and typed rows."""

from __future__ import annotations

import json
import re
from collections.abc import Callable, Mapping
from dataclasses import dataclass
from datetime import datetime
from typing import Any, Generic, Literal, TypeAlias, TypeVar, cast, overload
from uuid import UUID

import httpx2

from ._csv import parse_csv
from ._generated.models.finding_outcomes_drilldown import FindingOutcomesDrilldown
from ._generated.models.finding_outcomes_export_row import FindingOutcomesExportRow
from ._generated.models.finding_outcomes_fixed_evidence import FindingOutcomesFixedEvidence
from ._generated.models.finding_outcomes_outcome import FindingOutcomesOutcome
from ._generated.models.finding_outcomes_post_merge_outcome import FindingOutcomesPostMergeOutcome
from ._generated.models.finding_validations_export_row import FindingValidationsExportRow
from ._generated.models.findings_export_row import FindingsExportRow
from ._generated.models.reviews_export_row import ReviewsExportRow
from ._generated.models.spend_export_row import SpendExportRow
from ._generated.types import Unset
from ._transport import MAX_RESPONSE_BYTES, ProoflineError

ExportDataset = Literal["reviews", "finding_outcomes", "finding_validations", "spend", "findings"]
ExportFormat = Literal["csv", "ndjson"]
ExportRow: TypeAlias = (
    ReviewsExportRow
    | FindingsExportRow
    | FindingOutcomesExportRow
    | FindingValidationsExportRow
    | SpendExportRow
)
RowT = TypeVar("RowT", bound=ExportRow)

# Version 2 of the finding datasets adds code-lane rows. Version 1 stays accepted from servers
# that have not moved to version 2.
_VERSIONS: dict[str, tuple[str, ...]] = {"findings": ("1", "2"), "finding_validations": ("1", "2")}
_DATASETS: frozenset[str] = frozenset(
    ("reviews", "finding_outcomes", "finding_validations", "spend", "findings")
)
_RFC3339_INSTANT = re.compile(
    r"\d{4}-\d{2}-\d{2}[Tt]\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:[Zz]|[+-](?:[01]\d|2[0-3]):[0-5]\d)"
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
class TypedExportPage(Generic[RowT]):
    """One NDJSON export page whose rows are validated against the dataset's OpenAPI schema."""

    format: Literal["ndjson"]
    text: str
    rows: list[RowT]
    version: int
    settled_until: str
    next_cursor: str | None


def _invalid_export_response(status: int = 200) -> ProoflineError:
    return ProoflineError(
        status,
        "urn:proofline:sdk:invalid-response",
        "The export body or metadata is invalid.",
    )


def _is_int(value: object) -> bool:
    return type(value) is int


def _is_int_or_unset(value: object) -> bool:
    return isinstance(value, Unset) or type(value) is int


def _is_optional_int(value: object) -> bool:
    return value is None or isinstance(value, Unset) or type(value) is int


def _is_optional_str(value: object) -> bool:
    return value is None or isinstance(value, Unset) or isinstance(value, str)


def _is_optional_uuid(value: object) -> bool:
    return value is None or isinstance(value, Unset) or isinstance(value, UUID)


def _normalize_rfc3339_instant(value: object, key: str) -> str:
    if not isinstance(value, str) or _RFC3339_INSTANT.fullmatch(value) is None:
        raise TypeError(f"invalid timestamp field {key}")
    if value.endswith("z"):
        value = f"{value[:-1]}Z"
    if value[10] == "t":
        value = f"{value[:10]}T{value[11:]}"
    return value


def _with_normalized_instants(
    row: Mapping[str, Any], required: tuple[str, ...], optional: tuple[str, ...] = ()
) -> Mapping[str, Any]:
    updates: dict[str, str] = {}
    for key in required:
        raw = row.get(key)
        normalized = _normalize_rfc3339_instant(raw, key)
        if normalized != raw:
            updates[key] = normalized
    for key in optional:
        if key in row and row[key] is not None:
            raw = row[key]
            normalized = _normalize_rfc3339_instant(raw, key)
            if normalized != raw:
                updates[key] = normalized
    if not updates:
        return row
    return {**row, **updates}


def _is_aware_datetime(value: object) -> bool:
    return (
        isinstance(value, datetime) and value.tzinfo is not None and value.utcoffset() is not None
    )


def _is_optional_datetime(value: object) -> bool:
    return value is None or isinstance(value, Unset) or _is_aware_datetime(value)


def _is_valid_drilldown(drilldown: FindingOutcomesDrilldown) -> bool:
    return (
        isinstance(drilldown.group_key, str)
        and (
            drilldown.outcome is None
            or isinstance(drilldown.outcome, Unset)
            or isinstance(drilldown.outcome, FindingOutcomesOutcome)
        )
        and (
            drilldown.post_merge is None
            or isinstance(drilldown.post_merge, Unset)
            or isinstance(drilldown.post_merge, FindingOutcomesPostMergeOutcome)
        )
    )


def _is_valid_fixed_evidence(evidence: object) -> bool:
    if evidence is None or isinstance(evidence, Unset):
        return True
    if not isinstance(evidence, FindingOutcomesFixedEvidence):
        return False
    return (
        _is_int(evidence.code_changed)
        and _is_int(evidence.reply_only)
        and _is_int(evidence.verified)
    )


def _validate_reviews_row(row: Mapping[str, Any]) -> ReviewsExportRow:
    normalized = _with_normalized_instants(row, ("created_at",), ("completed_at",))
    parsed = ReviewsExportRow.from_dict(normalized)
    if (
        not _is_int(parsed.dataset_version)
        or not _is_aware_datetime(parsed.created_at)
        or not isinstance(parsed.trigger_origin, str)
        or not _is_optional_datetime(parsed.completed_at)
        or not _is_optional_int(parsed.github_repository_id)
        or not _is_optional_int(parsed.pull_request_number)
        or not _is_optional_int(parsed.run_number)
        or not _is_optional_uuid(parsed.repository_id)
        or not _is_optional_str(parsed.base_commit_sha)
        or not _is_optional_str(parsed.head_commit_sha)
        or not _is_optional_str(parsed.repository_full_name)
    ):
        raise TypeError("invalid reviews export row fields")
    return parsed


def _validate_findings_row(row: Mapping[str, Any]) -> FindingsExportRow:
    normalized = _with_normalized_instants(row, ("created_at",))
    evidence_refs = row.get("evidence_refs")
    if not isinstance(evidence_refs, list) or any(
        not isinstance(ref, Mapping) for ref in evidence_refs
    ):
        raise TypeError("invalid findings evidence_refs")
    parsed = FindingsExportRow.from_dict(normalized)
    if (
        not _is_int(parsed.dataset_version)
        or not _is_aware_datetime(parsed.created_at)
        or not isinstance(parsed.claim, str)
        or not isinstance(parsed.impact, str)
        or not isinstance(parsed.risk_domain, str)
        or not _is_optional_uuid(parsed.environment_id)
        or not _is_optional_str(parsed.remediation)
        or not _is_optional_uuid(parsed.repository_id)
        or not _is_optional_uuid(parsed.series_id)
        or any(not isinstance(ref.id, str) for ref in parsed.evidence_refs)
    ):
        raise TypeError("invalid findings export row fields")
    return parsed


def _require_mapping_list_items(
    items: object, nested_keys: tuple[str, ...], *, optional_keys: tuple[str, ...] = ()
) -> None:
    if not isinstance(items, list):
        raise TypeError("expected list of mapping objects")
    for item in items:
        if not isinstance(item, Mapping):
            raise TypeError("expected mapping element")
        for key in nested_keys:
            if not isinstance(item.get(key), Mapping):
                raise TypeError(f"expected mapping for {key}")
        for key in optional_keys:
            if key in item and item[key] is not None and not isinstance(item[key], Mapping):
                raise TypeError(f"expected optional mapping for {key}")


def _validate_finding_outcomes_row(row: Mapping[str, Any]) -> FindingOutcomesExportRow:
    normalized = _with_normalized_instants(row, ("from", "to"))
    code_changed = row.get("code_changed")
    outcomes = row.get("outcomes")
    post_merge = row.get("post_merge")
    if (
        not isinstance(code_changed, Mapping)
        or not isinstance(code_changed.get("drilldown"), Mapping)
        or not isinstance(post_merge, Mapping)
    ):
        raise TypeError("invalid finding_outcomes nested mappings")
    _require_mapping_list_items(
        outcomes, ("drilldown", "validation_sources"), optional_keys=("evidence",)
    )
    _require_mapping_list_items(post_merge.get("outcomes"), ("drilldown",))
    parsed = FindingOutcomesExportRow.from_dict(normalized)
    if (
        not _is_int(parsed.dataset_version)
        or not _is_aware_datetime(parsed.from_)
        or not _is_aware_datetime(parsed.to)
        or not _is_int(parsed.external_validation_denominator)
        or not _is_int(parsed.published)
        or not _is_int(parsed.code_changed.count)
        or not _is_valid_drilldown(parsed.code_changed.drilldown)
        or not isinstance(parsed.key, str)
        or not isinstance(parsed.name, str)
        or not isinstance(parsed.limitations, list)
        or any(not isinstance(item, str) for item in parsed.limitations)
        or not _is_int(parsed.post_merge.judged)
        or any(
            not _is_int(item.count) or not _is_valid_drilldown(item.drilldown)
            for item in parsed.post_merge.outcomes
        )
        or any(
            not _is_int(item.count)
            or not _is_valid_drilldown(item.drilldown)
            or not _is_valid_fixed_evidence(item.evidence)
            or not _is_int(item.validation_sources.console)
            or not _is_int(item.validation_sources.github_reply)
            or not _is_int(item.validation_sources.proofline)
            for item in parsed.outcomes
        )
    ):
        raise TypeError("invalid finding_outcomes export row fields")
    return parsed


def _validate_finding_validations_row(row: Mapping[str, Any]) -> FindingValidationsExportRow:
    normalized = _with_normalized_instants(row, ("created_at",), ("expires_at",))
    parsed = FindingValidationsExportRow.from_dict(normalized)
    if (
        not _is_int(parsed.dataset_version)
        or not _is_aware_datetime(parsed.created_at)
        or not _is_optional_int(parsed.actor_github_user_id)
        or not _is_optional_str(parsed.actor_login)
        or not _is_optional_uuid(parsed.actor_user_id)
        or not _is_optional_uuid(parsed.environment_id)
        or not _is_optional_datetime(parsed.expires_at)
        or not _is_optional_uuid(parsed.repository_id)
    ):
        raise TypeError("invalid finding_validations export row fields")
    return parsed


def _validate_spend_row(row: Mapping[str, Any]) -> SpendExportRow:
    normalized = _with_normalized_instants(row, ("day",))
    parsed = SpendExportRow.from_dict(normalized)
    if (
        not _is_int(parsed.dataset_version)
        or not _is_aware_datetime(parsed.day)
        or not _is_int(parsed.debits)
        or not _is_int(parsed.microcredits)
        or not _is_int_or_unset(parsed.free_review_microcredits)
        or not _is_int_or_unset(parsed.organization_microcredits)
        or not _is_int_or_unset(parsed.own_key_microcredits)
        or not _is_int_or_unset(parsed.plan_microcredits)
        or not _is_optional_str(parsed.account)
        or not _is_optional_str(parsed.transport)
    ):
        raise TypeError("invalid spend export row fields")
    return parsed


_ROW_DECODERS: dict[str, Callable[[Mapping[str, Any]], ExportRow]] = {
    "reviews": _validate_reviews_row,
    "findings": _validate_findings_row,
    "finding_outcomes": _validate_finding_outcomes_row,
    "finding_validations": _validate_finding_validations_row,
    "spend": _validate_spend_row,
}


@overload
def decode_export_row(dataset: Literal["reviews"], row: Mapping[str, Any]) -> ReviewsExportRow: ...


@overload
def decode_export_row(
    dataset: Literal["findings"], row: Mapping[str, Any]
) -> FindingsExportRow: ...


@overload
def decode_export_row(
    dataset: Literal["finding_outcomes"], row: Mapping[str, Any]
) -> FindingOutcomesExportRow: ...


@overload
def decode_export_row(
    dataset: Literal["finding_validations"], row: Mapping[str, Any]
) -> FindingValidationsExportRow: ...


@overload
def decode_export_row(dataset: Literal["spend"], row: Mapping[str, Any]) -> SpendExportRow: ...


@overload
def decode_export_row(dataset: ExportDataset, row: Mapping[str, Any]) -> ExportRow: ...


def decode_export_row(dataset: ExportDataset, row: Mapping[str, Any]) -> ExportRow:
    """Decode one NDJSON export row dict into its generated OpenAPI model."""
    if dataset not in _DATASETS:
        raise ValueError("Unknown export dataset.")
    if not isinstance(row, Mapping):
        raise _invalid_export_response()
    decoder = _ROW_DECODERS[dataset]
    try:
        parsed = decoder(row)
    except (KeyError, TypeError, ValueError, AttributeError):
        raise _invalid_export_response() from None
    if str(parsed.dataset_version) not in _VERSIONS.get(dataset, ("1",)):
        raise _invalid_export_response()
    return parsed


@overload
def decode_typed_export_page(
    page: ExportPage, dataset: Literal["reviews"]
) -> TypedExportPage[ReviewsExportRow]: ...


@overload
def decode_typed_export_page(
    page: ExportPage, dataset: Literal["findings"]
) -> TypedExportPage[FindingsExportRow]: ...


@overload
def decode_typed_export_page(
    page: ExportPage, dataset: Literal["finding_outcomes"]
) -> TypedExportPage[FindingOutcomesExportRow]: ...


@overload
def decode_typed_export_page(
    page: ExportPage, dataset: Literal["finding_validations"]
) -> TypedExportPage[FindingValidationsExportRow]: ...


@overload
def decode_typed_export_page(
    page: ExportPage, dataset: Literal["spend"]
) -> TypedExportPage[SpendExportRow]: ...


def decode_typed_export_page(page: ExportPage, dataset: ExportDataset) -> TypedExportPage[Any]:
    """Decode an NDJSON `ExportPage` into typed OpenAPI row models.

    CSV pages retain raw string cells and are refused here because CSV cannot
    unambiguously distinguish empty strings from null values on nullable text columns.
    """
    if dataset not in _DATASETS:
        raise ValueError("Unknown export dataset.")
    if page.format != "ndjson":
        raise ValueError(
            "Typed export row decoding requires format='ndjson'; CSV pages retain string cells."
        )
    typed_rows = [decode_export_row(dataset, row) for row in page.rows]
    if any(row.dataset_version != page.version for row in typed_rows):
        raise _invalid_export_response()
    return TypedExportPage(
        "ndjson",
        page.text,
        cast(list[Any], typed_rows),
        page.version,
        page.settled_until,
        page.next_cursor,
    )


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
        raise _invalid_export_response(response.status_code) from None
