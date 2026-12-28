from __future__ import annotations

import asyncio
from collections.abc import AsyncIterator, Callable
from dataclasses import replace
from typing import Any
from urllib.parse import parse_qs, urlsplit

import pytest

from proofline import ExportPage, ProoflineError
from proofline.client._async import exports as async_exports

from .client_session import MODES, Client, Clock, call, session
from .fixtures import ORG
from .http_server import Reply, Request, Server

LOST = "urn:proofline:sdk:transport-unavailable"
WINDOW: dict[str, Any] = {"from_time": "2026-10-01T00:00:00Z", "to_time": "2026-10-25T00:00:00Z"}
SECOND = "second/+cursor"
THIRD = "third/+cursor"
PAGES: dict[str | None, tuple[tuple[int, int], str | None]] = {
    None: ((0, 1), SECOND),
    SECOND: ((2, 3), THIRD),
    THIRD: ((4, 5), None),
}

Fault = Callable[[Reply], Reply]


class LostConnection(Exception):
    """The test server closes the connection without a response, as a restart does."""


def drop(reply: Reply) -> Reply:
    raise LostConnection


def cut_before_body(reply: Reply) -> Reply:
    return replace(reply, disconnect_after=0)


def cut_between_rows(reply: Reply) -> Reply:
    last_row = reply.body.splitlines(keepends=True)[-1]
    return replace(reply, disconnect_after=len(reply.body) - len(last_row))


def cut_inside_row(reply: Reply) -> Reply:
    return replace(reply, disconnect_after=len(reply.body) - 4)


def cut_problem(status: int, retry_after: str | None) -> Fault:
    headers = {} if retry_after is None else {"Retry-After": retry_after}
    return lambda reply: Reply(status, {"detail": "Slow down."}, headers, disconnect_after=5)


def problem(status: int, headers: dict[str, str] | None = None) -> Fault:
    return lambda reply: Reply(status, {"detail": "Refused."}, headers or {})


def stall(reply: Reply) -> Reply:
    return replace(reply, first_pause=3)


def malform(reply: Reply) -> Reply:
    return replace(reply, body=b"{")


def repeat_cursor(reply: Reply) -> Reply:
    return replace(reply, headers={**reply.headers, "X-Proofline-Export-Next-Cursor": SECOND})


def query_of(request: Request) -> dict[str, list[str]]:
    return parse_qs(urlsplit(request.path).query)


def cursors_of(server: Server) -> list[str | None]:
    return [query_of(request).get("cursor", [None])[0] for request in server.requests]


def exports(faults: dict[int, Fault]) -> Callable[[Request, int], Reply]:
    """Serve the page each cursor names, and break the requests whose index has a fault."""

    def respond(request: Request, index: int) -> Reply:
        query = query_of(request)
        rows, next_cursor = PAGES[query.get("cursor", [None])[0]]
        is_csv = query["format"] == ["csv"]
        lines = (
            ["dataset_version,row", *(f"1,{row}" for row in rows)]
            if is_csv
            else [f'{{"dataset_version":1,"row":{row}}}' for row in rows]
        )
        headers = {
            "Content-Type": "text/csv" if is_csv else "application/x-ndjson",
            "X-Proofline-Export-Version": "1",
            "X-Proofline-Export-Settled-Until": "2026-10-25T00:00:00Z",
        }
        if next_cursor is not None:
            headers["X-Proofline-Export-Next-Cursor"] = next_cursor
        reply = Reply(body="".join(f"{line}\n" for line in lines).encode(), headers=headers)
        return faults[index](reply) if index in faults else reply

    return respond


async def read_into(pages: list[ExportPage], client: Client, **options: Any) -> None:
    iterator = client.iter_export_pages(ORG, "finding_outcomes", **{**WINDOW, **options})
    if isinstance(iterator, AsyncIterator):
        async for page in iterator:
            pages.append(page)
    else:
        for page in iterator:
            pages.append(page)


def rows_of(pages: list[ExportPage]) -> list[int]:
    return [int(row["row"]) for page in pages for row in page.rows]


@MODES
@pytest.mark.parametrize("format", ["csv", "ndjson"])
@pytest.mark.parametrize("lost", [0, 1], ids=["first-page", "later-page"])
@pytest.mark.parametrize("fault", [drop, cut_before_body, cut_between_rows, cut_inside_row])
async def test_a_lost_page_is_read_again_with_an_identical_request(
    mode: str, format: str, lost: int, fault: Fault, monkeypatch: pytest.MonkeyPatch
) -> None:
    clock = Clock(monkeypatch)
    pages: list[ExportPage] = []
    with Server(exports({lost: fault})) as server:
        async with session(mode, server.url) as client:
            await read_into(pages, client, format=format, group_by="repository")
        assert rows_of(pages) == [0, 1, 2, 3, 4, 5]
        assert [page.next_cursor for page in pages] == [SECOND, THIRD, None]
        first, second = server.requests[lost : lost + 2]
        assert (first.method, first.path, first.headers) == (
            second.method,
            second.path,
            second.headers,
        )
        cursors = [None, SECOND, THIRD]
        cursors.insert(lost, cursors[lost])
        assert cursors_of(server) == cursors
        for request in server.requests:
            query = query_of(request)
            query.pop("cursor", None)
            assert urlsplit(request.path).path == (
                f"/api/v1/organizations/{ORG}/exports/finding_outcomes"
            )
            assert query == {
                "from": [WINDOW["from_time"]],
                "to": [WINDOW["to_time"]],
                "format": [format],
                "group_by": ["repository"],
            }
    assert clock.delays == [1]


