import inspect
import json

import pytest

from proofline._mcp import _call_body

from .client_session import MODES, session
from .http_server import Reply, Request, Server


@pytest.mark.parametrize(
    "question",
    [
        "\u0915" * 1600,
        "\u6f22" * 1600,
        "\U0001f642" * 1000,
        'Quotes: "example"\nBackslash: \\',
    ],
    ids=["hindi", "chinese", "emoji", "escaped-characters"],
)
def test_unicode_request_fits_byte_limit(question: str) -> None:
    body = _call_body(
        "ask_codebase",
        {"repository": "owner/repo", "question": question},
        None,
    )

    assert len(body) <= 8192
    assert json.loads(body)["params"]["arguments"]["question"] == question


def test_oversized_request_is_rejected() -> None:
    with pytest.raises(ValueError, match="MCP request exceeds 8192 bytes"):
        _call_body(
            "ask_codebase",
            {"repository": "owner/repo", "question": "\U0001f642" * 3000},
            None,
        )


def test_exact_byte_limit() -> None:
    def encode(question: str) -> bytes:
        return _call_body(
            "ask_codebase",
            {"repository": "owner/repo", "question": question},
            None,
        )

    available = 8192 - len(encode(""))
    question = "\u0915" * (available // 3) + "a" * (available % 3)

    assert len(encode(question)) == 8192

    with pytest.raises(ValueError, match="MCP request exceeds 8192 bytes"):
        encode(question + "a")


def test_invalid_unicode_is_rejected() -> None:
    with pytest.raises(ValueError, match="valid Unicode"):
        _call_body(
            "ask_codebase",
            {"repository": "owner/repo", "question": "\ud800"},
            None,
        )


@MODES
async def test_unicode_request_over_http(mode: str) -> None:
    question = "\u0915" * 1600

    def respond(request: Request, index: int) -> Reply:
        body = json.loads(request.body)

        if body["method"] == "initialize":
            return Reply(
                body={
                    "jsonrpc": "2.0",
                    "id": 1,
                    "result": {"protocolVersion": "2025-11-25"},
                }
            )

        if body["method"] == "notifications/initialized":
            return Reply(status=202, body=b"")

        assert len(request.body) <= 8192
        assert body["params"]["name"] == "ask_codebase"
        assert body["params"]["arguments"]["question"] == question

        return Reply(
            body={
                "jsonrpc": "2.0",
                "id": 2,
                "result": {"content": [{"type": "text", "text": "Success"}]},
            }
        )

    with Server(respond) as server:
        async with session(mode, server.url) as client:
            answer = client.knowledge.ask_codebase("owner/repo", question)
            result = await answer if inspect.isawaitable(answer) else answer

            assert result["content"] == [{"type": "text", "text": "Success"}]

        assert len(server.requests) == 3
