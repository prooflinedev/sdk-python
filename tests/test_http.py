from __future__ import annotations

import asyncio
import gzip
import json
import logging
import socket
import threading
import time
from datetime import UTC, datetime, timedelta
from typing import Any

import anyio
import httpx2
import pytest
from pydantic import SecretStr

from proofline import (
    AsyncProoflineClient,
    ProoflineError,
    RunNowMode,
    RunNowRequest,
    _sync_http,
    _transport,
)
from proofline.client._async import waits as async_waits

from .client_session import MODES, Clock, call, session
from .fixtures import (
    FINDING,
    ORG,
    PRIVATE,
    REPOSITORY,
    REVIEW,
    TOKEN,
    finding,
    review,
)
from .http_server import Reply, Server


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
        assert server.requests[0].path.endswith(
            f"/repositories/{REPOSITORY}/pull-requests/42/review"
        )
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
    poll_sleep = async_waits.async_sleep

    async def checkpoint(_delay: float) -> None:
        # Exercise the actual scheduler checkpoint without waiting five seconds.
        await poll_sleep(0)

    monkeypatch.setattr(async_waits, "async_sleep", checkpoint)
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
            assert result.review_url == f"{server.url}/orgs/by-id/{ORG}/reviews/{REVIEW}"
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
                assert result.review_url == f"{server.url}/orgs/by-id/{ORG}/reviews/{REVIEW}"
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
            assert result.review_url == (f"http://127.0.0.1/orgs/by-id/{ORG}/reviews/{REVIEW}")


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
                    assert result.review_url == f"{server.url}/orgs/by-id/{ORG}/reviews/{REVIEW}"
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
                assert result.review_url == f"{server.url}/orgs/by-id/{ORG}/reviews/{REVIEW}"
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
                assert result.review_url == f"{server.url}/orgs/by-id/{ORG}/reviews/{REVIEW}"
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
            assert result.review_url == f"{server.url}/orgs/by-id/{ORG}/reviews/{REVIEW}"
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
            assert result.review_url == f"{origin}/orgs/by-id/{ORG}/reviews/{REVIEW}"
            assert resolution_started.is_set()
            assert not resolution_finished.is_set()
            # Drain the abandoned resolver worker before the loopback peer closes.
            resolution_released.set()
            deadline = time.monotonic() + 5
            while not resolution_finished.is_set() and time.monotonic() < deadline:
                await asyncio.sleep(0.01)
            assert resolution_finished.is_set()
            assert server.requests == []