@MODES
@pytest.mark.parametrize("start", [0, 1], ids=["first-page", "later-page"])
async def test_three_losses_in_a_row_recover(
    mode: str, start: int, monkeypatch: pytest.MonkeyPatch
) -> None:
    clock = Clock(monkeypatch)
    pages: list[ExportPage] = []
    with Server(exports(dict.fromkeys(range(start, start + 3), drop))) as server:
        async with session(mode, server.url) as client:
            await read_into(pages, client)
        assert len(server.requests) == 6
    assert rows_of(pages) == [0, 1, 2, 3, 4, 5]
    assert clock.delays == [1, 2, 4]


@MODES
@pytest.mark.parametrize("start", [0, 1], ids=["first-page", "later-page"])
async def test_a_fourth_loss_in_a_row_raises_after_the_pages_already_read(
    mode: str, start: int, monkeypatch: pytest.MonkeyPatch
) -> None:
    clock = Clock(monkeypatch)
    pages: list[ExportPage] = []
    with Server(exports(dict.fromkeys(range(start, start + 4), drop))) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as raised:
                await read_into(pages, client)
        assert len(server.requests) == start + 4
    assert (raised.value.status, raised.value.type) == (0, LOST)
    assert rows_of(pages) == [0, 1][: start * 2]
    assert clock.delays == [1, 2, 4]


