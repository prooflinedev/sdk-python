"""Fix context and pushed-head verification. Tool refusals retain isError."""

from __future__ import annotations

import re
from collections.abc import Sequence
from typing import Any

from ._frames import guard_public_methods
from ._mcp import AsyncMcpTools, KnowledgeResult, McpTools
from ._transport import parse_uuid_text, validate_path_number


def _open_findings_args(repository: str, pull_request_number: int) -> dict[str, Any]:
    # The path grammar is ASCII, so the character and UTF-8 byte counts agree.
    if (
        not isinstance(repository, str)
        or len(repository) > 1024
        or not re.fullmatch(r"(?:[A-Za-z0-9._-]+/)+[A-Za-z0-9._-]+", repository)
        or any(part in (".", "..") for part in repository.split("/"))
    ):
        raise ValueError(
            "repository must be a full path such as owner/repo or group/subgroup/project "
            "of at most 1024 bytes, with no . or .. segments."
        )
    validate_path_number("pull_request_number", pull_request_number)
    return {"repository": repository, "pull_request_number": pull_request_number}


def _reverification_args(
    review_id: str, finding_ids: Sequence[str], commit_sha: str, note: str | None
) -> dict[str, Any]:
    parse_uuid_text("review_id", review_id)
    if (
        not isinstance(finding_ids, Sequence)
        or isinstance(finding_ids, (str, bytes))
        or not 1 <= len(finding_ids) <= 20
    ):
        raise ValueError("finding_ids must be a sequence of 1 to 20 UUID strings.")
    ids = list(finding_ids)
    if len({parse_uuid_text("finding_ids entry", item) for item in ids}) != len(ids):
        raise ValueError("finding_ids must contain distinct UUIDs.")
    if not isinstance(commit_sha, str) or not re.fullmatch(r"[0-9A-Fa-f]{40}", commit_sha):
        raise ValueError("commit_sha must be exactly 40 ASCII hexadecimal characters.")
    args = {"review_id": review_id, "finding_ids": ids, "commit_sha": commit_sha}
    if note is not None:
        if (
            not isinstance(note, str)
            or not 1 <= len(note) <= 2000
            or any(0xD800 <= ord(ch) <= 0xDFFF for ch in note)
        ):
            raise ValueError("note must be a string of 1 to 2000 Unicode scalar values.")
        args["note"] = note
    return args


@guard_public_methods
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
            _open_findings_args(repository, pull_request_number),
            organization_id=organization_id,
        )

    def get_fix_context(
        self, finding_id: str, *, organization_id: str | None = None
    ) -> KnowledgeResult:
        """Requires the Fixes private beta.

        Without access, the MCP tool result has ``isError: True`` and the error code
        ``PRIVATE_BETA_REQUIRED``.

        An organization administrator can open the Proofline console and go to
        Settings → Workspace → General & Notifications → Private beta.
        If the list is collapsed, select **Show features in private beta**.
        Select **Request access** for **Fixes**.
        """
        parse_uuid_text("finding_id", finding_id)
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
        """Requires the Fixes private beta.

        Without access, the MCP tool result has ``isError: True`` and the error code
        ``PRIVATE_BETA_REQUIRED``.

        An organization administrator can open the Proofline console and go to
        Settings → Workspace → General & Notifications → Private beta.
        If the list is collapsed, select **Show features in private beta**.
        Select **Request access** for **Fixes**.
        """
        args = _reverification_args(review_id, finding_ids, commit_sha, note)
        return self._call("request_reverification", args, organization_id=organization_id)

    def get_reverification(
        self, request_id: str, *, organization_id: str | None = None
    ) -> KnowledgeResult:
        """Requires the Fixes private beta.

        Without access, the MCP tool result has ``isError: True`` and the error code
        ``PRIVATE_BETA_REQUIRED``.

        An organization administrator can open the Proofline console and go to
        Settings → Workspace → General & Notifications → Private beta.
        If the list is collapsed, select **Show features in private beta**.
        Select **Request access** for **Fixes**.
        """
        parse_uuid_text("request_id", request_id)
        return self._call(
            "get_reverification", {"request_id": request_id}, organization_id=organization_id
        )


@guard_public_methods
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
            _open_findings_args(repository, pull_request_number),
            organization_id=organization_id,
        )

    async def get_fix_context(
        self, finding_id: str, *, organization_id: str | None = None
    ) -> KnowledgeResult:
        """Requires the Fixes private beta.

        Without access, the MCP tool result has ``isError: True`` and the error code
        ``PRIVATE_BETA_REQUIRED``.

        An organization administrator can open the Proofline console and go to
        Settings → Workspace → General & Notifications → Private beta.
        If the list is collapsed, select **Show features in private beta**.
        Select **Request access** for **Fixes**.
        """
        parse_uuid_text("finding_id", finding_id)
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
        """Requires the Fixes private beta.

        Without access, the MCP tool result has ``isError: True`` and the error code
        ``PRIVATE_BETA_REQUIRED``.

        An organization administrator can open the Proofline console and go to
        Settings → Workspace → General & Notifications → Private beta.
        If the list is collapsed, select **Show features in private beta**.
        Select **Request access** for **Fixes**.
        """
        args = _reverification_args(review_id, finding_ids, commit_sha, note)
        return await self._call("request_reverification", args, organization_id=organization_id)

    async def get_reverification(
        self, request_id: str, *, organization_id: str | None = None
    ) -> KnowledgeResult:
        """Requires the Fixes private beta.

        Without access, the MCP tool result has ``isError: True`` and the error code
        ``PRIVATE_BETA_REQUIRED``.

        An organization administrator can open the Proofline console and go to
        Settings → Workspace → General & Notifications → Private beta.
        If the list is collapsed, select **Show features in private beta**.
        Select **Request access** for **Fixes**.
        """
        parse_uuid_text("request_id", request_id)
        return await self._call(
            "get_reverification", {"request_id": request_id}, organization_id=organization_id
        )
