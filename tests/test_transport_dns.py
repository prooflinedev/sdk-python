"""Name resolution and connection fallback of the synchronous transport."""

from __future__ import annotations

import socket
import threading
import time
from typing import Any

import httpcore2
import httpx2
import pytest

from proofline import _sync_http

from .fixtures import FINDING, finding
from .http_server import Reply, Server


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
    result: list[BaseException | list[str]] = []

    def resolve(host: str, port: int, *args: Any, **kwargs: Any) -> list[Any]:
        started.set()
        release.wait(5)
        return [(socket.AF_INET, socket.SOCK_STREAM, 6, "", ("127.0.0.1", port))]

    monkeypatch.setattr(socket, "getaddrinfo", resolve)
    worker = threading.Thread(
        target=lambda: _capture_resolution(result),
        daemon=True,
    )
    worker.start()
    try:
        assert started.wait(1)
        with pytest.raises(httpcore2.ConnectError, match="Too many host name lookups"):
            _sync_http.resolve("another.invalid", 443, 0.1)
    finally:
        release.set()
        worker.join(1)
    assert not worker.is_alive()
    assert result == [["127.0.0.1"]]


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

    def interrupt_after_start(thread: threading.Thread) -> None:
        original_start(thread)
        assert worker_entered.wait(1)
        raise KeyboardInterrupt("interrupted while waiting for thread startup")

    def resolve(host: str, port: int, **kwargs: Any) -> list[Any]:
        worker_entered.set()
        release_worker.wait(2)
        return [(socket.AF_INET, socket.SOCK_STREAM, 6, "", ("127.0.0.1", port))]

    monkeypatch.setattr(socket, "getaddrinfo", resolve)
    monkeypatch.setattr(threading.Thread, "start", interrupt_after_start)
    with pytest.raises(KeyboardInterrupt, match="interrupted while waiting"):
        _sync_http.resolve("example.invalid", 443, 1)

    assert not slots.acquire(blocking=False)
    release_worker.set()
    deadline = time.monotonic() + 1
    acquired = False
    while time.monotonic() < deadline:
        if slots.acquire(blocking=False):
            acquired = True
            break
        time.sleep(0.01)
    assert acquired
    slots.release()


def test_sync_dns_releases_slot_before_waking_lookup_waiters(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    lookup = _sync_http.Lookup("example.invalid", 443)

    class CheckingSemaphore:
        def release(self) -> None:
            assert not lookup._finished.is_set()

    monkeypatch.setattr(_sync_http, "_LOOKUP_SLOTS", CheckingSemaphore())
    monkeypatch.setattr(
        socket,
        "getaddrinfo",
        lambda host, port, **kwargs: [
            (socket.AF_INET, socket.SOCK_STREAM, 6, "", ("127.0.0.1", port))
        ],
    )

    lookup.run()

    assert lookup._finished.is_set()
    assert lookup.addresses(0) == ["127.0.0.1"]


def _capture_resolution(result: list[BaseException | list[str]]) -> None:
    try:
        result.append(_sync_http.resolve("stalled.invalid", 443, 2))
    except BaseException as error:
        result.append(error)
