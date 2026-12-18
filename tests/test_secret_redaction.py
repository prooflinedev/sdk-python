"""A secret value the SDK sent never comes back in a raised error."""

from __future__ import annotations

import inspect
import json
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
from proofline._generated.api.operations import AsyncOperations, Operations

from .fixtures import ORG, PRIVATE, TOKEN
from .http_server import Reply, Request, Server

Client = ProoflineClient | AsyncProoflineClient
PACKAGE = str(Path(_transport.__file__).resolve().parent) + os.sep
MODES = pytest.mark.parametrize("mode", ["sync", "async"])
NAME = "DEPLOY_KEY_2"
METHODS = ("set_organization_secret", "put_organization_secret")
# Quotes, a backslash, a newline and a non-ASCII letter all change under JSON escaping.
VALUE = 'synthetic-secret-"canary"\\é\n'
INVALID = "urn:proofline:api:v2:invalid_secret"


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


async def write(client: Client, method: str, value: str, name: str = NAME) -> Any:
    return await call(client, method, ORG, name, body=SecretValue(value))


def forms(value: str) -> set[str]:
    return {
        value,
        json.dumps(value)[1:-1],
        json.dumps(value, ensure_ascii=False)[1:-1],
        repr(value)[1:-1],
    }


def chain(error: BaseException) -> list[BaseException]:
    found: list[BaseException] = []
    pending: list[BaseException | None] = [error]
    while pending:
        current = pending.pop()
        if current is None or current in found:
            continue
        found.append(current)
        pending += [current.__cause__, current.__context__]
    return found


def assert_clean(error: ProoflineError, value: str = VALUE) -> None:
    """Neither the text, a chained exception nor a frame may keep the value."""
    assert error.__cause__ is None
    for linked in chain(error):
        assert linked.__traceback__ is None or linked is error
    frames = [frame for frame, _ in traceback.walk_tb(error.__traceback__)]
    files = {frame.f_code.co_filename for frame in frames}
    assert not [name for name in files if "httpx" in name or "httpcore" in name]
    diagnostic = "".join(traceback.format_exception(error)) + repr(error) + repr(vars(error))
    for linked in chain(error):
        diagnostic += repr(linked) + str(linked) + repr(linked.args) + repr(vars(linked))
    # What a reporter that captures locals reads from SDK frames. A SecretValue is
    # the caller's own object, so it is not the SDK's to hide.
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


def test_the_generated_secret_methods_are_not_replaced() -> None:
    for method in METHODS:
        assert getattr(ProoflineClient, method) is getattr(Operations, method)
        assert getattr(AsyncProoflineClient, method) is getattr(AsyncOperations, method)
        parameters = inspect.signature(getattr(ProoflineClient, method)).parameters.values()
        assert [(p.name, p.kind.name) for p in parameters] == [
            ("self", "POSITIONAL_OR_KEYWORD"),
            ("org_id", "POSITIONAL_OR_KEYWORD"),
            ("name", "POSITIONAL_OR_KEYWORD"),
            ("body", "KEYWORD_ONLY"),
        ]


@MODES
@pytest.mark.parametrize("method", METHODS)
async def test_a_stored_secret_is_returned_unchanged(mode: str, method: str) -> None:
    def respond(request: Request, index: int) -> Reply:
        assert request.method == "PUT"
        assert json.loads(request.body) == {"value": VALUE}
        return Reply(body={"name": NAME})

    with Server(respond) as server:
        async with session(mode, server.url) as client:
            stored = await write(client, method, VALUE)
            assert isinstance(stored, StoredSecret)
            assert stored.name == NAME
        assert len(server.requests) == 1


