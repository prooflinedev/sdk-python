"""Fix context and pushed-head verification. Tool refusals retain isError."""

from __future__ import annotations

from collections.abc import Sequence
from string import hexdigits
from typing import Any

from ._mcp import AsyncMcpTools, KnowledgeResult, McpTools


def _validate_commit_sha(commit_sha: str) -> None:
    if (
        not isinstance(commit_sha, str)
        or len(commit_sha) not in (40, 64)
        or any(c not in hexdigits for c in commit_sha)
    ):
        raise ValueError("The commit SHA must be a full 40 or 64 character hexadecimal SHA.")


def _validate_note(note: str | None) -> None:
    if note is not None and not (isinstance(note, str) and 1 <= len(note) <= 2000):
        raise ValueError("The re-verification note must be 1 to 2,000 characters.")


def _validate_finding_ids(finding_ids: Sequence[str]) -> list[str]:
    if isinstance(finding_ids, (str, bytes)) or not isinstance(finding_ids, Sequence):
        raise ValueError("Re-verification requires 1 to 20 distinct, non-empty finding IDs.")
    items = list(finding_ids)
    if not 1 <= len(items) <= 20:
        raise ValueError("Re-verification requires 1 to 20 distinct, non-empty finding IDs.")
    if any(not isinstance(item, str) or not item.strip() for item in items):
        raise ValueError("Re-verification finding IDs must be non-empty strings.")
    if len(set(items)) != len(items):
        raise ValueError("Re-verification finding IDs must be distinct.")
    return items


def _reverification_arguments(
    review_id: str,
    finding_ids: Sequence[str],
    commit_sha: str,
    note: str | None,
) -> dict[str, Any]:
    validated_findings = _validate_finding_ids(finding_ids)
    _validate_commit_sha(commit_sha)
    _validate_note(note)

    args: dict[str, Any] = {
        "review_id": review_id,
        "finding_ids": validated_findings,
        "commit_sha": commit_sha,
    }

    if note is not None:
        args["note"] = note

    return args


class FixesClient(McpTools):
    def list_open_findings(
        self, repository: str, pull_request_number: int, *, organization_id: str | None = None
    ) -> KnowledgeResult:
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
        finding_ids: Sequence[str],
        commit_sha: str,
        *,
        note: str | None = None,
        organization_id: str | None = None,
    ) -> KnowledgeResult:

        args = _reverification_arguments(
            review_id=review_id, finding_ids=finding_ids, commit_sha=commit_sha, note=note
        )

        return self._call("request_reverification", args, organization_id=organization_id)

    def get_reverification(
        self, request_id: str, *, organization_id: str | None = None
    ) -> KnowledgeResult:
        return self._call(
            "get_reverification", {"request_id": request_id}, organization_id=organization_id
        )


class AsyncFixesClient(AsyncMcpTools):
    async def list_open_findings(
        self, repository: str, pull_request_number: int, *, organization_id: str | None = None
    ) -> KnowledgeResult:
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
        finding_ids: Sequence[str],
        commit_sha: str,
        *,
        note: str | None = None,
        organization_id: str | None = None,
    ) -> KnowledgeResult:

        args = _reverification_arguments(
            review_id=review_id, finding_ids=finding_ids, commit_sha=commit_sha, note=note
        )

        return await self._call("request_reverification", args, organization_id=organization_id)

    async def get_reverification(
        self, request_id: str, *, organization_id: str | None = None
    ) -> KnowledgeResult:
        return await self._call(
            "get_reverification", {"request_id": request_id}, organization_id=organization_id
        )
