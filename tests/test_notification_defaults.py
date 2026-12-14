"""Loopback HTTP tests for update_notification_default across both clients."""

from __future__ import annotations

import asyncio
import inspect
import json
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from typing import Any
from uuid import UUID

import anyio
import pytest
from pydantic import SecretStr

from proofline import (
    AsyncProoflineClient,
    NotificationDefaultUpdate,
    ProoflineClient,
    ProoflineError,
    _sync_http,
    _transport,
)
from proofline import client as client_module
from proofline import notifications as notifications_module
from proofline._generated.models.notification_kind_type_0 import NotificationKindType0

from .fixtures import ORG, TOKEN
from .http_server import Reply, Request, Server

Client = ProoflineClient | AsyncProoflineClient
MODES = pytest.mark.parametrize("mode", ["sync", "async"])
PATH = f"/v2/orgs/{ORG}/notification-defaults"


@asynccontextmanager
async def session(mode: str, url: str, **kwargs: Any) -> AsyncIterator[Client]:
    if mode == "sync":
        with ProoflineClient(SecretStr(TOKEN), base_url=url, **kwargs) as client:
            yield client
    else:
        async with AsyncProoflineClient(SecretStr(TOKEN), base_url=url, **kwargs) as async_client:
            yield async_client


async def call(client: Client, *args: Any, **kwargs: Any) -> NotificationDefaultUpdate:
    result = client.update_notification_default(*args, **kwargs)
    return await result if inspect.isawaitable(result) else result


class Clock:
    def __init__(self, monkeypatch: pytest.MonkeyPatch) -> None:
        self.now = 100.0
        self.delays: list[float] = []
        monkeypatch.setattr(_transport, "monotonic", lambda: self.now)
        monkeypatch.setattr(_sync_http, "monotonic", lambda: self.now)
        monkeypatch.setattr(client_module, "sleep", self.sleep)
        monkeypatch.setattr(_transport, "sleep", self.sleep)
        monkeypatch.setattr(client_module, "async_sleep", self.async_sleep)
        monkeypatch.setattr(_transport, "async_sleep", self.async_sleep)

    def sleep(self, delay: float) -> None:
        self.delays.append(delay)
        self.now += delay

    async def async_sleep(self, delay: float) -> None:
        self.sleep(delay)
        await asyncio.sleep(0)


def snapshot(
    revision: str,
    entries: list[dict[str, Any]],
    *,
    etag: str | None = None,
) -> Reply:
    headers = {"ETag": etag if etag is not None else f'"{revision}"'}
    return Reply(body={"revision": revision, "defaults": entries}, headers=headers)


@MODES
@pytest.mark.parametrize(
    ("kind_input", "wire_kind", "initial_enabled", "desired", "catalog_default", "expected_eff"),
    [
        ("DEPLOY_REGRESSION", "DEPLOY_REGRESSION", None, True, False, True),
        ("REVIEW_PUBLISHED", "REVIEW_PUBLISHED", True, False, True, False),
        (NotificationKindType0.REVIEW_UPDATED, "REVIEW_UPDATED", False, None, True, True),
    ],
)
async def test_writes_changed_default_with_if_match_and_uuid_idempotency_key(
    mode: str,
    kind_input: Any,
    wire_kind: str,
    initial_enabled: bool | None,
    desired: bool | None,
    catalog_default: bool,
    expected_eff: bool,
) -> None:
    def respond(request: Request, index: int) -> Reply:
        if index == 0:
            assert (request.method, request.path) == ("GET", PATH)
            return snapshot(
                "rev-1",
                [
                    {
                        "kind": wire_kind,
                        "catalog_default": catalog_default,
                        "enabled": initial_enabled,
                    },
                    {"kind": "CREDITS_LOW", "catalog_default": True, "enabled": None},
                ],
                etag='"etag-1"',
            )
        assert (request.method, request.path) == ("PATCH", PATH)
        assert request.headers.get("If-Match") == '"etag-1"'
        UUID(request.headers["Idempotency-Key"])
        payload = json.loads(request.body.decode())
        assert payload == {"kind": wire_kind, "enabled": desired}
        assert "enabled" in payload
        return snapshot(
            "rev-2",
            [
                {"kind": wire_kind, "catalog_default": catalog_default, "enabled": desired},
                {"kind": "CREDITS_LOW", "catalog_default": True, "enabled": None},
            ],
            etag='"etag-2"',
        )

    with Server(respond) as peer:
        async with session(mode, peer.url) as client:
            result = await call(client, ORG, kind_input, desired)
            assert result.written is True
            assert result.conflicts == 0
            assert result.revision == "rev-2"
            assert result.etag == '"etag-2"'
            assert result.kind == wire_kind
            assert result.enabled is desired
            assert result.effective_enabled is expected_eff
            assert len(peer.requests) == 2