@MODES
@pytest.mark.parametrize("method", METHODS)
@pytest.mark.parametrize(
    ("status", "kind", "retry"),
    [
        (400, INVALID, None),
        (409, "urn:proofline:api:v2:key_locked", None),
        (422, "urn:proofline:api:v2:invalid_configuration", None),
        (429, INVALID, "0"),
        (503, INVALID, "0"),
    ],
)
async def test_problem_text_never_returns_the_value_in_any_encoding(
    mode: str, method: str, status: int, kind: str, retry: str | None
) -> None:
    def respond(request: Request, index: int) -> Reply:
        # The peer echoes what it received, so the value exists only on the wire.
        sent = json.loads(request.body)["value"]
        unescaped = json.dumps(sent, ensure_ascii=False)[1:-1]
        body: dict[str, Any] = {
            "type": kind,
            "title": json.dumps(sent)[1:-1],
            "detail": f"{PRIVATE} {sent} {TOKEN} {repr(sent)[1:-1]} {unescaped}",
        }
        if kind.endswith("key_locked"):
            body.update(key=sent, owner={"layer": "organization", "resource_id": sent})
        if kind.endswith("invalid_configuration"):
            body["errors"] = [{"key": "secrets.deploy", "reason": f"rejected {sent}"}]
        return Reply(status, body, {"Retry-After": retry} if retry else {})

    assert len(forms(VALUE)) == 4
    with Server(respond) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as raised:
                await write(client, method, VALUE)
            error = raised.value
            assert (error.status, error.type) == (status, kind)
            assert error.title == "[redacted]"
            assert error.detail == f"{PRIVATE} [redacted] [redacted] [redacted] [redacted]"
            if kind.endswith("key_locked"):
                assert error.configuration_problem is not None
                assert error.configuration_problem.model_dump() == {
                    "type": kind,
                    "key": "[redacted]",
                    "owner": {"layer": "organization", "resource_id": "[redacted]"},
                }
            elif kind.endswith("invalid_configuration"):
                assert error.configuration_problem is not None
                assert error.configuration_problem.model_dump()["errors"] == [
                    {"key": "secrets.deploy", "reason": "rejected [redacted]"}
                ]
            assert_clean(error)
        # A write is sent once: a rate limit or outage with Retry-After is not retried.
        assert len(server.requests) == 1


@MODES
@pytest.mark.parametrize("method", METHODS)
async def test_an_empty_name_still_redacts_the_value(mode: str, method: str) -> None:
    # An empty name sends a path ending in "/secrets/".
    def respond(request: Request, index: int) -> Reply:
        sent = json.loads(request.body)["value"]
        return Reply(400, {"type": INVALID, "detail": f"rejected {sent}"})

    with Server(respond) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as raised:
                await write(client, method, VALUE, name="")
            assert raised.value.detail == "rejected [redacted]"
            assert_clean(raised.value)
        assert server.requests[0].path.endswith("/secrets/")


@MODES
@pytest.mark.parametrize(
    ("value", "text", "expected"),
    [
        # Eight characters or more are replaced wherever they appear.
        ("12345678", "id 12345678 and 123456789", "id [redacted] and [redacted]9"),
        # A shorter value is replaced only when it is the whole text or sits between quotes.
        ("abc", "abc", "[redacted]"),
        ("abc", "'abc' and \"abc\" and `abc`", "'[redacted]' and \"[redacted]\" and `[redacted]`"),
        ("abc", "the abcdef abc of cabbage", "the abcdef abc of cabbage"),
        ("a", "a value that a user sent", "a value that a user sent"),
        ("a", "a", "[redacted]"),
        ("1234567", "see 1234567 now", "see 1234567 now"),
    ],
)
async def test_short_values_are_redacted_only_where_they_cannot_garble_other_text(
    mode: str, value: str, text: str, expected: str
) -> None:
    with Server(lambda request, index: Reply(400, {"type": INVALID, "detail": text})) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as raised:
                await write(client, "put_organization_secret", value)
            assert raised.value.detail == expected


@MODES
async def test_redaction_belongs_to_one_call(mode: str) -> None:
    # Later calls on the same client are not redacted for an earlier write's value.
    replies = [
        Reply(400, {"type": INVALID, "detail": PRIVATE}),
        Reply(404, {"type": "urn:proofline:api:v2:not_found", "detail": PRIVATE}),
        Reply(400, {"type": INVALID, "detail": PRIVATE}),
    ]
    with Server(lambda request, index: replies[index]) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as written:
                await write(client, "put_organization_secret", PRIVATE)
            assert written.value.detail == "[redacted]"
            with pytest.raises(ProoflineError) as read:
                await call(client, "get_config", ORG)
            assert read.value.detail == PRIVATE
            with pytest.raises(ProoflineError) as again:
                await write(client, "set_organization_secret", "another-synthetic-value")
            assert again.value.detail == PRIVATE


def echoing_barrier() -> Any:
    # Both writes must be in flight at once before either problem is answered.
    barrier = threading.Barrier(2, timeout=10)

    def respond(request: Request, index: int) -> Reply:
        barrier.wait()
        sent = json.loads(request.body)["value"]
        return Reply(400, {"type": INVALID, "detail": sent})

    return respond


