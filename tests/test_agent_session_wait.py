from __future__ import annotations

from typing import Any
from uuid import UUID

import pytest

from proofline import AgentSessionOutcome, ProoflineError
from tests.client_session import MODES, Clock, call, session
from tests.fixtures import FINDING, ORG, PRIVATE, REVIEW
from tests.http_server import Reply, Request, Server

HEAD = "a" * 40

SESSION_ID = UUID("00000000-0000-4000-8000-000000000099")
CONNECTION_ID = UUID("00000000-0000-4000-8000-000000000098")
USER_ID = UUID("00000000-0000-4000-8000-000000000097")
REPO_ID = UUID("00000000-0000-4000-8000-000000000096")


def agent_session_payload(
    status: str,
    *,
    done: bool,
    session_id: UUID = SESSION_ID,
    cause: str | None = None,
    observed_head_sha: str | None = None,
    pull_request_url: str | None = None,
    vendor_url: str | None = None,
    untrusted_vendor_summary: str | None = None,
) -> dict[str, Any]:
    payload: dict[str, Any] = {
        "attempt": 1,
        "connection_id": str(CONNECTION_ID),
        "created_at": "2026-10-01T00:00:00Z",
        "done": done,
        "finding_id": str(FINDING),
        "id": str(session_id),
        "requested_by_user_id": str(USER_ID),
        "review_id": str(REVIEW),
        "status": status,
        "target": {
            "github_repository_id": 12345,
            "head_sha": HEAD,
            "pull_request_number": 42,
            "repository_full_name": "owner/repo",
            "repository_id": str(REPO_ID),
        },
        "updated_at": "2026-10-01T00:00:10Z",
        "vendor": "DEVIN",
    }
    if cause is not None:
        payload["cause"] = cause
    if observed_head_sha is not None:
        payload["observed_head_sha"] = observed_head_sha
    if pull_request_url is not None:
        payload["pull_request_url"] = pull_request_url
    if vendor_url is not None:
        payload["vendor_url"] = vendor_url
    if untrusted_vendor_summary is not None:
        payload["untrusted_vendor_summary"] = untrusted_vendor_summary
    return payload


