"""Findings, fix prompts and agent sessions for the asynchronous client."""

from __future__ import annotations

from uuid import UUID

from ..._generated.api.default import (
    get_agent_session,
    get_agent_session_prompt,
    get_finding,
    get_finding_fix_prompt,
    start_agent_session,
)
from ..._generated.models.agent_session import AgentSession
from ..._generated.models.customer_finding import CustomerFinding
from ..._generated.models.start_session import StartSession
from ..._transport import path_uuid
from .._types import (
    _AGENT_SESSION_PROMPT_MODELS,
    _FINDING_FIX_PROMPT_MODELS,
    AgentSessionPrompt,
    FindingFixPrompt,
)
from .base import BaseClient


class FindingMethods(BaseClient):
    async def get_finding(self, organization_id: UUID, finding_id: UUID) -> CustomerFinding:
        organization_id = path_uuid("organization_id", organization_id)
        finding_id = path_uuid("finding_id", finding_id)
        return await self._call(
            get_finding.asyncio_detailed, CustomerFinding, organization_id, finding_id
        )

    async def get_finding_fix_prompt(
        self, organization_id: UUID, finding_id: UUID
    ) -> FindingFixPrompt:
        """Get a prompt to fix a finding.

        This requires the Fixes private beta. Without access, the API returns 403
        ``private_beta_required``.

        An organization administrator can open the Proofline console and go to
        Settings → Workspace → General & Notifications → Private beta.
        If the list is collapsed, select **Show features in private beta**.
        Select **Request access** for **Fixes**.
        """
        organization_id = path_uuid("organization_id", organization_id)
        finding_id = path_uuid("finding_id", finding_id)
        return await self._call(
            get_finding_fix_prompt.asyncio_detailed,
            _FINDING_FIX_PROMPT_MODELS,
            organization_id,
            finding_id,
        )

    async def get_agent_session(self, organization_id: UUID, session_id: UUID) -> AgentSession:
        organization_id = path_uuid("organization_id", organization_id)
        session_id = path_uuid("session_id", session_id)
        return await self._call(
            get_agent_session.asyncio_detailed, AgentSession, organization_id, session_id
        )

    async def get_agent_session_prompt(
        self, organization_id: UUID, finding_id: UUID
    ) -> AgentSessionPrompt:
        """Get the prompt for a coding agent to fix a finding.

        This requires the Fixes private beta. Without access, the API returns 403
        ``private_beta_required``.

        An organization administrator can open the Proofline console and go to
        Settings → Workspace → General & Notifications → Private beta.
        If the list is collapsed, select **Show features in private beta**.
        Select **Request access** for **Fixes**.
        """
        organization_id = path_uuid("organization_id", organization_id)
        finding_id = path_uuid("finding_id", finding_id)
        return await self._call(
            get_agent_session_prompt.asyncio_detailed,
            _AGENT_SESSION_PROMPT_MODELS,
            organization_id,
            finding_id,
        )

    async def start_agent_session(
        self, organization_id: UUID, finding_id: UUID, *, body: StartSession
    ) -> AgentSession:
        """Start a coding agent session to fix a finding.

        This requires the Fixes private beta. Without access, the API returns 403
        ``private_beta_required``.

        An organization administrator can open the Proofline console and go to
        Settings → Workspace → General & Notifications → Private beta.
        If the list is collapsed, select **Show features in private beta**.
        Select **Request access** for **Fixes**.
        """
        organization_id = path_uuid("organization_id", organization_id)
        finding_id = path_uuid("finding_id", finding_id)
        return await self._call(
            start_agent_session.asyncio_detailed,
            AgentSession,
            organization_id,
            finding_id,
            body=body,
        )
