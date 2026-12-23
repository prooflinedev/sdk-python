"""Typed knowledge calls over Proofline's stateless MCP endpoint. No tool-call retries."""

from __future__ import annotations

import json
import re
from typing import Any, NotRequired, TypedDict, cast

import httpx2

from ._transport import ProoflineError

PROTOCOL = "2025-11-25"
_CANONICAL_UUID = re.compile(r"[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}", re.IGNORECASE)


class TextContent(TypedDict):
    type: str
    text: str


class KnowledgeResult(TypedDict):
    content: list[TextContent]
    structuredContent: NotRequired[dict[str, Any]]
    isError: NotRequired[bool]


def _refused(
    detail: str = "Invalid or refused MCP response.", *, code: str | None = None
) -> ProoflineError:
    return ProoflineError(0, "urn:proofline:sdk:mcp", detail, code=code)


def _body(method: str, params: dict[str, Any] | None, identity: int | None) -> bytes:
    value: dict[str, Any] = {"jsonrpc": "2.0", "method": method}
    if identity is not None:
        value["id"] = identity
    if params is not None:
        value["params"] = params

    try:
        data = json.dumps(
            value,
            ensure_ascii=False,
            separators=(",", ":"),
        ).encode("utf-8")
    except UnicodeEncodeError:
        raise ValueError("MCP request must contain valid Unicode.") from None
    if len(data) > 8192:
        raise ValueError("MCP request exceeds 8192 bytes.")
    return data


def _call_body(name: str, args: dict[str, Any], organization_id: str | None) -> bytes:
    if organization_id is not None:
        if not isinstance(organization_id, str) or not _CANONICAL_UUID.fullmatch(organization_id):
            raise ValueError("organization_id must be a UUID string.")
        args = {**args, "organization_id": organization_id}
    return _body("tools/call", {"name": name, "arguments": args}, 2)


def _decode(response: httpx2.Response, identity: int | None) -> dict[str, Any]:
    if (
        response.status_code != (202 if identity is None else 200)
        or "mcp-session-id" in response.headers
    ):
        raise _refused()
    if identity is None:
        if response.content:
            raise _refused()
        return {}
    if response.headers.get("content-type", "").split(";")[0].strip().lower() != "application/json":
        raise _refused()
    try:
        value = response.json()
    except ValueError:
        raise _refused() from None
    if (
        not isinstance(value, dict)
        or value.get("jsonrpc") != "2.0"
        or value.get("id") != identity
        or "error" in value
        or not isinstance(value.get("result"), dict)
    ):
        raise _refused()
    return cast(dict[str, Any], value["result"])


def _result(value: dict[str, Any]) -> KnowledgeResult:
    content = value.get("content")
    if not isinstance(content, list) or any(
        not isinstance(item, dict)
        or item.get("type") != "text"
        or not isinstance(item.get("text"), str)
        for item in content
    ):
        raise _refused()
    if "isError" in value and not isinstance(value["isError"], bool):
        raise _refused()
    if "structuredContent" in value and not isinstance(value["structuredContent"], dict):
        raise _refused()
    return cast(KnowledgeResult, value)


def _repository(repository: str, commit: str | None) -> dict[str, Any]:
    args = {"repository": repository}
    if commit is not None:
        args["commit"] = commit
    return args


class McpTools:
    """Knowledge operations preserve MCP result wrappers and isError refusals."""

    def __init__(self, http: httpx2.Client) -> None:
        self._http = http

    def _call(
        self, name: str, args: dict[str, Any], *, organization_id: str | None = None
    ) -> KnowledgeResult:
        call = _call_body(name, args, organization_id)
        frames = [
            (
                _body(
                    "initialize",
                    {
                        "protocolVersion": PROTOCOL,
                        "capabilities": {},
                        "clientInfo": {"name": "proofline-python", "version": "1"},
                    },
                    1,
                ),
                1,
            ),
            (_body("notifications/initialized", None, None), None),
            (call, 2),
        ]
        result: dict[str, Any] = {}
        for data, identity in frames:
            headers = {
                "Content-Type": "application/json",
                "Accept": "application/json, text/event-stream",
                "Origin": str(self._http.base_url).rstrip("/"),
            }
            if identity != 1:
                headers["MCP-Protocol-Version"] = PROTOCOL
            try:
                response = self._http.post("/mcp", content=data, headers=headers)
            except httpx2.HTTPError:
                raise ProoflineError(
                    0, "urn:proofline:sdk:transport", "MCP transport failed."
                ) from None
            result = _decode(response, identity)
            if identity == 1 and result.get("protocolVersion") != PROTOCOL:
                raise _refused()
        return _result(result)


class AsyncMcpTools:
    """Knowledge operations preserve MCP result wrappers and isError refusals."""

    def __init__(self, http: httpx2.AsyncClient) -> None:
        self._http = http

    async def _call(
        self, name: str, args: dict[str, Any], *, organization_id: str | None = None
    ) -> KnowledgeResult:
        call = _call_body(name, args, organization_id)
        frames = [
            (
                _body(
                    "initialize",
                    {
                        "protocolVersion": PROTOCOL,
                        "capabilities": {},
                        "clientInfo": {"name": "proofline-python", "version": "1"},
                    },
                    1,
                ),
                1,
            ),
            (_body("notifications/initialized", None, None), None),
            (call, 2),
        ]
        result: dict[str, Any] = {}
        for data, identity in frames:
            headers = {
                "Content-Type": "application/json",
                "Accept": "application/json, text/event-stream",
                "Origin": str(self._http.base_url).rstrip("/"),
            }
            if identity != 1:
                headers["MCP-Protocol-Version"] = PROTOCOL
            try:
                response = await self._http.post("/mcp", content=data, headers=headers)
            except httpx2.HTTPError:
                raise ProoflineError(
                    0, "urn:proofline:sdk:transport", "MCP transport failed."
                ) from None
            result = _decode(response, identity)
            if identity == 1 and result.get("protocolVersion") != PROTOCOL:
                raise _refused()
        return _result(result)


class McpClient(McpTools):
    """Discover the organizations currently authorized for this MCP credential."""

    def list_organizations(self) -> KnowledgeResult:
        return self._call("list_organizations", {})


class AsyncMcpClient(AsyncMcpTools):
    """Discover the organizations currently authorized for this MCP credential."""

    async def list_organizations(self) -> KnowledgeResult:
        return await self._call("list_organizations", {})
