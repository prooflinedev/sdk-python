"""proofline.testing: the real clients against the fake server."""

from __future__ import annotations

from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from typing import Any
from uuid import UUID, uuid4

import httpx2
import pytest

from proofline import AsyncProoflineClient, ProoflineClient, ProoflineError
from proofline._generated.models.problem import Problem
from proofline.testing import FakeProofline, FakeRequest, fake_finding

from .client_session import MODES, Clock, call


@asynccontextmanager
async def connect(mode: str, fake: FakeProofline) -> AsyncIterator[Any]:
    if mode == "sync":
        with ProoflineClient(fake.token, base_url=fake.url) as client:
            yield client
    else:
        async with AsyncProoflineClient(fake.token, base_url=fake.url) as async_client:
            yield async_client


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


async def test_the_fake_records_requests_and_checks_the_token() -> None:
    with FakeProofline() as fake:
        with ProoflineClient("pln_wrong", base_url=fake.url) as client:
            with pytest.raises(ProoflineError) as raised:
                client.list_reviews(fake.organization_id)
        with ProoflineClient(fake.token, base_url=fake.url) as client:
            client.list_reviews(fake.organization_id)
    assert raised.value.status == 401
    assert [request.method for request in fake.requests] == ["GET", "GET"]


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
                client.list_reviews(fake.organization_id, cursor="elsewhere")
    assert raised.value.status == 400


async def test_an_endpoint_outside_the_fake_is_a_404() -> None:
    with FakeProofline() as fake:
        async with connect("sync", fake) as client:
            with pytest.raises(ProoflineError) as raised:
                client.list_repositories(fake.organization_id)
    assert raised.value.status == 404


def test_a_pull_request_number_the_client_would_refuse_is_rejected() -> None:
    with FakeProofline() as fake, pytest.raises(ValueError):
        fake.add_review(pull_request=0)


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


