from __future__ import annotations

from typing import Any
from uuid import UUID

import pytest

from proofline import (
    AsyncProoflineClient,
    CustomerReviewDetail,
    ProoflineClient,
    ProoflineError,
)

from .client_session import MODES, Clock, call, session
from .fixtures import (
    CODE_ASSESSMENT,
    FINDING,
    ORG,
    REVIEW,
    code_assessment,
    review,
    review_at,
)
from .http_server import Reply, Request, Server


@MODES
async def test_wait_rejects_invalid_ids_before_any_request(mode: str) -> None:
    with Server(lambda request, index: Reply(body=review())) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ValueError, match="organization_id"):
                await call(client, "wait_for_review", "org/../../admin", REVIEW)
            with pytest.raises(ValueError, match="review_id"):
                await call(client, "wait_for_review", ORG, "not-a-uuid")
        assert server.requests == []


@MODES
async def test_wait_normalizes_uuid_strings(mode: str) -> None:
    with Server(lambda request, index: Reply(body=review())) as server:
        async with session(mode, server.url) as client:
            result = await call(client, "wait_for_review", ORG.hex, str(REVIEW), timeout=0)
        assert len(server.requests) == 1
        assert server.requests[0].path == f"/api/v1/organizations/{ORG}/reviews/{REVIEW}"
        assert result.status == "COMPLETED"
        assert result.review.id == REVIEW
        assert result.review_url == f"{server.url}/orgs/by-id/{ORG}/reviews/{REVIEW}"


