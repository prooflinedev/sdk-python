from __future__ import annotations

import asyncio
import inspect
import json
from collections.abc import AsyncIterator, Callable
from contextlib import asynccontextmanager
from typing import Any
from uuid import UUID

import anyio
import pytest
from pydantic import SecretStr

from proofline import (
    AsyncProoflineClient,
    LayerOutcome,
    LayerValidation,
    PlanImplementationOutcome,
    ProoflineClient,
    ProoflineError,
    _sync_http,
    _transport,
)
from proofline import knowledge as knowledge_module

from .fixtures import ORG, PRIVATE, REVIEW, TOKEN
from .http_server import Reply, Request, Server

Client = ProoflineClient | AsyncProoflineClient
MODES = pytest.mark.parametrize("mode", ["sync", "async"])
IMPLEMENTATION = UUID("00000000-0000-4000-8000-000000000010")
OTHER_IMPLEMENTATION = UUID("00000000-0000-4000-8000-000000000011")


@asynccontextmanager
async def session(mode: str, url: str, **kwargs: Any) -> AsyncIterator[Client]:
    if mode == "sync":
        with ProoflineClient(SecretStr(TOKEN), base_url=url, **kwargs) as client:
            yield client
    else:
        async with AsyncProoflineClient(SecretStr(TOKEN), base_url=url, **kwargs) as async_client:
            yield async_client


async def wait_call(
    client: Client,
    implementation_id: str | UUID,
    **kwargs: Any,
) -> PlanImplementationOutcome:
    result = client.knowledge.wait_for_plan_implementation(implementation_id, **kwargs)
    return await result if inspect.isawaitable(result) else result


class Clock:
    def __init__(self, monkeypatch: pytest.MonkeyPatch) -> None:
        self.now = 100.0
        self.delays: list[float] = []
        monkeypatch.setattr(_transport, "monotonic", lambda: self.now)
        monkeypatch.setattr(_sync_http, "monotonic", lambda: self.now)
        monkeypatch.setattr(knowledge_module, "sleep", self.sleep)
        monkeypatch.setattr(_transport, "sleep", self.sleep)
        monkeypatch.setattr(knowledge_module, "async_sleep", self.async_sleep)
        monkeypatch.setattr(_transport, "async_sleep", self.async_sleep)

    def sleep(self, delay: float) -> None:
        self.delays.append(delay)
        self.now += delay

    async def async_sleep(self, delay: float) -> None:
        self.sleep(delay)
        await asyncio.sleep(0)


def implementation_result(
    status: str = "VALIDATED",
    *,
    implementation_id: str = str(IMPLEMENTATION),
    plan_version: int | None = 2,
    attempt: int | None = 1,
    layers: list[dict[str, Any]] | None = None,
    include_layers: bool = True,
) -> dict[str, Any]:
    data: dict[str, Any] = {
        "id": implementation_id,
        "status": status,
    }
    if plan_version is not None:
        data["plan_version"] = plan_version
    if attempt is not None:
        data["attempt"] = attempt
    if include_layers:
        data["layers"] = (
            layers
            if layers is not None
            else [
                {
                    "layer": 1,
                    "status": "VALIDATED" if status == "VALIDATED" else status,
                    "validations": [
                        {"step": "build", "status": "PASSED"},
                        {"step": "test", "status": "PASSED"},
                    ],
                }
            ]
        )
    return {
        "isError": False,
        "content": [{"type": "text", "text": json.dumps({"ok": True, "data": data})}],
        "structuredContent": {"ok": True, "data": data},
    }


def mcp_responder(
    handler: Callable[[dict[str, Any], int], Reply],
) -> Callable[[Request, int], Reply]:
    tool_calls = 0

    def respond(request: Request, index: int) -> Reply:
        nonlocal tool_calls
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
        call_index = tool_calls
        tool_calls += 1
        return handler(body["params"], call_index)

    return respond