@MODES
@pytest.mark.parametrize(
    ("entry", "desired", "expected_eff"),
    [
        ({"kind": "DEPLOY_REGRESSION", "catalog_default": False, "enabled": True}, True, True),
        ({"kind": "DEPLOY_REGRESSION", "catalog_default": True, "enabled": False}, False, False),
        ({"kind": "DEPLOY_REGRESSION", "catalog_default": True, "enabled": None}, None, True),
        ({"kind": "DEPLOY_REGRESSION", "catalog_default": False}, None, False),
    ],
)
async def test_skips_write_when_saved_default_already_matches(
    mode: str,
    entry: dict[str, Any],
    desired: bool | None,
    expected_eff: bool,
) -> None:
    def respond(request: Request, _index: int) -> Reply:
        assert (request.method, request.path) == ("GET", PATH)
        return snapshot("rev-steady", [entry])

    with Server(respond) as peer:
        async with session(mode, peer.url) as client:
            result = await call(client, ORG, "DEPLOY_REGRESSION", desired)
            assert result.written is False
            assert result.conflicts == 0
            assert result.revision == "rev-steady"
            assert result.etag == '"rev-steady"'
            assert result.enabled is desired
            assert result.effective_enabled is expected_eff
            assert len(peer.requests) == 1


@MODES
async def test_unlisted_kind_is_sent_to_server_instead_of_claimed_converged(mode: str) -> None:
    def respond(request: Request, index: int) -> Reply:
        if index == 0:
            return snapshot(
                "rev-1",
                [{"kind": "REVIEW_PUBLISHED", "catalog_default": True, "enabled": None}],
            )
        assert request.method == "PATCH"
        assert json.loads(request.body.decode()) == {"kind": "WEEKLY_SUMMARY", "enabled": None}
        return Reply(
            status=400,
            body={
                "type": "urn:proofline:api:v2:invalid_request",
                "title": "Invalid request",
                "detail": "WEEKLY_SUMMARY is configured per administrator, not organization-wide.",
            },
        )

    with Server(respond) as peer:
        async with session(mode, peer.url) as client:
            with pytest.raises(ProoflineError) as exc_info:
                await call(client, ORG, "WEEKLY_SUMMARY", None)
            assert exc_info.value.status == 400
            assert len(peer.requests) == 2


