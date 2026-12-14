"""Revision-checked updates for organization inbox notification defaults."""

from __future__ import annotations

from dataclasses import dataclass
from random import uniform
from typing import Any, Literal, TypeAlias, cast
from uuid import UUID

from . import _transport
from ._generated.models.notification_default import NotificationDefault
from ._generated.models.notification_default_patch import NotificationDefaultPatch
from ._generated.models.notification_defaults import NotificationDefaults
from ._generated.models.notification_kind_type_0 import NotificationKindType0
from ._generated.types import Unset
from ._transport import ProoflineError, RevisionResponse

NotificationKindLiteral: TypeAlias = Literal[
    "ANSWER_READY",
    "CREDITS_LOW",
    "DEPLOYMENT_GATE",
    "DEPLOYMENT_OUTCOME",
    "DEPLOY_REGRESSION",
    "EVIDENCE_RECHECK",
    "FIX_OFFERED",
    "FIX_RECHECK_FAILED",
    "INTEGRATION_BROKEN",
    "INVESTIGATION_RESULT",
    "LATENT_RISK_FOUND",
    "REVIEW_PUBLISHED",
    "REVIEW_UPDATED",
    "SETUP_TASK_OPENED",
    "SPEND_LIMIT_REACHED",
    "TERRAFORM_OUTCOME",
    "TERRAFORM_REQUEST",
    "TERRAFORM_RETRY",
    "TOPUP_FAILED",
    "TRIAL_ENDING",
    "WEEKLY_SUMMARY",
]
NotificationKind: TypeAlias = NotificationKindLiteral | NotificationKindType0

_CONST_KINDS = frozenset(
    {
        "ANSWER_READY",
        "CREDITS_LOW",
        "DEPLOY_REGRESSION",
        "EVIDENCE_RECHECK",
        "FIX_OFFERED",
        "FIX_RECHECK_FAILED",
        "INTEGRATION_BROKEN",
        "INVESTIGATION_RESULT",
        "LATENT_RISK_FOUND",
        "SETUP_TASK_OPENED",
        "SPEND_LIMIT_REACHED",
        "TOPUP_FAILED",
        "TRIAL_ENDING",
        "WEEKLY_SUMMARY",
    }
)
_ENUM_KINDS = frozenset(member.value for member in NotificationKindType0)
_KNOWN_KINDS = _CONST_KINDS | _ENUM_KINDS

_UNDECIDED_TYPES = frozenset(
    {"urn:proofline:sdk:transport-unavailable", "urn:proofline:sdk:timeout"}
)
_UNDECIDED_STATUSES = frozenset({429, 502, 503, 504})
_REVISION_MISMATCH = 412
_MAX_RETRY_DELAY = 8.0


@dataclass(frozen=True)
class NotificationDefaultUpdate:
    """The result of ``update_notification_default``.

    defaults holds the latest ``NotificationDefaults`` snapshot, revision its
    opaque revision, and etag the strong quoted validator for a follow-up
    If-Match header. enabled is the organization's saved override for kind
    (True, False, or None when cleared so catalog_default applies), while
    effective_enabled resolves None against catalog_default. written is True
    only when this call completed a PATCH, and conflicts counts 412 responses
    handled before converging.
    """

    defaults: NotificationDefaults
    revision: str
    etag: str
    kind: str
    enabled: bool | None
    effective_enabled: bool | None
    written: bool
    conflicts: int


def _bound(name: str, value: object) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or type(value) is not int:
        raise ValueError(f"{name} must be an integer from 0 to 10.")
    if not 0 <= value <= 10:
        raise ValueError(f"{name} must be an integer from 0 to 10.")
    return value


def validate_request(
    organization_id: object,
    kind: object,
    enabled: object,
    max_conflicts: object,
    max_retries: object,
) -> tuple[str, bool | None, NotificationDefaultPatch, int, int]:
    """Validate arguments before any network request and build the wire patch."""

    if not isinstance(organization_id, UUID):
        raise ValueError("organization_id must be a UUID.")
    if isinstance(kind, NotificationKindType0):
        canonical_kind: str = kind.value
    elif type(kind) is str:
        canonical_kind = kind
    else:
        raise ValueError("Unknown notification kind.")
    if canonical_kind not in _KNOWN_KINDS:
        raise ValueError("Unknown notification kind.")
    if enabled is not None and (not isinstance(enabled, bool) or type(enabled) is not bool):
        raise ValueError("Notification default enabled must be True, False or None.")
    conflict_limit = _bound("max_conflicts", max_conflicts)
    retry_limit = _bound("max_retries", max_retries)

    wire_kind: Any = (
        NotificationKindType0(canonical_kind) if canonical_kind in _ENUM_KINDS else canonical_kind
    )
    patch = NotificationDefaultPatch(kind=wire_kind, enabled=enabled)
    return canonical_kind, enabled, patch, conflict_limit, retry_limit


