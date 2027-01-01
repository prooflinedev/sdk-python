from __future__ import annotations

from typing import Any
from urllib.parse import parse_qs, urlsplit
from uuid import UUID

import pytest

from proofline import ProoflineError

from .client_session import (
    MODES,
    STRUCTURED_QUERY,
    collect_pull_request_reviews,
    session,
)
from .fixtures import ORG, REPOSITORY, REVIEW, TOKEN, page
from .http_server import Reply, Request, Server

SECOND_REVIEW = UUID("00000000-0000-4000-8000-000000000009")


async def start(iterator: Any) -> Any:
    if hasattr(iterator, "__aiter__"):
        return await anext(iterator)
    return next(iterator)


def pull_request_path(number: int = 42, repository: str = "project") -> str:
    return f"/api/v1/organizations/{ORG}/reviews/pr/{repository}/{number}"


def two_reviews(*, cursor: str | None = None, truncated: bool = False) -> dict[str, Any]:
    body = page(cursor=cursor, truncated=truncated)
    body["items"].append({**body["items"][0], "id": str(SECOND_REVIEW)})
    return body


@MODES
async def test_iter_pull_request_reviews_follows_cursors_and_preserves_filters(mode: str) -> None:
    def respond(request: Request, index: int) -> Reply:
        path = urlsplit(request.path)
        assert path.path == pull_request_path()
        assert request.headers["Authorization"] == f"Bearer {TOKEN}"
        query = parse_qs(path.query)
        assert query["repository"] == [str(REPOSITORY)]
        assert query["status"] == ["COMPLETED"]
        assert query["limit"] == ["2"]
        assert query["query"] == [STRUCTURED_QUERY]
        assert query["search"] == ["text & space"]
        if index == 0:
            assert "cursor" not in query
            return Reply(body=page(cursor="opaque+/cursor", truncated=True))
        assert query["cursor"] == ["opaque+/cursor"]
        second = page()
        second["items"][0] = {**second["items"][0], "id": str(SECOND_REVIEW)}
        return Reply(body=second)

    filters: dict[str, Any] = {
        "repository": REPOSITORY,
        "status": "COMPLETED",
        "query": STRUCTURED_QUERY,
        "search": "text & space",
        "limit": 5,
    }
    original = dict(filters)
    with Server(respond) as server:
        async with session(mode, server.url) as client:
            items = await collect_pull_request_reviews(client, page_size=2, filters=filters)
            assert [item.id for item in items] == [REVIEW, SECOND_REVIEW]
            assert filters == original
        assert len(server.requests) == 2


@MODES
async def test_iter_pull_request_reviews_keeps_the_pull_request_coordinate(mode: str) -> None:
    maximum = (1 << 63) - 1

    def respond(request: Request, index: int) -> Reply:
        url = urlsplit(request.path)
        assert url.path == pull_request_path(maximum, "my%20repo")
        assert parse_qs(url.query) == {"limit": ["100"]}
        return Reply(body=page())

    with Server(respond) as server:
        async with session(mode, server.url) as client:
            items = await collect_pull_request_reviews(client, "my repo", maximum)
            assert [item.id for item in items] == [REVIEW]
        assert len(server.requests) == 1


@MODES
async def test_iter_pull_request_reviews_refuses_invalid_continuations(mode: str) -> None:
    cases: list[tuple[dict[str, Any], int]] = [
        (page(cursor="repeated", truncated=True), 2),
        (page(cursor=None, truncated=True), 1),
    ]
    for body, expected_requests in cases:
        with Server(lambda request, index, body=body: Reply(body=body)) as server:
            async with session(mode, server.url) as client:
                with pytest.raises(ProoflineError) as raised:
                    await collect_pull_request_reviews(client)
                assert raised.value.type == "urn:proofline:sdk:invalid-pagination"
            assert len(server.requests) == expected_requests

    with Server(
        lambda request, index: Reply(body=page(cursor="initial", truncated=True))
    ) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as raised:
                await collect_pull_request_reviews(client, filters={"cursor": "initial"})
            assert raised.value.type == "urn:proofline:sdk:invalid-pagination"
            assert parse_qs(urlsplit(server.requests[0].path).query)["cursor"] == ["initial"]
        assert len(server.requests) == 1

    with Server(lambda request, index: Reply(body=page(cursor="stray", truncated=False))) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as raised:
                await collect_pull_request_reviews(client)
            assert raised.value.type == "urn:proofline:sdk:invalid-response"
        assert len(server.requests) == 1


