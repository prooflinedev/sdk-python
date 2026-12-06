"""Organization secret writes keep the value out of errors, reprs and tracebacks."""

from __future__ import annotations

import inspect
import json
import logging
import os
import socket
import threading
import traceback
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Any

import anyio
import pytest
from pydantic import SecretStr

from proofline import (
    AsyncProoflineClient,
    ProoflineClient,
    ProoflineError,
    SecretValue,
    StoredSecret,
    _transport,
)

from .fixtures import ORG, PRIVATE, TOKEN
from .http_server import Reply, Request, Server

Client = ProoflineClient | AsyncProoflineClient
PACKAGE = str(Path(_transport.__file__).resolve().parent) + os.sep
MODES = pytest.mark.parametrize("mode", ["sync", "async"])
NAME = "DEPLOY_KEY-2"
# Quotes, a backslash, a newline and a non-ASCII letter all change under JSON escaping.
VALUE = 'synthetic-secret-"canary"\\é\n'
METHODS = {
    "store_organization_secret": f"/v2/orgs/{ORG}/secrets/{NAME}",
    "set_organization_secret": f"/v2/orgs/{ORG}/secrets/{NAME}",
    "put_organization_secret": f"/api/v2/organizations/{ORG}/secrets/{NAME}",
}


@asynccontextmanager
async def session(mode: str, url: str, **kwargs: Any) -> AsyncIterator[Client]:
    if mode == "sync":
        with ProoflineClient(SecretStr(TOKEN), base_url=url, **kwargs) as client:
            yield client
    else:
        async with AsyncProoflineClient(SecretStr(TOKEN), base_url=url, **kwargs) as async_client:
            yield async_client


async def call(client: Client, name: str, *args: Any, **kwargs: Any) -> Any:
    result = getattr(client, name)(*args, **kwargs)
    return await result if inspect.isawaitable(result) else result


async def write(client: Client, method: str, value: str | SecretStr, name: str = NAME) -> Any:
    if method == "store_organization_secret":
        return await call(client, method, ORG, name, value)
    raw = value.get_secret_value() if isinstance(value, SecretStr) else value
    return await call(client, method, ORG, name, body=SecretValue(raw))


def forms(value: str) -> set[str]:
    return {
        value,
        json.dumps(value)[1:-1],
        json.dumps(value, ensure_ascii=False)[1:-1],
        repr(value)[1:-1],
    }


def assert_detached(error: ProoflineError, value: str = VALUE) -> None:
    # Neither a chained exception nor an HTTP-layer frame may keep the request body.
    assert error.__cause__ is None and error.__context__ is None
    frames = [frame for frame, _ in traceback.walk_tb(error.__traceback__)]
    files = {frame.f_code.co_filename for frame in frames}
    assert not [name for name in files if "httpx" in name or "httpcore" in name]
    assert not [name for name in files if name.endswith(("_transport.py", "_sync_http.py"))]
    diagnostic = repr(error) + str(error) + "".join(traceback.format_exception(error))
    diagnostic += repr(vars(error))
    # What a locals-capturing reporter reads from SDK frames. A SecretValue is
    # the caller's own object (its repr shows the value), never one the SDK makes.
    for frame in frames:
        if frame.f_code.co_filename.startswith(PACKAGE):
            diagnostic += "".join(
                repr(local)
                for local in frame.f_locals.values()
                if not isinstance(local, SecretValue)
            )
    for form in forms(value):
        assert form not in diagnostic
    assert TOKEN not in diagnostic
    assert _transport.REDACTIONS.get() == ()


