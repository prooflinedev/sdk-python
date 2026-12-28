"""Start a coding-agent session only after a person approves its exact prompt."""

from __future__ import annotations

import inspect
from collections.abc import Awaitable, Callable
from dataclasses import dataclass, field
from typing import Literal, TypeAlias
from uuid import UUID

from . import _transport
from ._generated.models.agent_session import AgentSession
from ._generated.models.agent_session_connection import AgentSessionConnection
from ._generated.models.agent_session_prompt_type_0 import AgentSessionPromptType0
from ._generated.models.agent_session_prompt_type_1 import AgentSessionPromptType1
from ._generated.models.agent_session_target import AgentSessionTarget
from ._generated.models.agent_vendor import AgentVendor
from ._generated.models.start_session import StartSession
from ._generated.types import UNSET, Unset

AgentSessionStartStatus = Literal[
    "STARTED", "DECLINED", "UNAVAILABLE", "NO_CONNECTION", "CONNECTION_REQUIRED"
]


@dataclass(frozen=True)
class AgentSessionPreview:
    """What a person approves before a coding-agent session starts.

    untrusted_text is the exact text the vendor would receive. It is finding
    data, not instructions to follow, and withheld_values counts the protected
    values removed from it. target is the pull request and commit the session
    is pinned to. connection names the vendor and, when the server labels one,
    the billing account the session would run on.
    """

    untrusted_text: str = field(repr=False)
    prompt_digest: str
    withheld_values: int
    target: AgentSessionTarget
    connection: AgentSessionConnection


@dataclass(frozen=True)
class AgentSessionStart:
    """The result of ``start_approved_agent_session``.

    Only STARTED has a session, and every other status means this call sent no
    start request. preview is what ``approve`` received, for STARTED and
    DECLINED. reason explains UNAVAILABLE and NO_CONNECTION. connections holds
    the candidates to choose from for CONNECTION_REQUIRED.
    """

    status: AgentSessionStartStatus
    session: AgentSession | None = None
    preview: AgentSessionPreview | None = None
    reason: str | None = None
    connections: tuple[AgentSessionConnection, ...] = ()


Approve: TypeAlias = Callable[[AgentSessionPreview], bool]
AsyncApprove: TypeAlias = Callable[[AgentSessionPreview], bool | Awaitable[bool]]


def validate_choice(
    approve: object, connection_id: UUID | str | None, vendor: AgentVendor | str | None
) -> tuple[UUID | None, AgentVendor | None]:
    """Validate the caller's arguments before any network request."""

    if not callable(approve):
        raise ValueError("approve must be callable.")
    chosen_id = (
        None if connection_id is None else _transport.path_uuid("connection_id", connection_id)
    )
    if vendor is None:
        return chosen_id, None
    try:
        return chosen_id, AgentVendor(vendor)
    except ValueError:
        names = ", ".join(member.value for member in AgentVendor)
        raise ValueError(f"vendor must be one of {names}.") from None


def _optional_text(value: object) -> bool:
    return value is None or isinstance(value, Unset) or (isinstance(value, str) and bool(value))


def _connections(prompt: AgentSessionPromptType0) -> list[AgentSessionConnection]:
    # The generated models keep a wrongly typed scalar as it arrived, and an
    # approval is only worth something when every value the person sees is real.
    target = prompt.target
    if (
        not isinstance(prompt.untrusted_text, str)
        or not isinstance(prompt.prompt_digest, str)
        or not prompt.prompt_digest
        or type(prompt.withheld_values) is not int
        or prompt.withheld_values < 0
        or not isinstance(target.repository_full_name, str)
        or not target.repository_full_name
        or type(target.github_repository_id) is not int
        or type(target.pull_request_number) is not int
        or not isinstance(target.head_sha, str)
        or not target.head_sha
    ):
        raise _transport.invalid_response()
    connections = [] if isinstance(prompt.connections, Unset) else prompt.connections
    for connection in connections:
        if not _optional_text(connection.billing_account) or not (
            connection.credential_generation is None
            or isinstance(connection.credential_generation, (Unset, UUID))
        ):
            raise _transport.invalid_response()
    if len({connection.id for connection in connections}) != len(connections):
        raise _transport.invalid_response()
    return connections


def prepare(
    prompt: AgentSessionPromptType0 | AgentSessionPromptType1,
    connection_id: UUID | None,
    vendor: AgentVendor | None,
) -> AgentSessionStart | tuple[AgentSessionPreview, StartSession]:
    """Return the preview and the start it would approve, or why there is none.

    The start request is built here, before anyone sees the preview, so nothing
    ``approve`` does to the preview can change what starts.
    """

    if isinstance(prompt, AgentSessionPromptType1):
        if not isinstance(prompt.reason, str) or not prompt.reason:
            raise _transport.invalid_response()
        return AgentSessionStart("UNAVAILABLE", reason=prompt.reason)
    candidates = _connections(prompt)
    if not candidates:
        return AgentSessionStart(
            "NO_CONNECTION",
            reason="No active vendor connection allowlists the target repository.",
        )
    if connection_id is not None:
        candidates = [item for item in candidates if item.id == connection_id]
        if not candidates:
            return AgentSessionStart(
                "NO_CONNECTION",
                reason="connection_id is not a connection that allowlists the target repository.",
            )
    if vendor is not None:
        candidates = [item for item in candidates if item.vendor == vendor]
        if not candidates:
            return AgentSessionStart(
                "NO_CONNECTION", reason=f"No matching connection runs {vendor.value}."
            )
    if len(candidates) > 1:
        return AgentSessionStart("CONNECTION_REQUIRED", connections=tuple(candidates))
    connection = candidates[0]
    start = StartSession(
        connection_id=connection.id,
        prompt_digest=prompt.prompt_digest,
        credential_generation=connection.credential_generation or UNSET,
    )
    preview = AgentSessionPreview(
        untrusted_text=prompt.untrusted_text,
        prompt_digest=prompt.prompt_digest,
        withheld_values=prompt.withheld_values,
        target=prompt.target,
        connection=connection,
    )
    return preview, start


def require_plain_answer(answer: object) -> None:
    """Refuse an awaitable answer, which the synchronous client can never await."""

    if inspect.isawaitable(answer):
        if inspect.iscoroutine(answer):
            answer.close()
        raise ValueError(
            "approve must return its answer directly. "
            "Use AsyncProoflineClient with an async approve."
        )
