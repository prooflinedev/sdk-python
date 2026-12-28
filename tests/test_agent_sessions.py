"""Loopback HTTP tests for start_approved_agent_session across both clients."""

from __future__ import annotations

import json
from collections.abc import Callable
from typing import Any
from uuid import UUID

import pytest

from proofline import AgentSessionPreview, AgentSessionStart, AgentVendor, ProoflineError

from .client_session import MODES, call, session
from .fixtures import FINDING, ORG, PRIVATE, REPOSITORY, REVIEW
from .http_server import Reply, Request, Server

SESSION = UUID("00000000-0000-4000-8000-000000000007")
CURSOR = UUID("00000000-0000-4000-8000-000000000008")
DEVIN = UUID("00000000-0000-4000-8000-000000000009")
OTHER_DEVIN = UUID("00000000-0000-4000-8000-00000000000a")
GENERATION = UUID("00000000-0000-4000-8000-00000000000b")
PROMPT_PATH = f"/api/v1/organizations/{ORG}/findings/{FINDING}/agent-session-prompt"
START_PATH = f"/api/v1/organizations/{ORG}/findings/{FINDING}/agent-sessions"
TARGET = {
    "repository_id": str(REPOSITORY),
    "repository_full_name": "owner/name",
    "github_repository_id": 1,
    "pull_request_number": 12,
    "head_sha": "a" * 40,
}


def connection(id: UUID = DEVIN, vendor: str = "DEVIN", **fields: Any) -> dict[str, Any]:
    return {"id": str(id), "vendor": vendor, **fields}


BOTH = [connection(CURSOR, "CURSOR_CLOUD_AGENTS"), connection()]


def prompt(connections: list[dict[str, Any]] | None = None, **fields: Any) -> dict[str, Any]:
    body = {
        "status": "AVAILABLE",
        "target": TARGET,
        "untrusted_text": f"Fix the finding. {PRIVATE}",
        "prompt_digest": "digest-1",
        "withheld_values": 2,
        **fields,
    }
    return body if connections is None else {**body, "connections": connections}


def started(request: Request) -> Reply:
    return Reply(
        201,
        {
            "id": str(SESSION),
            "finding_id": str(FINDING),
            "review_id": str(REVIEW),
            "connection_id": json.loads(request.body)["connection_id"],
            "vendor": "DEVIN",
            "target": TARGET,
            "attempt": 1,
            "status": "REQUESTED",
            "done": False,
            "requested_by_user_id": str(ORG),
            "created_at": "2026-01-01T00:00:00Z",
            "updated_at": "2026-01-01T00:00:00Z",
        },
    )


def serve(body: Any, start: Callable[[Request], Reply] = started) -> Server:
    def respond(request: Request, _index: int) -> Reply:
        if request.method == "GET":
            assert request.path == PROMPT_PATH
            return Reply(body=body)
        assert (request.method, request.path) == ("POST", START_PATH)
        return start(request)

    return Server(respond)


async def start(client: Any, **kwargs: Any) -> AgentSessionStart:
    result = await call(client, "start_approved_agent_session", ORG, FINDING, **kwargs)
    assert isinstance(result, AgentSessionStart)
    return result


def methods(peer: Server) -> list[str]:
    return [request.method for request in peer.requests]


def unexpected(preview: AgentSessionPreview) -> bool:
    raise AssertionError("approve must not be called")


@MODES
@pytest.mark.parametrize("vendor", ["DEVIN", AgentVendor.DEVIN])
async def test_approval_starts_the_previewed_prompt_once(mode: str, vendor: Any) -> None:
    previews: list[AgentSessionPreview] = []

    def approve(preview: AgentSessionPreview) -> bool:
        previews.append(preview)
        return True

    with serve(prompt(BOTH)) as peer:
        async with session(mode, peer.url) as client:
            result = await start(client, approve=approve, vendor=vendor)
    assert result.status == "STARTED"
    assert result.session is not None and result.session.id == SESSION
    assert len(previews) == 1 and result.preview is previews[0]
    preview = previews[0]
    assert preview.untrusted_text == f"Fix the finding. {PRIVATE}"
    assert (preview.prompt_digest, preview.withheld_values) == ("digest-1", 2)
    assert preview.target.to_dict() == TARGET
    assert preview.connection.id == DEVIN
    assert PRIVATE not in repr(result)
    assert methods(peer) == ["GET", "POST"]
    assert json.loads(peer.requests[1].body) == {
        "connection_id": str(DEVIN),
        "prompt_digest": "digest-1",
    }