@MODES
async def test_wait_polls_through_pending_and_running_to_validated(
    mode: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    clock = Clock(monkeypatch)
    seen_params: list[dict[str, Any]] = []
    responses = [
        implementation_result("PENDING", layers=[]),
        implementation_result(
            "RUNNING",
            layers=[{"layer": 1, "status": "VALIDATED", "validations": []}],
        ),
        implementation_result(
            "VALIDATED",
            layers=[
                {
                    "layer": 1,
                    "status": "VALIDATED",
                    "validations": [{"step": "build", "status": "PASSED"}],
                },
                {
                    "layer": "Layer 2: Application",
                    "status": "VALIDATED",
                    "validations": [{"step": "pytest", "status": "PASSED"}],
                },
            ],
        ),
    ]

    def on_tool(params: dict[str, Any], call_index: int) -> Reply:
        seen_params.append(params)
        return Reply(body={"jsonrpc": "2.0", "id": 2, "result": responses[call_index]})

    with Server(mcp_responder(on_tool)) as server:
        async with session(mode, server.url) as client:
            result = await wait_call(
                client,
                str(IMPLEMENTATION).upper(),
                plan_version=2,
                attempt=1,
                organization_id=str(ORG),
            )
    assert result.status == "VALIDATED"
    assert result.implementation_id == IMPLEMENTATION
    assert result.plan_version == 2
    assert result.attempt == 1
    assert result.recorded_status == "VALIDATED"
    assert result.is_error is False
    assert result.error_code is None
    assert result.reason is None
    assert result.result == responses[2]
    assert result.layers == (
        LayerOutcome(
            layer=1,
            status="VALIDATED",
            validations=(LayerValidation(step="build", status="PASSED"),),
        ),
        LayerOutcome(
            layer="Layer 2: Application",
            status="VALIDATED",
            validations=(LayerValidation(step="pytest", status="PASSED"),),
        ),
    )
    assert clock.delays == [5.0, 10.0]
    expected_call = {
        "name": "get_plan_implementation",
        "arguments": {
            "implementation_id": str(IMPLEMENTATION),
            "organization_id": str(ORG),
        },
    }
    assert seen_params == [expected_call, expected_call, expected_call]


@MODES
@pytest.mark.parametrize("terminal", ["VALIDATION_FAILED", "REFUSED", "FAILED", "STOPPED"])
async def test_wait_returns_terminal_non_validated_statuses_without_repolling(
    mode: str, terminal: str
) -> None:
    calls = 0

    def on_tool(params: dict[str, Any], call_index: int) -> Reply:
        nonlocal calls
        calls += 1
        return Reply(
            body={
                "jsonrpc": "2.0",
                "id": 2,
                "result": implementation_result(
                    terminal,
                    layers=[
                        {
                            "layer": 1,
                            "status": terminal,
                            "validations": [{"step": "test", "status": "FAILED"}],
                        }
                    ],
                ),
            }
        )

    with Server(mcp_responder(on_tool)) as server:
        async with session(mode, server.url) as client:
            result = await wait_call(client, IMPLEMENTATION)
    assert calls == 1
    assert result.status == terminal
    assert result.recorded_status == terminal
    assert result.is_error is False
    assert result.reason is None
    assert len(result.layers) == 1
    assert result.layers[0].status == terminal


@MODES
@pytest.mark.parametrize(
    ("kwargs", "expected_reason"),
    [
        ({"include_layers": False}, "Implementation layer metadata is unavailable."),
        ({"layers": []}, "Not every implementation layer is validated."),
        (
            {
                "layers": [
                    {"layer": 1, "status": "VALIDATED", "validations": []},
                    {"layer": 2, "status": "VALIDATION_FAILED", "validations": []},
                ]
            },
            "Not every implementation layer is validated.",
        ),
        (
            {
                "layers": [
                    {"layer": 1, "status": "RUNNING", "validations": []},
                ]
            },
            "Not every implementation layer is validated.",
        ),
    ],
)
async def test_validated_requires_every_layer_to_be_validated(
    mode: str, kwargs: dict[str, Any], expected_reason: str
) -> None:
    def on_tool(params: dict[str, Any], call_index: int) -> Reply:
        return Reply(
            body={"jsonrpc": "2.0", "id": 2, "result": implementation_result("VALIDATED", **kwargs)}
        )

    with Server(mcp_responder(on_tool)) as server:
        async with session(mode, server.url) as client:
            result = await wait_call(client, IMPLEMENTATION)
    assert result.status == "INCOMPLETE"
    assert result.recorded_status == "VALIDATED"
    assert result.reason == expected_reason


@MODES
async def test_unrecognized_status_fails_closed_as_incomplete(mode: str) -> None:
    calls = 0

    def on_tool(params: dict[str, Any], call_index: int) -> Reply:
        nonlocal calls
        calls += 1
        return Reply(
            body={"jsonrpc": "2.0", "id": 2, "result": implementation_result("SUPERSEDED")}
        )

    with Server(mcp_responder(on_tool)) as server:
        async with session(mode, server.url) as client:
            result = await wait_call(client, IMPLEMENTATION)
    assert calls == 1
    assert result.status == "INCOMPLETE"
    assert result.recorded_status == "SUPERSEDED"
    assert result.reason == "The implementation reported an unrecognized status."


@MODES
@pytest.mark.parametrize("recorded_status", ["PENDING", "RUNNING", "VALIDATED", "FAILED"])
async def test_pinned_plan_version_or_attempt_mismatch_ends_wait_immediately(
    mode: str, recorded_status: str
) -> None:
    calls = 0

    def on_tool(params: dict[str, Any], call_index: int) -> Reply:
        nonlocal calls
        calls += 1
        return Reply(
            body={
                "jsonrpc": "2.0",
                "id": 2,
                "result": implementation_result(recorded_status, plan_version=3, attempt=2),
            }
        )

    with Server(mcp_responder(on_tool)) as server:
        async with session(mode, server.url) as client:
            version_mismatch = await wait_call(client, IMPLEMENTATION, plan_version=2)
            attempt_mismatch = await wait_call(client, IMPLEMENTATION, plan_version=3, attempt=1)
    assert calls == 2
    assert version_mismatch.status == "INCOMPLETE"
    assert version_mismatch.plan_version == 3
    assert version_mismatch.reason == "The implementation belongs to another plan version."
    assert attempt_mismatch.status == "INCOMPLETE"
    assert attempt_mismatch.attempt == 2
    assert attempt_mismatch.reason == "The implementation belongs to another attempt."


@MODES
async def test_pinned_plan_version_or_attempt_missing_never_validates(
    mode: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    Clock(monkeypatch)
    responses = [
        implementation_result("RUNNING", plan_version=None, attempt=1),
        implementation_result("VALIDATED", plan_version=None, attempt=1),
    ]

    def on_tool(params: dict[str, Any], call_index: int) -> Reply:
        return Reply(body={"jsonrpc": "2.0", "id": 2, "result": responses[call_index]})

    with Server(mcp_responder(on_tool)) as server:
        async with session(mode, server.url) as client:
            result = await wait_call(client, IMPLEMENTATION, plan_version=2)
    assert result.status == "INCOMPLETE"
    assert result.recorded_status == "VALIDATED"
    assert result.reason == "The implementation names no plan version."

    with Server(
        mcp_responder(
            lambda params, idx: Reply(
                body={
                    "jsonrpc": "2.0",
                    "id": 2,
                    "result": implementation_result("VALIDATED", plan_version=2, attempt=None),
                }
            )
        )
    ) as server:
        async with session(mode, server.url) as client:
            result = await wait_call(client, IMPLEMENTATION, plan_version=2, attempt=1)
    assert result.status == "INCOMPLETE"
    assert result.reason == "The implementation names no attempt number."


@MODES
@pytest.mark.parametrize(
    ("tool_reply", "expected_code"),
    [
        (
            {
                "isError": True,
                "content": [{"type": "text", "text": "NOT_AUTHORIZED"}],
                "structuredContent": {
                    "ok": False,
                    "error": {
                        "code": "NOT_AUTHORIZED",
                        "message": "Missing knowledge:read scope.",
                        "retryable": False,
                    },
                },
            },
            "NOT_AUTHORIZED",
        ),
        (
            {
                "isError": True,
                "content": [{"type": "text", "text": "RESOURCE_NOT_FOUND"}],
            },
            None,
        ),
    ],
)
async def test_tool_refusal_stops_immediately_and_preserves_is_error(
    mode: str, tool_reply: dict[str, Any], expected_code: str | None
) -> None:
    calls = 0

    def on_tool(params: dict[str, Any], call_index: int) -> Reply:
        nonlocal calls
        calls += 1
        return Reply(body={"jsonrpc": "2.0", "id": 2, "result": tool_reply})

    with Server(mcp_responder(on_tool)) as server:
        async with session(mode, server.url) as client:
            result = await wait_call(client, IMPLEMENTATION)
    assert calls == 1
    assert result.status == "REFUSED"
    assert result.is_error is True
    assert result.error_code == expected_code
    assert result.result == tool_reply
    assert result.reason == "The plan implementation read was refused."


@MODES
@pytest.mark.parametrize("status_code", [429, 503])
async def test_http_errors_propagate_without_retry(mode: str, status_code: int) -> None:
    calls = 0

    def on_tool(params: dict[str, Any], call_index: int) -> Reply:
        nonlocal calls
        calls += 1
        return Reply(
            status=status_code,
            body={"detail": "temporarily unavailable"},
            headers={"Retry-After": "0"},
        )

    with Server(mcp_responder(on_tool)) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as caught:
                await wait_call(client, IMPLEMENTATION)
    assert caught.value.status == status_code
    assert calls == 1


@MODES
async def test_polling_backoff_cap_and_timeout_retain_last_result(
    mode: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    clock = Clock(monkeypatch)
    pending = implementation_result("RUNNING", layers=[{"layer": 1, "status": "RUNNING"}])

    with Server(
        mcp_responder(
            lambda params, idx: Reply(body={"jsonrpc": "2.0", "id": 2, "result": pending})
        )
    ) as server:
        async with session(mode, server.url) as client:
            result = await wait_call(client, IMPLEMENTATION, timeout=200)
    assert result.status == "TIMED_OUT"
    assert result.recorded_status == "RUNNING"
    assert result.result == pending
    assert result.layers == (LayerOutcome(layer=1, status="RUNNING"),)
    assert clock.delays == [5.0, 10.0, 20.0, 40.0, 60.0, 60.0, 5.0]


@MODES
async def test_zero_timeout_reads_once(mode: str, monkeypatch: pytest.MonkeyPatch) -> None:
    clock = Clock(monkeypatch)
    calls = 0

    def on_tool(params: dict[str, Any], call_index: int) -> Reply:
        nonlocal calls
        calls += 1
        status = "PENDING" if call_index == 0 else "VALIDATED"
        return Reply(body={"jsonrpc": "2.0", "id": 2, "result": implementation_result(status)})

    with Server(mcp_responder(on_tool)) as server:
        async with session(mode, server.url) as client:
            first = await wait_call(client, IMPLEMENTATION, timeout=0)
            second = await wait_call(client, IMPLEMENTATION, timeout=0)
    assert calls == 2
    assert clock.delays == []
    assert first.status == "TIMED_OUT"
    assert first.recorded_status == "PENDING"
    assert second.status == "VALIDATED"


@MODES
@pytest.mark.parametrize("wrong_id", [False, True])
async def test_wait_evaluates_result_decoded_at_the_deadline(
    mode: str, wrong_id: bool, monkeypatch: pytest.MonkeyPatch
) -> None:
    clock = Clock(monkeypatch)
    payload = implementation_result(
        "RUNNING" if wrong_id else "VALIDATED",
        implementation_id=str(OTHER_IMPLEMENTATION if wrong_id else IMPLEMENTATION),
    )
    sync_get = knowledge_module.KnowledgeClient.get_plan_implementation
    async_get = knowledge_module.AsyncKnowledgeClient.get_plan_implementation

    def finish_sync(
        client: knowledge_module.KnowledgeClient,
        implementation_id: str,
        *,
        organization_id: str | None = None,
    ) -> knowledge_module.KnowledgeResult:
        decoded = sync_get(client, implementation_id, organization_id=organization_id)
        clock.now += 10.0
        return decoded

    async def finish_async(
        client: knowledge_module.AsyncKnowledgeClient,
        implementation_id: str,
        *,
        organization_id: str | None = None,
    ) -> knowledge_module.KnowledgeResult:
        decoded = await async_get(client, implementation_id, organization_id=organization_id)
        clock.now += 10.0
        return decoded

    monkeypatch.setattr(knowledge_module.KnowledgeClient, "get_plan_implementation", finish_sync)
    monkeypatch.setattr(
        knowledge_module.AsyncKnowledgeClient, "get_plan_implementation", finish_async
    )

    def on_tool(params: dict[str, Any], call_index: int) -> Reply:
        return Reply(body={"jsonrpc": "2.0", "id": 2, "result": payload})

    with Server(mcp_responder(on_tool)) as server:
        async with session(mode, server.url) as client:
            if wrong_id:
                with pytest.raises(ProoflineError) as raised:
                    await wait_call(client, IMPLEMENTATION, timeout=10)
                assert raised.value.type == "urn:proofline:sdk:invalid-response"
            else:
                result = await wait_call(client, IMPLEMENTATION, timeout=10)
                assert result.status == "VALIDATED"
    assert clock.delays == []


@MODES
async def test_wait_deadline_expiring_in_flight_returns_timed_out(mode: str) -> None:
    def on_tool(params: dict[str, Any], call_index: int) -> Reply:
        return Reply(
            body={"jsonrpc": "2.0", "id": 2, "result": implementation_result("RUNNING")},
            header_pause=0.25,
        )

    with Server(mcp_responder(on_tool)) as server:
        async with session(mode, server.url, timeout=5) as client:
            result = await wait_call(client, IMPLEMENTATION, timeout=0.08)
    assert result.status == "TIMED_OUT"
    assert result.result is None
    assert result.reason == "No plan implementation result is available."


@MODES
async def test_per_request_timeout_before_wait_deadline_raises_proofline_error(mode: str) -> None:
    def on_tool(params: dict[str, Any], call_index: int) -> Reply:
        return Reply(
            body={"jsonrpc": "2.0", "id": 2, "result": implementation_result("RUNNING")},
            header_pause=0.25,
        )

    with Server(mcp_responder(on_tool)) as server:
        async with session(mode, server.url, timeout=0.06) as client:
            with pytest.raises(ProoflineError) as caught:
                await wait_call(client, IMPLEMENTATION, timeout=10)
    assert caught.value.status == 0
    assert caught.value.type == "urn:proofline:sdk:timeout"


@pytest.mark.parametrize("backend", ["asyncio", "trio"])
def test_async_wait_runs_on_asyncio_and_trio(backend: str, monkeypatch: pytest.MonkeyPatch) -> None:
    delays: list[float] = []
    now = 100.0
    monkeypatch.setattr(_transport, "monotonic", lambda: now)

    async def fake_async_sleep(delay: float) -> None:
        nonlocal now
        delays.append(delay)
        now += delay
        await anyio.lowlevel.checkpoint()

    monkeypatch.setattr(knowledge_module, "async_sleep", fake_async_sleep)
    responses = [
        implementation_result("PENDING", layers=[]),
        implementation_result("VALIDATED"),
    ]

    async def run() -> PlanImplementationOutcome:
        def on_tool(params: dict[str, Any], idx: int) -> Reply:
            return Reply(body={"jsonrpc": "2.0", "id": 2, "result": responses[idx]})

        with Server(mcp_responder(on_tool)) as server:
            async with AsyncProoflineClient(SecretStr(TOKEN), base_url=server.url) as client:
                return await client.knowledge.wait_for_plan_implementation(
                    IMPLEMENTATION, plan_version=2, attempt=1
                )

    result = anyio.run(run, backend=backend)
    assert result.status == "VALIDATED"
    assert delays == [5.0]


@MODES
@pytest.mark.parametrize(
    ("impl_id", "kwargs"),
    [
        ("", {}),
        ("not-a-uuid", {}),
        (f" {IMPLEMENTATION}", {}),
        (IMPLEMENTATION, {"timeout": -1}),
        (IMPLEMENTATION, {"timeout": float("nan")}),
        (IMPLEMENTATION, {"timeout": float("inf")}),
        (IMPLEMENTATION, {"timeout": True}),
        (IMPLEMENTATION, {"timeout": False}),
        (IMPLEMENTATION, {"plan_version": 0}),
        (IMPLEMENTATION, {"plan_version": -1}),
        (IMPLEMENTATION, {"plan_version": True}),
        (IMPLEMENTATION, {"attempt": 0}),
        (IMPLEMENTATION, {"attempt": False}),
    ],
)
async def test_invalid_arguments_fail_before_any_request(
    mode: str, impl_id: Any, kwargs: dict[str, Any]
) -> None:
    with Server(lambda request, index: Reply(body={})) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ValueError):
                await wait_call(client, impl_id, **kwargs)
    assert server.requests == []


@MODES
@pytest.mark.parametrize(
    "bad_result",
    [
        {"content": [{"type": "text", "text": "missing structured"}]},
        {
            "isError": False,
            "content": [{"type": "text", "text": "ok false"}],
            "structuredContent": {"ok": False, "error": {"code": "INTERNAL"}},
        },
        {
            "isError": False,
            "content": [{"type": "text", "text": "wrong id"}],
            "structuredContent": {
                "ok": True,
                "data": {"id": str(OTHER_IMPLEMENTATION), "status": "VALIDATED", "layers": []},
            },
        },
        {
            "isError": False,
            "content": [{"type": "text", "text": "bad id"}],
            "structuredContent": {
                "ok": True,
                "data": {"id": "not-a-uuid", "status": "VALIDATED", "layers": []},
            },
        },
        {
            "isError": False,
            "content": [{"type": "text", "text": "missing status"}],
            "structuredContent": {
                "ok": True,
                "data": {"id": str(IMPLEMENTATION), "status": ""},
            },
        },
        {
            "isError": False,
            "content": [{"type": "text", "text": "bool plan_version"}],
            "structuredContent": {
                "ok": True,
                "data": {"id": str(IMPLEMENTATION), "status": "RUNNING", "plan_version": True},
            },
        },
        {
            "isError": False,
            "content": [{"type": "text", "text": "non-list layers"}],
            "structuredContent": {
                "ok": True,
                "data": {"id": str(IMPLEMENTATION), "status": "VALIDATED", "layers": "bad"},
            },
        },
        {
            "isError": False,
            "content": [{"type": "text", "text": "bool layer id"}],
            "structuredContent": {
                "ok": True,
                "data": {
                    "id": str(IMPLEMENTATION),
                    "status": "VALIDATED",
                    "layers": [{"layer": True, "status": "VALIDATED"}],
                },
            },
        },
        {
            "isError": False,
            "content": [{"type": "text", "text": "bad validations"}],
            "structuredContent": {
                "ok": True,
                "data": {
                    "id": str(IMPLEMENTATION),
                    "status": "VALIDATED",
                    "layers": [
                        {
                            "layer": 1,
                            "status": "VALIDATED",
                            "validations": [{"step": "", "status": "PASSED"}],
                        }
                    ],
                },
            },
        },
    ],
)
async def test_malformed_implementation_payloads_raise_invalid_response(
    mode: str, bad_result: dict[str, Any]
) -> None:
    with Server(
        mcp_responder(
            lambda params, idx: Reply(body={"jsonrpc": "2.0", "id": 2, "result": bad_result})
        )
    ) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as caught:
                await wait_call(client, IMPLEMENTATION)
    assert caught.value.status == 0
    assert caught.value.type == "urn:proofline:sdk:invalid-response"


@MODES
async def test_outcome_repr_omits_untrusted_text_and_tokens(mode: str) -> None:
    payload = implementation_result(
        "VALIDATED",
        layers=[
            {
                "layer": f"untrusted-layer-{PRIVATE}",
                "status": "VALIDATED",
                "validations": [{"step": f"untrusted-step-{TOKEN}", "status": "PASSED"}],
            }
        ],
    )
    with Server(
        mcp_responder(
            lambda params, idx: Reply(body={"jsonrpc": "2.0", "id": 2, "result": payload})
        )
    ) as server:
        async with session(mode, server.url) as client:
            result = await wait_call(client, IMPLEMENTATION)
    rendered = repr(result)
    assert PRIVATE not in rendered
    assert TOKEN not in rendered
    assert repr(result.layers[0]).find(PRIVATE) == -1
    assert repr(result.layers[0].validations[0]).find(TOKEN) == -1
    assert str(REVIEW) not in rendered
