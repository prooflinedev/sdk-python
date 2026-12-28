from __future__ import annotations

import asyncio
import inspect
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from typing import Any
from urllib.parse import parse_qs, urlsplit
from uuid import UUID

import anyio
import pytest
from pydantic import SecretStr

from proofline import (
    AsyncProoflineClient,
    ProoflineClient,
    ProoflineError,
    RecheckOutcome,
    _sync_http,
    _transport,
)
from proofline import client as client_module

from .fixtures import FINDING, ORG, TOKEN
from .http_server import Reply, Request, Server

Client = ProoflineClient | AsyncProoflineClient
MODES = pytest.mark.parametrize("mode", ["sync", "async"])
SHA_A = "a" * 40
SHA_B = "b" * 40


@asynccontextmanager
async def session(mode: str, url: str, **kwargs: Any) -> AsyncIterator[Client]:
    if mode == "sync":
        with ProoflineClient(SecretStr(TOKEN), base_url=url, **kwargs) as client:
            yield client
    else:
        async with AsyncProoflineClient(SecretStr(TOKEN), base_url=url, **kwargs) as async_client:
            yield async_client


async def call(client: Client, name: str, *args: Any, **kwargs: Any) -> Any:
    result = getattr(client, name)(*args, **kwargs)
    return await result if inspect.isawaitable(result) else result


class Clock:
    def __init__(self, monkeypatch: pytest.MonkeyPatch) -> None:
        self.now = 100.0
        self.delays: list[float] = []
        monkeypatch.setattr(_transport, "monotonic", lambda: self.now)
        monkeypatch.setattr(_sync_http, "monotonic", lambda: self.now)
        monkeypatch.setattr(client_module, "sleep", self.sleep)
        monkeypatch.setattr(_transport, "sleep", self.sleep)
        monkeypatch.setattr(client_module, "async_sleep", self.async_sleep)
        monkeypatch.setattr(_transport, "async_sleep", self.async_sleep)

    def sleep(self, delay: float) -> None:
        self.delays.append(delay)
        self.now += delay

    async def async_sleep(self, delay: float) -> None:
        self.sleep(delay)
        await asyncio.sleep(0)


def recheck_payload(
    *,
    outcome: str = "not_found",
    subject: str = "finding",
    subject_id: UUID = FINDING,
    commit_sha: str = SHA_A,
    reason: str | None = "NO_COUNTEREXAMPLE",
) -> dict[str, Any]:
    data: dict[str, Any] = {
        "commit_sha": commit_sha,
        "outcome": outcome,
        "started_at": "2026-12-01T12:00:00Z",
        "subject": subject,
        "subject_id": str(subject_id),
    }
    if reason is not None:
        data["reason"] = reason
    return data


