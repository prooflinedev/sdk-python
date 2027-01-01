"""proofline.testing: actions on a pull request.

Requesting a review, the history calls, stop and rerun.
"""

from __future__ import annotations

import pytest

from proofline import ProoflineError
from proofline.testing import FakeProofline

from .client_session import MODES, call
from .fake_session import connect


@MODES
async def test_a_requested_review_is_the_one_added_for_that_pull_request(mode: str) -> None:
    with FakeProofline() as fake:
        review_id = fake.add_review(pull_request=7)
        async with connect(mode, fake) as client:
            response = await call(
                client, "request_review", fake.organization_id, fake.repository_id, 7
            )
    assert (response.review_id, response.run_number, response.existing) == (review_id, 1, True)


async def test_requesting_an_unknown_pull_request_is_a_404() -> None:
    with FakeProofline() as fake:
        async with connect("sync", fake) as client:
            with pytest.raises(ProoflineError) as raised:
                client.request_review(fake.organization_id, fake.repository_id, 9)
    assert raised.value.status == 404


@MODES
async def test_the_history_of_a_pull_request_lists_every_run_newest_first(mode: str) -> None:
    with FakeProofline() as fake:
        first = fake.add_review(pull_request=7, repository="api")
        second = fake.add_review(pull_request=7, repository="api")
        fake.add_review(pull_request=8, repository="api")
        async with connect(mode, fake) as client:
            page = await call(client, "list_pull_request_reviews", fake.organization_id, "api", 7)
            run = await call(client, "get_pull_request_review", fake.organization_id, "api", 7, 1)
    assert [item.id for item in page.items] == [second, first]
    assert run.id == first


async def test_an_unknown_run_is_a_404() -> None:
    with FakeProofline() as fake:
        fake.add_review(pull_request=7, repository="api")
        async with connect("sync", fake) as client:
            with pytest.raises(ProoflineError) as raised:
                client.get_pull_request_review(fake.organization_id, "api", 7, 2)
    assert raised.value.status == 404


@MODES
async def test_stop_review_stops_the_review_the_client_last_saw_running(mode: str) -> None:
    with FakeProofline() as fake:
        review_id = fake.add_review(states=("RUNNING", "COMPLETED"))
        async with connect(mode, fake) as client:
            await call(client, "get_review", fake.organization_id, review_id)
            stopped = await call(client, "stop_review", fake.organization_id, review_id)
            after = await call(client, "get_review", fake.organization_id, review_id)
    assert (stopped.status, after.status, after.stoppable) == ("STOPPED", "STOPPED", False)


async def test_stopping_a_finished_review_is_a_409() -> None:
    with FakeProofline() as fake:
        review_id = fake.add_review()
        async with connect("sync", fake) as client:
            with pytest.raises(ProoflineError) as raised:
                client.stop_review(fake.organization_id, review_id)
    assert raised.value.status == 409


@MODES
async def test_rerun_review_adds_a_run_that_replays_the_states(mode: str) -> None:
    with FakeProofline() as fake:
        original = fake.add_review(pull_request=7, states=("RUNNING", "FAILED"))
        async with connect(mode, fake) as client:
            await call(client, "get_review", fake.organization_id, original)
            await call(client, "get_review", fake.organization_id, original)
            rerun = await call(client, "rerun_review", fake.organization_id, original)
            new = await call(client, "get_review", fake.organization_id, rerun.review_id)
    assert (rerun.run_number, rerun.pull_request_number) == (2, 7)
    assert (new.status, new.trigger_origin) == ("RUNNING", "RERUN")


async def test_rerunning_an_active_review_is_a_409() -> None:
    with FakeProofline() as fake:
        review_id = fake.add_review(states=("RUNNING",))
        async with connect("sync", fake) as client:
            with pytest.raises(ProoflineError) as raised:
                client.rerun_review(fake.organization_id, review_id)
    assert raised.value.status == 409