def _etagc(token: str) -> bool:
    return bool(token) and all(
        ch == "!" or "#" <= ch <= "~" or 0x80 <= ord(ch) <= 0xFF for ch in token
    )


def _strong_etag(etag: str | None, revision: str) -> str:
    if etag is not None:
        if not isinstance(etag, str):
            raise _transport.invalid_response()
        trimmed = etag.strip()
        if len(trimmed) < 3 or trimmed[0] != '"' or trimmed[-1] != '"' or not _etagc(trimmed[1:-1]):
            raise _transport.invalid_response()
        return trimmed
    if not _etagc(revision):
        raise _transport.invalid_response()
    return f'"{revision}"'


def inspect_snapshot(
    response: RevisionResponse[NotificationDefaults],
    target_kind: str,
) -> tuple[NotificationDefaults, str, str, tuple[bool | None, bool] | None]:
    """Validate a read or write response and locate target_kind's state."""

    body = response.body
    if not isinstance(body, NotificationDefaults):
        raise _transport.invalid_response()
    revision = body.revision
    if type(revision) is not str or not revision:
        raise _transport.invalid_response()
    etag = _strong_etag(response.etag, revision)
    entries = body.defaults
    if not isinstance(entries, list):
        raise _transport.invalid_response()

    seen: set[str] = set()
    matched: tuple[bool | None, bool] | None = None
    for item in entries:
        if not isinstance(item, NotificationDefault):
            raise _transport.invalid_response()
        if not isinstance(item.kind, str):
            raise _transport.invalid_response()
        item_kind = item.kind.value if isinstance(item.kind, NotificationKindType0) else item.kind
        if not item_kind or item_kind in seen:
            raise _transport.invalid_response()
        seen.add(item_kind)
        if type(item.catalog_default) is not bool:
            raise _transport.invalid_response()
        raw_enabled = None if isinstance(item.enabled, Unset) else item.enabled
        if raw_enabled is not None and type(raw_enabled) is not bool:
            raise _transport.invalid_response()
        if item_kind == target_kind:
            effective = item.catalog_default if raw_enabled is None else raw_enabled
            matched = (cast(bool | None, raw_enabled), effective)

    return body, revision, etag, matched


def converged_result(
    response: RevisionResponse[NotificationDefaults],
    target_kind: str,
    desired: bool | None,
    conflicts: int,
) -> tuple[NotificationDefaultUpdate | None, str]:
    """Return an unchanged update if target_kind already matches desired, else If-Match."""

    body, revision, etag, matched = inspect_snapshot(response, target_kind)
    if matched is not None and matched[0] == desired:
        return (
            NotificationDefaultUpdate(
                defaults=body,
                revision=revision,
                etag=etag,
                kind=target_kind,
                enabled=matched[0],
                effective_enabled=matched[1],
                written=False,
                conflicts=conflicts,
            ),
            etag,
        )
    return None, etag


def written_result(
    response: RevisionResponse[NotificationDefaults],
    target_kind: str,
    desired: bool | None,
    conflicts: int,
) -> NotificationDefaultUpdate:
    """Validate a PATCH response and confirm target_kind recorded desired."""

    body, revision, etag, matched = inspect_snapshot(response, target_kind)
    if matched is None or matched[0] != desired:
        raise _transport.invalid_response()
    return NotificationDefaultUpdate(
        defaults=body,
        revision=revision,
        etag=etag,
        kind=target_kind,
        enabled=matched[0],
        effective_enabled=matched[1],
        written=True,
        conflicts=conflicts,
    )


def undecided(error: ProoflineError) -> bool:
    """Whether a PATCH may or may not have committed, requiring an idempotent resend."""

    if error.status == 0:
        return error.type in _UNDECIDED_TYPES
    return error.status in _UNDECIDED_STATUSES


def revision_mismatch(error: ProoflineError) -> bool:
    return error.status == _REVISION_MISMATCH


def retry_delay(retry: int) -> float:
    """Bounded jittered backoff before resending an undecided PATCH."""

    delay = min(_MAX_RETRY_DELAY, float(2**retry)) * uniform(0.5, 1.0)
    _transport.require_retry_budget(delay)
    return delay