@MODES
async def test_412_re_reads_with_fresh_idempotency_key_and_stops_when_concurrently_converged(
    mode: str,
) -> None:
    # Phase 1: 412 followed by a distinct concurrent change -> retries with new key & new If-Match.
    def respond_retry(request: Request, index: int) -> Reply:
        if index == 0:
            return snapshot(
                "rev-1",
                [{"kind": "CREDITS_LOW", "catalog_default": True, "enabled": None}],
            )
        if index == 1:
            assert request.method == "PATCH"
            return Reply(
                status=412,
                body={
                    "type": "urn:proofline:api:v2:revision_mismatch",
                    "title": "Revision mismatch",
                    "detail": "Notification defaults changed since rev-1.",
                },
            )
        if index == 2:
            return snapshot(
                "rev-2",
                [{"kind": "CREDITS_LOW", "catalog_default": True, "enabled": False}],
            )
        assert request.method == "PATCH"
        return snapshot(
            "rev-3",
            [{"kind": "CREDITS_LOW", "catalog_default": True, "enabled": True}],
        )

    with Server(respond_retry) as peer:
        async with session(mode, peer.url) as client:
            result = await call(client, ORG, "CREDITS_LOW", True)
            assert result.written is True
            assert result.conflicts == 1
            assert result.revision == "rev-3"
            patch_1, patch_2 = peer.requests[1], peer.requests[3]
            assert patch_1.headers["If-Match"] == '"rev-1"'
            assert patch_2.headers["If-Match"] == '"rev-2"'
            assert patch_1.headers["Idempotency-Key"] != patch_2.headers["Idempotency-Key"]

    # Phase 2: 412 where concurrent writer already applied target value -> no 2nd PATCH.
    def respond_converged(_request: Request, index: int) -> Reply:
        if index == 0:
            return snapshot(
                "rev-10",
                [{"kind": "CREDITS_LOW", "catalog_default": True, "enabled": None}],
            )
        if index == 1:
            return Reply(
                status=412,
                body={
                    "type": "urn:proofline:api:v2:revision_mismatch",
                    "title": "Revision mismatch",
                    "detail": "Concurrent update.",
                },
            )
        return snapshot(
            "rev-11",
            [{"kind": "CREDITS_LOW", "catalog_default": True, "enabled": True}],
        )

    with Server(respond_converged) as peer2:
        async with session(mode, peer2.url) as client:
            result2 = await call(client, ORG, "CREDITS_LOW", True)
            assert result2.written is False
            assert result2.conflicts == 1
            assert result2.revision == "rev-11"
            assert [r.method for r in peer2.requests] == ["GET", "PATCH", "GET"]


@MODES
async def test_412_exceeding_max_conflicts_raises_after_exact_attempts(mode: str) -> None:
    def respond(request: Request, index: int) -> Reply:
        if request.method == "GET":
            return snapshot(
                f"rev-{index}",
                [{"kind": "FIX_OFFERED", "catalog_default": False, "enabled": None}],
            )
        return Reply(
            status=412,
            body={
                "type": "urn:proofline:api:v2:revision_mismatch",
                "title": "Revision mismatch",
                "detail": "Still changing.",
            },
        )

    with Server(respond) as peer:
        async with session(mode, peer.url) as client:
            with pytest.raises(ProoflineError) as exc_info:
                await call(client, ORG, "FIX_OFFERED", True, max_conflicts=2)
            assert exc_info.value.status == 412
            patches = [r for r in peer.requests if r.method == "PATCH"]
            assert len(patches) == 3
            assert len({p.headers["Idempotency-Key"] for p in patches}) == 3


