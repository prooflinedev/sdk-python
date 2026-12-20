"""Fix context and pushed-head verification. Tool refusals retain isError."""

from __future__ import annotations

import math
from time import sleep
from typing import Any

from anyio import sleep as async_sleep

from . import _transport
from ._mcp import AsyncMcpTools, KnowledgeResult, McpTools

_ACTIVE_REVERIFICATION_STATES = frozenset(("PENDING", "QUEUED", "RUNNING", "IN_PROGRESS"))


def _validate_wait_args(request_id: str, timeout: float, poll_interval: float) -> None:
    if not isinstance(request_id, str) or not request_id.strip():
        raise ValueError("request_id must be a non-empty string.")
    if not math.isfinite(timeout) or timeout < 0:
        raise ValueError(
            "The reverification timeout must be a finite nonnegative number of seconds."
        )
    if not math.isfinite(poll_interval) or poll_interval <= 0:
        raise ValueError("The poll interval must be a finite positive number of seconds.")


def _is_active_reverification(result: KnowledgeResult) -> bool:
    if result.get("isError"):
        return False
    structured = result.get("structuredContent")
    if not isinstance(structured, dict):
        return False
    status = structured.get("status")
    return isinstance(status, str) and status.upper() in _ACTIVE_REVERIFICATION_STATES


class FixesClient(McpTools):
    def list_open_findings(
        self, repository: str, pull_request_number: int, *, organization_id: str | None = None
    ) -> KnowledgeResult:
        """List a change's open findings.

        ``repository`` is the full path, including any GitLab subgroups
        (``group/subgroup/project``). ``pull_request_number`` is the GitHub pull
        request number or the GitLab merge request IID, the number after ``!``.
        """
        return self._call(
            "list_open_findings",
            {"repository": repository, "pull_request_number": pull_request_number},
            organization_id=organization_id,
        )

    def get_fix_context(
        self, finding_id: str, *, organization_id: str | None = None
    ) -> KnowledgeResult:
        return self._call(
            "get_fix_context", {"finding_id": finding_id}, organization_id=organization_id
        )

    def request_reverification(
        self,
        review_id: str,
        finding_ids: list[str],
        commit_sha: str,
        *,
        note: str | None = None,
        organization_id: str | None = None,
    ) -> KnowledgeResult:
        args: dict[str, Any] = {
            "review_id": review_id,
            "finding_ids": finding_ids,
            "commit_sha": commit_sha,
        }
        if note is not None:
            args["note"] = note
        return self._call("request_reverification", args, organization_id=organization_id)

    def get_reverification(
        self, request_id: str, *, organization_id: str | None = None
    ) -> KnowledgeResult:
        return self._call(
            "get_reverification", {"request_id": request_id}, organization_id=organization_id
        )

    def wait_for_reverification(
        self,
        request_id: str,
        *,
        timeout: float = 300,
        poll_interval: float = 5.0,
        organization_id: str | None = None,
    ) -> KnowledgeResult:
        """Poll get_reverification until it reaches a terminal state or raises TimeoutError."""

        _validate_wait_args(request_id, timeout, poll_interval)
        interval = poll_interval
        max_interval = max(60.0, poll_interval)
        with _transport.review_wait_budget(timeout):
            while timeout == 0 or (_transport.remaining() or 0) > 0:
                try:
                    result = self.get_reverification(request_id, organization_id=organization_id)
                except _transport.RetryDeadlineExceeded:
                    break
                except _transport.ProoflineError as error:
                    if timeout > 0 and error.status == 0 and (_transport.remaining() or 0) <= 0:
                        break
                    raise
                if not _is_active_reverification(result):
                    return result
                budget = _transport.remaining()
                if timeout == 0 or not budget:
                    break
                sleep(min(interval, budget))
                interval = min(max_interval, interval * 2)
        raise TimeoutError(f"Reverification {request_id!r} did not complete within {timeout}s.")


class AsyncFixesClient(AsyncMcpTools):
    async def list_open_findings(
        self, repository: str, pull_request_number: int, *, organization_id: str | None = None
    ) -> KnowledgeResult:
        """List a change's open findings.

        ``repository`` is the full path, including any GitLab subgroups
        (``group/subgroup/project``). ``pull_request_number`` is the GitHub pull
        request number or the GitLab merge request IID, the number after ``!``.
        """
        return await self._call(
            "list_open_findings",
            {"repository": repository, "pull_request_number": pull_request_number},
            organization_id=organization_id,
        )

    async def get_fix_context(
        self, finding_id: str, *, organization_id: str | None = None
    ) -> KnowledgeResult:
        return await self._call(
            "get_fix_context", {"finding_id": finding_id}, organization_id=organization_id
        )

    async def request_reverification(
        self,
        review_id: str,
        finding_ids: list[str],
        commit_sha: str,
        *,
        note: str | None = None,
        organization_id: str | None = None,
    ) -> KnowledgeResult:
        args: dict[str, Any] = {
            "review_id": review_id,
            "finding_ids": finding_ids,
            "commit_sha": commit_sha,
        }
        if note is not None:
            args["note"] = note
        return await self._call("request_reverification", args, organization_id=organization_id)

    async def get_reverification(
        self, request_id: str, *, organization_id: str | None = None
    ) -> KnowledgeResult:
        return await self._call(
            "get_reverification", {"request_id": request_id}, organization_id=organization_id
        )

    async def wait_for_reverification(
        self,
        request_id: str,
        *,
        timeout: float = 300,
        poll_interval: float = 5.0,
        organization_id: str | None = None,
    ) -> KnowledgeResult:
        """Poll get_reverification until it reaches a terminal state or raises TimeoutError."""

        _validate_wait_args(request_id, timeout, poll_interval)
        interval = poll_interval
        max_interval = max(60.0, poll_interval)
        with _transport.review_wait_budget(timeout):
            while timeout == 0 or (_transport.remaining() or 0) > 0:
                try:
                    result = await self.get_reverification(
                        request_id, organization_id=organization_id
                    )
                except _transport.RetryDeadlineExceeded:
                    break
                except _transport.ProoflineError as error:
                    if timeout > 0 and error.status == 0 and (_transport.remaining() or 0) <= 0:
                        break
                    raise
                if not _is_active_reverification(result):
                    return result
                budget = _transport.remaining()
                if timeout == 0 or not budget:
                    break
                await async_sleep(min(interval, budget))
                interval = min(max_interval, interval * 2)
        raise TimeoutError(f"Reverification {request_id!r} did not complete within {timeout}s.")
