"""Tests for waiting on several reviews under one shared deadline."""

from __future__ import annotations

import asyncio
import inspect
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from typing import Any
from uuid import UUID

import pytest
from pydantic import SecretStr

from proofline import AsyncProoflineClient, ProoflineClient, _sync_http, _transport
from proofline import client as client_module

from .fixtures import FINDING, ORG, REVIEW, code_assessment, review
from .http_server import Reply, Request, Server

Client = ProoflineClient | AsyncProoflineClient
MODES = pytest.mark.parametrize("mode", ["sync", "async"])


@asynccontextmanager
async def session(mode: str, url: str) -> AsyncIterator[Client]:
    if mode == "sync":
        with ProoflineClient(SecretStr("t"), base_url=url) as client:
            yield client
    else:
        async with AsyncProoflineClient(SecretStr("t"), base_url=url) as async_client:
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


def requested_review(request: Request) -> UUID:
    for review_id in (REVIEW, FINDING):
        if request.path.endswith(f"/reviews/{review_id}"):
            return review_id
    raise AssertionError(f"Unexpected request path {request.path}.")


@MODES
async def test_wait_for_reviews_waits_for_each_review_under_one_deadline(
    mode: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    clock = Clock(monkeypatch)
    pending = review("PENDING")
    other = review()
    other["id"] = str(FINDING)

    def respond(request: Request, index: int) -> Reply:
        if request.path.endswith(f"/reviews/{FINDING}"):
            return Reply(body=other)
        return Reply(body=pending if index == 0 else review())

    with Server(respond) as server:
        async with session(mode, server.url) as client:
            results = await call(
                client, "wait_for_reviews", ORG, [REVIEW, REVIEW, FINDING], timeout=100
            )
        assert sorted(results, key=str) == sorted([REVIEW, FINDING], key=str)
        assert results[REVIEW].status == "COMPLETED"
        assert results[REVIEW].review.id == REVIEW
        assert results[REVIEW].review_url == f"{server.url}/orgs/by-id/{ORG}/reviews/{REVIEW}"
        assert results[FINDING].status == "COMPLETED"
        assert results[FINDING].review.id == FINDING
        assert results[FINDING].review_url == f"{server.url}/orgs/by-id/{ORG}/reviews/{FINDING}"
    assert len(server.requests) == 3
    assert clock.delays == [5]


@MODES
async def test_wait_for_reviews_shared_deadline_ends_the_unreached_waits(
    mode: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    clock = Clock(monkeypatch)

    def running(review_id: UUID) -> dict[str, Any]:
        body = review("RUNNING")
        body["id"] = str(review_id)
        body.update(assessment_count=0, assessments=[], code_assessment=code_assessment("RUNNING"))
        return body

    bodies = {REVIEW: running(REVIEW), FINDING: running(FINDING)}
    with Server(lambda request, index: Reply(body=bodies[requested_review(request)])) as server:
        async with session(mode, server.url) as client:
            results = await call(client, "wait_for_reviews", ORG, [REVIEW, FINDING], timeout=12)
        assert results[REVIEW].status == "TIMED_OUT"
        assert results[FINDING].status == "TIMED_OUT"
        assert results[REVIEW].review.id == REVIEW
        if mode == "sync":
            # The first wait spends the whole deadline; the next starts after
            # it and is answered without a request.
            assert clock.delays == [5, 7]
            assert all(request.path.endswith(f"/reviews/{REVIEW}") for request in server.requests)
    assert len(server.requests) == (4 if mode == "async" else 2)


@MODES
async def test_wait_for_reviews_records_one_error_per_review(mode: str) -> None:
    def respond(request: Request, index: int) -> Reply:
        if request.path.endswith(f"/reviews/{FINDING}"):
            return Reply(404, {"detail": "No such review."})
        return Reply(body=review())

    with Server(respond) as server:
        async with session(mode, server.url) as client:
            results = await call(client, "wait_for_reviews", ORG, [REVIEW, FINDING])
        assert results[REVIEW].status == "COMPLETED"
        assert results[FINDING].status == "FAILED"
        assert "404" in (results[FINDING].reason or "")


@MODES
async def test_wait_for_reviews_rejects_bad_timeouts_and_commits_first(mode: str) -> None:
    with Server(lambda request, index: Reply(body=review())) as server:
        async with session(mode, server.url) as client:
            for kwargs in [
                {"timeout": -1},
                {"timeout": float("nan")},
                {"head_commit_shas": {REVIEW: "z" * 64}},
            ]:
                with pytest.raises(ValueError):
                    await call(client, "wait_for_reviews", ORG, [REVIEW], **kwargs)
        assert server.requests == []
