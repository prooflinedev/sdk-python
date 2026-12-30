"""Pagination for one pull request's review history."""

from __future__ import annotations

from typing import Any
from urllib.parse import parse_qs, quote, urlsplit

import pytest

from proofline import ProoflineError

from .client_session import MODES, session
from .fixtures import ORG, REPOSITORY, REVIEW, TOKEN, page
from .http_server import Reply, Request, Server

REPOSITORY_NAME = "samy/clinic-app"
PULL_REQUEST = 7
PATH = f"/api/v1/organizations/{ORG}/reviews/pr/{quote(REPOSITORY_NAME, safe='')}/{PULL_REQUEST}"


async def drain(client: Any, **kwargs: Any) -> list[Any]:
    iterator = client.iter_pull_request_reviews(ORG, REPOSITORY_NAME, PULL_REQUEST, **kwargs)
    if hasattr(iterator, "__aiter__"):
        return [item async for item in iterator]
    return list(iterator)


@MODES
async def test_streams_one_pull_requests_history_and_keeps_filters(mode: str) -> None:
    def respond(request: Request, index: int) -> Reply:
        url = urlsplit(request.path)
        assert url.path == PATH
        assert request.headers["Authorization"] == f"Bearer {TOKEN}"
        query = parse_qs(url.query)
        assert query["limit"] == ["2"]
        assert query["status"] == ["COMPLETED"]
        assert query["repository"] == [str(REPOSITORY)]
        if index == 0:
            assert "cursor" not in query
        else:
            assert query["cursor"] == ["opaque+/cursor"]
        return Reply(
            body=page(cursor="opaque+/cursor" if index == 0 else None, truncated=index == 0)
        )

    with Server(respond) as server:
        async with session(mode, server.url) as client:
            items = await drain(
                client,
                page_size=2,
                filters={"status": "COMPLETED", "repository": REPOSITORY},
            )
            assert [item.id for item in items] == [REVIEW, REVIEW]
        assert len(server.requests) == 2


@MODES
async def test_resumes_from_a_supplied_cursor(mode: str) -> None:
    def respond(request: Request, index: int) -> Reply:
        query = parse_qs(urlsplit(request.path).query)
        assert query["cursor"] == ["resume/+cursor"]
        return Reply(body=page())

    with Server(respond) as server:
        async with session(mode, server.url) as client:
            items = await drain(client, filters={"cursor": "resume/+cursor"})
            assert [item.id for item in items] == [REVIEW]
        assert len(server.requests) == 1


@MODES
@pytest.mark.parametrize("cursor", ["repeated", None])
async def test_refuses_missing_or_repeated_continuation_cursor(
    mode: str, cursor: str | None
) -> None:
    with Server(lambda request, index: Reply(body=page(cursor=cursor, truncated=True))) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as raised:
                await drain(client)
            assert raised.value.type == "urn:proofline:sdk:invalid-pagination"
        assert len(server.requests) <= 2


@MODES
async def test_stops_at_max_pages(mode: str) -> None:
    with Server(
        lambda request, index: Reply(body=page(cursor=str(index), truncated=True))
    ) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as raised:
                await drain(client, max_pages=2)
            assert raised.value.type == "urn:proofline:sdk:pagination-limit"
            assert raised.value.detail == (
                "Review pagination stopped at max_pages=2 with more pages remaining."
            )
        assert len(server.requests) == 2


@MODES
async def test_stops_at_max_items(mode: str) -> None:
    two_items = page()
    two_items["items"].append(dict(two_items["items"][0]))
    with Server(lambda request, index: Reply(body=two_items)) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as raised:
                await drain(client, max_items=1)
            assert raised.value.type == "urn:proofline:sdk:pagination-limit"
            assert raised.value.detail == (
                "Review pagination stopped at max_items=1 with more reviews remaining."
            )
        assert len(server.requests) == 1


@MODES
@pytest.mark.parametrize("bound", ["page_size", "max_pages", "max_items"])
@pytest.mark.parametrize("value", [True, 0, 1.5, "1"])
async def test_rejects_invalid_bounds_before_any_request(
    mode: str, bound: str, value: object
) -> None:
    with Server(lambda request, index: Reply(body=page())) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ValueError) as raised:
                await drain(client, **{bound: value})
            assert str(raised.value) == (
                "Pagination requires page_size 1..100, max_pages 1..1000, max_items 1..100000."
            )
        assert server.requests == []
