"""Small sync and async facades over the generated review operations."""

from __future__ import annotations

from .._transport import ProoflineError
from ..exports import (
    _FRACTION,
    _NAIVE_INSTANT,
    _RFC3339,
    ExportDataset,
    ExportFormat,
    ExportGroupBy,
    ExportPage,
)
from ..notifications import NotificationDefaultUpdate, NotificationKind
from ..outcomes import ReviewOutcome
from . import _async, _sync
from ._types import AgentSessionPrompt, FindingFixPrompt, ReviewFilters, ReviewRoutingView

__all__ = [
    "AgentSessionPrompt",
    "AsyncProoflineClient",
    "ExportDataset",
    "ExportFormat",
    "ExportGroupBy",
    "ExportPage",
    "FRACTION",
    "FindingFixPrompt",
    "NAIVE_INSTANT",
    "NotificationDefaultUpdate",
    "NotificationKind",
    "ProoflineClient",
    "ProoflineError",
    "RFC3339",
    "ReviewFilters",
    "ReviewOutcome",
    "ReviewRoutingView",
]

# Kept on proofline.client for backwards compatibility with existing module imports.
RFC3339 = _RFC3339
NAIVE_INSTANT = _NAIVE_INSTANT
FRACTION = _FRACTION


class ProoflineClient(
    _sync.ExportMethods,
    _sync.WaitMethods,
    _sync.RequestMethods,
    _sync.FindingMethods,
    _sync.NotificationMethods,
):
    """Synchronous typed HTTP operations.

    Name resolution, connection, TLS and socket operations stop at the configured
    HTTP timeout and at a wait deadline.
    """


class AsyncProoflineClient(
    _async.ExportMethods,
    _async.WaitMethods,
    _async.RequestMethods,
    _async.FindingMethods,
    _async.NotificationMethods,
):
    """Asynchronous typed HTTP operations for asyncio and Trio."""
