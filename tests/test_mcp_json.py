from __future__ import annotations

import json

import pytest

from proofline import ProoflineError

from .http_server import Reply, Request, Server
from .test_http import MODES, call, session


@MODES
@pytest.mark.parametrize("stage", ["initialize", "tools/call"])
@pytest.mark.parametrize(
    "payload",
    [
        '"jsonrpc":"2.0","id":99,"id":ID,"result":RESULT',
        '"jsonrpc":"1.0","jsonrpc":"2.0","id":ID,"result":RESULT',
        '"jsonrpc":"2.0","id":ID,"result":{},"result":RESULT',
        '"jsonrpc":"2.0","id":ID,"result":RESULT,"extra":{"x":1,"x":2}',
        '"jsonrpc":"2.0","id":ID,"result":RESULT,"extra":NaN',
        '"jsonrpc":"2.0","id":ID,"result":RESULT,"extra":Infinity',
        '"jsonrpc":"2.0","id":ID,"result":RESULT,"extra":-Infinity',
    ],
)
async def test_ambiguous_mcp_json_is_refused(mode: str, stage: str, payload: str) -> None:
    def respond(request: Request, index: int) -> Reply:
        body = json.loads(request.body)
        method = body["method"]
        if method == "notifications/initialized":
            return Reply(status=202, body=b"")
        result = (
            {"protocolVersion": "2025-11-25"}
            if method == "initialize"
            else {"content": [], "isError": False}
        )
        if method == stage:
            raw = payload.replace("ID", str(body["id"])).replace("RESULT", json.dumps(result))
            return Reply(body=("{" + raw + "}").encode())
        return Reply(body={"jsonrpc": "2.0", "id": body["id"], "result": result})

    with Server(respond) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as caught:
                await call(client.knowledge, "get_wiki_page", "owner/name", "index")
            assert caught.value.type == "urn:proofline:sdk:mcp"
            assert caught.value.detail == "Invalid or refused MCP response."
        assert len(server.requests) == (1 if stage == "initialize" else 3)


@MODES
async def test_duplicate_tool_refusal_flag_is_not_overwritten(mode: str) -> None:
    def respond(request: Request, index: int) -> Reply:
        if index == 0:
            return Reply(
                body={
                    "jsonrpc": "2.0",
                    "id": 1,
                    "result": {
                        "protocolVersion": "2025-11-25",
                    },
                }
            )
        if index == 1:
            return Reply(status=202, body=b"")
        return Reply(
            body=b'{"jsonrpc":"2.0","id":2,"result":{"content":[],"isError":true,"isError":false}}'
        )

    with Server(respond) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError):
                await call(client.knowledge, "get_wiki_page", "owner/name", "index")
        assert len(server.requests) == 3


@MODES
async def test_deeply_nested_mcp_json_retains_typed_error(mode: str) -> None:
    raw = b'{"jsonrpc":"2.0","id":1,"result":{"extra":' + b"[" * 2000
    raw += b"0" + b"]" * 2000 + b"}}"
    with Server(lambda request, index: Reply(body=raw)) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as caught:
                await call(client.knowledge, "get_wiki_page", "owner/name", "index")
            assert caught.value.type == "urn:proofline:sdk:mcp"
        assert len(server.requests) == 1
