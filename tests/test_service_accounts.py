"""iter_service_accounts joins accounts that the inventory splits across pages."""

from __future__ import annotations

import inspect
from collections.abc import AsyncIterator, Iterator
from contextlib import asynccontextmanager
from typing import Any
from urllib.parse import parse_qs, urlsplit
from uuid import UUID

import pytest
from pydantic import SecretStr

from proofline import AsyncProoflineClient, ProoflineClient, ProoflineError

from .fixtures import ORG, TOKEN
from .http_server import Reply, Request, Server

Client = ProoflineClient | AsyncProoflineClient
MODES = pytest.mark.parametrize("mode", ["sync", "async"])
PATH = f"/v2/orgs/{ORG}/service-accounts"


def uid(number: int) -> str:
    return str(UUID(int=number))


def key(number: int) -> dict[str, Any]:
    return {
        "id": uid(0x1000 + number),
        "created_at": "2026-11-01T00:00:00Z",
        "expires_at": "2027-11-01T00:00:00Z",
        "last_used_at": None,
        "revoked_at": None,
    }


def grant(number: int, access: str = "READ", grant_id: int | None = None) -> dict[str, Any]:
    # Grant n is on repository n, so ascending numbers are ascending repository IDs.
    return {
        "id": uid(0x2000 + (number if grant_id is None else grant_id)),
        "repository_id": uid(0x3000 + number),
        "access": access,
    }


def account(
    number: int,
    *,
    keys: tuple[int, ...] | list[int] = (),
    grants: tuple[int, ...] | list[int] = (),
    name: str | None = None,
    enabled: bool = True,
) -> dict[str, Any]:
    return {
        "id": uid(number),
        "name": name or f"ci-bot-{number}",
        "enabled": enabled,
        "keys": [key(index) for index in keys],
        "repository_grants": [grant(index) for index in grants],
    }


def page(items: list[dict[str, Any]], cursor: Any = None) -> dict[str, Any]:
    return {"items": items, "next_cursor": cursor}


def serve(pages: list[dict[str, Any]]) -> Server:
    def respond(request: Request, index: int) -> Reply:
        return Reply(body=pages[index])

    return Server(respond)


@asynccontextmanager
async def session(mode: str, url: str) -> AsyncIterator[Client]:
    if mode == "sync":
        with ProoflineClient(SecretStr(TOKEN), base_url=url) as client:
            yield client
    else:
        async with AsyncProoflineClient(SecretStr(TOKEN), base_url=url) as async_client:
            yield async_client


async def step(iterator: Iterator[Any] | AsyncIterator[Any]) -> Any:
    if isinstance(iterator, AsyncIterator):
        return await anext(iterator)
    return next(iterator)


async def drain(iterator: Iterator[Any] | AsyncIterator[Any], into: list[Any]) -> None:
    if isinstance(iterator, AsyncIterator):
        async for item in iterator:
            into.append(item)
    else:
        into.extend(iterator)


def query(request: Request) -> dict[str, list[str]]:
    return parse_qs(urlsplit(request.path).query)