@MODES
async def test_wait_for_agent_session_polls_until_finished(
    mode: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    clock = Clock(monkeypatch)
    responses = [
        agent_session_payload("REQUESTED", done=False),
        agent_session_payload("STARTING", done=False),
        agent_session_payload("RUNNING", done=False),
        agent_session_payload(
            "FINISHED",
            done=True,
            pull_request_url="https://github.com/owner/repo/pull/99",
            vendor_url="https://app.devin.ai/sessions/abc",
            untrusted_vendor_summary=PRIVATE,
        ),
    ]
    seen_paths: list[str] = []

    def respond(request: Request, index: int) -> Reply:
        seen_paths.append(request.path)
        return Reply(body=responses[index])

    with Server(respond) as server:
        async with session(mode, server.url) as client:
            result = await call(client, "wait_for_agent_session", ORG, SESSION_ID, timeout=100)

    assert isinstance(result, AgentSessionOutcome)
    assert result.status == "FINISHED"
    assert result.cause is None
    assert result.pull_request_url == "https://github.com/owner/repo/pull/99"
    assert result.vendor_url == "https://app.devin.ai/sessions/abc"
    assert result.observed_head_sha is None
    assert result.session is not None
    assert result.session.id == SESSION_ID
    assert result.session.untrusted_vendor_summary == PRIVATE
    assert PRIVATE not in repr(result)
    assert clock.delays == [5, 10, 20]
    assert seen_paths == [f"/api/v1/organizations/{ORG}/agent-sessions/{SESSION_ID}"] * 4


@MODES
@pytest.mark.parametrize(
    ("raw_status", "expected_status", "cause", "observed_head_sha"),
    [
        ("FAILED", "FAILED", "VENDOR_ERROR", None),
        ("REFUSED", "REFUSED", "RATE_LIMITED", None),
        ("HEAD_MOVED", "HEAD_MOVED", "PR_HEAD_CHANGED", "b" * 40),
        ("UNKNOWN", "UNKNOWN", "LOST_SESSION", None),
        ("FUTURE_STATUS", "UNKNOWN", None, None),
    ],
)
async def test_wait_for_agent_session_terminal_statuses(
    mode: str,
    raw_status: str,
    expected_status: str,
    cause: str | None,
    observed_head_sha: str | None,
) -> None:
    body = agent_session_payload(
        raw_status,
        done=True,
        cause=cause,
        observed_head_sha=observed_head_sha,
    )
    with Server(lambda request, index: Reply(body=body)) as server:
        async with session(mode, server.url) as client:
            result = await call(client, "wait_for_agent_session", ORG, SESSION_ID, timeout=10)

    assert result.status == expected_status
    assert result.cause == cause
    assert result.observed_head_sha == observed_head_sha


@MODES
async def test_wait_for_agent_session_timeout_zero_does_one_read(mode: str) -> None:
    body = agent_session_payload("RUNNING", done=False, vendor_url="https://vendor.example/1")
    with Server(lambda request, index: Reply(body=body)) as server:
        async with session(mode, server.url) as client:
            result = await call(client, "wait_for_agent_session", ORG, SESSION_ID, timeout=0)
            assert len(server.requests) == 1

    assert result.status == "TIMED_OUT"
    assert result.vendor_url == "https://vendor.example/1"
    assert result.session is not None
    assert result.session.status == "RUNNING"


@MODES
async def test_wait_for_agent_session_custom_poll_interval_and_deadline_expiry(
    mode: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    clock = Clock(monkeypatch)
    body = agent_session_payload("RUNNING", done=False)
    with Server(lambda request, index: Reply(body=body)) as server:
        async with session(mode, server.url) as client:
            result = await call(
                client,
                "wait_for_agent_session",
                ORG,
                SESSION_ID,
                timeout=7,
                poll_interval=2,
            )

    assert result.status == "TIMED_OUT"
    assert clock.delays == [2, 4, 1]


@MODES
async def test_wait_for_agent_session_retry_deadline_returns_timed_out(
    mode: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    Clock(monkeypatch)
    with Server(lambda request, index: Reply(status=503, headers={"Retry-After": "30"})) as server:
        async with session(mode, server.url) as client:
            result = await call(client, "wait_for_agent_session", ORG, SESSION_ID, timeout=10)

    assert result.status == "TIMED_OUT"
    assert result.session is None


@MODES
async def test_wait_for_agent_session_rejects_mismatched_id_and_invalid_args(mode: str) -> None:
    other_id = UUID("00000000-0000-4000-8000-000000000123")
    body = agent_session_payload("FINISHED", done=True, session_id=other_id)
    with Server(lambda request, index: Reply(body=body)) as server:
        async with session(mode, server.url) as client:
            for bad_timeout in (-1, float("nan"), float("inf")):
                with pytest.raises(ValueError):
                    await call(
                        client,
                        "wait_for_agent_session",
                        ORG,
                        SESSION_ID,
                        timeout=bad_timeout,
                    )
            for bad_interval in (0, -1, float("nan"), float("inf")):
                with pytest.raises(ValueError):
                    await call(
                        client,
                        "wait_for_agent_session",
                        ORG,
                        SESSION_ID,
                        poll_interval=bad_interval,
                    )
            with pytest.raises(ProoflineError) as exc_info:
                await call(client, "wait_for_agent_session", ORG, SESSION_ID, timeout=10)
            assert exc_info.value.type == "urn:proofline:sdk:invalid-response"


@MODES
async def test_wait_for_agent_session_propagates_non_retryable_http_errors(mode: str) -> None:
    with Server(
        lambda request, index: Reply(
            status=404,
            headers={"Content-Type": "application/problem+json"},
            body={
                "type": "https://proofline.sh/problems/not-found",
                "title": "Not Found",
                "status": 404,
                "detail": "Agent session not found.",
            },
        )
    ) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as exc_info:
                await call(client, "wait_for_agent_session", ORG, SESSION_ID, timeout=10)
            assert exc_info.value.status == 404