@MODES
async def test_a_queued_429_goes_through_the_client_retry(
    mode: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    clock = Clock(monkeypatch)
    with FakeProofline() as fake:
        review_id = fake.add_review()
        fake.fail(429, retry_after=2)
        async with connect(mode, fake) as client:
            review = await call(client, "get_review", fake.organization_id, review_id)
    assert review.id == review_id
    assert clock.delays == [2.0]
    assert len(fake.requests) == 2


@pytest.mark.parametrize("status", [401, 404])
async def test_a_queued_problem_reaches_the_caller(status: int) -> None:
    with FakeProofline() as fake:
        fake.fail(status, detail="Scripted failure.")
        async with connect("sync", fake) as client:
            with pytest.raises(ProoflineError) as raised:
                client.list_reviews(fake.organization_id)
            client.list_reviews(fake.organization_id)
    assert (raised.value.status, raised.value.detail) == (status, "Scripted failure.")


async def test_a_queued_problem_can_wait_for_its_method() -> None:
    with FakeProofline() as fake:
        review_id = fake.add_review(states=("RUNNING",))
        fake.fail(409, method="POST")
        async with connect("sync", fake) as client:
            client.get_review(fake.organization_id, review_id)
            with pytest.raises(ProoflineError) as raised:
                client.stop_review(fake.organization_id, review_id)
    assert raised.value.status == 409


@pytest.mark.parametrize(
    "arguments",
    [
        {"status": 200},
        {"status": 429, "times": 0},
        {"status": 429, "retry_after": 2.5},
        {"status": 429, "retry_after": -1},
    ],
)
def test_a_failure_that_cannot_happen_is_rejected(arguments: dict[str, Any]) -> None:
    with FakeProofline() as fake, pytest.raises(ValueError):
        fake.fail(**arguments)


async def test_route_answers_an_endpoint_the_fake_does_not_cover() -> None:
    seen: list[FakeRequest] = []

    def repositories(request: FakeRequest) -> tuple[int, dict[str, Any]]:
        seen.append(request)
        return 200, {"repositories": []}

    with FakeProofline() as fake:
        path = f"/api/v1/organizations/{fake.organization_id}/repository-names"
        fake.route("GET", path, repositories)
        async with connect("sync", fake) as client:
            response = client.list_repositories(fake.organization_id)
    assert response.to_dict() == {"repositories": []}
    assert seen == fake.requests
    assert seen[0].headers["authorization"] == f"Bearer {fake.token}"


async def test_the_request_log_keeps_the_query_and_the_body() -> None:
    with FakeProofline() as fake:
        async with connect("sync", fake) as client:
            client.list_reviews(fake.organization_id, limit=5)
    assert fake.requests[0].query == {"limit": ["5"]}
    assert fake.requests[0].body == b""


async def test_a_route_that_raises_is_reported_as_a_500() -> None:
    def broken(request: FakeRequest) -> tuple[int, dict[str, Any]]:
        raise KeyError("scripted")

    with FakeProofline() as fake:
        fake.route("GET", "/api/v1/broken", broken)
        fake.route("GET", f"/api/v1/organizations/{fake.organization_id}/repository-names", broken)
        async with connect("sync", fake) as client:
            with pytest.raises(ProoflineError) as raised:
                client.list_repositories(fake.organization_id)
    assert raised.value.status == 500
    assert "scripted" in str(raised.value.detail)


@pytest.mark.parametrize(
    ("method", "path", "status"),
    [
        ("GET", "/api/v1/organizations/{organization}/reviews?limit=0", 400),
        ("GET", "/api/v1/organizations/{organization}/reviews?limit=abc", 400),
        ("POST", "/v2/orgs/{organization}/repos/not-a-uuid/pulls/1/reviews", 404),
    ],
)
def test_a_malformed_request_gets_an_answer(method: str, path: str, status: int) -> None:
    with FakeProofline() as fake:
        response = httpx2.request(
            method,
            fake.url + path.format(organization=fake.organization_id),
            headers={"Authorization": f"Bearer {fake.token}"},
            timeout=3,
        )
    assert response.status_code == status


def test_problem_answers_are_built_through_the_generated_model(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    built: list[int] = []
    original = Problem.from_dict.__func__

    def record(model: type[Problem], document: dict[str, Any]) -> Problem:
        built.append(document["status"])
        return original(model, document)

    monkeypatch.setattr(Problem, "from_dict", classmethod(record))
    with FakeProofline() as fake:
        response = httpx2.get(fake.url + "/nowhere", timeout=3)
    assert response.status_code == 401
    assert built == [401]


@pytest.mark.parametrize(
    "arguments",
    [
        {"method": "FETCH"},
        {"path": "api/v1/organizations"},
        {"path": "/api/v1/organizations?limit=1"},
        {"times": 1.5},
        {"retry_after": True},
    ],
)
def test_a_failure_that_would_never_apply_is_rejected(arguments: dict[str, Any]) -> None:
    with FakeProofline() as fake, pytest.raises(ValueError):
        fake.fail(429, **arguments)


def test_a_fractional_status_is_rejected() -> None:
    with FakeProofline() as fake, pytest.raises(ValueError):
        fake.fail(429.5)


@pytest.mark.parametrize(("method", "path"), [("FETCH", "/x"), ("GET", "x"), ("GET", "/x?page=1")])
def test_a_route_that_would_never_match_is_rejected(method: str, path: str) -> None:
    with FakeProofline() as fake, pytest.raises(ValueError):
        fake.route(method, path, lambda request: (200, {}))


async def test_methods_are_accepted_in_lowercase() -> None:
    with FakeProofline() as fake:
        fake.fail(404, method="get")
        async with connect("sync", fake) as client:
            with pytest.raises(ProoflineError) as raised:
                client.list_reviews(fake.organization_id)
    assert raised.value.status == 404


@pytest.mark.parametrize(
    "arguments",
    [
        {"pull_request": 1.5},
        {"pull_request": True},
        {"repository": ""},
        {"repository": "owner/name"},
        {"repository_id": "not-a-uuid"},
    ],
)
def test_a_review_the_client_could_not_ask_for_is_rejected(arguments: dict[str, Any]) -> None:
    with FakeProofline() as fake, pytest.raises(ValueError):
        fake.add_review(**arguments)


def test_a_repository_name_stands_for_one_repository() -> None:
    other = UUID("11111111-1111-4111-8111-111111111111")
    with FakeProofline() as fake:
        fake.add_review(repository="api")
        with pytest.raises(ValueError):
            fake.add_review(repository="api", repository_id=other)
        with pytest.raises(ValueError):
            fake.add_review(repository="web")


async def test_the_default_repository_name_differs_between_repositories() -> None:
    other = UUID("11111111-1111-4111-8111-111111111111")
    with FakeProofline() as fake:
        mine = fake.add_review(pull_request=9)
        theirs = fake.add_review(pull_request=9, repository_id=other)
        async with connect("sync", fake) as client:
            page = client.list_pull_request_reviews(fake.organization_id, "repository", 9)
    assert mine != theirs
    assert [item.id for item in page.items] == [mine]


@pytest.mark.parametrize("answer", [(200, {"value": object()}), None, (200, {}, {}), ("200", {})])
def test_a_route_with_a_broken_answer_is_a_500(answer: Any) -> None:
    with FakeProofline() as fake:
        fake.route("GET", "/broken", lambda request: answer)
        response = httpx2.get(
            fake.url + "/broken",
            headers={"Authorization": f"Bearer {fake.token}"},
            timeout=3,
        )
    assert response.status_code == 500
