from __future__ import annotations

import asyncio
import json
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from typing import Any
from urllib.parse import parse_qs, urlsplit
from uuid import UUID

import pytest
from pydantic import SecretStr

from proofline import (
    AsyncProoflineClient,
    ProoflineClient,
    ProoflineError,
    _sync_http,
    _transport,
)
from proofline import client as client_module

from .fixtures import FINDING, ORG, REPOSITORY, REVIEW, TOKEN, page, summary
from .http_server import Reply, Request, Server

Client = ProoflineClient | AsyncProoflineClient
MODES = pytest.mark.parametrize("mode", ["sync", "async"])
SESSION_ID = UUID("00000000-0000-4000-8000-000000000010")
CONNECTION_ID = UUID("00000000-0000-4000-8000-000000000011")
USER_ID = UUID("00000000-0000-4000-8000-000000000012")
LEARNING_ID_1 = UUID("00000000-0000-4000-8000-000000000021")
LEARNING_ID_2 = UUID("00000000-0000-4000-8000-000000000022")


@asynccontextmanager
async def session(mode: str, url: str, **kwargs: Any) -> AsyncIterator[Client]:
    if mode == "sync":
        with ProoflineClient(SecretStr(TOKEN), base_url=url, **kwargs) as client:
            yield client
    else:
        async with AsyncProoflineClient(SecretStr(TOKEN), base_url=url, **kwargs) as async_client:
            yield async_client


async def collect_iter(iterator: Any) -> list[Any]:
    if hasattr(iterator, "__aiter__"):
        return [item async for item in iterator]
    return list(iterator)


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


def _learning(learning_id: UUID, sentence: str) -> dict[str, Any]:
    return {
        "id": str(learning_id),
        "scope": {"kind": "organization"},
        "sentence": sentence,
        "status": "proposed",
        "last_confirmed_at": "2026-12-01T00:00:00Z",
        "evidence": [],
    }


def _agent_session(*, done: bool, status: str = "RUNNING") -> dict[str, Any]:
    return {
        "id": str(SESSION_ID),
        "finding_id": str(FINDING),
        "review_id": str(REVIEW),
        "connection_id": str(CONNECTION_ID),
        "requested_by_user_id": str(USER_ID),
        "vendor": "CURSOR_CLOUD_AGENTS",
        "status": status,
        "done": done,
        "attempt": 1,
        "target": {
            "github_repository_id": 123,
            "head_sha": "a" * 40,
            "pull_request_number": 42,
            "repository_full_name": "owner/repo",
            "repository_id": str(REPOSITORY),
        },
        "created_at": "2026-12-01T00:00:00Z",
        "updated_at": "2026-12-01T00:01:00Z",
    }


@MODES
async def test_iter_pull_request_reviews_paginates_and_enforces_bounds(mode: str) -> None:
    pages = [
        {**page(), "next_cursor": "c2", "truncated": True, "items": [summary("COMPLETED")]},
        {**page(), "next_cursor": None, "truncated": False, "items": [summary("FAILED")]},
    ]

    def respond(request: Request, index: int) -> Reply:
        url = urlsplit(request.path)
        assert url.path == f"/api/v1/organizations/{ORG}/reviews/pr/owner%2Frepo/42"
        qs = parse_qs(url.query)
        assert qs["limit"] == ["1"]
        if index == 1:
            assert qs["cursor"] == ["c2"]
        return Reply(body=pages[index])

    with Server(respond) as server:
        async with session(mode, server.url) as client:
            items = await collect_iter(
                client.iter_pull_request_reviews(ORG, "owner/repo", 42, page_size=1)
            )
            assert [item.status for item in items] == ["COMPLETED", "FAILED"]

    with Server(respond) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as raised:
                await collect_iter(
                    client.iter_pull_request_reviews(
                        ORG, "owner/repo", 42, page_size=1, max_items=1
                    )
                )
            assert raised.value.type == "urn:proofline:sdk:pagination-limit"


