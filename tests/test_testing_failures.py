"""proofline.testing: failures and custom answers.

Queued errors and the client's retries, ``route``, the request log, the token
and uncovered endpoints.
"""

from __future__ import annotations

from typing import Any

import httpx2
import pytest

from proofline import ProoflineClient, ProoflineError
from proofline._generated.models.problem import Problem
from proofline.testing import FakeProofline, FakeRequest

from .client_session import MODES, Clock, call
from .fake_session import connect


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


async def test_an_endpoint_outside_the_fake_is_a_404() -> None:
    with FakeProofline() as fake:
        async with connect("sync", fake) as client:
            with pytest.raises(ProoflineError) as raised:
                client.list_repositories(fake.organization_id)
    assert raised.value.status == 404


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


async def test_methods_are_accepted_in_lowercase() -> None:
    with FakeProofline() as fake:
        fake.fail(404, method="get")
        async with connect("sync", fake) as client:
            with pytest.raises(ProoflineError) as raised:
                client.list_reviews(fake.organization_id)
    assert raised.value.status == 404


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
