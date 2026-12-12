"""Revision-checked configuration updates that converge on a desired set of overrides."""

from __future__ import annotations

import json
from collections.abc import Iterable, Mapping
from dataclasses import dataclass
from random import uniform
from typing import Any

from . import _transport
from ._generated.models.configuration import Configuration
from ._generated.models.configuration_apply_receipt import ConfigurationApplyReceipt
from ._generated.models.configuration_patch import ConfigurationPatch
from ._generated.models.configuration_patch_set_type_0 import ConfigurationPatchSetType0
from ._generated.types import UNSET
from ._transport import ProoflineError, RevisionResponse

# A write that ends with one of these never reached a decision the client can
# see, so the identical request (same Idempotency-Key, If-Match and body) is
# sent again. The server answers an authorized retry with the original receipt.
_UNDECIDED_TYPES = frozenset(
    {"urn:proofline:sdk:transport-unavailable", "urn:proofline:sdk:timeout"}
)
_UNDECIDED_STATUSES = frozenset({429, 502, 503, 504})
_REVISION_MISMATCH = 412
_MAX_RETRY_DELAY = 8.0


@dataclass(frozen=True)
class ConfigurationUpdate:
    """The result of ``update_config`` or ``update_repo_config``.

    revision is the layer's opaque revision after the call: the receipt's
    revision when this call wrote, otherwise the revision of the last read.
    written is True only when the server confirmed a write from this call.
    patch is the minimal patch that was written, or None when every requested
    override was already in place. conflicts counts the writes that another
    writer's change refused with 412 before this call converged.
    """

    revision: str
    written: bool
    patch: ConfigurationPatch | None
    conflicts: int


def validate_request(
    set: Mapping[str, Any] | None,
    unset: Iterable[str] | None,
    max_conflicts: int,
    max_retries: int,
) -> tuple[dict[str, Any], list[str]]:
    """Check the caller's request before any network call and return a private deep copy."""

    for name, value in (("max_conflicts", max_conflicts), ("max_retries", max_retries)):
        if isinstance(value, bool) or not isinstance(value, int) or not 0 <= value <= 10:
            raise ValueError(f"{name} must be an integer from 0 to 10.")
    if isinstance(unset, str):
        raise ValueError("Pass unset as a collection of setting keys, not one string.")
    desired = dict(set or {})
    removed = list(dict.fromkeys(unset or ()))
    if not desired and not removed:
        raise ValueError("Pass at least one setting key to set or unset.")
    for key in (*desired, *removed):
        if not isinstance(key, str) or not key:
            raise ValueError("Setting keys must be nonempty strings.")
    both = sorted(desired.keys() & removed)
    if both:
        raise ValueError(f"A setting key cannot be both set and unset: {', '.join(both)}.")
    for key, value in desired.items():
        try:
            desired[key] = _snapshot(value)
        except (TypeError, ValueError):
            raise ValueError(f"The value for {key} is not JSON.") from None
    return desired, removed


def _snapshot(value: object) -> Any:
    # A JSON round trip copies every nested list and object. Every attempt,
    # including a resend under the same Idempotency-Key, then serializes the
    # value as it was at the call, even if the caller changes it meanwhile.
    return json.loads(json.dumps(value, allow_nan=False))


def _canonical(value: object) -> str:
    # JSON equality: 1 and True differ, and key order in objects does not matter.
    return json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False)


def remaining_changes(
    read: RevisionResponse[Configuration], desired: Mapping[str, Any], removed: Iterable[str]
) -> ConfigurationPatch | None:
    """The smallest patch that moves the read's overrides to the desired state.

    Only the layer's own overrides are compared. An inherited effective value
    that already equals a desired value still gets an override, because an
    override pins the value where inheritance would follow later changes.
    """

    overrides = read.body.overrides
    if not isinstance(overrides, dict):
        raise _transport.invalid_response()
    changed = {
        key: value
        for key, value in desired.items()
        if key not in overrides or _canonical(overrides[key]) != _canonical(value)
    }
    cleared = [key for key in removed if key in overrides]
    if not changed and not cleared:
        return None
    return ConfigurationPatch(
        set_=ConfigurationPatchSetType0.from_dict(changed) if changed else UNSET,
        unset=cleared if cleared else UNSET,
    )


def if_match(read: RevisionResponse[Configuration]) -> str:
    """The exact quoted revision for If-Match: the ETag, or the quoted body revision."""

    revision = read.body.revision
    if not isinstance(revision, str) or not revision:
        raise _transport.invalid_response()
    return read.etag if read.etag else f'"{revision}"'


def unchanged(read: RevisionResponse[Configuration], conflicts: int) -> ConfigurationUpdate:
    return ConfigurationUpdate(read.body.revision, False, None, conflicts)


def written(
    receipt: RevisionResponse[ConfigurationApplyReceipt], patch: ConfigurationPatch, conflicts: int
) -> ConfigurationUpdate:
    revision = receipt.body.revision
    if not isinstance(revision, str) or not revision:
        raise _transport.invalid_response()
    return ConfigurationUpdate(revision, True, patch, conflicts)


def undecided(error: ProoflineError) -> bool:
    """Whether a write may or may not have been applied, so resending it is the only way to know."""

    if error.status == 0:
        return error.type in _UNDECIDED_TYPES
    return error.status in _UNDECIDED_STATUSES


def revision_mismatch(error: ProoflineError) -> bool:
    return error.status == _REVISION_MISMATCH


def retry_delay(retry: int) -> float:
    """Exponential backoff with jitter, so parallel CI jobs do not resend in lockstep."""

    return min(_MAX_RETRY_DELAY, float(2**retry)) * uniform(0.5, 1.0)