@MODES
async def test_polling_backoff_and_timeout_keep_review_url_and_last_record(
    mode: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    clock = Clock(monkeypatch)
    body = review("RUNNING")
    body.update(assessment_count=0, assessments=[], code_assessment=code_assessment("RUNNING"))
    with Server(lambda request, index: Reply(body=body)) as server:
        async with session(mode, server.url) as client:
            result = await call(client, "wait_for_review", ORG, REVIEW, timeout=260)
            assert result.status == "TIMED_OUT"
            assert result.review.id == REVIEW
            assert result.review.code_assessment.id == CODE_ASSESSMENT
            assert result.gaps[0].assessment_id == CODE_ASSESSMENT
            assert result.review_url == f"{server.url}/orgs/by-id/{ORG}/reviews/{REVIEW}"
        assert clock.delays == [5, 10, 20, 40, 60, 60, 60, 5]
        assert len(server.requests) == 8


@MODES
@pytest.mark.parametrize("status", ["COMPLETED", "RUNNING"])
async def test_zero_wait_reads_once(
    mode: str, status: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    clock = Clock(monkeypatch)
    with Server(lambda request, index: Reply(body=review(status))) as server:
        async with session(mode, server.url) as client:
            result = await call(client, "wait_for_review", ORG, REVIEW, timeout=0)
        assert result.status == ("COMPLETED" if status == "COMPLETED" else "TIMED_OUT")
        assert result.review.id == REVIEW
        assert len(server.requests) == 1
        assert clock.delays == []


@MODES
async def test_zero_wait_keeps_a_retryable_problem_without_a_second_read(mode: str) -> None:
    with Server(
        lambda request, index: Reply(503, {"detail": "Unavailable."}, {"Retry-After": "0"})
    ) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as raised:
                await call(client, "wait_for_review", ORG, REVIEW, timeout=0)
        assert raised.value.status == 503
        assert len(server.requests) == 1


class LostConnection(Exception):
    """The test server closes the connection without a response, as a restart does."""


def replay(*steps: str) -> Any:
    replies = {"running": review("RUNNING"), "done": review(), "malformed": b"{"}

    def respond(request: Request, index: int) -> Reply:
        step = steps[min(index, len(steps) - 1)]
        if step == "drop":
            raise LostConnection
        return Reply(body=replies[step])

    return respond


@MODES
async def test_wait_reads_again_after_a_lost_connection(
    mode: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    clock = Clock(monkeypatch)
    with Server(replay("drop", "done")) as server:
        async with session(mode, server.url) as client:
            result = await call(client, "wait_for_review", ORG, REVIEW, timeout=60)
        assert result.status == "COMPLETED"
        assert result.review.id == REVIEW
        assert len(server.requests) == 2
        assert clock.delays == [5]


@MODES
async def test_wait_raises_when_the_connection_is_lost_four_times_in_a_row(
    mode: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    clock = Clock(monkeypatch)
    with Server(replay("drop")) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as raised:
                await call(client, "wait_for_review", ORG, REVIEW, timeout=300)
        assert raised.value.type == "urn:proofline:sdk:transport-unavailable"
        assert len(server.requests) == 4
        assert clock.delays == [5, 10, 20]


@MODES
async def test_a_successful_read_resets_the_lost_connection_count(
    mode: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    clock = Clock(monkeypatch)
    steps = ("drop", "running", "drop", "drop", "drop", "done")
    with Server(replay(*steps)) as server:
        async with session(mode, server.url) as client:
            result = await call(client, "wait_for_review", ORG, REVIEW, timeout=300)
        assert result.status == "COMPLETED"
        assert len(server.requests) == len(steps)
        assert clock.delays == [5, 10, 20, 40, 60]


@MODES
async def test_zero_wait_keeps_a_lost_connection_without_a_second_read(mode: str) -> None:
    with Server(replay("drop", "done")) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as raised:
                await call(client, "wait_for_review", ORG, REVIEW, timeout=0)
        assert raised.value.type == "urn:proofline:sdk:transport-unavailable"
        assert len(server.requests) == 1


@MODES
async def test_wait_reads_again_only_after_a_lost_connection(
    mode: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    clock = Clock(monkeypatch)
    with Server(replay("malformed", "done")) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as raised:
                await call(client, "wait_for_review", ORG, REVIEW, timeout=60)
        assert raised.value.type == "urn:proofline:sdk:invalid-response"
        assert len(server.requests) == 1
        assert clock.delays == []


def cut_off(status: int, retry_after: str | None) -> Reply:
    # The status line and headers arrive; the body ends after five bytes.
    headers = {} if retry_after is None else {"Retry-After": retry_after}
    return Reply(status, {"detail": "Slow down."}, headers, disconnect_after=5)


@MODES
@pytest.mark.parametrize("status", [429, 503])
@pytest.mark.parametrize(
    ("retry_after", "timeout", "outcome_status", "delays"),
    [
        # The next read waits for the Retry-After the cut-off problem sent.
        ("30", 300, "COMPLETED", [30]),
        # The wait honours a Retry-After past the transport's own 60 s retry cap.
        ("120", 300, "COMPLETED", [120]),
        # A shorter Retry-After never polls sooner than the normal interval.
        ("1", 300, "COMPLETED", [5]),
        (None, 300, "COMPLETED", [5]),
        # A Retry-After that would reach the deadline ends the wait without sleeping.
        ("30", 20, "TIMED_OUT", []),
    ],
)
async def test_wait_keeps_retry_after_when_a_retryable_problem_body_is_cut_off(
    mode: str,
    status: int,
    retry_after: str | None,
    timeout: float,
    outcome_status: str,
    delays: list[float],
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    clock = Clock(monkeypatch)

    def respond(request: Request, index: int) -> Reply:
        return cut_off(status, retry_after) if index == 0 else Reply(body=review())

    with Server(respond) as server:
        async with session(mode, server.url) as client:
            result = await call(client, "wait_for_review", ORG, REVIEW, timeout=timeout)
        assert result.status == outcome_status
        assert len(server.requests) == (2 if outcome_status == "COMPLETED" else 1)
    assert clock.delays == delays


@MODES
async def test_cut_off_retryable_problems_count_toward_the_lost_connection_limit(
    mode: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    clock = Clock(monkeypatch)
    with Server(lambda request, index: cut_off(429, "1")) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as raised:
                await call(client, "wait_for_review", ORG, REVIEW, timeout=300)
        assert raised.value.type == "urn:proofline:sdk:transport-unavailable"
        assert raised.value.status == 0
        assert len(server.requests) == 4
    assert clock.delays == [5, 10, 20]


@MODES
async def test_a_cut_off_retryable_problem_outside_a_wait_is_still_a_lost_connection(
    mode: str,
) -> None:
    with Server(lambda request, index: cut_off(503, "30")) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as raised:
                await call(client, "get_review", ORG, REVIEW)
        assert raised.value.type == "urn:proofline:sdk:transport-unavailable"
        assert raised.value.status == 0
        assert len(server.requests) == 1


@MODES
async def test_lost_connections_until_the_deadline_time_out(
    mode: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    clock = Clock(monkeypatch)
    with Server(replay("drop")) as server:
        async with session(mode, server.url) as client:
            result = await call(client, "wait_for_review", ORG, REVIEW, timeout=10)
        assert result.status == "TIMED_OUT"
        assert result.review is None
        assert result.review_url == f"{server.url}/orgs/by-id/{ORG}/reviews/{REVIEW}"
        assert len(server.requests) == 2
        assert clock.delays == [5, 5]


@MODES
@pytest.mark.parametrize("wrong_id", [False, True])
async def test_wait_evaluates_review_decoded_at_the_deadline(
    mode: str, wrong_id: bool, monkeypatch: pytest.MonkeyPatch
) -> None:
    clock = Clock(monkeypatch)
    body = review("RUNNING" if wrong_id else "COMPLETED")
    if wrong_id:
        body["id"] = str(FINDING)
    sync_get = ProoflineClient.get_review
    async_get = AsyncProoflineClient.get_review

    def finish_sync(client: ProoflineClient, org_id: UUID, review_id: UUID) -> CustomerReviewDetail:
        decoded = sync_get(client, org_id, review_id)
        clock.now += 10
        return decoded

    async def finish_async(
        client: AsyncProoflineClient, org_id: UUID, review_id: UUID
    ) -> CustomerReviewDetail:
        decoded = await async_get(client, org_id, review_id)
        clock.now += 10
        return decoded

    monkeypatch.setattr(ProoflineClient, "get_review", finish_sync)
    monkeypatch.setattr(AsyncProoflineClient, "get_review", finish_async)
    with Server(lambda request, index: Reply(body=body)) as server:
        async with session(mode, server.url) as client:
            if wrong_id:
                with pytest.raises(ProoflineError) as raised:
                    await call(client, "wait_for_review", ORG, REVIEW, timeout=10)
                assert raised.value.type == "urn:proofline:sdk:invalid-response"
            else:
                result = await call(client, "wait_for_review", ORG, REVIEW, timeout=10)
                assert result.status == "COMPLETED"
                assert result.review.id == REVIEW
        assert len(server.requests) == 1
        assert clock.delays == []


@MODES
async def test_wait_refuses_boolean_and_non_numeric_timeouts_before_http(mode: str) -> None:
    with Server(lambda request, index: Reply(body=review_at("d" * 64))) as server:
        async with session(mode, server.url) as client:
            for value in (True, False, "30", None, float("nan"), float("inf"), -1):
                with pytest.raises(ValueError, match="timeout"):
                    await call(client, "wait_for_review", ORG, REVIEW, timeout=value)
            assert server.requests == []


@pytest.mark.parametrize("value", [True, False, "30", None, 0, float("nan")])
def test_client_refuses_boolean_and_non_numeric_http_timeouts(value: Any) -> None:
    with pytest.raises(ValueError, match="timeout"):
        ProoflineClient("t" * 20, timeout=value)
    with pytest.raises(ValueError, match="timeout"):
        AsyncProoflineClient("t" * 20, timeout=value)