@MODES
async def test_iter_export_rows_streams_pages_and_enforces_max_items(mode: str) -> None:
    pages = [
        (
            [
                {"dataset_version": 1, "review_id": "r1"},
                {"dataset_version": 1, "review_id": "r2"},
            ],
            "cursor-2",
        ),
        (
            [
                {"dataset_version": 1, "review_id": "r3"},
            ],
            None,
        ),
    ]

    def respond(request: Request, index: int) -> Reply:
        rows, next_cursor = pages[index]
        headers = {
            "Content-Type": "application/x-ndjson",
            "x-proofline-export-version": "1",
            "x-proofline-export-settled-until": "2026-12-02T00:00:00Z",
        }
        if next_cursor is not None:
            headers["x-proofline-export-next-cursor"] = next_cursor
        body = ("\n".join(json.dumps(row) for row in rows) + "\n").encode("utf-8")
        return Reply(body=body, headers=headers)

    with Server(respond) as server:
        async with session(mode, server.url) as client:
            rows = await collect_iter(
                client.iter_export_rows(
                    ORG,
                    "reviews",
                    from_time="2026-12-01T00:00:00Z",
                    to_time="2026-12-02T00:00:00Z",
                )
            )
            assert [row["review_id"] for row in rows] == ["r1", "r2", "r3"]

    with Server(respond) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as raised:
                await collect_iter(
                    client.iter_export_rows(
                        ORG,
                        "reviews",
                        from_time="2026-12-01T00:00:00Z",
                        to_time="2026-12-02T00:00:00Z",
                        max_items=2,
                    )
                )
            assert raised.value.type == "urn:proofline:sdk:pagination-limit"

            with pytest.raises(ValueError, match="max_items"):
                await collect_iter(
                    client.iter_export_rows(
                        ORG,
                        "reviews",
                        from_time="2026-12-01T00:00:00Z",
                        to_time="2026-12-02T00:00:00Z",
                        max_items=0,
                    )
                )


@MODES
async def test_iter_learnings_paginates_and_rejects_cursor_cycles(mode: str) -> None:
    pages = [
        {"items": [_learning(LEARNING_ID_1, "Rule one.")], "next_cursor": "l2"},
        {"items": [_learning(LEARNING_ID_2, "Rule two.")], "next_cursor": None},
    ]

    def respond(request: Request, index: int) -> Reply:
        url = urlsplit(request.path)
        assert url.path == f"/v2/orgs/{ORG}/learnings"
        qs = parse_qs(url.query)
        assert qs["limit"] == ["1"]
        assert qs["repository_id"] == [str(REPOSITORY)]
        assert qs["status"] == ["proposed"]
        if index == 1:
            assert qs["cursor"] == ["l2"]
        return Reply(body=pages[index])

    with Server(respond) as server:
        async with session(mode, server.url) as client:
            items = await collect_iter(
                client.iter_learnings(ORG, repository_id=REPOSITORY, status="proposed", page_size=1)
            )
            assert [item.id for item in items] == [LEARNING_ID_1, LEARNING_ID_2]

    def cyclic_respond(request: Request, index: int) -> Reply:
        return Reply(body={"items": [_learning(LEARNING_ID_1, "Loop.")], "next_cursor": "same"})

    with Server(cyclic_respond) as server:
        async with session(mode, server.url) as client:
            yielded: list[Any] = []
            with pytest.raises(ProoflineError) as raised:
                iterator = client.iter_learnings(ORG, page_size=1)
                if hasattr(iterator, "__aiter__"):
                    async for item in iterator:
                        yielded.append(item)
                else:
                    for item in iterator:
                        yielded.append(item)
            assert raised.value.type == "urn:proofline:sdk:invalid-pagination"
            assert [item.id for item in yielded] == [LEARNING_ID_1]

    with Server(respond) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as raised:
                await collect_iter(
                    client.iter_learnings(
                        ORG, repository_id=REPOSITORY, status="proposed", page_size=1, max_items=1
                    )
                )
            assert raised.value.type == "urn:proofline:sdk:pagination-limit"