@MODES
def test_wait_for_recheck_polls_until_settled_and_filters_commit_sha(
    mode: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    async def _run() -> None:
        clock = Clock(monkeypatch)
        seen_queries: list[dict[str, list[str]]] = []

        def respond(request: Request, index: int) -> Reply:
            seen_queries.append(parse_qs(urlsplit(request.path).query))
            if index == 0:
                return Reply(
                    body={
                        "rechecks": [
                            recheck_payload(
                                outcome="found",
                                commit_sha=SHA_B,
                                reason="STILL_PRESENT",
                            ),
                            recheck_payload(outcome="pending", commit_sha=SHA_A, reason=None),
                        ]
                    }
                )
            return Reply(
                body={
                    "rechecks": [
                        recheck_payload(
                            outcome="not_found",
                            commit_sha=SHA_A,
                            reason="NO_COUNTEREXAMPLE",
                        )
                    ]
                }
            )

        with Server(respond) as server:
            async with session(mode, server.url) as client:
                result = await call(
                    client,
                    "wait_for_recheck",
                    str(ORG),
                    "finding",
                    str(FINDING),
                    timeout=30,
                    commit_sha=SHA_A.upper(),
                )
        assert isinstance(result, RecheckOutcome)
        assert result.status == "not_found"
        assert result.reason == "NO_COUNTEREXAMPLE"
        assert result.recheck is not None
        assert result.recheck.commit_sha == SHA_A
        assert clock.delays == [5.0]
        assert len(seen_queries) == 2
        assert seen_queries[0] == {"id": [str(FINDING)], "subject": ["finding"]}

    anyio.run(_run)


@MODES
@pytest.mark.parametrize(
    ("terminal_outcome", "reason"),
    [
        ("found", "STILL_PRESENT"),
        ("not_established", "NOT_REVERIFIED_BY_REVIEW"),
    ],
)
def test_wait_for_recheck_preserves_terminal_status_and_reason(
    mode: str, terminal_outcome: str, reason: str
) -> None:
    async def _run() -> None:
        with Server(
            lambda _req, _idx: Reply(
                body={
                    "rechecks": [
                        recheck_payload(subject="fix", outcome=terminal_outcome, reason=reason)
                    ]
                }
            )
        ) as server:
            async with session(mode, server.url) as client:
                result = await call(client, "wait_for_recheck", ORG, "fix", FINDING, timeout=0)
        assert result.status == terminal_outcome
        assert result.reason == reason
        assert result.recheck is not None
        assert result.recheck.outcome == terminal_outcome

    anyio.run(_run)


@MODES
def test_wait_for_recheck_timeout_zero_and_empty_history(mode: str) -> None:
    async def _run() -> None:
        with Server(lambda _req, _idx: Reply(body={"rechecks": []})) as server:
            async with session(mode, server.url) as client:
                result = await call(client, "wait_for_recheck", ORG, "evidence", FINDING, timeout=0)
        assert result.status == "timed_out"
        assert result.recheck is None
        assert result.reason == "No matching re-check was recorded."

    anyio.run(_run)


@MODES
def test_wait_for_recheck_retries_dropped_connections_and_resets_counter(
    mode: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    async def _run() -> None:
        clock = Clock(monkeypatch)
        calls = 0

        def fake_list(*_args: Any, **_kwargs: Any) -> Any:
            nonlocal calls
            idx = calls
            calls += 1
            if idx in (0, 1, 2, 4, 5, 6):
                raise ProoflineError(0, "urn:proofline:sdk:transport-unavailable", "dropped")
            if idx == 3:
                return client_module.RecheckResult.from_dict(
                    recheck_payload(outcome="pending", reason="IN_PROGRESS")
                )
            return client_module.RecheckResult.from_dict(
                recheck_payload(outcome="not_found", reason="NO_COUNTEREXAMPLE")
            )

        class _Page:
            def __init__(self, item: Any) -> None:
                self.rechecks = [item]

        async def _alist(*a: Any, **k: Any) -> Any:
            return _Page(fake_list(*a, **k))

        with Server(lambda _r, _i: Reply(body={"rechecks": []})) as server:
            async with session(mode, server.url) as client:
                if mode == "sync":
                    monkeypatch.setattr(
                        client,
                        "list_rechecks",
                        lambda *a, **k: _Page(fake_list(*a, **k)),
                    )
                else:
                    monkeypatch.setattr(client, "list_rechecks", _alist)
                result = await call(
                    client,
                    "wait_for_recheck",
                    ORG,
                    "finding",
                    FINDING,
                    timeout=600,
                )
        assert result.status == "not_found"
        assert clock.delays == [5.0, 10.0, 20.0, 40.0, 60.0, 60.0, 60.0]

    anyio.run(_run)


@MODES
def test_wait_for_recheck_raises_on_fourth_consecutive_dropped_connection(
    mode: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    async def _run() -> None:
        clock = Clock(monkeypatch)

        def fail(*_a: Any, **_k: Any) -> Any:
            raise ProoflineError(0, "urn:proofline:sdk:transport-unavailable", "dropped")

        async def _afail(*a: Any, **k: Any) -> Any:
            fail(*a, **k)

        with Server(lambda _r, _i: Reply(body={"rechecks": []})) as server:
            async with session(mode, server.url) as client:
                if mode == "sync":
                    monkeypatch.setattr(client, "list_rechecks", fail)
                else:
                    monkeypatch.setattr(client, "list_rechecks", _afail)
                with pytest.raises(ProoflineError) as exc_info:
                    await call(client, "wait_for_recheck", ORG, "finding", FINDING, timeout=120)
        assert exc_info.value.type == "urn:proofline:sdk:transport-unavailable"
        assert clock.delays == [5.0, 10.0, 20.0]

    anyio.run(_run)


@MODES
def test_wait_for_recheck_honors_retry_after_and_deadline_cap(
    mode: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    async def _run() -> None:
        clock = Clock(monkeypatch)
        replies = [
            Reply(body={"rechecks": [recheck_payload(outcome="pending", reason="IN_PROGRESS")]}),
            Reply(503, {"detail": "Unavailable."}, {"Retry-After": "60"}),
        ]
        with Server(lambda _req, index: replies[index]) as server:
            async with session(mode, server.url) as client:
                result = await call(client, "wait_for_recheck", ORG, "finding", FINDING, timeout=10)
        assert result.status == "timed_out"
        assert result.reason == "IN_PROGRESS"
        assert result.recheck is not None
        assert result.recheck.outcome == "pending"
        assert clock.delays == [5.0]
        assert len(server.requests) == 2

    anyio.run(_run)


@MODES
@pytest.mark.parametrize(
    ("org", "subject", "subject_id", "timeout", "commit_sha"),
    [
        ("not-a-uuid", "finding", FINDING, 10.0, None),
        (ORG, "finding", "not-a-uuid", 10.0, None),
        (ORG, "unknown", FINDING, 10.0, None),
        (ORG, "finding", FINDING, -1.0, None),
        (ORG, "finding", FINDING, True, None),
        (ORG, "finding", FINDING, False, None),
        (ORG, "finding", FINDING, float("nan"), None),
        (ORG, "finding", FINDING, float("inf"), None),
        (ORG, "finding", FINDING, 10.0, "deadbeef"),
    ],
)
def test_wait_for_recheck_rejects_invalid_inputs_before_request(
    mode: str,
    org: Any,
    subject: Any,
    subject_id: Any,
    timeout: Any,
    commit_sha: str | None,
) -> None:
    async def _run() -> None:
        with Server(lambda _req, _idx: Reply(body={"rechecks": []})) as server:
            async with session(mode, server.url) as client:
                with pytest.raises(ValueError):
                    await call(
                        client,
                        "wait_for_recheck",
                        org,
                        subject,
                        subject_id,
                        timeout=timeout,
                        commit_sha=commit_sha,
                    )
        assert server.requests == []

    anyio.run(_run)


@MODES
def test_wait_for_recheck_raises_on_auth_error(mode: str) -> None:
    async def _run() -> None:
        with Server(lambda _req, _idx: Reply(403, {"detail": "Forbidden"})) as server:
            async with session(mode, server.url) as client:
                with pytest.raises(ProoflineError) as exc_info:
                    await call(client, "wait_for_recheck", ORG, "finding", FINDING, timeout=10)
        assert exc_info.value.status == 403

    anyio.run(_run)