@MODES
@pytest.mark.parametrize("method", list(METHODS))
@pytest.mark.parametrize("masked", [False, True])
async def test_secret_write_sends_one_put_and_returns_the_stored_name(
    mode: str, method: str, masked: bool
) -> None:
    def respond(request: Request, index: int) -> Reply:
        assert request.method == "PUT"
        assert request.path == METHODS[method]
        assert request.headers["Authorization"] == f"Bearer {TOKEN}"
        assert request.headers["Content-Type"] == "application/json"
        assert json.loads(request.body) == {"value": VALUE}
        return Reply(body={"name": NAME})

    value: str | SecretStr = SecretStr(VALUE) if masked else VALUE
    with Server(respond) as server:
        async with session(mode, server.url) as client:
            stored = await write(client, method, value)
            assert isinstance(stored, StoredSecret)
            assert stored.name == NAME
            assert TOKEN not in repr(client)
        assert len(server.requests) == 1
    assert _transport.REDACTIONS.get() == ()


@MODES
async def test_secret_write_accepts_the_documented_bounds(mode: str) -> None:
    longest_name = "K" * 64
    largest = "é" * 16_384  # 32,768 bytes in UTF-8
    with Server(lambda request, index: Reply(body={"name": longest_name})) as server:
        async with session(mode, server.url) as client:
            stored = await write(client, "store_organization_secret", largest, longest_name)
            assert stored.name == longest_name
        assert json.loads(server.requests[0].body) == {"value": largest}
        assert server.requests[0].path.endswith(f"/secrets/{longest_name}")


@MODES
@pytest.mark.parametrize(
    ("status", "extensions"),
    [
        (400, {}),
        (409, {"type": "urn:proofline:api:v2:key_locked"}),
        (422, {"type": "urn:proofline:api:v2:invalid_configuration"}),
        (429, {"retry": "0"}),
        (503, {"retry": "0"}),
    ],
)
async def test_problem_text_never_returns_the_value_in_any_encoding(
    mode: str, status: int, extensions: dict[str, str]
) -> None:
    ascii_escaped = json.dumps(VALUE)[1:-1]
    unicode_escaped = json.dumps(VALUE, ensure_ascii=False)[1:-1]
    python_repr = repr(VALUE)[1:-1]
    kind = extensions.get("type", "urn:proofline:api:v2:invalid_secret")

    def respond(request: Request, index: int) -> Reply:
        # The peer echoes what it received, so the value exists only on the wire.
        sent = json.loads(request.body)["value"]
        body: dict[str, Any] = {
            "type": kind,
            "title": json.dumps(sent)[1:-1],
            "detail": f"{PRIVATE} {sent} {TOKEN} {repr(sent)[1:-1]}",
        }
        if kind.endswith("key_locked"):
            body.update(key=sent, owner={"layer": "organization", "resource_id": sent})
        if kind.endswith("invalid_configuration"):
            reason = json.dumps(sent, ensure_ascii=False)[1:-1]
            body["errors"] = [{"key": "secrets.deploy", "reason": f"rejected {reason}"}]
        headers = {"Retry-After": extensions["retry"]} if "retry" in extensions else {}
        return Reply(status, body, headers)

    assert len({VALUE, ascii_escaped, unicode_escaped, python_repr}) == 4
    with Server(respond) as server:
        async with session(mode, server.url) as client:
            for method in METHODS:
                with pytest.raises(ProoflineError) as raised:
                    await write(client, method, SecretStr(VALUE))
                error = raised.value
                assert (error.status, error.type) == (status, kind)
                assert error.title == "[redacted]"
                assert error.detail == f"{PRIVATE} [redacted] [redacted] [redacted]"
                problem = error.configuration_problem
                if kind.endswith("key_locked"):
                    assert problem is not None
                    assert problem.model_dump() == {
                        "type": kind,
                        "key": "[redacted]",
                        "owner": {"layer": "organization", "resource_id": "[redacted]"},
                    }
                elif kind.endswith("invalid_configuration"):
                    assert problem is not None
                    assert problem.model_dump()["errors"] == [
                        {"key": "secrets.deploy", "reason": "rejected [redacted]"}
                    ]
                else:
                    assert problem is None
                assert_detached(error)
        # A write is sent once: a rate limit or outage with Retry-After is not retried.
        assert len(server.requests) == len(METHODS)