@MODES
async def test_wait_for_agent_session_polls_until_done_and_handles_timeout(
    mode: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    clock = Clock(monkeypatch)
    replies = [
        Reply(body=_agent_session(done=False, status="RUNNING")),
        Reply(body=_agent_session(done=True, status="COMPLETED")),
    ]

    with Server(lambda request, index: replies[index]) as server:
        async with session(mode, server.url) as client:
            if isinstance(client, AsyncProoflineClient):
                result = await client.wait_for_agent_session(ORG, SESSION_ID, timeout=30)
            else:
                result = await asyncio.to_thread(
                    client.wait_for_agent_session, ORG, SESSION_ID, timeout=30
                )
            assert result.done is True
            assert result.status == "COMPLETED"
            assert clock.delays == [5.0]

    with Server(lambda request, index: Reply(body=_agent_session(done=False))) as server:
        async with session(mode, server.url) as client:
            if isinstance(client, AsyncProoflineClient):
                timed_out = await client.wait_for_agent_session(ORG, SESSION_ID, timeout=0)
            else:
                timed_out = await asyncio.to_thread(
                    client.wait_for_agent_session, ORG, SESSION_ID, timeout=0
                )
            assert timed_out.done is False
            assert timed_out.status == "RUNNING"

            with pytest.raises(ValueError, match="timeout"):
                if isinstance(client, AsyncProoflineClient):
                    await client.wait_for_agent_session(ORG, SESSION_ID, timeout=-1)
                else:
                    client.wait_for_agent_session(ORG, SESSION_ID, timeout=-1)

    malformed = {**_agent_session(done=False), "done": "false"}
    with Server(lambda request, index: Reply(body=malformed)) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as raised:
                if isinstance(client, AsyncProoflineClient):
                    await client.wait_for_agent_session(ORG, SESSION_ID, timeout=5)
                else:
                    await asyncio.to_thread(
                        client.wait_for_agent_session, ORG, SESSION_ID, timeout=5
                    )
            assert raised.value.type == "urn:proofline:sdk:invalid-response"

    wrong_id = {**_agent_session(done=True), "id": str(REVIEW)}
    with Server(lambda request, index: Reply(body=wrong_id)) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as raised:
                if isinstance(client, AsyncProoflineClient):
                    await client.wait_for_agent_session(ORG, SESSION_ID, timeout=5)
                else:
                    await asyncio.to_thread(
                        client.wait_for_agent_session, ORG, SESSION_ID, timeout=5
                    )
            assert raised.value.type == "urn:proofline:sdk:invalid-response"

    def raise_deadline(*args: Any, **kwargs: Any) -> Any:
        raise _transport.RetryDeadlineExceeded(0, "urn:proofline:sdk:timeout", "deadline")

    with Server(lambda request, index: Reply(body=_agent_session(done=False))) as server:
        async with session(mode, server.url) as client:
            monkeypatch.setattr(client, "get_agent_session", raise_deadline)
            with pytest.raises(ProoflineError) as raised:
                if isinstance(client, AsyncProoflineClient):
                    await client.wait_for_agent_session(ORG, SESSION_ID, timeout=5)
                else:
                    await asyncio.to_thread(
                        client.wait_for_agent_session, ORG, SESSION_ID, timeout=5
                    )
            assert raised.value.type == "urn:proofline:sdk:timeout"

            with pytest.raises(ValueError, match="timeout"):
                if isinstance(client, AsyncProoflineClient):
                    await client.wait_for_agent_session(ORG, SESSION_ID, timeout=True)
                else:
                    client.wait_for_agent_session(ORG, SESSION_ID, timeout=True)

    def raise_invalid_at_deadline(*args: Any, **kwargs: Any) -> Any:
        clock.now += 10
        raise _transport.invalid_response()

    with Server(lambda request, index: Reply(body=_agent_session(done=False))) as server:
        async with session(mode, server.url) as client:
            monkeypatch.setattr(client, "get_agent_session", raise_invalid_at_deadline)
            with pytest.raises(ProoflineError) as raised:
                if isinstance(client, AsyncProoflineClient):
                    await client.wait_for_agent_session(ORG, SESSION_ID, timeout=5)
                else:
                    await asyncio.to_thread(
                        client.wait_for_agent_session, ORG, SESSION_ID, timeout=5
                    )
            assert raised.value.type == "urn:proofline:sdk:invalid-response"


@MODES
@pytest.mark.parametrize("bad_limit", [True, 1.5])
async def test_pagination_rejects_non_int_limits(mode: str, bad_limit: Any) -> None:
    with Server(lambda request, index: Reply(body=page())) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ValueError, match="Pagination requires"):
                await collect_iter(
                    client.iter_pull_request_reviews(ORG, "owner/repo", 42, max_items=bad_limit)
                )
            with pytest.raises(ValueError, match="Pagination requires"):
                await collect_iter(client.iter_learnings(ORG, page_size=bad_limit))
