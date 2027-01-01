from __future__ import annotations

import asyncio
import gzip
import inspect
import json
import logging
import socket
import subprocess
import sys
import threading
import time
import warnings
from contextlib import nullcontext
from datetime import UTC, datetime, timedelta
from pathlib import Path
from typing import Any
from urllib.parse import parse_qs, urlsplit

import anyio
import httpcore2
import httpx2
import pytest
from pydantic import SecretStr

from proofline import (
    AsyncProoflineClient,
    ProoflineClient,
    ProoflineError,
    RunNowMode,
    RunNowRequest,
    _sync_http,
    _transport,
)
from proofline import client as client_module
from proofline.knowledge import _walkthrough

from .client_session import MODES, Clock, call, collect, session
from .fixtures import (
    ASSESSMENT,
    FINDING,
    ORG,
    PRIVATE,
    REPOSITORY,
    REVIEW,
    REVIEW_PATH,
    TOKEN,
    finding,
    page,
    review,
)
from .http_server import Reply, Request, Server


@MODES
async def test_redirect_never_contacts_other_origin(mode: str) -> None:
    with Server(lambda request, index: Reply(body=finding())) as other:
        with Server(
            lambda request, index: Reply(307, None, {"Location": f"{other.url}/stolen"})
        ) as server:
            async with session(mode, server.url) as client:
                with pytest.raises(ProoflineError) as raised:
                    await call(client, "get_finding", ORG, FINDING)
                assert raised.value.status == 307
                assert raised.value.type == "urn:proofline:sdk:redirect-refused"
            assert len(server.requests) == 1
            assert other.requests == []