@MODES
async def test_billing_account_is_shown_and_its_generation_echoed(mode: str) -> None:
    billed = connection(billing_account="Platform team", credential_generation=str(GENERATION))

    def approve(preview: AgentSessionPreview) -> bool:
        return preview.connection.billing_account == "Platform team"

    with serve(prompt([billed])) as peer:
        async with session(mode, peer.url) as client:
            result = await start(client, approve=approve)
    assert result.status == "STARTED"
    assert json.loads(peer.requests[1].body) == {
        "connection_id": str(DEVIN),
        "prompt_digest": "digest-1",
        "credential_generation": str(GENERATION),
    }


@MODES
async def test_changing_the_preview_cannot_change_what_starts(mode: str) -> None:
    billed = connection(billing_account="Platform team", credential_generation=str(GENERATION))

    def approve(preview: AgentSessionPreview) -> bool:
        with pytest.raises(AttributeError):
            preview.prompt_digest = "other"  # type: ignore[misc]
        preview.connection.id = CURSOR
        preview.connection.credential_generation = None
        return True

    with serve(prompt([billed])) as peer:
        async with session(mode, peer.url) as client:
            assert (await start(client, approve=approve)).status == "STARTED"
    assert json.loads(peer.requests[1].body) == {
        "connection_id": str(DEVIN),
        "prompt_digest": "digest-1",
        "credential_generation": str(GENERATION),
    }


@MODES
@pytest.mark.parametrize("answer", [False, None, 1, "yes"])
async def test_only_true_starts_a_session(mode: str, answer: Any) -> None:
    with serve(prompt([connection()])) as peer:
        async with session(mode, peer.url) as client:
            result = await start(client, approve=lambda preview: answer)
    assert result.status == "DECLINED"
    assert result.session is None
    assert result.preview is not None and result.preview.connection.id == DEVIN
    assert methods(peer) == ["GET"]


@MODES
async def test_an_exception_from_approve_propagates_and_starts_nothing(mode: str) -> None:
    def approve(preview: AgentSessionPreview) -> bool:
        raise RuntimeError("the reviewer closed the dialog")

    with serve(prompt([connection()])) as peer:
        async with session(mode, peer.url) as client:
            with pytest.raises(RuntimeError, match="closed the dialog"):
                await start(client, approve=approve)
    assert methods(peer) == ["GET"]


@pytest.mark.parametrize(("answer", "status"), [(True, "STARTED"), (False, "DECLINED")])
async def test_async_client_awaits_an_async_approve(answer: bool, status: str) -> None:
    async def approve(preview: AgentSessionPreview) -> bool:
        return answer

    with serve(prompt([connection()])) as peer:
        async with session("async", peer.url) as client:
            assert (await start(client, approve=approve)).status == status
    assert methods(peer) == (["GET", "POST"] if answer else ["GET"])


@pytest.mark.filterwarnings("error")
async def test_sync_client_refuses_an_async_approve_instead_of_declining() -> None:
    async def approve(preview: AgentSessionPreview) -> bool:
        return True

    with serve(prompt([connection()])) as peer:
        async with session("sync", peer.url) as client:
            with pytest.raises(ValueError, match="AsyncProoflineClient"):
                await start(client, approve=approve)
    assert methods(peer) == ["GET"]


@MODES
async def test_several_matching_connections_are_returned_not_chosen(mode: str) -> None:
    two_devins = [*BOTH, connection(OTHER_DEVIN)]
    with serve(prompt(two_devins)) as peer:
        async with session(mode, peer.url) as client:
            every = await start(client, approve=unexpected)
            devins = await start(client, approve=unexpected, vendor="DEVIN")
            chosen = await start(client, approve=lambda _: True, connection_id=str(OTHER_DEVIN))
    assert every.status == devins.status == "CONNECTION_REQUIRED"
    assert [item.id for item in every.connections] == [CURSOR, DEVIN, OTHER_DEVIN]
    assert [item.id for item in devins.connections] == [DEVIN, OTHER_DEVIN]
    assert chosen.status == "STARTED"
    assert json.loads(peer.requests[-1].body)["connection_id"] == str(OTHER_DEVIN)
    assert methods(peer) == ["GET", "GET", "GET", "POST"]


