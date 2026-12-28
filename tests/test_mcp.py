"""Knowledge and fix operations over the stateless MCP endpoint."""

from __future__ import annotations

import asyncio
import inspect
import json
import subprocess
import sys
import threading
from contextlib import nullcontext
from pathlib import Path
from typing import Any

import pytest

from proofline import ProoflineError
from proofline.knowledge import _walkthrough

from .client_session import MODES, session
from .fixtures import ASSESSMENT, FINDING, ORG, REPOSITORY, REVIEW, TOKEN
from .http_server import Reply, Request, Server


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
        assert len(server.requests) == 12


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
    lines.append("from proofline import WalkthroughResult")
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