@MODES
async def test_a_successful_page_resets_the_loss_count(
    mode: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    clock = Clock(monkeypatch)
    pages: list[ExportPage] = []
    with Server(exports(dict.fromkeys([0, 1, 3, 4, 5, 7], drop))) as server:
        async with session(mode, server.url) as client:
            await read_into(pages, client)
        assert cursors_of(server) == [None] * 3 + [SECOND] * 4 + [THIRD] * 2
    assert rows_of(pages) == [0, 1, 2, 3, 4, 5]
    assert clock.delays == [1, 2, 1, 2, 4, 1]


@MODES
@pytest.mark.parametrize("status", [429, 503])
@pytest.mark.parametrize(
    ("retry_after", "delays"),
    [
        pytest.param("30", [30], id="longer"),
        pytest.param("60", [60], id="longest-accepted"),
        pytest.param("3", [3, 3, 4], id="longer-then-shorter"),
        pytest.param("1", [1, 2, 4], id="shorter"),
        pytest.param(None, [1, 2, 4], id="absent"),
    ],
)
async def test_a_cut_off_problem_waits_at_least_its_retry_after(
    mode: str,
    status: int,
    retry_after: str | None,
    delays: list[float],
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    clock = Clock(monkeypatch)
    pages: list[ExportPage] = []
    fault = cut_problem(status, retry_after)
    with Server(exports(dict.fromkeys(range(1, 1 + len(delays)), fault))) as server:
        async with session(mode, server.url) as client:
            await read_into(pages, client)
        assert len(server.requests) == 3 + len(delays)
    assert rows_of(pages) == [0, 1, 2, 3, 4, 5]
    assert clock.delays == delays


@MODES
@pytest.mark.parametrize("status", [429, 503])
async def test_a_cut_off_problem_with_a_retry_after_over_60_seconds_raises_at_once(
    mode: str, status: int, monkeypatch: pytest.MonkeyPatch
) -> None:
    clock = Clock(monkeypatch)
    pages: list[ExportPage] = []
    with Server(exports({1: cut_problem(status, "61")})) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as raised:
                await read_into(pages, client)
        assert len(server.requests) == 2
    assert (raised.value.status, raised.value.type) == (0, LOST)
    assert rows_of(pages) == [0, 1]
    assert clock.delays == []


@MODES
async def test_repeated_reads_do_not_count_toward_max_pages(
    mode: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    clock = Clock(monkeypatch)
    pages: list[ExportPage] = []
    faults: dict[int, Fault] = dict.fromkeys([0, 2, 4], drop)
    with Server(exports(faults)) as server:
        async with session(mode, server.url) as client:
            await read_into(pages, client, max_pages=3)
        assert len(server.requests) == 6
    assert rows_of(pages) == [0, 1, 2, 3, 4, 5]
    pages.clear()
    with Server(exports(faults)) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as raised:
                await read_into(pages, client, max_pages=2)
        assert len(server.requests) == 4
    assert raised.value.type == "urn:proofline:sdk:pagination-limit"
    assert rows_of(pages) == [0, 1, 2, 3]
    assert clock.delays == [1, 1, 1, 1, 1]


@MODES
async def test_a_lost_page_after_a_resume_is_read_again_from_the_callers_cursor(
    mode: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    clock = Clock(monkeypatch)
    pages: list[ExportPage] = []
    with Server(exports({0: drop, 1: cut_inside_row})) as server:
        async with session(mode, server.url) as client:
            await read_into(pages, client, cursor=SECOND)
        assert cursors_of(server) == [SECOND, SECOND, SECOND, THIRD]
    assert rows_of(pages) == [2, 3, 4, 5]
    assert clock.delays == [1, 2]


@MODES
@pytest.mark.parametrize(
    ("fault", "status", "error_type"),
    [
        pytest.param(stall, 0, "urn:proofline:sdk:timeout", id="timeout"),
        pytest.param(problem(502), 502, None, id="bad-gateway"),
        pytest.param(problem(503, {"Retry-After": "61"}), 503, None, id="complete-503"),
        pytest.param(problem(429, {"Retry-After": "61"}), 429, None, id="complete-429"),
        pytest.param(problem(500), 500, None, id="server-error"),
        pytest.param(problem(404), 404, None, id="not-found"),
        pytest.param(malform, 200, "urn:proofline:sdk:invalid-response", id="malformed"),
        pytest.param(
            repeat_cursor, 0, "urn:proofline:sdk:invalid-pagination", id="repeated-cursor"
        ),
    ],
)
async def test_other_errors_raise_without_another_read(
    mode: str,
    fault: Fault,
    status: int,
    error_type: str | None,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    clock = Clock(monkeypatch)
    pages: list[ExportPage] = []
    with Server(exports({1: fault})) as server:
        async with session(mode, server.url, timeout=2 if fault is stall else 30) as client:
            with pytest.raises(ProoflineError) as raised:
                await read_into(pages, client)
        assert len(server.requests) == 2
    assert raised.value.status == status
    assert raised.value.type != LOST
    if error_type is not None:
        assert raised.value.type == error_type
    assert rows_of(pages) == [0, 1]
    assert clock.delays == []


@MODES
async def test_a_repeated_cursor_after_a_loss_is_still_refused(
    mode: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    Clock(monkeypatch)
    pages: list[ExportPage] = []
    with Server(exports({1: drop, 2: repeat_cursor})) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as raised:
                await read_into(pages, client)
        assert len(server.requests) == 3
    assert raised.value.type == "urn:proofline:sdk:invalid-pagination"
    assert rows_of(pages) == [0, 1]


@MODES
@pytest.mark.parametrize(
    "fault",
    [drop, cut_between_rows, cut_problem(429, "1")],
    ids=["dropped", "cut-page", "cut-problem"],
)
async def test_export_reviews_sends_one_request_after_a_lost_connection(
    mode: str, fault: Fault, monkeypatch: pytest.MonkeyPatch
) -> None:
    clock = Clock(monkeypatch)
    with Server(exports({0: fault})) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as raised:
                await call(client, "export_reviews", ORG, "finding_outcomes", **WINDOW)
        assert len(server.requests) == 1
    assert (raised.value.status, raised.value.type) == (0, LOST)
    assert clock.delays == []


@MODES
async def test_a_lost_connection_thrown_by_the_caller_is_not_read_again(
    mode: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    clock = Clock(monkeypatch)
    lost = ProoflineError(0, LOST, "From the caller.")
    with Server(exports({})) as server:
        async with session(mode, server.url) as client:
            iterator: Any = client.iter_export_pages(ORG, "finding_outcomes", **WINDOW)
            with pytest.raises(ProoflineError) as raised:
                if mode == "sync":
                    next(iterator)
                    iterator.throw(lost)
                else:
                    await anext(iterator)
                    await iterator.athrow(lost)
        assert len(server.requests) == 1
    assert raised.value is lost
    assert clock.delays == []


async def test_cancelling_between_reads_stops_the_iterator(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    sleeping = asyncio.Event()

    async def sleep_until_cancelled(_delay: float) -> None:
        sleeping.set()
        await asyncio.Event().wait()

    monkeypatch.setattr(async_exports, "async_sleep", sleep_until_cancelled)
    pages: list[ExportPage] = []
    with Server(exports({1: drop})) as server:
        async with session("async", server.url) as client:
            read = asyncio.create_task(read_into(pages, client))
            await asyncio.wait_for(sleeping.wait(), 5)
            read.cancel()
            with pytest.raises(asyncio.CancelledError):
                await read
            assert len(server.requests) == 2
            assert rows_of(pages) == [0, 1]
            await read_into(pages, client, cursor=SECOND)
    assert rows_of(pages) == [0, 1, 2, 3, 4, 5]