@MODES
@pytest.mark.parametrize("transient_status", [429, 502, 503, 504])
async def test_undecided_status_resends_identical_key_if_match_and_body_without_re_reading(
    mode: str,
    transient_status: int,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    clock = Clock(monkeypatch)

    def respond(request: Request, index: int) -> Reply:
        if index == 0:
            return snapshot(
                "rev-1",
                [{"kind": "ANSWER_READY", "catalog_default": True, "enabled": True}],
            )
        if index == 1:
            return Reply(
                status=transient_status,
                body={"type": "about:blank", "title": "Transient", "detail": "Try again."},
            )
        assert request.method == "PATCH"
        return snapshot(
            "rev-2",
            [{"kind": "ANSWER_READY", "catalog_default": True, "enabled": False}],
        )

    with Server(respond) as peer:
        async with session(mode, peer.url) as client:
            result = await call(client, ORG, "ANSWER_READY", False, max_retries=2)
            assert result.written is True
            assert result.revision == "rev-2"
            assert [r.method for r in peer.requests] == ["GET", "PATCH", "PATCH"]
            first, second = peer.requests[1], peer.requests[2]
            assert first.headers["Idempotency-Key"] == second.headers["Idempotency-Key"]
            assert first.headers["If-Match"] == second.headers["If-Match"] == '"rev-1"'
            assert first.body == second.body
            assert len(clock.delays) == 1
            assert 0.5 <= clock.delays[0] <= 1.0


@MODES
async def test_client_timeout_on_patch_resends_with_same_idempotency_key(
    mode: str,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(notifications_module, "uniform", lambda a, _b: a)

    def respond(_request: Request, index: int) -> Reply:
        if index == 0:
            return snapshot(
                "rev-1",
                [{"kind": "TOPUP_FAILED", "catalog_default": True, "enabled": None}],
            )
        if index == 1:
            return Reply(
                status=200,
                body={"revision": "rev-2", "defaults": []},
                header_pause=0.25,
            )
        return snapshot(
            "rev-2",
            [{"kind": "TOPUP_FAILED", "catalog_default": True, "enabled": True}],
        )

    with Server(respond) as peer:
        async with session(mode, peer.url, timeout=0.08) as client:
            monkeypatch.setattr(client_module, "sleep", lambda _d: None)

            async def _fast_sleep(_d: float) -> None:
                await asyncio.sleep(0)

            monkeypatch.setattr(client_module, "async_sleep", _fast_sleep)
            result = await call(client, ORG, "TOPUP_FAILED", True, max_retries=1)
            assert result.written is True
            assert [r.method for r in peer.requests] == ["GET", "PATCH", "PATCH"]
            assert (
                peer.requests[1].headers["Idempotency-Key"]
                == peer.requests[2].headers["Idempotency-Key"]
            )


@MODES
@pytest.mark.parametrize("status", [403, 409, 422, 500])
async def test_decided_errors_raise_immediately_without_retry_or_sleep(
    mode: str,
    status: int,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    clock = Clock(monkeypatch)

    def respond(_request: Request, index: int) -> Reply:
        if index == 0:
            return snapshot(
                "rev-1",
                [{"kind": "LATENT_RISK_FOUND", "catalog_default": False, "enabled": None}],
            )
        return Reply(
            status=status,
            body={
                "type": "urn:proofline:api:v2:problem",
                "title": "Refused",
                "detail": "Not retryable.",
                "code": "private_beta_required" if status == 403 else None,
            },
        )

    with Server(respond) as peer:
        async with session(mode, peer.url) as client:
            with pytest.raises(ProoflineError) as exc_info:
                await call(client, ORG, "LATENT_RISK_FOUND", True)
            assert exc_info.value.status == status
            if status == 403:
                assert exc_info.value.code == "private_beta_required"
            assert [r.method for r in peer.requests] == ["GET", "PATCH"]
            assert clock.delays == []


@MODES
@pytest.mark.parametrize(
    ("etag", "revision", "entries"),
    [
        ('W/"rev-1"', "rev-1", [{"kind": "CREDITS_LOW", "catalog_default": True, "enabled": None}]),
        ("rev-1", "rev-1", [{"kind": "CREDITS_LOW", "catalog_default": True, "enabled": None}]),
        ('""', "rev-1", [{"kind": "CREDITS_LOW", "catalog_default": True, "enabled": None}]),
        ('"rev 1"', "rev-1", [{"kind": "CREDITS_LOW", "catalog_default": True, "enabled": None}]),
        ('"rev-1"', "", [{"kind": "CREDITS_LOW", "catalog_default": True, "enabled": None}]),
        (
            '"rev-1"',
            "rev-1",
            [
                {"kind": "CREDITS_LOW", "catalog_default": True, "enabled": None},
                {"kind": "CREDITS_LOW", "catalog_default": True, "enabled": True},
            ],
        ),
        (
            '"rev-1"',
            "rev-1",
            [{"kind": "CREDITS_LOW", "catalog_default": "yes", "enabled": None}],
        ),
    ],
)
async def test_corrupt_read_snapshot_raises_invalid_response(
    mode: str,
    etag: str,
    revision: str,
    entries: list[dict[str, Any]],
) -> None:
    def respond(_request: Request, _index: int) -> Reply:
        return Reply(body={"revision": revision, "defaults": entries}, headers={"ETag": etag})

    with Server(respond) as peer:
        async with session(mode, peer.url) as client:
            with pytest.raises(ProoflineError) as exc_info:
                await call(client, ORG, "CREDITS_LOW", True)
            assert exc_info.value.type == "urn:proofline:sdk:invalid-response"


@MODES
async def test_write_response_that_omits_requested_state_raises_invalid_response(mode: str) -> None:
    def respond(_request: Request, index: int) -> Reply:
        if index == 0:
            return snapshot(
                "rev-1",
                [{"kind": "CREDITS_LOW", "catalog_default": True, "enabled": None}],
            )
        # Server returned 200 OK on PATCH but left enabled as False instead of True.
        return snapshot(
            "rev-2",
            [{"kind": "CREDITS_LOW", "catalog_default": True, "enabled": False}],
        )

    with Server(respond) as peer:
        async with session(mode, peer.url) as client:
            with pytest.raises(ProoflineError) as exc_info:
                await call(client, ORG, "CREDITS_LOW", True)
            assert exc_info.value.type == "urn:proofline:sdk:invalid-response"


@MODES
@pytest.mark.parametrize(
    ("org_arg", "kind_arg", "enabled_arg", "kwargs"),
    [
        ("not-a-uuid", "CREDITS_LOW", True, {}),
        (ORG, "", True, {}),
        (ORG, "NOT_A_KIND", True, {}),
        (ORG, 123, True, {}),
        (ORG, "CREDITS_LOW", 1, {}),
        (ORG, "CREDITS_LOW", 0, {}),
        (ORG, "CREDITS_LOW", "true", {}),
        (ORG, "CREDITS_LOW", True, {"max_conflicts": -1}),
        (ORG, "CREDITS_LOW", True, {"max_conflicts": 11}),
        (ORG, "CREDITS_LOW", True, {"max_conflicts": True}),
        (ORG, "CREDITS_LOW", True, {"max_retries": -1}),
        (ORG, "CREDITS_LOW", True, {"max_retries": 11}),
        (ORG, "CREDITS_LOW", True, {"max_retries": False}),
    ],
)
async def test_invalid_arguments_raise_value_error_with_zero_network_requests(
    mode: str,
    org_arg: Any,
    kind_arg: Any,
    enabled_arg: Any,
    kwargs: dict[str, Any],
) -> None:
    def respond(_request: Request, _index: int) -> Reply:
        raise AssertionError("No HTTP request should be sent for invalid input.")

    with Server(respond) as peer:
        async with session(mode, peer.url) as client:
            with pytest.raises(ValueError):
                await call(client, org_arg, kind_arg, enabled_arg, **kwargs)
            assert peer.requests == []


@MODES
async def test_undecided_status_exceeding_max_retries_raises_with_identical_key(
    mode: str,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    clock = Clock(monkeypatch)

    def respond(request: Request, index: int) -> Reply:
        if index == 0:
            return snapshot(
                "rev-1",
                [{"kind": "ANSWER_READY", "catalog_default": True, "enabled": True}],
            )
        assert request.method == "PATCH"
        return Reply(
            status=503,
            body={"type": "about:blank", "title": "Unavailable", "detail": "Overloaded."},
        )

    with Server(respond) as peer:
        async with session(mode, peer.url) as client:
            with pytest.raises(ProoflineError) as exc_info:
                await call(client, ORG, "ANSWER_READY", False, max_retries=2)
            assert exc_info.value.status == 503
            assert [r.method for r in peer.requests] == ["GET", "PATCH", "PATCH", "PATCH"]
            patches = peer.requests[1:]
            assert len({p.headers["Idempotency-Key"] for p in patches}) == 1
            assert len(clock.delays) == 2


def test_async_client_runs_under_trio(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(notifications_module, "uniform", lambda _a, _b: 0.0)

    def respond(_request: Request, index: int) -> Reply:
        if index == 0:
            return snapshot(
                "rev-1",
                [{"kind": "CREDITS_LOW", "catalog_default": True, "enabled": None}],
            )
        if index == 1:
            return Reply(
                status=503,
                body={"type": "about:blank", "title": "Unavailable", "detail": "Retry."},
            )
        return snapshot(
            "rev-2",
            [{"kind": "CREDITS_LOW", "catalog_default": True, "enabled": False}],
        )

    async def exercise(url: str) -> NotificationDefaultUpdate:
        async with AsyncProoflineClient(SecretStr(TOKEN), base_url=url) as client:
            return await client.update_notification_default(ORG, "CREDITS_LOW", False)

    with Server(respond) as peer:
        result = anyio.run(exercise, peer.url, backend="trio")
        assert result.written is True
        assert result.enabled is False
        assert [r.method for r in peer.requests] == ["GET", "PATCH", "PATCH"]
        assert (
            peer.requests[1].headers["Idempotency-Key"]
            == peer.requests[2].headers["Idempotency-Key"]
        )
