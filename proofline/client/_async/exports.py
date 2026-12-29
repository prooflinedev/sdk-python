"""Export pages for the asynchronous client."""

from __future__ import annotations

from collections.abc import AsyncIterator
from uuid import UUID

import httpx2
from anyio import sleep as async_sleep

from ... import _transport
from ..._transport import ProoflineError, path_uuid
from ...exports import (
    ExportDataset,
    ExportFormat,
    ExportGroupBy,
    ExportPage,
    _export_cursor,
    decode_export,
)
from .._pagination import _export_next_cursor, _export_pages_exhausted, _export_retry_delay
from .._validation import _export_dataset, _export_group_by, _export_page_limit, _export_window
from .base import BaseClient


class ExportMethods(BaseClient):
    async def export_reviews(
        self,
        organization_id: UUID | str,
        dataset: ExportDataset,
        *,
        from_time: str,
        to_time: str,
        format: ExportFormat = "ndjson",
        cursor: str | None = None,
        group_by: ExportGroupBy | None = None,
    ) -> ExportPage:
        """Read one export page. Pass ``next_cursor`` as ``cursor`` and keep the same filters.

        This requires the PR automation private beta on GitHub.com and GitHub Enterprise Server
        or Merge request automation on GitLab. Without access, the API returns 403
        ``private_beta_required``.

        An organization administrator can open the Proofline console and go to
        Settings → Workspace → General & Notifications → Private beta.
        If the list is collapsed, select **Show features in private beta**.
        Select **Request access** for **PR automation** on GitHub.com and GitHub Enterprise Server
        or **Merge request automation** on GitLab.
        """
        organization_id = path_uuid("organization_id", organization_id)
        _export_dataset(dataset)
        if format not in ("csv", "ndjson"):
            raise ValueError("Export format must be csv or ndjson.")
        _export_window(from_time, to_time)
        params = {"from": from_time, "to": to_time, "format": format}
        if cursor is not None:
            _export_cursor(cursor)
            params["cursor"] = cursor
        if group_by is not None:
            _export_group_by(dataset, group_by)
            params["group_by"] = group_by
        try:
            response = await self._http.get(
                f"/api/v1/organizations/{organization_id}/exports/{dataset}",
                params=params,
                headers={"Accept": "text/csv" if format == "csv" else "application/x-ndjson"},
            )
            return decode_export(response, format, dataset)
        except httpx2.HTTPError as error:
            raise _transport.network_error(error) from None

    async def iter_export_pages(
        self,
        organization_id: UUID | str,
        dataset: ExportDataset,
        *,
        from_time: str,
        to_time: str,
        format: ExportFormat = "ndjson",
        cursor: str | None = None,
        group_by: ExportGroupBy | None = None,
        max_pages: int = 100,
    ) -> AsyncIterator[ExportPage]:
        """Follow an export's cursors to stream its pages.

        The iterator raises an error if a cursor repeats or if a cursor remains after
        ``max_pages`` pages.

        A page whose connection is lost is read again with the same cursor, up to three
        times in a row, after 1, 2 and 4 seconds or a longer ``Retry-After``. A fourth loss,
        or a ``Retry-After`` over 60 seconds on a lost response, raises ``ProoflineError``
        with type ``urn:proofline:sdk:transport-unavailable``. Complete 429 and 503 responses
        are retried inside each read, as in ``export_reviews``; the iterator adds no retry
        for other errors.

        This requires the PR automation private beta on GitHub.com and GitHub Enterprise Server
        or Merge request automation on GitLab. Without access, the API returns 403
        ``private_beta_required``.

        An organization administrator can open the Proofline console and go to
        Settings → Workspace → General & Notifications → Private beta.
        If the list is collapsed, select **Show features in private beta**.
        Select **Request access** for **PR automation** on GitHub.com and GitHub Enterprise Server
        or **Merge request automation** on GitLab.
        """
        _export_page_limit(max_pages)
        if cursor is not None:
            _export_cursor(cursor)
        seen = {cursor} if cursor is not None else set()
        for _ in range(max_pages):
            lost = 0
            while True:
                try:
                    page = await self.export_reviews(
                        organization_id,
                        dataset,
                        from_time=from_time,
                        to_time=to_time,
                        format=format,
                        cursor=cursor,
                        group_by=group_by,
                    )
                    break
                except ProoflineError as error:
                    delay = _export_retry_delay(error, lost)
                    if delay is None:
                        raise
                lost += 1
                await async_sleep(delay)
            cursor = _export_next_cursor(page, seen)
            yield page
            if cursor is None:
                return
        raise _export_pages_exhausted(max_pages)
