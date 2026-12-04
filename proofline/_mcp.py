"""Typed knowledge calls over Proofline's stateless MCP endpoint. No tool-call retries."""

from __future__ import annotations

import json
from typing import Any, NotRequired, TypedDict, cast

import httpx2
from pydantic import SecretStr

from ._transport import BearerAuth, ProoflineError, redacted

PROTOCOL = "2025-11-25"


class TextContent(TypedDict):
    type: str
    text: str


class KnowledgeResult(TypedDict):
    content: list[TextContent]
    structuredContent: NotRequired[dict[str, Any]]
    isError: NotRequired[bool]


def _refused() -> ProoflineError:
    return ProoflineError(0, "urn:proofline:sdk:mcp", "Invalid or refused MCP response.")


def _jsonrpc_error(value: dict[str, Any], token: SecretStr | None) -> ProoflineError:
    """Keep a well-formed JSON-RPC error's code and redacted message.

    Anything malformed stays the fixed refusal: the error must be an object
    with an integer code (a bool is not one) and a string message, and the
    response cannot carry both an error and a result.
    """
    error = value.get("error")
    if (
        "result" in value
        or not isinstance(error, dict)
        or not isinstance(error.get("code"), int)
        or isinstance(error.get("code"), bool)
        or not isinstance(error.get("message"), str)
    ):
        return _refused()
    message: str = error["message"]
    if token is not None:
        message = cast(str, redacted(message, token.get_secret_value()))
    return ProoflineError(
        0,
        "urn:proofline:sdk:mcp",
        message,
        title=f"JSON-RPC error {error['code']}",
    )


def _bearer(header: str) -> SecretStr | None:
    scheme, _, value = header.partition(" ")
    if scheme.lower() == "bearer" and value.strip():
        return SecretStr(value.strip())
    return None


def _token(
    http: httpx2.Client | httpx2.AsyncClient,
    response: httpx2.Response | None = None,
) -> SecretStr | None:
    # The credential that can echo back is the one on the actual request, so
    # it wins over client settings: custom auth can add it per request.
    if response is not None:
        try:
            header = response.request.headers.get("authorization", "")
        except RuntimeError:
            header = ""
        token = _bearer(header)
        if token is not None:
            return token
    auth = http.auth
    if isinstance(auth, BearerAuth):
        return auth.token
    return _bearer(http.headers.get("authorization", ""))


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


def _decode(
    response: httpx2.Response, identity: int | None, token: SecretStr | None = None
) -> dict[str, Any]:
    if (
        response.status_code != (202 if identity is None else 200)
        or "mcp-session-id" in response.headers
    ):
        raise _refused()
    if identity is None:
        if response.content:
            raise _refused()
        return {}
    content_type = response.headers.get("content-type", "").split(";")[0].strip().lower()
    if content_type != "application/json":
        raise _refused()
    try:
        value = response.json()
    except ValueError:
        raise _refused() from None
    if (
        not isinstance(value, dict)
        or value.get("jsonrpc") != "2.0"
        or not isinstance(value.get("id"), int)
        or isinstance(value.get("id"), bool)
        or value.get("id") != identity
    ):
        raise _refused()
    if "error" in value:
        raise _jsonrpc_error(value, token)
    if not isinstance(value.get("result"), dict):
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
        if organization_id is not None:
            args = {**args, "organization_id": organization_id}
        call = _body("tools/call", {"name": name, "arguments": args}, 2)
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
            result = _decode(response, identity, _token(self._http, response))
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
        if organization_id is not None:
            args = {**args, "organization_id": organization_id}
        call = _body("tools/call", {"name": name, "arguments": args}, 2)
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
            result = _decode(response, identity, _token(self._http, response))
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