@MODES
async def test_redaction_is_scoped_to_the_write(mode: str) -> None:
    # A later call on the same client is not redacted for an earlier write's value.
    replies = [
        Reply(400, {"type": "urn:proofline:api:v2:invalid_secret", "detail": PRIVATE}),
        Reply(404, {"type": "urn:proofline:api:v2:not_found", "detail": PRIVATE}),
    ]
    with Server(lambda request, index: replies[index]) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as written:
                await write(client, "store_organization_secret", PRIVATE)
            assert written.value.detail == "[redacted]"
            with pytest.raises(ProoflineError) as read:
                await call(client, "get_config", ORG)
            assert read.value.detail == PRIVATE


def echoing_barrier() -> Any:
    # Both writes must be in flight at once before either problem is answered.
    barrier = threading.Barrier(2, timeout=10)

    def respond(request: Request, index: int) -> Reply:
        barrier.wait()
        sent = json.loads(request.body)["value"]
        return Reply(400, {"type": "urn:proofline:api:v2:invalid_secret", "detail": sent})

    return respond


VALUES = ("synthetic-first-secret-canary", "synthetic-second-secret-canary")


@pytest.mark.parametrize("backend", ["asyncio", "trio"])
def test_concurrent_async_writes_each_redact_their_own_value(backend: str) -> None:
    respond = echoing_barrier()
    # Errors are keyed by index: the calling frames hold only masked values.
    errors: dict[int, ProoflineError] = {}

    async def run(url: str) -> None:
        async with AsyncProoflineClient(SecretStr(TOKEN), base_url=url) as client:

            async def one(index: int, secret: SecretStr) -> None:
                try:
                    await client.store_organization_secret(ORG, NAME, secret)
                except ProoflineError as error:
                    errors[index] = error

            async with anyio.create_task_group() as group:
                for index, value in enumerate(VALUES):
                    group.start_soon(one, index, SecretStr(value))

    with Server(respond) as server:
        anyio.run(run, server.url, backend=backend)
        assert len(server.requests) == 2
    assert set(errors) == {0, 1}
    for index, error in errors.items():
        assert error.detail == "[redacted]"
        assert_detached(error, VALUES[index])
        assert_detached(error, VALUES[1 - index])


def test_concurrent_sync_writes_on_one_client_each_redact_their_own_value() -> None:
    respond = echoing_barrier()
    errors: dict[int, ProoflineError] = {}
    with Server(respond) as server:
        with ProoflineClient(SecretStr(TOKEN), base_url=server.url) as client:

            def one(index: int, secret: SecretStr) -> None:
                try:
                    client.store_organization_secret(ORG, NAME, secret)
                except ProoflineError as error:
                    errors[index] = error

            threads = [
                threading.Thread(target=one, args=(index, SecretStr(value)))
                for index, value in enumerate(VALUES)
            ]
            for thread in threads:
                thread.start()
            for thread in threads:
                thread.join(timeout=15)
        assert len(server.requests) == 2
    assert set(errors) == {0, 1}
    for index, error in errors.items():
        assert error.detail == "[redacted]"
        assert_detached(error, VALUES[index])
        assert_detached(error, VALUES[1 - index])


@MODES
@pytest.mark.parametrize(
    ("organization_id", "name", "value"),
    [
        (str(ORG), NAME, VALUE),
        (ORG, "", VALUE),
        (ORG, "1KEY", VALUE),
        (ORG, "_KEY", VALUE),
        (ORG, "K" * 65, VALUE),
        (ORG, "KEY NAME", VALUE),
        (ORG, "KEY/NAME", VALUE),
        (ORG, "KEY.NAME", VALUE),
        (ORG, "..", VALUE),
        (ORG, "KEY\n", VALUE),
        (ORG, "KÉY", VALUE),
        (ORG, None, VALUE),
        (ORG, NAME, ""),
        (ORG, NAME, SecretStr("")),
        (ORG, NAME, "é" * 16_384 + "x"),
        (ORG, NAME, VALUE + "\ud800"),
        (ORG, NAME, 42),
    ],
)
async def test_invalid_writes_are_refused_before_any_request(
    mode: str, organization_id: Any, name: Any, value: Any
) -> None:
    with Server(lambda request, index: Reply(body={"name": NAME})) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ValueError) as raised:
                await call(client, "store_organization_secret", organization_id, name, value)
            error = raised.value
            # An encoding error holds the value, so it is never chained.
            assert error.__cause__ is None and error.__context__ is None
            assert VALUE not in str(error) + repr(error)
        assert not server.requests
    assert _transport.REDACTIONS.get() == ()