@MODES
async def test_iter_pull_request_reviews_enforces_bounds(mode: str) -> None:
    with Server(
        lambda request, index: Reply(body=page(cursor=str(index), truncated=True))
    ) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as raised:
                await collect_pull_request_reviews(client, max_pages=2)
            assert raised.value.type == "urn:proofline:sdk:pagination-limit"
            assert raised.value.detail == (
                "Review pagination stopped at max_pages=2 with more pages remaining."
            )
        assert len(server.requests) == 2

    with Server(lambda request, index: Reply(body=two_reviews())) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as raised:
                await collect_pull_request_reviews(client, max_items=1)
            assert raised.value.type == "urn:proofline:sdk:pagination-limit"
            assert raised.value.detail == (
                "Review pagination stopped at max_items=1 with more reviews remaining."
            )
        assert len(server.requests) == 1

    first = page(cursor="next", truncated=True)
    with Server(
        lambda request, index: Reply(body=first if index == 0 else two_reviews())
    ) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as raised:
                await collect_pull_request_reviews(client, max_items=2)
            assert raised.value.type == "urn:proofline:sdk:pagination-limit"
            assert raised.value.detail == (
                "Review pagination stopped at max_items=2 with more reviews remaining."
            )
        assert len(server.requests) == 2

    with Server(lambda request, index: Reply(body=page())) as server:
        async with session(mode, server.url) as client:
            items = await collect_pull_request_reviews(client, max_items=1)
            assert [item.id for item in items] == [REVIEW]
        assert len(server.requests) == 1


@MODES
async def test_iter_pull_request_reviews_validates_before_requests(mode: str) -> None:
    with Server(lambda request, index: Reply(body=page())) as server:
        async with session(mode, server.url) as client:
            for value in ("not-a-uuid", "../other", "..", "", 1, None):
                with pytest.raises(ValueError, match="^organization_id must be a UUID"):
                    await start(client.iter_pull_request_reviews(value, "project", 42))
            for value in ("..", ".", "", "   ", "a\x00b", "a\nb", "a\x7fb", 1, None):
                with pytest.raises(ValueError, match="^repository "):
                    await start(client.iter_pull_request_reviews(ORG, value, 42))
            error = r"leaf repository name.*owner or group.*list_pull_request_reviews.*get_review"
            for value in ("owner/repo", "group/sub/project"):
                with pytest.raises(ValueError, match=error):
                    await start(client.iter_pull_request_reviews(ORG, value, 42))
            for value in (0, -1, True, False, 1 << 63, 1.5, "1", None):
                with pytest.raises(ValueError, match="^pull_request_number "):
                    await start(client.iter_pull_request_reviews(ORG, "project", value))
            for value in ("", "   ", "a b", "a\u00a0b", "a\nb", "a\x00b", "a\x7fb", 1, True):
                with pytest.raises(ValueError, match="^cursor "):
                    await start(
                        client.iter_pull_request_reviews(
                            ORG, "project", 42, filters={"cursor": value}
                        )
                    )
            for value in (0, -1, 101, True, False, 1.5, "1"):
                with pytest.raises(ValueError, match="^limit "):
                    await start(
                        client.iter_pull_request_reviews(
                            ORG, "project", 42, filters={"limit": value}
                        )
                    )
            for field in ("repository", "environment"):
                for value in ("not-a-uuid", "", 123, True):
                    with pytest.raises(ValueError, match=f"^{field} must be a UUID"):
                        await start(
                            client.iter_pull_request_reviews(
                                ORG, "project", 42, filters={field: value}
                            )
                        )
            for bound, value in (
                ("page_size", 0),
                ("page_size", 101),
                ("page_size", True),
                ("page_size", 1.5),
                ("page_size", "1"),
                ("max_pages", 0),
                ("max_pages", 1_001),
                ("max_pages", False),
                ("max_pages", 2.5),
                ("max_items", 0),
                ("max_items", 100_001),
                ("max_items", True),
                ("max_items", "1"),
            ):
                with pytest.raises(
                    ValueError,
                    match="^Pagination requires page_size 1..100, max_pages 1..1000, "
                    "max_items 1..100000.$",
                ):
                    await start(
                        client.iter_pull_request_reviews(ORG, "project", 42, **{bound: value})
                    )
        assert server.requests == []