@MODES
async def test_an_account_spanning_pages_is_yielded_once_and_complete(mode: str) -> None:
    pages = [
        page([account(1, keys=[1], grants=[1]), account(2, keys=[2, 3])], "after-2"),
        page([account(2, keys=[4], grants=[2]), account(3, keys=[5])], "after-3"),
        page([account(3, grants=[3, 4])]),
    ]
    with serve(pages) as server:
        async with session(mode, server.url) as client:
            iterator = client.iter_service_accounts(ORG, page_size=2)
            assert not server.requests
            first = await step(iterator)
            assert first.id == UUID(uid(1))
            assert len(server.requests) == 1
            # Account 2 continues on the next page, so it waits for that page.
            second = await step(iterator)
            assert len(server.requests) == 2
            assert second.id == UUID(uid(2))
            assert [item.id for item in second.keys] == [UUID(key(n)["id"]) for n in (2, 3, 4)]
            assert [item.id for item in second.repository_grants] == [UUID(grant(2)["id"])]
            third = await step(iterator)
            assert len(server.requests) == 3
            assert third.id == UUID(uid(3))
            assert len(third.keys) == 1
            assert [item.id for item in third.repository_grants] == [
                UUID(grant(n)["id"]) for n in (3, 4)
            ]
            rest: list[Any] = []
            await drain(iterator, rest)
            assert rest == []
        assert [request.method for request in server.requests] == ["GET"] * 3
        assert all(urlsplit(request.path).path == PATH for request in server.requests)
        assert [query(request) for request in server.requests] == [
            {"limit": ["2"]},
            {"limit": ["2"], "cursor": ["after-2"]},
            {"limit": ["2"], "cursor": ["after-3"]},
        ]


@MODES
async def test_empty_pages_and_absent_cursor(mode: str) -> None:
    # An empty page with a cursor carries the pending account on; a page with
    # no next_cursor field at all is the last one, like an explicit null.
    pages = [
        page([account(1, keys=[1])], "a"),
        page([], "b"),
        {"items": [account(1, keys=[2]), account(2)]},
    ]
    accounts: list[Any] = []
    with serve(pages) as server:
        async with session(mode, server.url) as client:
            await drain(client.iter_service_accounts(ORG), accounts)
        assert len(server.requests) == 3
    assert [item.id for item in accounts] == [UUID(uid(1)), UUID(uid(2))]
    assert len(accounts[0].keys) == 2


@MODES
async def test_an_empty_inventory_yields_nothing(mode: str) -> None:
    accounts: list[Any] = []
    with serve([page([])]) as server:
        async with session(mode, server.url) as client:
            await drain(client.iter_service_accounts(ORG), accounts)
        assert len(server.requests) == 1
    assert accounts == []


@MODES
@pytest.mark.parametrize(
    ("pages", "kind", "yielded"),
    [
        ([page([account(1)], "")], "invalid-pagination", 0),
        # Account 1 is complete only on the page that repeats the cursor,
        # and nothing from that page is trusted.
        ([page([account(1)], "a"), page([account(2)], "a")], "invalid-pagination", 0),
        (
            [page([account(1, keys=[1])], "a"), page([account(1, keys=[2], name="renamed")])],
            "invalid-pagination",
            0,
        ),
        (
            [page([account(1, keys=[1])], "a"), page([account(1, keys=[2], enabled=False)])],
            "invalid-pagination",
            0,
        ),
        ([page([account(2)], "a"), page([account(1)])], "invalid-pagination", 0),
        ([page([account(2), account(1)])], "invalid-pagination", 0),
        ([page([account(1), account(1)])], "invalid-pagination", 0),
        (
            [page([account(1), account(2), account(3)], "a"), page([account(3), account(2)])],
            "invalid-pagination",
            2,
        ),
        (
            [page([account(1, keys=[1])], "a"), page([account(1, keys=[1])])],
            "invalid-pagination",
            0,
        ),
        (
            [page([account(1, grants=[1])], "a"), page([account(1, grants=[1])])],
            "invalid-pagination",
            0,
        ),
        ([page([account(1, keys=[1, 1])])], "invalid-pagination", 0),
        ([page([account(1, keys=[2, 1])])], "invalid-pagination", 0),
        ([page([account(1, grants=[2, 1])])], "invalid-pagination", 0),
        (
            [page([account(1, keys=[5])], "a"), page([account(1, keys=[3])])],
            "invalid-pagination",
            0,
        ),
        (
            [page([account(1, grants=[5])], "a"), page([account(1, grants=[3])])],
            "invalid-pagination",
            0,
        ),
        (
            # Revoked READ and its replacement WRITE grant on one repository,
            # read on either side of a page boundary.
            [
                page([{**account(1), "repository_grants": [grant(1, "READ")]}], "a"),
                page([{**account(1), "repository_grants": [grant(1, "WRITE", grant_id=9)]}]),
            ],
            "invalid-pagination",
            0,
        ),
        ([page([account(1)], 7)], "invalid-response", 0),
        ([{"items": {"id": uid(1)}, "next_cursor": None}], "invalid-response", 0),
    ],
    ids=[
        "empty-cursor",
        "repeated-cursor",
        "renamed-between-pages",
        "disabled-between-pages",
        "descending-across-pages",
        "descending-within-page",
        "repeated-within-page",
        "rewound-after-continuation",
        "overlapping-keys",
        "overlapping-grants",
        "repeated-key",
        "descending-keys",
        "descending-grants",
        "keys-rewound-across-pages",
        "grants-rewound-across-pages",
        "repository-granted-again-across-pages",
        "non-string-cursor",
        "items-not-a-list",
    ],
)
async def test_inconsistent_pages_raise_and_never_yield_a_partial_account(
    mode: str, pages: list[dict[str, Any]], kind: str, yielded: int
) -> None:
    accounts: list[Any] = []
    with serve(pages) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as raised:
                await drain(client.iter_service_accounts(ORG), accounts)
        assert len(server.requests) == len(pages)
    assert raised.value.type == f"urn:proofline:sdk:{kind}"
    assert raised.value.status == 0
    assert [item.id for item in accounts] == [UUID(uid(n)) for n in range(1, yielded + 1)]