LEGACY = ("set_organization_secret", "put_organization_secret")


@MODES
@pytest.mark.parametrize("method", LEGACY)
@pytest.mark.parametrize(
    ("name", "value"),
    [
        ("1KEY", VALUE),
        ("K" * 65, VALUE),
        ("KEY NAME", VALUE),
        ("KEY.NAME", VALUE),
        (NAME, ""),
        (NAME, "\u00e9" * 16_384 + "x"),
    ],
)
async def test_legacy_methods_leave_the_checks_to_the_server(
    mode: str, method: str, name: str, value: str
) -> None:
    # As at HEAD: no local ValueError; the server judges and answers a problem.
    def respond(request: Request, index: int) -> Reply:
        sent = json.loads(request.body)["value"]
        return Reply(422, {"type": "urn:proofline:api:v2:invalid_secret", "detail": f"x{sent}"})

    with Server(respond) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as raised:
                await call(client, method, ORG, name, body=SecretValue(value))
            error = raised.value
            assert error.status == 422
            assert error.detail == ("x" if not value else "x[redacted]")
            assert error.__cause__ is None and error.__context__ is None
        assert len(server.requests) == 1
        assert json.loads(server.requests[0].body) == {"value": value}
    assert _transport.REDACTIONS.get() == ()


class DuckBody:
    def __init__(self, value: object) -> None:
        self.value = value

    def to_dict(self) -> dict[str, Any]:
        return {"value": self.value}


@MODES
@pytest.mark.parametrize("method", LEGACY)
async def test_legacy_methods_keep_head_inputs_and_results(mode: str, method: str) -> None:
    replies = [
        Reply(body={"name": "OTHER_KEY"}),
        Reply(400, {"type": "urn:proofline:api:v2:invalid_secret", "detail": f"x{VALUE}"}),
        Reply(400, {"type": "urn:proofline:api:v2:invalid_secret", "detail": "x42"}),
    ]
    with Server(lambda request, index: replies[index]) as server:
        async with session(mode, server.url) as client:
            # A str organization ID still works, and any 200 is the result.
            stored = await call(client, method, str(ORG), NAME, body=SecretValue(VALUE))
            assert isinstance(stored, StoredSecret)
            assert stored.name == "OTHER_KEY"
            # A duck-typed body is sent through to_dict() and its str value redacted.
            with pytest.raises(ProoflineError) as duck:
                await call(client, method, ORG, NAME, body=DuckBody(VALUE))
            assert duck.value.detail == "x[redacted]"
            assert_detached(duck.value)
            # A value that is not text is sent as before and simply not redacted.
            with pytest.raises(ProoflineError) as number:
                await call(client, method, ORG, NAME, body=DuckBody(42))
            assert number.value.detail == "x42"
            # Bodies the generated method could not send fail as they did at HEAD.
            for body in (object(), SecretValue(VALUE + "\ud800")):
                with pytest.raises(ProoflineError) as unsent:
                    await call(client, method, ORG, NAME, body=body)
                assert unsent.value.type == "urn:proofline:sdk:invalid-response"
                assert_detached(unsent.value)
        assert len(server.requests) == len(replies)
        assert server.requests[0].path.endswith(f"{ORG}/secrets/{NAME}")
        assert json.loads(server.requests[2].body) == {"value": 42}
    assert _transport.REDACTIONS.get() == ()


