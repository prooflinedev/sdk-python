from __future__ import annotations

import time
from typing import Any
from uuid import UUID, uuid4

import pytest
import trio

from proofline import AsyncProoflineClient, ProoflineClient, ReviewRequest, RunNowMode
from proofline._transport import ProoflineError

from .client_session import MODES, call, session
from .fixtures import ORG, REPOSITORY, TOKEN
from .http_server import Reply, Request, Server

PREFIX = f"/api/v1/organizations/{ORG}/repositories"


def requested(existing: bool = False) -> dict[str, Any]:
    return {
        "automatic_reviews_paused": False,
        "existing": existing,
        "review_id": str(uuid4()),
        "run_number": 1,
    }


def refusal() -> dict[str, Any]:
    return {
        "title": "invalid request",
        "status": 400,
        "detail": f"Nothing was created for {TOKEN}.",
        "repository_name": "api",
        "refusal": {"reason": "NO_LINKED_ENVIRONMENT"},
    }


def targets(count: int, repository: UUID = REPOSITORY) -> list[ReviewRequest]:
    return [ReviewRequest(repository, number) for number in range(1, count + 1)]


def number(request: Request) -> int:
    return int(request.path.rsplit("/", 2)[-2])


@MODES
async def test_request_reviews_keeps_order_and_reports_each_request(mode: str) -> None:
    def respond(request: Request, index: int) -> Reply:
        return Reply(200, requested(existing=number(request) == 3))

    with Server(respond) as server:
        async with session(mode, server.url) as client:
            outcomes = await call(client, "request_reviews", ORG, targets(5), concurrency=3)

    assert [outcome.request.pull_request_number for outcome in outcomes] == [1, 2, 3, 4, 5]
    assert [outcome.status for outcome in outcomes] == [
        "REQUESTED",
        "REQUESTED",
        "EXISTING",
        "REQUESTED",
        "REQUESTED",
    ]
    assert all(outcome.review_id is not None and outcome.run_number == 1 for outcome in outcomes)
    assert all(outcome.error is None for outcome in outcomes)
    assert sorted(number(request) for request in server.requests) == [1, 2, 3, 4, 5]
    assert all(request.method == "POST" for request in server.requests)
    assert all(request.path.startswith(PREFIX) for request in server.requests)


@MODES
async def test_request_reviews_keeps_one_refusal_from_ending_the_batch(mode: str) -> None:
    def respond(request: Request, index: int) -> Reply:
        if number(request) == 2:
            return Reply(400, refusal())
        return Reply(200, requested())

    with Server(respond) as server:
        async with session(mode, server.url) as client:
            outcomes = await call(client, "request_reviews", ORG, targets(5), concurrency=2)

    assert [outcome.status for outcome in outcomes] == [
        "REQUESTED",
        "REFUSED",
        "REQUESTED",
        "REQUESTED",
        "REQUESTED",
    ]
    refused = outcomes[1]
    assert isinstance(refused.error, ProoflineError)
    assert refused.error.refusal is not None
    assert refused.error.refusal.reason == "NO_LINKED_ENVIRONMENT"
    assert refused.review_id is None
    assert len(server.requests) == 5


@MODES
async def test_request_reviews_reports_a_request_with_no_verdict(mode: str) -> None:
    def respond(request: Request, index: int) -> Reply:
        if number(request) == 1:
            time.sleep(0.6)
        return Reply(200, requested())

    with Server(respond) as server:
        async with session(mode, server.url, timeout=0.2) as client:
            outcomes = await call(client, "request_reviews", ORG, targets(2), concurrency=2)

    assert outcomes[0].status == "FAILED"
    assert isinstance(outcomes[0].error, ProoflineError)
    assert outcomes[0].error.status == 0
    assert outcomes[1].status == "REQUESTED"


@MODES
async def test_request_reviews_holds_the_concurrency_it_is_given(mode: str) -> None:
    in_flight = [0]
    peak = [0]

    def respond(request: Request, index: int) -> Reply:
        in_flight[0] += 1
        peak[0] = max(peak[0], in_flight[0])
        try:
            time.sleep(0.05)
            return Reply(200, requested())
        finally:
            in_flight[0] -= 1

    with Server(respond) as server:
        async with session(mode, server.url) as client:
            outcomes = await call(client, "request_reviews", ORG, targets(6), concurrency=2)

    assert [outcome.status for outcome in outcomes] == ["REQUESTED"] * 6
    assert 1 < peak[0] <= 2


@MODES
async def test_request_reviews_sends_the_reuse_mode(mode: str) -> None:
    def respond(request: Request, index: int) -> Reply:
        return Reply(200, requested())

    with Server(respond) as server:
        async with session(mode, server.url) as client:
            await call(client, "request_reviews", ORG, targets(1), mode=RunNowMode.FULL)

    assert server.requests[0].body == b'{"mode":"FULL"}'


@pytest.mark.parametrize(
    "requests, concurrency",
    [
        ([], 4),
        ([ReviewRequest(REPOSITORY, 1), ReviewRequest(REPOSITORY, 1)], 4),
        ([ReviewRequest(REPOSITORY, 0)], 4),
        ([ReviewRequest(REPOSITORY, 1)], 0),
    ],
)
def test_request_reviews_refuses_an_unusable_batch_before_it_spends_one(
    requests: list[ReviewRequest], concurrency: int
) -> None:
    def respond(request: Request, index: int) -> Reply:
        raise AssertionError("no request may reach the server")

    with Server(respond) as server, pytest.raises(ValueError):
        with ProoflineClient(TOKEN, base_url=server.url) as client:
            client.request_reviews(ORG, requests, concurrency=concurrency)
    assert server.requests == []


def test_request_reviews_runs_on_trio() -> None:
    def respond(request: Request, index: int) -> Reply:
        return Reply(200, requested())

    async def run() -> list[str]:
        async with AsyncProoflineClient(TOKEN, base_url=server.url) as client:
            outcomes = await client.request_reviews(ORG, targets(4), concurrency=2)
        return [outcome.status for outcome in outcomes]

    with Server(respond) as server:
        statuses = trio.run(run)

    assert statuses == ["REQUESTED"] * 4
    assert len(server.requests) == 4
