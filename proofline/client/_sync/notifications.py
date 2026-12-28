"""Revision-checked notification defaults for the synchronous client."""

from __future__ import annotations

from time import sleep
from uuid import UUID, uuid4

from ... import _transport, notifications
from ..._transport import ProoflineError
from ...notifications import NotificationDefaultUpdate, NotificationKind
from .base import BaseClient


class NotificationMethods(BaseClient):
    def update_notification_default(
        self,
        organization_id: UUID,
        kind: NotificationKind,
        enabled: bool | None,
        *,
        max_conflicts: int = 3,
        max_retries: int = 2,
    ) -> NotificationDefaultUpdate:
        """Converge one organization inbox notification default on ``enabled``.

        Reads the current defaults and their strong ETag, skipping the write
        when ``kind`` already has ``enabled`` saved (or is already cleared when
        ``enabled`` is None). Otherwise sends ``PATCH`` with ``If-Match`` and a
        fresh UUIDv4 ``Idempotency-Key``.

        A 412 means another writer changed the defaults first: the defaults are
        re-read and checked again, up to ``max_conflicts`` times. A write whose
        outcome is undecided (429, 502, 503, 504, or a transport/timeout error)
        is resent with the identical ``Idempotency-Key`` and ``If-Match``, up
        to ``max_retries`` times.
        """

        canonical_kind, desired, patch, conflict_limit, retry_limit = (
            notifications.validate_request(
                organization_id, kind, enabled, max_conflicts, max_retries
            )
        )
        conflicts = 0
        while True:
            current = self.get_notification_defaults(organization_id)
            unchanged, if_match = notifications.converged_result(
                current, canonical_kind, desired, conflicts
            )
            if unchanged is not None:
                return unchanged
            key = str(uuid4())
            retry = 0
            while True:
                try:
                    updated = self.patch_notification_defaults(
                        organization_id,
                        body=patch,
                        if_match=if_match,
                        idempotency_key=key,
                    )
                except _transport.RetryDeadlineExceeded:
                    raise
                except ProoflineError as error:
                    if notifications.undecided(error) and retry < retry_limit:
                        sleep(notifications.retry_delay(retry))
                        retry += 1
                        continue
                    if notifications.revision_mismatch(error) and conflicts < conflict_limit:
                        conflicts += 1
                        break
                    raise
                return notifications.written_result(updated, canonical_kind, desired, conflicts)
