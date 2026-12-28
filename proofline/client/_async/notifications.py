"""Revision-checked notification defaults for the asynchronous client."""

from __future__ import annotations

from uuid import UUID, uuid4

from anyio import sleep as async_sleep

from ... import _transport, notifications
from ..._transport import ProoflineError
from ...notifications import NotificationDefaultUpdate, NotificationKind
from .base import BaseClient


class NotificationMethods(BaseClient):
    async def update_notification_default(
        self,
        organization_id: UUID,
        kind: NotificationKind,
        enabled: bool | None,
        *,
        max_conflicts: int = 3,
        max_retries: int = 2,
    ) -> NotificationDefaultUpdate:
        """Converge one organization inbox notification default on ``enabled``.

        Behaves asynchronously as ``ProoflineClient.update_notification_default``.
        """

        canonical_kind, desired, patch, conflict_limit, retry_limit = (
            notifications.validate_request(
                organization_id, kind, enabled, max_conflicts, max_retries
            )
        )
        conflicts = 0
        while True:
            current = await self.get_notification_defaults(organization_id)
            unchanged, if_match = notifications.converged_result(
                current, canonical_kind, desired, conflicts
            )
            if unchanged is not None:
                return unchanged
            key = str(uuid4())
            retry = 0
            while True:
                try:
                    updated = await self.patch_notification_defaults(
                        organization_id,
                        body=patch,
                        if_match=if_match,
                        idempotency_key=key,
                    )
                except _transport.RetryDeadlineExceeded:
                    raise
                except ProoflineError as error:
                    if notifications.undecided(error) and retry < retry_limit:
                        await async_sleep(notifications.retry_delay(retry))
                        retry += 1
                        continue
                    if notifications.revision_mismatch(error) and conflicts < conflict_limit:
                        conflicts += 1
                        break
                    raise
                return notifications.written_result(updated, canonical_kind, desired, conflicts)
