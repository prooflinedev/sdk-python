"""proofline.testing: the real clients against the fake server."""

from __future__ import annotations

from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from typing import Any
from uuid import uuid4

import pytest

from proofline import AsyncProoflineClient, ProoflineClient, ProoflineError
from proofline.testing import ORGANIZATION_ID, REPOSITORY_ID, TOKEN, FakeProofline, fake_finding

from .client_session import MODES, Clock, call


@asynccontextmanager
async def connect(mode: str, fake: FakeProofline) -> AsyncIterator[Any]:
    if mode == "sync":
        with ProoflineClient(TOKEN, base_url=fake.url) as client:
            yield client
    else:
        async with AsyncProoflineClient(TOKEN, base_url=fake.url) as async_client:
            yield async_client


@MODES
async def test_a_requested_review_is_the_one_added_for_that_pull_request(mode: str) -> None:
    with FakeProofline() as fake:
        review_id = fake.add_review(pull_request_number=7)
        async with connect(mode, fake) as client:
            response = await call(client, "request_review", ORGANIZATION_ID, REPOSITORY_ID, 7)
    assert (response.review_id, response.run_number, response.existing) == (review_id, 1, True)


async def test_requesting_an_unknown_pull_request_is_a_404() -> None:
    with FakeProofline() as fake:
        async with connect("sync", fake) as client:
            with pytest.raises(ProoflineError) as raised:
                client.request_review(ORGANIZATION_ID, REPOSITORY_ID, 9)
    assert raised.value.status == 404


@MODES
async def test_wait_for_review_walks_the_states_and_returns_the_findings(
    mode: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    clock = Clock(monkeypatch)
    with FakeProofline() as fake:
        review_id = fake.add_review(
            states=("PENDING", "RUNNING", "COMPLETED"),
            findings=[fake_finding(severity="SERIOUS", claim="Token is logged.")],
        )
        async with connect(mode, fake) as client:
            outcome = await call(client, "wait_for_review", ORGANIZATION_ID, review_id)
    assert outcome.status == "COMPLETED"
    assert outcome.review is not None
    assert outcome.review.code_assessment.findings[0].claim == "Token is logged."
    assert outcome.review.finding_count == 1
    assert clock.delays == [5.0, 10.0]


@pytest.mark.parametrize("state", ["INCOMPLETE", "FAILED", "STOPPED"])
async def test_wait_for_review_reports_how_a_review_ended(state: str) -> None:
    with FakeProofline() as fake:
        review_id = fake.add_review(states=(state,))
        async with connect("sync", fake) as client:
            outcome = client.wait_for_review(ORGANIZATION_ID, review_id, timeout=0)
    assert outcome.status == state


async def test_wait_for_review_holds_a_review_to_its_head_commit() -> None:
    with FakeProofline() as fake:
        review_id = fake.add_review(head_commit_sha="c" * 40)
        async with connect("sync", fake) as client:
            same = client.wait_for_review(
                ORGANIZATION_ID, review_id, timeout=0, head_commit_sha="c" * 40
            )
            other = client.wait_for_review(
                ORGANIZATION_ID, review_id, timeout=0, head_commit_sha="d" * 40
            )
    assert (same.status, other.status) == ("COMPLETED", "INCOMPLETE")


@MODES
async def test_list_reviews_returns_the_latest_run_of_each_pull_request(mode: str) -> None:
    with FakeProofline() as fake:
        fake.add_review(pull_request_number=1)
        second_run = fake.add_review(pull_request_number=1)
        other = fake.add_review(pull_request_number=2, states=("RUNNING",))
        async with connect(mode, fake) as client:
            page = await call(client, "list_reviews", ORGANIZATION_ID)
    assert [(item.id, item.run_number) for item in page.items] == [(other, 1), (second_run, 2)]
    assert page.truncated is False


async def test_listing_does_not_advance_the_states() -> None:
    with FakeProofline() as fake:
        review_id = fake.add_review(states=("PENDING", "COMPLETED"))
        async with connect("sync", fake) as client:
            before = client.list_reviews(ORGANIZATION_ID).items[0].status
            first_read = client.get_review(ORGANIZATION_ID, review_id).status
            after = client.list_reviews(ORGANIZATION_ID).items[0].status
    assert (before, first_read, after) == ("PENDING", "PENDING", "PENDING")


async def test_iter_reviews_follows_pages_that_survive_a_new_review() -> None:
    with FakeProofline() as fake:
        oldest = fake.add_review(pull_request_number=1)
        newer = fake.add_review(pull_request_number=2)
        async with connect("sync", fake) as client:
            iterator = client.iter_reviews(ORGANIZATION_ID, page_size=1)
            first = next(iterator)
            fake.add_review(pull_request_number=3)
            rest = list(iterator)
    assert [first.id, *(item.id for item in rest)] == [newer, oldest]


async def test_list_reviews_filters_by_repository() -> None:
    elsewhere = uuid4()
    with FakeProofline() as fake:
        fake.add_review()
        wanted = fake.add_review(repository_id=elsewhere)
        async with connect("sync", fake) as client:
            page = client.list_reviews(ORGANIZATION_ID, repository=elsewhere)
    assert [item.id for item in page.items] == [wanted]


async def test_a_filter_the_fake_does_not_model_is_refused_by_name() -> None:
    with FakeProofline() as fake:
        async with connect("sync", fake) as client:
            with pytest.raises(ProoflineError) as raised:
                client.list_reviews(ORGANIZATION_ID, query="status:FAILED")
    assert raised.value.status == 400
    assert "query" in str(raised.value.detail)


async def test_an_unknown_review_is_a_404() -> None:
    with FakeProofline() as fake:
        async with connect("sync", fake) as client:
            with pytest.raises(ProoflineError) as raised:
                client.get_review(ORGANIZATION_ID, uuid4())
    assert raised.value.status == 404


async def test_the_fake_records_requests_and_checks_the_token() -> None:
    with FakeProofline() as fake:
        with ProoflineClient("pln_wrong", base_url=fake.url) as client:
            with pytest.raises(ProoflineError) as raised:
                client.list_reviews(ORGANIZATION_ID)
        with ProoflineClient(TOKEN, base_url=fake.url) as client:
            client.list_reviews(ORGANIZATION_ID)
    assert raised.value.status == 401
    assert [method for method, _ in fake.requests] == ["GET", "GET"]


@pytest.mark.parametrize(
    "arguments",
    [
        {"states": ()},
        {"states": ("DONE",)},
        {"findings": [{"claim": "incomplete"}]},
        {"head_commit_sha": "short"},
    ],
)
def test_a_broken_setup_fails_when_it_is_written(arguments: dict[str, Any]) -> None:
    with FakeProofline() as fake, pytest.raises(ValueError):
        fake.add_review(**arguments)


async def test_a_cursor_the_fake_did_not_issue_is_refused() -> None:
    with FakeProofline() as fake:
        async with connect("sync", fake) as client:
            with pytest.raises(ProoflineError) as raised:
                client.list_reviews(ORGANIZATION_ID, cursor="elsewhere")
    assert raised.value.status == 400


async def test_an_endpoint_outside_the_fake_is_a_404() -> None:
    with FakeProofline() as fake:
        async with connect("sync", fake) as client:
            with pytest.raises(ProoflineError) as raised:
                client.stop_review(ORGANIZATION_ID, fake.add_review())
    assert raised.value.status == 404
