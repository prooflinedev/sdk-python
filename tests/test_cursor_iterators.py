from __future__ import annotations

from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from typing import Any, NamedTuple
from urllib.parse import parse_qs, urlsplit
from uuid import UUID

import pytest
from pydantic import SecretStr

from proofline import AsyncProoflineClient, ProoflineClient, ProoflineError

from .fixtures import ORG, REPOSITORY, TOKEN
from .http_server import Reply, Request, Server

ENTERPRISE = UUID("00000000-0000-4000-8000-000000000007")
MODES = pytest.mark.parametrize("mode", ["sync", "async"])
Client = ProoflineClient | AsyncProoflineClient


def uuid_of(index: int) -> str:
    return f"00000000-0000-4000-8000-{index:012d}"


def learning(index: int) -> dict[str, Any]:
    return {
        "id": uuid_of(index),
        "sentence": f"Learning {index}.",
        "scope": {"kind": "organization"},
        "status": "approved",
        "last_confirmed_at": "2026-11-01T00:00:00Z",
        "evidence": [],
    }


def rule(index: int) -> dict[str, Any]:
    return {
        "name": f"rule-{index}",
        "revision": index,
        "markdown": "Rule.",
        "path_globs": [],
        "blocks_merge": False,
    }


def organization(index: int) -> dict[str, Any]:
    return {
        "organization_id": uuid_of(index),
        "link_id": uuid_of(99),
        "status": "invited",
        "invited_at": "2026-11-01T00:00:00Z",
    }


class Spec(NamedTuple):
    method: str
    owner: UUID
    path: str
    make: Any
    field: str


SPECS = [
    Spec("iter_learnings", ORG, f"/v2/orgs/{ORG}/learnings", learning, "sentence"),
    Spec("iter_organization_rules", ORG, f"/v2/orgs/{ORG}/rules", rule, "name"),
    Spec("iter_inherited_enterprise_rules", ORG, f"/v2/orgs/{ORG}/enterprise-rules", rule, "name"),
    Spec("iter_enterprise_rules", ENTERPRISE, f"/v2/enterprises/{ENTERPRISE}/rules", rule, "name"),
    Spec(
        "iter_enterprise_organizations",
        ENTERPRISE,
        f"/api/v2/enterprises/{ENTERPRISE}/organizations",
        organization,
        "organization_id",
    ),
]
EACH = pytest.mark.parametrize("spec", SPECS, ids=[spec.method for spec in SPECS])


@asynccontextmanager
async def session(mode: str, url: str) -> AsyncIterator[Client]:
    if mode == "sync":
        with ProoflineClient(SecretStr(TOKEN), base_url=url) as client:
            yield client
    else:
        async with AsyncProoflineClient(SecretStr(TOKEN), base_url=url) as async_client:
            yield async_client


async def drain(mode: str, url: str, spec: Spec, got: list[Any], **kwargs: Any) -> list[Any]:
    async with session(mode, url) as client:
        iterator = getattr(client, spec.method)(spec.owner, **kwargs)
        if mode == "sync":
            for item in iterator:
                got.append(item)
        else:
            async for item in iterator:
                got.append(item)
    return got


def page(items: list[dict[str, Any]], cursor: str | None = None) -> dict[str, Any]:
    return {"items": items, "next_cursor": cursor}


@MODES
@EACH
async def test_follows_cursors_through_an_empty_page_to_the_end(mode: str, spec: Spec) -> None:
    pages = [page([spec.make(1), spec.make(2)], "a+/b"), page([], "c"), page([spec.make(3)])]

    def respond(request: Request, index: int) -> Reply:
        assert urlsplit(request.path).path == spec.path
        assert request.headers["Authorization"] == f"Bearer {TOKEN}"
        query = parse_qs(urlsplit(request.path).query)
        assert query["limit"] == ["2"]
        assert query.get("cursor") == [None, ["a+/b"], ["c"]][index]
        return Reply(body=pages[index])

    with Server(respond) as server:
        items = await drain(mode, server.url, spec, [], page_size=2)
        assert len(server.requests) == 3
    assert [str(getattr(item, spec.field)) for item in items] == [
        str(spec.make(index)[spec.field]) for index in (1, 2, 3)
    ]


@MODES
@EACH
async def test_resumes_from_a_cursor(mode: str, spec: Spec) -> None:
    def respond(request: Request, index: int) -> Reply:
        assert parse_qs(urlsplit(request.path).query)["cursor"] == ["resume"]
        return Reply(body={"items": [spec.make(4)]})

    with Server(respond) as server:
        assert len(await drain(mode, server.url, spec, [], cursor="resume")) == 1


@MODES
@EACH
@pytest.mark.parametrize("cursor", ["", "start", "repeat"])
async def test_a_bad_cursor_stops_before_its_page_is_yielded(
    mode: str, spec: Spec, cursor: str
) -> None:
    got: list[Any] = []
    start = {"cursor": "start"} if cursor == "start" else {}
    with Server(lambda request, index: Reply(body=page([spec.make(index)], cursor))) as server:
        with pytest.raises(ProoflineError) as raised:
            await drain(mode, server.url, spec, got, **start)
    assert raised.value.type == "urn:proofline:sdk:invalid-pagination"
    assert len(got) == (1 if cursor == "repeat" else 0)


@MODES
@EACH
async def test_a_bound_raises_instead_of_returning_a_partial_list(mode: str, spec: Spec) -> None:
    with Server(lambda request, index: Reply(body=page([spec.make(1)], f"c{index}"))) as server:
        with pytest.raises(ProoflineError) as raised:
            await drain(mode, server.url, spec, [], max_pages=2)
        assert raised.value.type == "urn:proofline:sdk:pagination-limit"
        assert len(server.requests) == 2
    with Server(lambda request, index: Reply(body=page([spec.make(1), spec.make(2)]))) as server:
        with pytest.raises(ProoflineError) as raised:
            await drain(mode, server.url, spec, [], max_items=1)
        assert raised.value.type == "urn:proofline:sdk:pagination-limit"
        assert len(await drain(mode, server.url, spec, [], max_items=2)) == 2


@MODES
@EACH
@pytest.mark.parametrize("bad", [{"page_size": 0}, {"max_pages": 1001}, {"cursor": ""}])
async def test_bad_arguments_fail_at_the_call_without_a_request(
    mode: str, spec: Spec, bad: dict[str, Any]
) -> None:
    async with session(mode, "https://proofline.invalid") as client:
        with pytest.raises(ValueError):
            getattr(client, spec.method)(spec.owner, **bad)


@MODES
async def test_learnings_keep_the_repository_filter_on_every_page(mode: str) -> None:
    def respond(request: Request, index: int) -> Reply:
        assert parse_qs(urlsplit(request.path).query)["repository_id"] == [str(REPOSITORY)]
        return Reply(body=page([learning(index)], "next" if index == 0 else None))

    with Server(respond) as server:
        items = await drain(mode, server.url, SPECS[0], [], repository_id=REPOSITORY)
        assert len(server.requests) == 2
    assert len(items) == 2


@MODES
async def test_a_server_problem_on_a_later_page_raises(mode: str) -> None:
    problem = {"type": "about:blank", "title": "Forbidden", "status": 403, "detail": "No."}

    def respond(request: Request, index: int) -> Reply:
        if index == 0:
            return Reply(body=page([rule(1)], "next"))
        return Reply(403, problem, {"Content-Type": "application/problem+json"})

    with Server(respond) as server:
        with pytest.raises(ProoflineError) as raised:
            await drain(mode, server.url, SPECS[1], [])
    assert raised.value.status == 403
