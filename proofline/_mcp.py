"""Typed calls and discovery over Proofline's stateless MCP endpoint. No tool-call retries."""

from __future__ import annotations

import json
from typing import Any, NoReturn, NotRequired, TypedDict, cast

import httpx2

from ._transport import ProoflineError

PROTOCOL = "2025-11-25"


class TextContent(TypedDict):
    type: str
    text: str


class KnowledgeResult(TypedDict):
    content: list[TextContent]
    structuredContent: NotRequired[dict[str, Any]]
    isError: NotRequired[bool]


class McpToolDefinition(TypedDict):
    name: str
    inputSchema: dict[str, Any]
    title: NotRequired[str]
    description: NotRequired[str]
    outputSchema: NotRequired[dict[str, Any]]
    annotations: NotRequired[dict[str, Any]]
    _meta: NotRequired[dict[str, Any]]


class McpToolPage(TypedDict):
    tools: list[McpToolDefinition]
    nextCursor: NotRequired[str]
    _meta: NotRequired[dict[str, Any]]


def _refused() -> ProoflineError:
    return ProoflineError(0, "urn:proofline:sdk:mcp", "Invalid or refused MCP response.")


def _body(method: str, params: dict[str, Any] | None, identity: int | None) -> bytes:
    value: dict[str, Any] = {"jsonrpc": "2.0", "method": method}
    if identity is not None:
        value["id"] = identity
    if params is not None:
        value["params"] = params
    data = json.dumps(value).encode("utf-8")
    if len(data) > 8192:
        raise ValueError("MCP request exceeds 8192 bytes.")
    return data


def _invalid_json_constant(_: str) -> NoReturn:
    raise ValueError("Invalid JSON constant.")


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
        value = response.json(parse_constant=_invalid_json_constant)
    except (ValueError, RecursionError):
        value = None
    if (
        not isinstance(value, dict)
        or value.get("jsonrpc") != "2.0"
        or type(value.get("id")) is not int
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


def _tool_page(value: dict[str, Any]) -> McpToolPage:
    tools = value.get("tools")
    if not isinstance(tools, list):
        raise _refused()
    if "nextCursor" in value and not isinstance(value["nextCursor"], str):
        raise _refused()
    if "_meta" in value and not isinstance(value["_meta"], dict):
        raise _refused()
    for tool in tools:
        if not isinstance(tool, dict) or not isinstance(tool.get("name"), str):
            raise _refused()
        for key in ("title", "description"):
            if key in tool and not isinstance(tool[key], str):
                raise _refused()
        for key in ("annotations", "_meta"):
            if key in tool and not isinstance(tool[key], dict):
                raise _refused()
        for key in ("inputSchema", "outputSchema"):
            if key == "outputSchema" and key not in tool:
                continue
            schema = tool.get(key)
            if not isinstance(schema, dict) or schema.get("type") != "object":
                raise _refused()
    return cast(McpToolPage, value)


def _frames(method: str, params: dict[str, Any] | None) -> list[tuple[bytes, int | None]]:
    return [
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
        (_body(method, params, 2), 2),
    ]


def _headers(origin: str, identity: int | None) -> dict[str, str]:
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json, text/event-stream",
        "Origin": origin.rstrip("/"),
    }
    if identity != 1:
        headers["MCP-Protocol-Version"] = PROTOCOL
    return headers


def _check_initialize(result: dict[str, Any], method: str) -> None:
    if result.get("protocolVersion") != PROTOCOL:
        raise _refused()
    if method == "tools/list":
        capabilities = result.get("capabilities")
        if not isinstance(capabilities, dict) or not isinstance(capabilities.get("tools"), dict):
            raise _refused()


def _list_params(cursor: str | None) -> dict[str, Any] | None:
    if cursor is None:
        return None
    if not isinstance(cursor, str):
        raise ValueError("MCP tools/list cursor must be a string.")
    return {"cursor": cursor}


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
        if organization_id is not None:
            args = {**args, "organization_id": organization_id}
        return _result(self._exchange("tools/call", {"name": name, "arguments": args}))

    def _exchange(self, method: str, params: dict[str, Any] | None) -> dict[str, Any]:
        result: dict[str, Any] = {}
        for data, identity in _frames(method, params):
            headers = _headers(str(self._http.base_url), identity)
            try:
                response = self._http.post("/mcp", content=data, headers=headers)
            except ProoflineError as error:
                if method != "tools/list" or not error.status:
                    raise
                failure = ProoflineError(
                    error.status, "urn:proofline:sdk:mcp", "MCP HTTP request failed."
                )
            except httpx2.HTTPError:
                failure = ProoflineError(0, "urn:proofline:sdk:transport", "MCP transport failed.")
            except RecursionError:
                if method != "tools/list":
                    raise
                failure = _refused()
            else:
                result = _decode(response, identity)
                if identity == 1:
                    _check_initialize(result, method)
                continue
            # The original exception can retain response text or request headers.
            raise failure
        return result


class AsyncMcpTools:
    """Knowledge operations preserve MCP result wrappers and isError refusals."""

    def __init__(self, http: httpx2.AsyncClient) -> None:
        self._http = http

    async def _call(
        self, name: str, args: dict[str, Any], *, organization_id: str | None = None
    ) -> KnowledgeResult:
        if organization_id is not None:
            args = {**args, "organization_id": organization_id}
        return _result(await self._exchange("tools/call", {"name": name, "arguments": args}))

    async def _exchange(self, method: str, params: dict[str, Any] | None) -> dict[str, Any]:
        result: dict[str, Any] = {}
        for data, identity in _frames(method, params):
            headers = _headers(str(self._http.base_url), identity)
            try:
                response = await self._http.post("/mcp", content=data, headers=headers)
            except ProoflineError as error:
                if method != "tools/list" or not error.status:
                    raise
                failure = ProoflineError(
                    error.status, "urn:proofline:sdk:mcp", "MCP HTTP request failed."
                )
            except httpx2.HTTPError:
                failure = ProoflineError(0, "urn:proofline:sdk:transport", "MCP transport failed.")
            except RecursionError:
                if method != "tools/list":
                    raise
                failure = _refused()
            else:
                result = _decode(response, identity)
                if identity == 1:
                    _check_initialize(result, method)
                continue
            # The original exception can retain response text or request headers.
            raise failure
        return result


class McpClient(McpTools):
    """Discover the server's tools and the credential's authorized organizations."""

    def list_tools(self, *, cursor: str | None = None) -> McpToolPage:
        """Read one page of tool definitions from the server."""
        return _tool_page(self._exchange("tools/list", _list_params(cursor)))

    def list_organizations(self) -> KnowledgeResult:
        return self._call("list_organizations", {})


class AsyncMcpClient(AsyncMcpTools):
    """Discover the server's tools and the credential's authorized organizations."""

    async def list_tools(self, *, cursor: str | None = None) -> McpToolPage:
        """Read one page of tool definitions from the server."""
        return _tool_page(await self._exchange("tools/list", _list_params(cursor)))

    async def list_organizations(self) -> KnowledgeResult:
        return await self._call("list_organizations", {})