@MODES
@pytest.mark.parametrize("method", LEGACY)
async def test_legacy_secret_methods_keep_their_call_shape(mode: str, method: str) -> None:
    with Server(lambda request, index: Reply(body={"name": NAME})) as server:
        async with session(mode, server.url) as client:
            bound = getattr(client, method)
            stored = bound(org_id=ORG, name=NAME, body=SecretValue("v"))
            stored = await stored if inspect.isawaitable(stored) else stored
            assert stored.name == NAME
            with pytest.raises(TypeError):
                bound(ORG, NAME, SecretValue("v"))
        assert len(server.requests) == 1
    for cls in (ProoflineClient, AsyncProoflineClient):
        signature = inspect.signature(getattr(cls, method))
        assert [(p.name, p.kind.name) for p in signature.parameters.values()] == [
            ("self", "POSITIONAL_OR_KEYWORD"),
            ("org_id", "POSITIONAL_OR_KEYWORD"),
            ("name", "POSITIONAL_OR_KEYWORD"),
            ("body", "KEYWORD_ONLY"),
        ]
        assert signature.return_annotation in (StoredSecret, "StoredSecret")


@MODES
@pytest.mark.parametrize("body", [f"<html>{VALUE}</html>".encode(), [VALUE]])
async def test_a_problem_body_that_is_not_a_document_is_never_echoed(
    mode: str, body: Any, caplog: pytest.LogCaptureFixture
) -> None:
    caplog.set_level(logging.DEBUG)
    with Server(lambda request, index: Reply(500, body)) as server:
        async with session(mode, server.url) as client:
            for method in METHODS:
                with pytest.raises(ProoflineError) as raised:
                    await write(client, method, SecretStr(VALUE))
                assert raised.value.status == 500
                assert all(form not in raised.value.detail for form in forms(VALUE))
                assert_detached(raised.value)
    assert all(form not in caplog.text for form in forms(VALUE))


@MODES
@pytest.mark.parametrize(
    "reply",
    [
        Reply(body={"name": "OTHER_KEY"}),
        Reply(body={"value": VALUE}),
        Reply(body=f"not json {VALUE}".encode()),
        Reply(body=[VALUE]),
        Reply(201, {"name": NAME}),
    ],
)
async def test_unconfirmed_writes_raise_a_static_invalid_response(mode: str, reply: Reply) -> None:
    with Server(lambda request, index: reply) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as raised:
                await write(client, "store_organization_secret", SecretStr(VALUE))
            error = raised.value
            assert error.type == "urn:proofline:sdk:invalid-response"
            assert error.detail == "Proofline returned an invalid API response."
            assert_detached(error)
        assert len(server.requests) == 1


@MODES
async def test_a_write_that_times_out_is_not_repeated(mode: str) -> None:
    with Server(lambda request, index: Reply(body={"name": NAME}, header_pause=1.0)) as server:
        async with session(mode, server.url, timeout=0.2) as client:
            with pytest.raises(ProoflineError) as raised:
                await write(client, "store_organization_secret", SecretStr(VALUE))
            error = raised.value
            assert error.type == "urn:proofline:sdk:timeout"
            assert_detached(error)
        assert len(server.requests) == 1


@MODES
async def test_an_unreachable_server_keeps_no_request_in_the_error(mode: str) -> None:
    with socket.socket() as probe:
        probe.bind(("127.0.0.1", 0))
        url = f"http://127.0.0.1:{probe.getsockname()[1]}"
    async with session(mode, url, timeout=5) as client:
        with pytest.raises(ProoflineError) as raised:
            await write(client, "store_organization_secret", SecretStr(VALUE))
        error = raised.value
        assert error.type in (
            "urn:proofline:sdk:transport-unavailable",
            "urn:proofline:sdk:timeout",
        )
        assert_detached(error)


def test_store_organization_secret_keeps_sync_and_async_signatures() -> None:
    for method in METHODS:
        sync = inspect.signature(getattr(ProoflineClient, method))
        asynchronous = inspect.signature(getattr(AsyncProoflineClient, method))
        assert sync == asynchronous
        assert inspect.iscoroutinefunction(getattr(AsyncProoflineClient, method))