@MODES
@pytest.mark.parametrize(
    ("body", "choice", "status", "reason"),
    [
        (prompt(), {}, "NO_CONNECTION", "No active vendor connection"),
        (prompt([]), {}, "NO_CONNECTION", "No active vendor connection"),
        (prompt(BOTH), {"connection_id": OTHER_DEVIN}, "NO_CONNECTION", "connection_id"),
        (
            prompt(BOTH),
            {"connection_id": CURSOR, "vendor": "DEVIN"},
            "NO_CONNECTION",
            "No matching connection runs DEVIN",
        ),
        (
            {"status": "UNAVAILABLE", "reason": "FINDING_RESOLVED"},
            {},
            "UNAVAILABLE",
            "FINDING_RESOLVED",
        ),
    ],
)
async def test_nothing_to_approve_returns_the_reason(
    mode: str, body: Any, choice: dict[str, Any], status: str, reason: str
) -> None:
    with serve(body) as peer:
        async with session(mode, peer.url) as client:
            result = await start(client, approve=unexpected, **choice)
    assert result.status == status
    assert result.reason is not None and reason in result.reason
    assert result.preview is None and result.session is None
    assert methods(peer) == ["GET"]


@MODES
@pytest.mark.parametrize(
    "body",
    [
        [],
        {"status": "PENDING"},
        {"status": "UNAVAILABLE", "reason": ""},
        prompt([connection()], prompt_digest=""),
        prompt([connection()], untrusted_text=None),
        prompt([connection()], withheld_values=-1),
        prompt([connection()], withheld_values=True),
        prompt([connection()], target={**TARGET, "head_sha": 7}),
        prompt([connection()], target={**TARGET, "repository_full_name": ""}),
        prompt([connection(billing_account=7)]),
        prompt([connection(credential_generation="not-a-uuid")]),
        prompt([connection(), connection()]),
    ],
)
async def test_malformed_prompts_are_refused_before_approval(mode: str, body: Any) -> None:
    with serve(body) as peer:
        async with session(mode, peer.url) as client:
            with pytest.raises(ProoflineError) as caught:
                await start(client, approve=unexpected)
    assert caught.value.type == "urn:proofline:sdk:invalid-response"
    assert PRIVATE not in str(caught.value) + repr(caught.value)
    assert methods(peer) == ["GET"]


@MODES
@pytest.mark.parametrize("status", [409, 429, 503])
async def test_a_refused_start_is_never_sent_again(mode: str, status: int) -> None:
    def refuse(request: Request) -> Reply:
        headers = {"Content-Type": "application/problem+json", "Retry-After": "0"}
        return Reply(status, {"title": "Refused", "status": status, "detail": "No."}, headers)

    with serve(prompt([connection()]), refuse) as peer:
        async with session(mode, peer.url) as client:
            with pytest.raises(ProoflineError) as caught:
                await start(client, approve=lambda preview: True)
    assert caught.value.status == status
    assert methods(peer) == ["GET", "POST"]


@MODES
async def test_a_lost_start_response_is_never_sent_again(mode: str) -> None:
    def lose(request: Request) -> Reply:
        reply = started(request)
        reply.disconnect_after = 5
        return reply

    with serve(prompt([connection()]), lose) as peer:
        async with session(mode, peer.url) as client:
            with pytest.raises(ProoflineError) as caught:
                await start(client, approve=lambda preview: True)
    assert caught.value.type == "urn:proofline:sdk:transport-unavailable"
    assert methods(peer) == ["GET", "POST"]


@MODES
@pytest.mark.parametrize(
    ("arguments", "message"),
    [
        ({"approve": True}, "approve must be callable"),
        ({"approve": unexpected, "connection_id": "devin"}, "connection_id"),
        ({"approve": unexpected, "vendor": "devin"}, "CURSOR_CLOUD_AGENTS, DEVIN"),
    ],
)
async def test_invalid_arguments_are_refused_before_any_request(
    mode: str, arguments: dict[str, Any], message: str
) -> None:
    with serve(prompt(BOTH)) as peer:
        async with session(mode, peer.url) as client:
            with pytest.raises(ValueError, match=message):
                await start(client, **arguments)
    assert peer.requests == []
