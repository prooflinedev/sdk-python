"""proofline.testing: setups and requests the fake rejects.

Invalid arguments to ``add_review``, ``fail`` and ``route``, and malformed
query parameters.
"""

from __future__ import annotations

from typing import Any
from uuid import UUID

import httpx2
import pytest

from proofline.testing import FakeProofline

from .fake_session import connect


def test_a_pull_request_number_the_client_would_refuse_is_rejected() -> None:
    with FakeProofline() as fake, pytest.raises(ValueError):
        fake.add_review(pull_request=0)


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
