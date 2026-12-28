"""Configuration and argument checks shared by both clients."""

from __future__ import annotations

import math
from datetime import timedelta
from string import hexdigits
from typing import Any, cast, get_args
from urllib.parse import quote
from uuid import UUID

import httpx2
from pydantic import SecretStr

from .. import _transport
from .._generated.client import AuthenticatedClient
from .._generated.types import Response
from .._transport import path_uuid, validate_path_number
from ..exports import ExportDataset, ExportGroupBy, _parse_export_instant
from ._types import (
    ReviewFilters,
    T,
    _AgentSessionPromptModels,
    _FindingFixPromptModels,
    _ReviewRoutingModels,
)


def _decoded(
    response: Response[Any],
    expected: type[T] | _ReviewRoutingModels | _FindingFixPromptModels | _AgentSessionPromptModels,
) -> T:
    if not isinstance(response.parsed, expected):
        raise _transport.invalid_response()
    return cast(T, response.parsed)


def _finite_seconds(value: object) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)


def _configuration(
    token: str | SecretStr | None, base_url: str, timeout: float
) -> AuthenticatedClient:
    if not _finite_seconds(timeout) or timeout <= 0:
        raise ValueError("The HTTP timeout must be a finite positive number of seconds.")
    return AuthenticatedClient(
        base_url=_transport.base_url(base_url),
        token=_transport.token_value(token),
        timeout=httpx2.Timeout(timeout),
    )


def _review_url(base_url: str, organization_id: UUID, review_id: UUID) -> str:
    return (
        f"{base_url}/orgs/by-id/{quote(str(organization_id), safe='')}"
        f"/reviews/{quote(str(review_id), safe='')}"
    )


def _ascii_control(character: str) -> bool:
    return ord(character) < 32 or ord(character) == 127


def _review_coordinate(field: str, value: object) -> None:
    if (
        not isinstance(value, str)
        or not value.strip()
        or value in (".", "..")
        or any(_ascii_control(c) for c in value)
    ):
        raise ValueError(
            f"{field} must be a nonblank string without ASCII control characters "
            "and cannot be '.' or '..'."
        )


def _review_filters(filters: ReviewFilters | None) -> ReviewFilters:
    """Return a validated copy, so the caller's filters stay unchanged."""
    if filters is None:
        return {}
    cursor = filters.get("cursor")
    if cursor is not None and (
        not isinstance(cursor, str)
        or not cursor
        or any(c.isspace() or _ascii_control(c) for c in cursor)
    ):
        raise ValueError("cursor must be a nonempty string without whitespace or ASCII controls.")
    limit = filters.get("limit")
    if limit is not None:
        validate_path_number("limit", limit, maximum=100)
    checked = filters.copy()
    repository = filters.get("repository")
    if repository is not None:
        checked["repository"] = path_uuid("repository", repository)
    environment = filters.get("environment")
    if environment is not None:
        checked["environment"] = path_uuid("environment", environment)
    return checked


def _page_limits(page_size: int, max_pages: int, max_items: int) -> None:
    for value, maximum in ((page_size, 100), (max_pages, 1_000), (max_items, 100_000)):
        if isinstance(value, bool) or not isinstance(value, int) or not 1 <= value <= maximum:
            raise ValueError(
                "Pagination requires page_size 1..100, max_pages 1..1000, max_items 1..100000."
            )


def _head_commit(value: str | None) -> None:
    # Only a full SHA names one exact commit; a branch or an abbreviation does not.
    if value is not None and (
        not isinstance(value, str)
        or len(value) not in (40, 64)
        or any(character not in hexdigits for character in value)
    ):
        raise ValueError("The head commit must be a full 40 or 64 character hexadecimal SHA.")


def _export_page_limit(max_pages: int) -> None:
    if isinstance(max_pages, bool) or not isinstance(max_pages, int) or not 1 <= max_pages <= 1_000:
        raise ValueError("Export pagination requires max_pages 1..1000.")


def _export_dataset(dataset: str) -> None:
    datasets = get_args(ExportDataset)
    if dataset not in datasets:
        raise ValueError(f"Unknown export dataset {dataset!r}. Use one of: {', '.join(datasets)}.")


def _export_group_by(dataset: ExportDataset, group_by: str) -> None:
    if dataset != "finding_outcomes":
        raise ValueError("group_by is only supported for finding_outcomes.")
    groups = get_args(ExportGroupBy)
    if group_by not in groups:
        raise ValueError(f"Unknown export group_by {group_by!r}. Use one of: {', '.join(groups)}.")


def _export_window(from_time: str, to_time: str) -> None:
    start, start_nanos = _parse_export_instant(from_time, "from")
    end, end_nanos = _parse_export_instant(to_time, "to")
    if end < start or (end == start and end_nanos <= start_nanos):
        raise ValueError("Export windows must end after they start.")
    span_micros = (end - start) // timedelta(microseconds=1)
    span_nanos = span_micros * 1_000 + end_nanos - start_nanos
    if span_nanos > 31 * 86_400 * 1_000_000_000:
        raise ValueError("Export windows cover at most 31 days.")