VALUES = ("synthetic-first-secret-canary", "synthetic-second-secret-canary")


@pytest.mark.parametrize("backend", ["asyncio", "trio"])
def test_concurrent_async_writes_each_redact_their_own_value(backend: str) -> None:
    respond = echoing_barrier()
    errors: dict[int, ProoflineError] = {}

    async def run(url: str) -> None:
        async with AsyncProoflineClient(SecretStr(TOKEN), base_url=url) as client:

            async def one(index: int, value: str) -> None:
                try:
                    await client.put_organization_secret(ORG, NAME, body=SecretValue(value))
                except ProoflineError as error:
                    errors[index] = error

            async with anyio.create_task_group() as group:
                for index, value in enumerate(VALUES):
                    group.start_soon(one, index, value)

    with Server(respond) as server:
        anyio.run(run, server.url, backend=backend)
        assert len(server.requests) == 2
    assert set(errors) == {0, 1}
    for index, error in errors.items():
        assert error.detail == "[redacted]"
        assert_clean(error, VALUES[index])


def test_concurrent_sync_writes_on_one_client_each_redact_their_own_value() -> None:
    respond = echoing_barrier()
    errors: dict[int, ProoflineError] = {}
    with Server(respond) as server:
        with ProoflineClient(SecretStr(TOKEN), base_url=server.url) as client:

            def one(index: int, value: str) -> None:
                try:
                    client.set_organization_secret(ORG, NAME, body=SecretValue(value))
                except ProoflineError as error:
                    errors[index] = error

            threads = [
                threading.Thread(target=one, args=(index, value))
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
        assert_clean(error, VALUES[index])
        assert_clean(error, VALUES[1 - index])


@MODES
@pytest.mark.parametrize("method", METHODS)
async def test_a_value_that_is_not_text_is_sent_as_before_and_not_redacted(
    mode: str, method: str
) -> None:
    class Number:
        def to_dict(self) -> dict[str, Any]:
            return {"value": 42}

    with Server(lambda request, index: Reply(400, {"type": INVALID, "detail": "x42"})) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as raised:
                await call(client, method, ORG, NAME, body=Number())
            assert raised.value.detail == "x42"
        assert json.loads(server.requests[0].body) == {"value": 42}


@MODES
@pytest.mark.parametrize("body", [f"<html>{VALUE}</html>".encode(), [VALUE]])
async def test_a_problem_body_that_is_not_a_document_is_never_echoed(mode: str, body: Any) -> None:
    with Server(lambda request, index: Reply(500, body)) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as raised:
                await write(client, "put_organization_secret", VALUE)
            assert raised.value.status == 500
            assert_clean(raised.value)


@MODES
@pytest.mark.parametrize(
    "reply",
    [
        Reply(body={"value": VALUE}),
        Reply(body=f"not json {VALUE}".encode()),
        Reply(body=[VALUE]),
        Reply(201, {"name": NAME}),
    ],
)
async def test_an_unconfirmed_write_raises_a_static_error_with_no_chain(
    mode: str, reply: Reply
) -> None:
    with Server(lambda request, index: reply) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as raised:
                await write(client, "put_organization_secret", VALUE)
            error = raised.value
            assert error.type == "urn:proofline:sdk:invalid-response"
            assert error.detail == "Proofline returned an invalid API response."
            assert_clean(error)
        assert len(server.requests) == 1


@MODES
async def test_a_write_that_times_out_is_not_repeated(mode: str) -> None:
    with Server(lambda request, index: Reply(body={"name": NAME}, header_pause=1.0)) as server:
        async with session(mode, server.url, timeout=0.2) as client:
            with pytest.raises(ProoflineError) as raised:
                await write(client, "put_organization_secret", VALUE)
            assert raised.value.type == "urn:proofline:sdk:timeout"
            assert_clean(raised.value)
        assert len(server.requests) == 1


@MODES
async def test_an_unreachable_server_keeps_no_request_in_the_error(mode: str) -> None:
    with socket.socket() as probe:
        probe.bind(("127.0.0.1", 0))
        url = f"http://127.0.0.1:{probe.getsockname()[1]}"
    async with session(mode, url, timeout=5) as client:
        with pytest.raises(ProoflineError) as raised:
            await write(client, "put_organization_secret", VALUE)
        assert raised.value.type in (
            "urn:proofline:sdk:transport-unavailable",
            "urn:proofline:sdk:timeout",
        )
        assert_clean(raised.value)
