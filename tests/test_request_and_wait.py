from __future__ import annotations

from typing import Any

from proofline import CommitReviewRequest, ReviewRequestOutcome, RunNowMode, RunNowRequest

from .fixtures import ORG, REPOSITORY, REVIEW, review
from .http_server import Reply, Request, Server
from .test_http import MODES, call, session

COMMIT = CommitReviewRequest(base_commit_sha="b" * 40, head_commit_sha="c" * 40)


def run_now_body(existing: bool = False) -> dict[str, Any]:
    return {
        "review_id": str(REVIEW),
        "run_number": 3,
        "existing": existing,
        "automatic_reviews_paused": False,
    }


@MODES
async def test_request_and_wait_review_posts_then_waits(mode: str) -> None:
    def respond(request: Request, index: int) -> Reply:
        if request.method == "POST":
            assert request.path.endswith(f"/repositories/{REPOSITORY}/pull-requests/42/review")
            return Reply(body=run_now_body())
        return Reply(body=review())

    with Server(respond) as server:
        async with session(mode, server.url) as client:
            result = await call(client, "request_and_wait_review", ORG, REPOSITORY, 42, timeout=100)
        assert isinstance(result, ReviewRequestOutcome)
        assert result.request.review_id == REVIEW
        assert result.request.existing is False
        assert result.outcome.status == "COMPLETED"
        assert result.outcome.review.id == REVIEW
        assert [request.method for request in server.requests] == ["POST", "GET"]


@MODES
async def test_request_and_wait_commit_review_keeps_existing_flag(mode: str) -> None:
    def respond(request: Request, index: int) -> Reply:
        if request.method == "POST":
            assert request.path.endswith(f"/repositories/{REPOSITORY}/commit-reviews")
            return Reply(body={"review_id": str(REVIEW), "existing": True})
        return Reply(body=review())

    with Server(respond) as server:
        async with session(mode, server.url) as client:
            result = await call(
                client,
                "request_and_wait_commit_review",
                ORG,
                REPOSITORY,
                body=COMMIT,
                timeout=100,
            )
        assert isinstance(result, ReviewRequestOutcome)
        assert result.request.existing is True
        assert result.outcome.status == "COMPLETED"
        assert [request.method for request in server.requests] == ["POST", "GET"]


@MODES
async def test_request_and_wait_review_forwards_the_body(mode: str) -> None:
    import json

    sent = {"mode": "FULL"}

    def respond(request: Request, index: int) -> Reply:
        if request.method == "POST":
            assert json.loads(request.body) == sent
            return Reply(body=run_now_body(existing=True))
        return Reply(body=review())

    with Server(respond) as server:
        async with session(mode, server.url) as client:
            result = await call(
                client,
                "request_and_wait_review",
                ORG,
                REPOSITORY,
                42,
                body=RunNowRequest(mode=RunNowMode.FULL),
                timeout=100,
            )
        assert result.request.existing is True
        assert result.outcome.status == "COMPLETED"