@MODES
async def test_retry_after_waits_for_server_then_returns_typed_success(
    mode: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    clock = Clock(monkeypatch)
    with Server(
        lambda request, index: (
            Reply(429, {"detail": "Rate limit."}, {"Retry-After": "2"})
            if index == 0
            else Reply(body=finding())
        )
    ) as server:
        async with session(mode, server.url) as client:
            result = await call(client, "get_finding", ORG, FINDING)
            assert result.id == FINDING
        assert clock.delays == [2.0]
        assert len(server.requests) == 2

    instant = datetime(2069, 9, 30, tzinfo=UTC)

    class Calendar(datetime):
        @classmethod
        def now(cls, tz: Any = None) -> datetime:
            return instant

    monkeypatch.setattr(_transport, "datetime", Calendar)
    header = (instant + timedelta(seconds=2)).strftime("%A, %d-%b-%y %H:%M:%S GMT")
    with Server(
        lambda request, index: (
            Reply(429, {"detail": "Rate limit."}, {"Retry-After": header})
            if index == 0
            else Reply(body=finding())
        )
    ) as server:
        async with session(mode, server.url) as client:
            assert (await call(client, "get_finding", ORG, FINDING)).id == FINDING
        assert clock.delays == [2.0, 2.0]
        assert len(server.requests) == 2


@MODES
@pytest.mark.parametrize("status", [429, 503])
async def test_retry_count_is_bounded_for_rate_limit_and_provider_unavailable(
    mode: str, status: int
) -> None:
    with Server(
        lambda request, index: Reply(status, {"detail": "Unavailable."}, {"Retry-After": "0"})
    ) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as raised:
                await call(client, "get_finding", ORG, FINDING)
            assert raised.value.status == status
        assert len(server.requests) == 4
    with Server(
        lambda request, index: Reply(status, {"detail": "Unavailable."}, {"Retry-After": "0"})
    ) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as raised:
                await call(client, "rerun_review", ORG, REVIEW)
            assert raised.value.status == status
        assert len(server.requests) == 1
        assert server.requests[0].method == "POST"
        assert server.requests[0].path.endswith(f"/reviews/{REVIEW}/rerun")
    with Server(
        lambda request, index: Reply(status, {"detail": "Unavailable."}, {"Retry-After": "0"})
    ) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as raised:
                await call(
                    client,
                    "request_review",
                    ORG,
                    REPOSITORY,
                    42,
                    body=RunNowRequest(mode=RunNowMode.FULL),
                )
            assert raised.value.status == status
        assert len(server.requests) == 1
        assert server.requests[0].method == "POST"
        assert server.requests[0].path == f"/v2/orgs/{ORG}/repos/{REPOSITORY}/pulls/42/reviews"
        assert json.loads(server.requests[0].body) == {"mode": "FULL"}


@MODES
async def test_long_retry_after_is_not_retried_early(
    mode: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    class Calendar(datetime):
        @classmethod
        def now(cls, tz: Any = None) -> datetime:
            return datetime(2026, 9, 30, tzinfo=UTC)

    monkeypatch.setattr(_transport, "datetime", Calendar)
    future = datetime(2069, 11, 6, 8, 49, 37, tzinfo=UTC)
    for header in ["61", future.strftime("%A, %d-%b-%y %H:%M:%S GMT")]:
        with Server(
            lambda request, index: Reply(503, {"detail": "Unavailable."}, {"Retry-After": header})
        ) as server:
            async with session(mode, server.url) as client:
                with pytest.raises(ProoflineError) as raised:
                    await call(client, "get_finding", ORG, FINDING)
                assert raised.value.status == 503
            assert len(server.requests) == 1
    # An obsolete year more than fifty years ahead belongs to the past, not a later century.
    for header in [
        "Sunday, 06-Nov-94 08:49:37 GMT",
        "Sun Nov  6 08:49:37 1994",
        "Sun, 06 Nov 1994 08:49:37 GMT",
    ]:
        with Server(
            lambda request, index: (
                Reply(429, {"detail": "Rate limit."}, {"Retry-After": header})
                if index == 0
                else Reply(body=finding())
            )
        ) as server:
            async with session(mode, server.url) as client:
                assert (await call(client, "get_finding", ORG, FINDING)).id == FINDING
            assert len(server.requests) == 2


@MODES
async def test_malformed_retry_after_refuses_retry_without_interpreting_number_as_date(
    mode: str,
) -> None:
    for header in [
        "not a date",
        "NaN",
        "Infinity",
        "-1",
        "1.5",
        "Mon, 06 Nov 1994 08:49:37 GMT",
        "Sun, 31 Feb 2026 08:49:37 GMT",
    ]:
        with Server(
            lambda request, index: Reply(429, {"detail": "Rate limit."}, {"Retry-After": header})
        ) as server:
            async with session(mode, server.url) as client:
                with pytest.raises(ProoflineError) as raised:
                    await call(client, "get_finding", ORG, FINDING)
                assert raised.value.status == 429
            assert len(server.requests) == 1


@MODES
async def test_success_and_authority_problems_bound_wire_and_encoded_response_bodies(
    mode: str, caplog: pytest.LogCaptureFixture
) -> None:
    caplog.set_level(logging.DEBUG)
    payload = b" " * (_transport.MAX_RESPONSE_BYTES + 1) + json.dumps(finding()).encode()
    for status in [200, 401, 403]:
        with Server(lambda request, index: Reply(status, payload)) as server:
            async with session(mode, server.url) as client:
                with pytest.raises(ProoflineError) as raised:
                    await call(client, "get_finding", ORG, FINDING)
                assert raised.value.status == status
                assert raised.value.type == "urn:proofline:sdk:invalid-response"
                assert "8 MiB" in raised.value.detail
            assert len(server.requests) == 1
    compressed = gzip.compress(payload)
    assert len(compressed) < _transport.MAX_RESPONSE_BYTES
    with Server(
        lambda request, index: Reply(body=compressed, headers={"Content-Encoding": "gzip"})
    ) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as raised:
                await call(client, "get_finding", ORG, FINDING)
            assert raised.value.type == "urn:proofline:sdk:invalid-response"
            assert "identity encoding" in raised.value.detail
        assert len(server.requests) == 1
    assert PRIVATE not in caplog.text
    assert TOKEN not in caplog.text


@pytest.mark.parametrize("backend", ["asyncio", "trio"])
def test_async_wait_retries_and_polls_on_anyio_backends(
    backend: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    poll_sleep = client_module.async_sleep

    async def checkpoint(_delay: float) -> None:
        # Exercise the actual scheduler checkpoint without waiting five seconds.
        await poll_sleep(0)

    monkeypatch.setattr(client_module, "async_sleep", checkpoint)
    replies = [
        Reply(429, {"detail": "Rate limit."}, {"Retry-After": "0"}),
        Reply(503, {"detail": "Unavailable."}, {"Retry-After": "0"}),
        Reply(body=review("RUNNING")),
        Reply(body=review()),
    ]

    async def wait(url: str) -> None:
        async with AsyncProoflineClient(SecretStr(TOKEN), base_url=url) as client:
            result = await client.wait_for_review(ORG, REVIEW)
        assert result.status == "COMPLETED"
        assert result.review.id == REVIEW

    with Server(lambda request, index: replies[index]) as server:
        anyio.run(wait, server.url, backend=backend)
        assert len(server.requests) == len(replies)


@MODES
@pytest.mark.parametrize("retry_after", ["10", "20"])
async def test_retry_after_is_bounded_by_wait_deadline(
    mode: str, retry_after: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    clock = Clock(monkeypatch)
    with Server(
        lambda request, index: Reply(503, {"detail": "Unavailable."}, {"Retry-After": retry_after})
    ) as server:
        async with session(mode, server.url) as client:
            result = await call(client, "wait_for_review", ORG, REVIEW, timeout=10)
            assert result.status == "TIMED_OUT"
            assert result.review_url == f"{server.url}{REVIEW_PATH}"
        assert len(server.requests) == 1
        assert clock.delays == []


@MODES
@pytest.mark.parametrize("status", [429, 503, 403])
async def test_deadline_expiring_with_a_received_problem_chunk_keeps_retry_policy(
    mode: str, status: int, monkeypatch: pytest.MonkeyPatch
) -> None:
    clock = Clock(monkeypatch)
    checked = _transport.check_stream

    def late(size: int, response_status: int, deadline: float) -> None:
        # The wait deadline passes while a received body chunk is still being checked.
        clock.now += 10
        checked(size, response_status, deadline)

    monkeypatch.setattr(_transport, "check_stream", late)
    with Server(
        lambda request, index: Reply(status, {"detail": PRIVATE}, {"Retry-After": "2"})
    ) as server:
        async with session(mode, server.url) as client:
            if status == 403:
                with pytest.raises(ProoflineError) as raised:
                    await call(client, "wait_for_review", ORG, REVIEW, timeout=1)
                assert raised.value.status == 403
            else:
                result = await call(client, "wait_for_review", ORG, REVIEW, timeout=1)
                assert result.status == "TIMED_OUT"
                assert result.review_url == f"{server.url}{REVIEW_PATH}"
        assert len(server.requests) == 1
        assert clock.delays == []


async def test_sync_wait_for_review_handles_socket_timeout_just_before_deadline(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    with monkeypatch.context() as patch:
        clock = Clock(patch)

        def timeout_just_before_deadline(
            transport: _sync_http.Transport, request: httpx2.Request
        ) -> httpx2.Response:
            deadline = _transport.DEADLINE.get()
            assert deadline is not None

            clock.now = deadline - 0.0001
            assert 0 < deadline - clock.now < 0.001

            raise httpx2.ReadTimeout("Simulated early socket timeout.")

        patch.setattr(
            _sync_http.Transport,
            "handle_request",
            timeout_just_before_deadline,
        )

        async with session("sync", "http://127.0.0.1") as client:
            result = await call(
                client,
                "wait_for_review",
                ORG,
                REVIEW,
                timeout=0.3,
            )

            assert result.status == "TIMED_OUT"
            assert result.review is None
            assert result.review_url == f"http://127.0.0.1{REVIEW_PATH}"


@MODES
@pytest.mark.parametrize("status", [200, 403])
async def test_body_stream_deadline_does_not_turn_authority_into_timeout(
    mode: str, status: int, monkeypatch: pytest.MonkeyPatch
) -> None:
    body = review() if status == 200 else {"detail": PRIVATE}
    # Expire only after the real transport receives the status. A short wall-clock
    # timeout can expire before headers on a busy worker, when TIMED_OUT is correct.
    with monkeypatch.context() as patch:
        clock = Clock(patch)
        sync_request = _sync_http.Transport.handle_request
        async_request = httpx2.AsyncHTTPTransport.handle_async_request

        def expire_sync(
            transport: _sync_http.Transport, request: httpx2.Request
        ) -> httpx2.Response:
            response = sync_request(transport, request)
            clock.now += 10
            return response

        async def expire_async(
            transport: httpx2.AsyncHTTPTransport, request: httpx2.Request
        ) -> httpx2.Response:
            response = await async_request(transport, request)
            clock.now += 10
            return response

        patch.setattr(_sync_http.Transport, "handle_request", expire_sync)
        patch.setattr(httpx2.AsyncHTTPTransport, "handle_async_request", expire_async)
        with Server(lambda request, index: Reply(status, body, split=8, pause=0.2)) as server:
            async with session(mode, server.url) as client:
                if status == 200:
                    result = await call(client, "wait_for_review", ORG, REVIEW, timeout=10)
                    assert result.status == "TIMED_OUT"
                    assert result.review_url == f"{server.url}{REVIEW_PATH}"
                else:
                    with pytest.raises(ProoflineError) as raised:
                        await call(client, "wait_for_review", ORG, REVIEW, timeout=10)
                    assert raised.value.status == 403
            assert len(server.requests) == 1
    # Each gap is shorter than the deadline, so only a deadline over the whole body ends the call.
    slow_reply = Reply(status, body, chunk_size=1, header_pause=0.06, first_pause=0.26, pause=0.7)
    with Server(
        lambda request, index: slow_reply if index == 0 else Reply(body=finding())
    ) as server:
        async with session(mode, server.url) as client:
            started = time.monotonic()
            if status == 200:
                result = await call(client, "wait_for_review", ORG, REVIEW, timeout=1.0)
                assert result.status == "TIMED_OUT"
                assert result.review_url == f"{server.url}{REVIEW_PATH}"
            else:
                with pytest.raises(ProoflineError) as raised:
                    await call(client, "wait_for_review", ORG, REVIEW, timeout=1.0)
                assert raised.value.status == 403
            # Either body lasts over 20 s, one byte every 0.7 s, so 15 s still tells a
            # deadline from a full read and leaves a loaded worker room.
            assert time.monotonic() - started < 15.0
            # The next call inherits neither an expired context nor abandoned response bytes.
            assert (await call(client, "get_finding", ORG, FINDING)).id == FINDING
        assert len(server.requests) == 2
        assert server.requests[0].peer_port != server.requests[1].peer_port
    with Server(lambda request, index: Reply(status, b"")) as server:
        async with session(mode, server.url) as client:
            # The empty reply completes immediately; leave ample deadline headroom so
            # CPU contention during sharded CI runs never turns the invalid-response
            # ProoflineError(0, "urn:proofline:sdk:invalid-response") into TIMED_OUT.
            with pytest.raises(ProoflineError) as raised:
                await call(client, "wait_for_review", ORG, REVIEW, timeout=5.0)
            assert raised.value.status == (0 if status == 200 else 403)
            if status == 200:
                assert raised.value.type == "urn:proofline:sdk:invalid-response"

    # The headers wait far past a deadline that leaves time to connect and send. The
    # client counts its own attempts, so the no-retry proof needs no scheduler timing.
    attempts = 0
    with monkeypatch.context() as patch:
        sync_request = _sync_http.Transport.handle_request
        async_request = httpx2.AsyncHTTPTransport.handle_async_request

        def count_sync(transport: _sync_http.Transport, request: httpx2.Request) -> httpx2.Response:
            nonlocal attempts
            attempts += 1
            return sync_request(transport, request)

        async def count_async(
            transport: httpx2.AsyncHTTPTransport, request: httpx2.Request
        ) -> httpx2.Response:
            nonlocal attempts
            attempts += 1
            return await async_request(transport, request)

        patch.setattr(_sync_http.Transport, "handle_request", count_sync)
        patch.setattr(httpx2.AsyncHTTPTransport, "handle_async_request", count_async)
        with Server(lambda request, index: Reply(status, body, header_pause=20.0)) as server:
            async with session(mode, server.url) as client:
                started = time.monotonic()
                result = await call(client, "wait_for_review", ORG, REVIEW, timeout=0.3)
                assert result.status == "TIMED_OUT"
                assert result.review is None
                assert result.review_url == f"{server.url}{REVIEW_PATH}"
                assert time.monotonic() - started < 15.0
            assert attempts == 1
            # The request was sent before the header wait, so the server reads it
            # even after the client gives up.
            recorded = time.monotonic() + 5
            while not server.requests and time.monotonic() < recorded:
                time.sleep(0.01)
            assert len(server.requests) == 1


@MODES
async def test_streaming_and_resolution_keep_deadline_outcomes_explicit(
    mode: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    # The bodies last over 15 s, in bytes that arrive well within each deadline.
    with Server(lambda request, index: Reply(body=review(), chunk_size=1, pause=0.05)) as server:
        async with session(mode, server.url) as client:
            started = time.monotonic()
            result = await call(client, "wait_for_review", ORG, REVIEW, timeout=0.2)
            assert result.status == "TIMED_OUT"
            assert result.review_url == f"{server.url}{REVIEW_PATH}"
            assert time.monotonic() - started < 15.0
    with Server(lambda request, index: Reply(body=finding(), chunk_size=1, pause=0.05)) as server:
        async with session(mode, server.url, timeout=0.2) as client:
            started = time.monotonic()
            with pytest.raises(ProoflineError) as raised:
                await call(client, "get_finding", ORG, FINDING)
            assert raised.value.type == "urn:proofline:sdk:timeout"
            assert time.monotonic() - started < 15.0

    original_resolution = socket.getaddrinfo
    resolution_started = threading.Event()
    resolution_released = threading.Event()
    resolution_finished = threading.Event()
    resolutions: list[bool] = []

    def resolve(host: Any, port: Any, *args: Any, **kwargs: Any) -> Any:
        resolutions.append(True)
        if len(resolutions) > 1:
            return original_resolution(host, port, *args, **kwargs)
        resolution_started.set()
        try:
            # Hang until the test releases it, so the deadline expires during the lookup
            # whenever the worker starts. The bound only ends a call that waits for it.
            resolution_released.wait(30)
            return original_resolution("127.0.0.1", port, *args, **kwargs)
        finally:
            resolution_finished.set()

    monkeypatch.setattr(socket, "getaddrinfo", resolve)
    with Server(lambda request, index: Reply(body=finding())) as server:
        origin = server.url.replace("http://127.0.0.1", "https://controlled.proofline.invalid")
        async with session(mode, origin) as client:
            # The resolver worker starts within a millisecond on an idle host; the deadline
            # leaves a loaded check worker five seconds to start it (#19783).
            result = await call(client, "wait_for_review", ORG, REVIEW, timeout=5.0)
            assert result.status == "TIMED_OUT"
            assert result.review is None
            assert result.review_url == f"{origin}{REVIEW_PATH}"
            assert resolution_started.is_set()
            assert not resolution_finished.is_set()
            # Drain the abandoned resolver worker before the loopback peer closes.
            resolution_released.set()
            deadline = time.monotonic() + 5
            while not resolution_finished.is_set() and time.monotonic() < deadline:
                await asyncio.sleep(0.01)
            assert resolution_finished.is_set()
            assert server.requests == []


def test_sync_transport_connects_to_each_resolved_address_under_the_original_host(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    lookups: list[tuple[Any, Any]] = []
    scoped_connections: list[str] = []

    def resolve(host: Any, port: Any, *args: Any, **kwargs: Any) -> Any:
        lookups.append((host, threading.current_thread().name))
        if host == "missing.proofline.invalid":
            raise socket.gaierror(socket.EAI_NONAME, "Name or service not known")
        if host == "service.proofline.invalid":
            return [
                (socket.AF_INET, socket.SOCK_STREAM, 6, "", ("127.0.0.2", port)),
                (socket.AF_INET, socket.SOCK_STREAM, 6, "", ("127.0.0.1", port)),
            ]
        if host == "scoped.proofline.invalid":
            return [
                (socket.AF_INET6, socket.SOCK_STREAM, 6, "", ("fe80::1", port, 0, 41)),
                (socket.AF_INET6, socket.SOCK_STREAM, 6, "", ("fe80::1", port, 0, 41)),
                (socket.AF_INET6, socket.SOCK_STREAM, 6, "", ("fe80::1", port, 0, 42)),
            ]
        if host in {"fe80::1", "fe80::1%41", "fe80::1%42"}:
            # Translate synthetic interface scopes at the OS boundary; TCP stays real.
            scoped_connections.append(host)
            if host == "fe80::1":
                raise socket.gaierror(socket.EAI_NONAME, "The IPv6 scope is missing")
            address = "127.0.0.2" if host == "fe80::1%41" else "127.0.0.1"
            return [(socket.AF_INET, socket.SOCK_STREAM, 6, "", (address, port))]
        return original(host, port, *args, **kwargs)

    original = socket.getaddrinfo
    monkeypatch.setattr(socket, "getaddrinfo", resolve)
    with Server(lambda request, index: Reply(body=finding())) as server:
        port = server.url.rsplit(":", 1)[1]
        with httpx2.Client(transport=_sync_http.Transport()) as client:
            response = client.get(f"http://service.proofline.invalid:{port}/finding")
            assert response.json()["id"] == str(FINDING)
            assert server.requests[0].headers["Host"] == f"service.proofline.invalid:{port}"
            assert ("service.proofline.invalid", "proofline-dns") in lookups
            response = client.get(f"http://scoped.proofline.invalid:{port}/finding")
            assert response.json()["id"] == str(FINDING)
            assert server.requests[1].headers["Host"] == f"scoped.proofline.invalid:{port}"
            assert ("scoped.proofline.invalid", "proofline-dns") in lookups
            assert scoped_connections == ["fe80::1%41", "fe80::1%42"]
            with pytest.raises(httpx2.TransportError) as raised:
                client.get(f"http://missing.proofline.invalid:{port}/finding")
            assert not isinstance(raised.value, httpx2.TimeoutException)
            # A bound socket that never listens refuses connections and keeps its port.
            with socket.socket() as refused:
                refused.bind(("127.0.0.1", 0))
                closed_port = refused.getsockname()[1]
                with pytest.raises(httpx2.TransportError):
                    client.get(f"http://127.0.0.1:{closed_port}/finding")
        assert len(server.requests) == 2


def test_sync_dns_caps_abandoned_lookup_workers(monkeypatch: pytest.MonkeyPatch) -> None:
    slots = threading.BoundedSemaphore(1)
    monkeypatch.setattr(_sync_http, "_LOOKUP_SLOTS", slots)
    started = threading.Event()
    release = threading.Event()
    workers: list[threading.Thread] = []

    def resolve(host: str, port: int, *args: Any, **kwargs: Any) -> list[Any]:
        workers.append(threading.current_thread())
        started.set()
        release.wait(5)
        return [(socket.AF_INET, socket.SOCK_STREAM, 6, "", ("127.0.0.1", port))]

    monkeypatch.setattr(socket, "getaddrinfo", resolve)
    try:
        # The caller gives up, but its worker is still blocked and keeps the slot.
        with pytest.raises(httpcore2.ConnectTimeout):
            _sync_http.resolve("stalled.invalid", 443, 0.1)
        assert started.wait(1)
        with pytest.raises(httpcore2.ConnectError, match="Too many host name lookups"):
            _sync_http.resolve("another.invalid", 443, 0.1)
    finally:
        release.set()
        for worker in workers:
            worker.join(1)
    assert _sync_http.resolve("another.invalid", 443, 1) == ["127.0.0.1"]


def test_sync_dns_resets_lookup_slots_after_fork(monkeypatch: pytest.MonkeyPatch) -> None:
    slots = threading.BoundedSemaphore(_sync_http._MAX_IN_FLIGHT_LOOKUPS)
    for _ in range(_sync_http._MAX_IN_FLIGHT_LOOKUPS):
        assert slots.acquire(blocking=False)
    monkeypatch.setattr(_sync_http, "_LOOKUP_SLOTS", slots)

    _sync_http._reset_lookup_slots_after_fork()

    assert _sync_http._LOOKUP_SLOTS is not slots
    for _ in range(_sync_http._MAX_IN_FLIGHT_LOOKUPS):
        assert _sync_http._LOOKUP_SLOTS.acquire(blocking=False)
    assert not _sync_http._LOOKUP_SLOTS.acquire(blocking=False)


@pytest.mark.parametrize("error", [RuntimeError, KeyboardInterrupt])
def test_sync_dns_releases_lookup_slot_when_thread_never_starts(
    error: type[BaseException], monkeypatch: pytest.MonkeyPatch
) -> None:
    slots = threading.BoundedSemaphore(1)
    monkeypatch.setattr(_sync_http, "_LOOKUP_SLOTS", slots)

    def fail_start(thread: threading.Thread) -> None:
        raise error("thread could not start")

    monkeypatch.setattr(threading.Thread, "start", fail_start)
    with pytest.raises(error, match="thread could not start"):
        _sync_http.resolve("example.invalid", 443, 1)

    assert slots.acquire(blocking=False)
    slots.release()


def test_sync_dns_keeps_slot_when_start_was_interrupted_after_worker_started(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    slots = threading.BoundedSemaphore(1)
    monkeypatch.setattr(_sync_http, "_LOOKUP_SLOTS", slots)
    worker_entered = threading.Event()
    release_worker = threading.Event()
    original_start = threading.Thread.start
    workers: list[threading.Thread] = []

    def interrupt_after_start(thread: threading.Thread) -> None:
        original_start(thread)
        workers.append(thread)
        assert worker_entered.wait(1)
        raise KeyboardInterrupt("interrupted while waiting for thread startup")

    def resolve(host: str, port: int, **kwargs: Any) -> list[Any]:
        worker_entered.set()
        release_worker.wait(2)
        return [(socket.AF_INET, socket.SOCK_STREAM, 6, "", ("127.0.0.1", port))]

    monkeypatch.setattr(socket, "getaddrinfo", resolve)
    monkeypatch.setattr(threading.Thread, "start", interrupt_after_start)
    try:
        with pytest.raises(KeyboardInterrupt, match="interrupted while waiting"):
            _sync_http.resolve("example.invalid", 443, 1)
        assert not slots.acquire(blocking=False)
    finally:
        release_worker.set()
        for worker in workers:
            worker.join(1)
    assert slots.acquire(blocking=False)
    slots.release()


def test_sync_dns_releases_slot_before_waking_lookup_waiters(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    lookup = _sync_http.Lookup("example.invalid", 443)
    finished_at_release: list[bool] = []

    class CheckingSemaphore:
        def release(self) -> None:
            finished_at_release.append(lookup._finished.is_set())

    monkeypatch.setattr(_sync_http, "_LOOKUP_SLOTS", CheckingSemaphore())
    monkeypatch.setattr(
        socket,
        "getaddrinfo",
        lambda host, port, **kwargs: [
            (socket.AF_INET, socket.SOCK_STREAM, 6, "", ("127.0.0.1", port))
        ],
    )

    lookup.run()

    assert finished_at_release == [False]
    assert lookup._finished.is_set()
    assert lookup.addresses(0) == ["127.0.0.1"]


@MODES
@pytest.mark.parametrize(
    ("field", "values"),
    [
        ("cursor", ["", "   ", "a b", "a\u00a0b", "a\nb", "a\x00b", "a\x7fb", 1, True]),
        ("limit", [0, -1, 101, True, False, 1.5, "1"]),
    ],
)
async def test_invalid_review_filters_send_no_requests(
    mode: str, field: str, values: list[object]
) -> None:
    with Server(lambda request, index: Reply(body=page())) as server:
        async with session(mode, server.url) as client:
            for value in values:
                filters = {field: value}
                with pytest.raises(ValueError, match=field):
                    await call(client, "list_reviews", ORG, **filters)
                with pytest.raises(ValueError, match=field):
                    await call(
                        client, "list_pull_request_reviews", ORG, "project", 42, filters=filters
                    )
                with pytest.raises(ValueError, match=field):
                    await collect(client, filters=filters)
        assert server.requests == []


@MODES
async def test_review_filters_preserve_opaque_cursors_and_page_size(mode: str) -> None:
    cursor = "a+/b==&%2F?"
    with Server(lambda request, index: Reply(body=page())) as server:
        async with session(mode, server.url) as client:
            await call(client, "list_reviews", ORG, cursor=cursor, limit=1)
            filters = {"cursor": cursor, "limit": 100}
            await call(client, "list_pull_request_reviews", ORG, "project", 42, filters=filters)
            await collect(client, filters=filters, page_size=7)
        assert [parse_qs(urlsplit(req.path).query) for req in server.requests] == [
            {"cursor": [cursor], "limit": [str(limit)]} for limit in (1, 100, 7)
        ]


@MODES
@pytest.mark.parametrize("bound", ["page_size", "max_pages", "max_items"])
@pytest.mark.parametrize("value", [True, False, 1.5, "1"])
async def test_iter_reviews_rejects_non_integer_bounds_before_requests(
    mode: str, bound: str, value: object
) -> None:
    with Server(lambda request, index: Reply(body=page())) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ValueError) as raised:
                await collect(client, **{bound: value})
            assert str(raised.value) == (
                "Pagination requires page_size 1..100, max_pages 1..1000, max_items 1..100000."
            )
        assert server.requests == []


def test_missing_token(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("PROOFLINE_TOKEN", raising=False)
    with pytest.raises(ValueError) as error:
        ProoflineClient()
    assert str(error.value) == "Pass a Proofline token or set PROOFLINE_TOKEN."


@pytest.mark.parametrize("value", ["", " \t", "example\n", "example token", "example\u00a0token"])
def test_invalid_token_message(monkeypatch: pytest.MonkeyPatch, value: str) -> None:
    expected = (
        "Proofline token must not contain whitespace."
        if value
        else "Pass a Proofline token or set PROOFLINE_TOKEN."
    )
    monkeypatch.setenv("PROOFLINE_TOKEN", TOKEN)
    for token in (value, SecretStr(value)):
        with pytest.raises(ValueError) as error:
            ProoflineClient(token)
        assert str(error.value) == expected

    monkeypatch.setenv("PROOFLINE_TOKEN", value)
    with pytest.raises(ValueError) as error:
        ProoflineClient()
    assert str(error.value) == expected


@pytest.mark.parametrize(
    "value", ["bad\x00token", "bad\x01token", "bad\x7ftoken", "bad\u2014token", "caf\u00e9"]
)
def test_token_rejects_control_and_non_ascii(monkeypatch: pytest.MonkeyPatch, value: str) -> None:
    monkeypatch.setenv("PROOFLINE_TOKEN", TOKEN)
    for token in (value, SecretStr(value)):
        with pytest.raises(ValueError) as error:
            ProoflineClient(token)
        assert str(error.value) == "Proofline token must contain only printable ASCII characters."
        assert value not in str(error.value)


def test_token_environment_and_https_origin_rejection(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("PROOFLINE_TOKEN", TOKEN)
    with ProoflineClient() as client:
        assert client._api.token.get_secret_value() == TOKEN
        assert TOKEN not in repr(client._api)
    for origin in [
        "http://api.example",
        "http://localhost.example",
        "http://api.localhost",
        "http://127.0.0.1.example",
        "https://user:password@example.com",
        "https://example.com?token=secret",
        "https://proofline.sh?",
        "https://proofline.sh#",
        "https://proofline.sh/?",
        "https://proofline.sh/#",
        "https://proofline.sh\x7f",
        "https://example.com/api/v1",
        " https://example.com",
    ]:
        with pytest.raises(ValueError) as error:
            ProoflineClient(TOKEN, base_url=origin)
        assert str(error.value) == "Use an HTTPS origin, or HTTP on localhost or loopback."
    for origin in [
        "https://proofline.sh",
        "http://localhost",
        "http://localhost:8080",
        "http://127.0.0.1:8080",
        "http://[::1]:8080",
    ]:
        for suffix in ("", "/"):
            with ProoflineClient(TOKEN, base_url=origin + suffix) as client:
                assert client._base_url == origin


@MODES
@pytest.mark.parametrize(
    ("environment", "explicit", "warns"),
    [
        (None, None, False),
        ("", None, False),
        ("https://proofline.sh", None, False),
        ("https://PROOFLINE.SH:443/", None, False),
        ("https://other.example", None, True),
        ("https://proofline.sh:8443", None, True),
        ("https://user:secret@[broken", None, True),
        ("https://other.example", "https://proofline.sh", False),
        ("https://other.example", "https://chosen.example", False),
    ],
)
async def test_base_url_environment(
    mode: str,
    monkeypatch: pytest.MonkeyPatch,
    environment: str | None,
    explicit: str | None,
    warns: bool,
) -> None:
    if environment is None:
        monkeypatch.delenv("PROOFLINE_BASE_URL", raising=False)
    else:
        monkeypatch.setenv("PROOFLINE_BASE_URL", environment)

    destinations = []

    def respond(request: httpx2.Request) -> httpx2.Response:
        url = request.url
        destinations.append((url.scheme, url.host, url.port, request.headers["Authorization"]))
        if url.path == f"/api/v1/organizations/{ORG}/reviews/{REVIEW}":
            return httpx2.Response(200, json=review())
        return httpx2.Response(200, json=finding())

    def transport(*args: Any) -> httpx2.MockTransport:
        return httpx2.MockTransport(respond)

    monkeypatch.setattr(_transport, "RetryTransport", transport)
    monkeypatch.setattr(_transport, "AsyncRetryTransport", transport)
    client_type = ProoflineClient if mode == "sync" else AsyncProoflineClient
    kwargs = {} if explicit is None else {"base_url": explicit}
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        client = client_type(TOKEN, **kwargs)
        assert len(caught) == int(warns)
        if warns:
            message = str(caught[0].message)
            assert "PROOFLINE_BASE_URL" in message and "not used" in message
            assert "pass base_url" in message
            assert environment and environment not in message and "secret" not in message
            assert TOKEN not in message

        try:
            await call(client, "get_finding", ORG, FINDING)
            result = await call(client, "wait_for_review", ORG, REVIEW, timeout=0)
        finally:
            await call(client, "close" if mode == "sync" else "aclose")
        assert len(caught) == int(warns)

    origin = explicit or "https://proofline.sh"
    assert result.review_url == f"{origin}{REVIEW_PATH}"
    expected = urlsplit(origin)
    destination = (expected.scheme, expected.hostname, expected.port, f"Bearer {TOKEN}")
    assert destinations == [destination, destination]


@MODES
async def test_knowledge_negotiation_scope_and_no_retry(mode: str) -> None:
    refusal = False
    wrong_id = False

    def respond(request: Request, index: int) -> Reply:
        body = json.loads(request.body)
        assert request.path == "/mcp"
        assert request.headers["Authorization"] == f"Bearer {TOKEN}"
        if body["method"] == "initialize":
            return Reply(
                body={"jsonrpc": "2.0", "id": 1, "result": {"protocolVersion": "2025-11-25"}}
            )
        assert request.headers["MCP-Protocol-Version"] == "2025-11-25"
        if body["method"] == "notifications/initialized":
            return Reply(status=202, body=b"")
        assert body["params"] == {
            "name": "get_wiki_page",
            "arguments": {"repository": "owner/name", "page_key": "index", "commit": "a" * 40},
        }
        if refusal:
            return Reply(status=503, body={"detail": "unavailable"})
        return Reply(
            body={
                "jsonrpc": "2.0",
                "id": 99 if wrong_id else 2,
                "result": {
                    "isError": True,
                    "content": [{"type": "text", "text": "RESOURCE_NOT_FOUND"}],
                },
            }
        )

    with Server(respond) as server:
        async with session(mode, server.url) as client:

            async def invoke() -> Any:
                with pytest.warns(DeprecationWarning, match=r"^get_wiki_page\b"):
                    result = client.knowledge.get_wiki_page("owner/name", "index", commit="a" * 40)
                    return await result if inspect.isawaitable(result) else result

            assert (await invoke())["isError"] is True
            wrong_id = True
            with pytest.raises(ProoflineError):
                await invoke()
            refusal = True
            with pytest.raises(ProoflineError):
                await invoke()
        assert len(server.requests) == 9


@MODES
async def test_get_walkthrough_keeps_order_and_distinguishes_absence_from_denial(mode: str) -> None:
    citation = {
        "repository_id": str(REPOSITORY),
        "commit_sha": "a" * 40,
        "side": "HEAD",
        "path": {"untrusted_text": "src/cache.py"},
        "start_line": 8,
        "end_line": 10,
    }
    summary = {
        "purpose": {"untrusted_text": "Reduce repeated reads."},
        "purpose_quote": {"untrusted_text": "Keep searches fast."},
        "parts": [
            {
                "number": 1,
                "title": {"untrusted_text": "Read the cache"},
                "explanation": [
                    {"text": {"untrusted_text": "A hit skips the store."}, "citation": citation}
                ],
            },
            {"number": 2, "title": {"untrusted_text": "Fill the cache"}, "explanation": []},
        ],
        "truncated": False,
        "scorecard_explanation": {
            "text": {"untrusted_text": "A stale entry can survive."},
            "findings": [{"id": str(FINDING), "claim": {"untrusted_text": "No expiry."}}],
        },
    }
    data: dict[str, Any] = {
        "review_id": str(REVIEW),
        "repository_id": str(REPOSITORY),
        "provider": "gitlab",
        "walkthrough_url": "https://proofline.example/walkthrough",
        "walkthrough": summary,
    }
    payload: dict[str, Any] = {"ok": True, "data": data}
    arguments = {"review_id": str(REVIEW), "organization_id": str(ORG)}

    def respond(request: Request, index: int) -> Reply:
        frame = json.loads(request.body)
        assert request.path == "/mcp"
        if frame["method"] == "initialize":
            return Reply(
                body={"jsonrpc": "2.0", "id": 1, "result": {"protocolVersion": "2025-11-25"}}
            )
        if frame["method"] == "notifications/initialized":
            return Reply(status=202, body=b"")
        assert frame["method"] == "tools/call"
        assert frame["params"] == {"name": "get_walkthrough", "arguments": arguments}
        result = {
            "content": [{"type": "text", "text": json.dumps(payload)}],
            "structuredContent": payload,
            "isError": not payload["ok"],
        }
        return Reply(body={"jsonrpc": "2.0", "id": 2, "result": result})

    with Server(respond) as server:
        async with session(mode, server.url) as client:

            async def read() -> Any:
                result = client.knowledge.get_walkthrough(
                    REVIEW, organization_id=arguments.get("organization_id")
                )
                return await result if inspect.isawaitable(result) else result

            found = await read()
            assert found.walkthrough.model_dump(exclude_unset=True) == summary
            assert found.message is None
            part = data["walkthrough"]["parts"][0]
            for target, field in (
                (part, "number"),
                (citation, "start_line"),
                (citation, "end_line"),
            ):
                target[field] = -1
                with pytest.raises(ProoflineError) as invalid:
                    await read()
                assert invalid.value.detail == "Invalid or refused MCP response."
                target[field] = 0
            assert (await read()).walkthrough.model_dump(exclude_unset=True) == summary
            del arguments["organization_id"]
            data["walkthrough"] = None
            missing = await read()
            assert missing.walkthrough is None
            assert missing.walkthrough_url == data["walkthrough_url"]
            assert "Write a walkthrough" in missing.message
            assert "private beta (Merge request automation)" in missing.message
            assert "Request access for Merge request automation" in missing.message
            assert "PR automation" not in missing.message
            data["provider"] = "github"
            missing = await read()
            assert "private beta (PR automation)" in missing.message
            assert "Request access for PR automation" in missing.message
            assert "Merge request" not in missing.message
            payload = {
                "ok": False,
                "error": {"code": "RESOURCE_NOT_FOUND", "message": "Review unavailable."},
            }
            with pytest.raises(ProoflineError) as denied:
                await read()
            assert denied.value.code == "RESOURCE_NOT_FOUND"
            assert denied.value.detail == "Review unavailable."
        assert len(server.requests) == 24


@pytest.mark.parametrize(
    ("provider", "host"),
    [
        ("github", "github.com"),
        ("github", "github.acme.example"),
        ("gitlab", "gitlab.acme.example"),
        ("github", None),
        ("unknown", "github.com"),
    ],
)
def test_get_walkthrough_keeps_the_recorded_provider_host(provider: str, host: str | None) -> None:
    data: dict[str, Any] = {
        "review_id": str(REVIEW),
        "repository_id": str(REPOSITORY),
        "provider": provider,
        "walkthrough": None,
    }
    if host is not None:
        data["provider_host"] = host
    read = _walkthrough({"structuredContent": {"ok": True, "data": data}})
    assert (read.provider, read.provider_host) == (provider, host)
    assert read.message is not None
    if provider == "github":
        assert "Request access for PR automation" in read.message
        assert "Merge request automation" not in read.message
    elif provider == "gitlab":
        assert "Request access for Merge request automation" in read.message
        assert "PR automation" not in read.message
    else:
        assert "This review has no stored walkthrough" in read.message
        assert "In an admitted organization" in read.message
        assert "an administrator of the organization" in read.message
        assert "Settings → Workspace → General & Notifications → Private beta" in read.message
        assert (
            "Request access for PR automation on GitHub.com and GitHub Enterprise Server"
            in read.message
        )
        assert "Merge request automation on GitLab" in read.message


@MODES
async def test_fixes_preserve_unavailable_context_and_never_retry(mode: str) -> None:
    observed: list[dict[str, Any]] = []
    refuse = False
    result = {
        "content": [{"type": "text", "text": "untrusted source"}],
        "structuredContent": {"status": "UNAVAILABLE", "items": None},
    }

    def respond(request: Request, index: int) -> Reply:
        body = json.loads(request.body)
        assert request.headers["Authorization"] == f"Bearer {TOKEN}"
        if body["method"] == "initialize":
            return Reply(
                body={"jsonrpc": "2.0", "id": 1, "result": {"protocolVersion": "2025-11-25"}}
            )
        if body["method"] == "notifications/initialized":
            return Reply(status=202, body=b"")
        observed.append(body["params"])
        if refuse:
            return Reply(status=503, body={"detail": "unavailable"}, headers={"Retry-After": "0"})
        return Reply(body={"jsonrpc": "2.0", "id": 2, "result": result})

    with Server(respond) as server:
        async with session(mode, server.url) as client:

            async def invoke(name: str, *args: Any, **kwargs: Any) -> Any:
                answer = getattr(client.fixes, name)(*args, **kwargs)
                return await answer if inspect.isawaitable(answer) else answer

            assert await invoke("list_open_findings", "owner/name", 7) == result
            assert await invoke("get_fix_context", str(REVIEW)) == result
            assert (
                await invoke(
                    "request_reverification",
                    str(REVIEW),
                    [str(REVIEW)],
                    "a" * 40,
                    note="fixed code",
                )
                == result
            )
            assert await invoke("get_reverification", str(REVIEW)) == result
            assert observed == [
                {
                    "name": "list_open_findings",
                    "arguments": {"repository": "owner/name", "pull_request_number": 7},
                },
                {"name": "get_fix_context", "arguments": {"finding_id": str(REVIEW)}},
                {
                    "name": "request_reverification",
                    "arguments": {
                        "review_id": str(REVIEW),
                        "finding_ids": [str(REVIEW)],
                        "commit_sha": "a" * 40,
                        "note": "fixed code",
                    },
                },
                {"name": "get_reverification", "arguments": {"request_id": str(REVIEW)}},
            ]
            refuse = True
            with pytest.raises(ProoflineError):
                await invoke("request_reverification", str(REVIEW), [str(REVIEW)], "a" * 40)
            assert len(observed) == 5


@MODES
async def test_mcp_per_call_organizations_and_refusals(mode: str) -> None:
    first, second, foreign = (str(ORG), str(REVIEW), str(ASSESSMENT))
    admitted = [first, second]
    observed: list[dict[str, Any]] = []
    concurrent = False
    overlap = threading.Barrier(2)

    def respond(request: Request, index: int) -> Reply:
        assert request.path == "/mcp"
        assert request.headers["Authorization"] == f"Bearer {TOKEN}"
        body = json.loads(request.body)
        if body["method"] == "initialize":
            return Reply(
                body={"jsonrpc": "2.0", "id": 1, "result": {"protocolVersion": "2025-11-25"}}
            )
        assert request.headers["MCP-Protocol-Version"] == "2025-11-25"
        if body["method"] == "notifications/initialized":
            return Reply(status=202, body=b"")
        params = body["params"]
        observed.append(params)
        if params["name"] == "list_organizations":
            assert params["arguments"] == {}
            result: dict[str, Any] = {
                "content": [],
                "structuredContent": {
                    "ok": True,
                    "data": {"organizations": [{"organization_id": value} for value in admitted]},
                },
            }
        else:
            if concurrent:
                # Neither response completes until both tool calls have arrived.
                overlap.wait(timeout=5)
            target = params["arguments"].get("organization_id")
            code = (
                "ORGANIZATION_REQUIRED"
                if target is None
                else "NOT_AUTHORIZED"
                if target not in admitted
                else None
            )
            payload = (
                {
                    "ok": False,
                    "error": {"code": code, "message": "Target refused", "retryable": False},
                }
                if code
                else {"ok": True, "data": {"organization_id": target}}
            )
            result = {
                "isError": code is not None,
                "content": [{"type": "text", "text": json.dumps(payload)}],
                "structuredContent": payload,
            }
        return Reply(body={"jsonrpc": "2.0", "id": 2, "result": result})

    with Server(respond) as server:
        async with session(mode, server.url) as client:

            async def invoke(group: str, name: str, *args: Any, **kwargs: Any) -> Any:
                deprecated = group == "knowledge" and name in {
                    "list_wiki_pages",
                    "get_wiki_page",
                    "get_plan",
                    "start_plan_implementation",
                    "get_plan_implementation",
                }
                warning = (
                    pytest.warns(DeprecationWarning, match=rf"^{name}\b")
                    if deprecated
                    else nullcontext()
                )
                with warning:
                    result = getattr(getattr(client, group), name)(*args, **kwargs)
                    return await result if inspect.isawaitable(result) else result

            discovery = await invoke("mcp", "list_organizations")
            assert discovery["structuredContent"]["data"]["organizations"] == [
                {"organization_id": first},
                {"organization_id": second},
            ]
            cases = [
                (
                    "knowledge",
                    "list_wiki_pages",
                    ("owner/name",),
                    {"commit": "a" * 40},
                    {"repository": "owner/name", "commit": "a" * 40},
                ),
                (
                    "knowledge",
                    "get_wiki_page",
                    ("owner/name", "index"),
                    {},
                    {"repository": "owner/name", "page_key": "index"},
                ),
                (
                    "knowledge",
                    "ask_codebase",
                    ("owner/name", "How?"),
                    {},
                    {"repository": "owner/name", "question": "How?"},
                ),
                (
                    "knowledge",
                    "get_architecture_document",
                    (str(REVIEW),),
                    {},
                    {"environment_id": str(REVIEW)},
                ),
                ("knowledge", "get_plan", (str(REVIEW),), {}, {"plan_id": str(REVIEW)}),
                (
                    "knowledge",
                    "start_plan_implementation",
                    (str(REVIEW),),
                    {},
                    {"plan_id": str(REVIEW)},
                ),
                (
                    "knowledge",
                    "get_plan_implementation",
                    (str(REVIEW),),
                    {},
                    {"implementation_id": str(REVIEW)},
                ),
                (
                    "fixes",
                    "list_open_findings",
                    ("owner/name", 7),
                    {},
                    {"repository": "owner/name", "pull_request_number": 7},
                ),
                ("fixes", "get_fix_context", (str(REVIEW),), {}, {"finding_id": str(REVIEW)}),
                (
                    "fixes",
                    "request_reverification",
                    (str(REVIEW), [str(REVIEW)], "a" * 40),
                    {"note": "fixed"},
                    {
                        "review_id": str(REVIEW),
                        "finding_ids": [str(REVIEW)],
                        "commit_sha": "a" * 40,
                        "note": "fixed",
                    },
                ),
                ("fixes", "get_reverification", (str(REVIEW),), {}, {"request_id": str(REVIEW)}),
            ]
            for group, name, args, kwargs, expected in cases:
                for target in (first, second):
                    answer = await invoke(group, name, *args, **kwargs, organization_id=target)
                    assert answer["structuredContent"]["data"]["organization_id"] == target
                    assert observed[-1] == {
                        "name": name,
                        "arguments": {**expected, "organization_id": target},
                    }

            if mode == "async":
                concurrent = True
                answers = await asyncio.gather(
                    invoke("knowledge", "get_plan", str(REVIEW), organization_id=first),
                    invoke("fixes", "get_fix_context", str(REVIEW), organization_id=second),
                )
                concurrent = False
                assert [
                    answer["structuredContent"]["data"]["organization_id"] for answer in answers
                ] == [first, second]

            async def refused(target: str | None, code: str) -> None:
                before = len(observed)
                kwargs = {} if target is None else {"organization_id": target}
                answer = await invoke(
                    "fixes",
                    "request_reverification",
                    str(REVIEW),
                    [str(REVIEW)],
                    "a" * 40,
                    **kwargs,
                )
                assert answer["isError"] is True
                assert answer["structuredContent"]["error"]["code"] == code
                assert json.loads(answer["content"][0]["text"]) == answer["structuredContent"]
                assert len(observed) == before + 1
                assert observed[-1]["arguments"].get("organization_id") == target
                assert ("organization_id" in observed[-1]["arguments"]) == (target is not None)

            # An earlier explicit target must never become an implicit default.
            await refused(None, "ORGANIZATION_REQUIRED")
            await refused(foreign, "NOT_AUTHORIZED")
            admitted.remove(first)
            await refused(first, "NOT_AUTHORIZED")
            remaining = await invoke("mcp", "list_organizations")
            assert remaining["structuredContent"]["data"]["organizations"] == [
                {"organization_id": second}
            ]
            answer = await invoke("fixes", "get_fix_context", str(REVIEW), organization_id=second)
            assert answer["structuredContent"]["data"]["organization_id"] == second
        assert len(server.requests) == len(observed) * 3


def test_mcp_public_types_accept_legacy_and_targeted_calls(tmp_path: Path) -> None:
    # Compile consumer code through the public entry point; dynamic HTTP tests
    # cannot catch a missing keyword in just one sync/async method signature.
    lines = ["from proofline import ProoflineClient, AsyncProoflineClient, KnowledgeResult"]
    lines.append("from proofline import WalkthroughResult, render_walkthrough_markdown")
    calls = [
        'knowledge.list_wiki_pages("owner/name", commit="a" * 40)',
        'knowledge.get_wiki_page("owner/name", "index")',
        'knowledge.ask_codebase("owner/name", "How?")',
        'knowledge.get_architecture_document("environment-id")',
        'knowledge.get_plan("plan-id")',
        'knowledge.start_plan_implementation("plan-id")',
        'knowledge.get_plan_implementation("implementation-id")',
        'fixes.list_open_findings("owner/name", 7)',
        'fixes.get_fix_context("finding-id")',
        'fixes.request_reverification("review-id", ["finding-id"], "a" * 40, note="fixed")',
        'fixes.get_reverification("request-id")',
    ]
    for prefix, kind, wait in [
        ("", "ProoflineClient", ""),
        ("async ", "AsyncProoflineClient", "await "),
    ]:
        lines.append(f"{prefix}def use_{kind}(client: {kind}) -> None:")
        lines.append(f"    result: KnowledgeResult = {wait}client.mcp.list_organizations()")
        lines.append(f'    read: WalkthroughResult = {wait}client.knowledge.get_walkthrough("id")')
        lines.append(
            f'    read = {wait}client.knowledge.get_walkthrough("id", organization_id="org")'
        )
        lines.append("    if read.walkthrough and read.walkthrough.purpose:")
        lines.append("        purpose: str = read.walkthrough.purpose.untrusted_text")
        lines.append("    rendered: str = render_walkthrough_markdown(read)")
        for expression in calls:
            lines.append(f"    result = {wait}client.{expression}")
            targeted = expression[:-1] + ', organization_id="00000000-0000-7000-8000-000000000001")'
            lines.append(f"    result = {wait}client.{targeted}")
    fixture = tmp_path / "mcp_types.py"
    fixture.write_text("\n".join(lines))
    # Use the same mypy configuration as the SDK qualification gate, with an
    # isolated cache so concurrent checks never contend on `.mypy_cache`.
    subprocess.run(
        [sys.executable, "-m", "mypy", "--cache-dir", str(tmp_path / "mypy-cache"), str(fixture)],
        check=True,
    )


@MODES
@pytest.mark.parametrize("format", ["csv", "ndjson"])
async def test_export_row_count_is_bounded(mode: str, format: str) -> None:
    count = 100_001
    if format == "csv":
        body = ("dataset_version\n" + "1\n" * count).encode()
        content_type = "text/csv"
    else:
        body = b'{"dataset_version":1}\n' * count
        content_type = "application/x-ndjson"

    def respond(request: Request, index: int) -> Reply:
        return Reply(
            body=body,
            headers={
                "Content-Type": content_type,
                "X-Proofline-Export-Version": "1",
                "X-Proofline-Export-Settled-Until": "2026-10-25T00:00:00Z",
            },
        )

    with Server(respond) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as raised:
                await call(
                    client,
                    "export_reviews",
                    ORG,
                    "reviews",
                    format=format,
                    from_time="2026-10-01T00:00:00Z",
                    to_time="2026-10-25T00:00:00Z",
                )
    assert raised.value.type == "urn:proofline:sdk:invalid-response"
