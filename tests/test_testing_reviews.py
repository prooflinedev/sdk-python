"""proofline.testing: reading and listing reviews.

Scripted states, ``wait_for_review``, the list with its filters and pagination,
and findings.
"""

from __future__ import annotations

from uuid import uuid4

import pytest

from proofline import ProoflineError
from proofline.testing import FakeProofline, fake_finding

from .client_session import MODES, Clock, call
from .fake_session import connect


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
            outcome = await call(client, "wait_for_review", fake.organization_id, review_id)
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
            outcome = client.wait_for_review(fake.organization_id, review_id, timeout=0)
    assert outcome.status == state


async def test_wait_for_review_holds_a_review_to_its_head_commit() -> None:
    with FakeProofline() as fake:
        review_id = fake.add_review(head_commit_sha="c" * 40)
        async with connect("sync", fake) as client:
            same = client.wait_for_review(
                fake.organization_id, review_id, timeout=0, head_commit_sha="c" * 40
            )
            other = client.wait_for_review(
                fake.organization_id, review_id, timeout=0, head_commit_sha="d" * 40
            )
    assert (same.status, other.status) == ("COMPLETED", "INCOMPLETE")


@MODES
async def test_list_reviews_returns_the_latest_run_of_each_pull_request(mode: str) -> None:
    with FakeProofline() as fake:
        fake.add_review(pull_request=1)
        second_run = fake.add_review(pull_request=1)
        other = fake.add_review(pull_request=2, states=("RUNNING",))
        async with connect(mode, fake) as client:
            page = await call(client, "list_reviews", fake.organization_id)
    assert [(item.id, item.run_number) for item in page.items] == [(other, 1), (second_run, 2)]
    assert page.truncated is False


async def test_listing_does_not_advance_the_states() -> None:
    with FakeProofline() as fake:
        review_id = fake.add_review(states=("PENDING", "COMPLETED"))
        async with connect("sync", fake) as client:
            before = client.list_reviews(fake.organization_id).items[0].status
            first_read = client.get_review(fake.organization_id, review_id).status
            after = client.list_reviews(fake.organization_id).items[0].status
    assert (before, first_read, after) == ("PENDING", "PENDING", "PENDING")


async def test_iter_reviews_follows_pages_that_survive_a_new_review() -> None:
    with FakeProofline() as fake:
        oldest = fake.add_review(pull_request=1)
        newer = fake.add_review(pull_request=2)
        async with connect("sync", fake) as client:
            iterator = client.iter_reviews(fake.organization_id, page_size=1)
            first = next(iterator)
            fake.add_review(pull_request=3)
            rest = list(iterator)
    assert [first.id, *(item.id for item in rest)] == [newer, oldest]


async def test_list_reviews_filters_by_repository() -> None:
    elsewhere = uuid4()
    with FakeProofline() as fake:
        fake.add_review()
        wanted = fake.add_review(repository_id=elsewhere)
        async with connect("sync", fake) as client:
            page = client.list_reviews(fake.organization_id, repository=elsewhere)
    assert [item.id for item in page.items] == [wanted]


async def test_a_filter_the_fake_does_not_model_is_refused_by_name() -> None:
    with FakeProofline() as fake:
        async with connect("sync", fake) as client:
            with pytest.raises(ProoflineError) as raised:
                client.list_reviews(fake.organization_id, query="status:FAILED")
    assert raised.value.status == 400
    assert "query" in str(raised.value.detail)


async def test_an_unknown_review_is_a_404() -> None:
    with FakeProofline() as fake:
        async with connect("sync", fake) as client:
            with pytest.raises(ProoflineError) as raised:
                client.get_review(fake.organization_id, uuid4())
    assert raised.value.status == 404


async def test_a_cursor_the_fake_did_not_issue_is_refused() -> None:
    with FakeProofline() as fake:
        async with connect("sync", fake) as client:
            with pytest.raises(ProoflineError) as raised:
                client.list_reviews(fake.organization_id, cursor="elsewhere")
    assert raised.value.status == 400