@MODES
async def test_exhausting_max_pages_withholds_the_account_still_open(mode: str) -> None:
    pages = [
        page([account(1), account(2, keys=[1])], "a"),
        page([account(2, keys=[2])], "b"),
        page([account(2, keys=[3])]),
    ]
    accounts: list[Any] = []
    with serve(pages) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as raised:
                await drain(client.iter_service_accounts(ORG, max_pages=2), accounts)
        assert len(server.requests) == 2
    assert raised.value.type == "urn:proofline:sdk:pagination-limit"
    assert [item.id for item in accounts] == [UUID(uid(1))]


@MODES
async def test_a_refusal_keeps_its_problem(mode: str) -> None:
    def respond(request: Request, index: int) -> Reply:
        if index == 0:
            return Reply(body=page([account(1), account(2)], "a"))
        return Reply(
            status=403,
            body={"type": "about:blank", "title": "Forbidden", "status": 403},
            headers={"Content-Type": "application/problem+json"},
        )

    accounts: list[Any] = []
    with Server(respond) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as raised:
                await drain(client.iter_service_accounts(ORG), accounts)
        assert len(server.requests) == 2
    assert raised.value.status == 403
    # Account 2 may continue on the page that was refused.
    assert [item.id for item in accounts] == [UUID(uid(1))]


@MODES
@pytest.mark.parametrize(
    "bounds",
    [
        {"page_size": 0},
        {"page_size": 101},
        {"page_size": True},
        {"page_size": 1.5},
        {"max_pages": 0},
        {"max_pages": 1001},
        {"max_pages": False},
        {"max_pages": "2"},
    ],
)
async def test_bounds_are_validated_before_any_request(mode: str, bounds: dict[str, Any]) -> None:
    with serve([page([])]) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ValueError, match="page_size 1..100, max_pages 1..1000"):
                await step(client.iter_service_accounts(ORG, **bounds))
        assert not server.requests


def test_sync_and_async_signatures_match() -> None:
    sync = inspect.signature(ProoflineClient.iter_service_accounts)
    asynchronous = inspect.signature(AsyncProoflineClient.iter_service_accounts)
    assert list(sync.parameters) == list(asynchronous.parameters)
    assert "cursor" not in sync.parameters
    assert [p.default for p in sync.parameters.values()] == [
        p.default for p in asynchronous.parameters.values()
    ]
