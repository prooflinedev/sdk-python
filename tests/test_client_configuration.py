"""Tokens, base URLs and review filters checked by both clients."""

from __future__ import annotations

import warnings
from typing import Any
from urllib.parse import parse_qs, urlsplit

import httpx2
import pytest
from pydantic import SecretStr

from proofline import AsyncProoflineClient, ProoflineClient, _transport

from .client_session import MODES, call, collect, session
from .fixtures import FINDING, ORG, TOKEN, finding, page
from .http_server import Reply, Server


@MODES
@pytest.mark.parametrize(
    ("field", "values"),
    [
        ("cursor", ["", "   ", "a b", "a\u00a0b", "a\nb", "a\x00b", "a\x7fb", 1, True]),
        ("limit", [0, -1, 101, True, False, 1.5, "1"]),
    ],
)
async def test_invalid_review_filters_send_no_requests(
    mode: str, field: str, values: list[object]
) -> None:
    with Server(lambda request, index: Reply(body=page())) as server:
        async with session(mode, server.url) as client:
            for value in values:
                filters = {field: value}
                with pytest.raises(ValueError, match=field):
                    await call(client, "list_reviews", ORG, **filters)
                with pytest.raises(ValueError, match=field):
                    await call(
                        client, "list_pull_request_reviews", ORG, "repo/name", 42, filters=filters
                    )
                with pytest.raises(ValueError, match=field):
                    await collect(client, filters=filters)
        assert server.requests == []


@MODES
async def test_review_filters_preserve_opaque_cursors_and_page_size(mode: str) -> None:
    cursor = "a+/b==&%2F?"
    with Server(lambda request, index: Reply(body=page())) as server:
        async with session(mode, server.url) as client:
            await call(client, "list_reviews", ORG, cursor=cursor, limit=1)
            filters = {"cursor": cursor, "limit": 100}
            await call(client, "list_pull_request_reviews", ORG, "repo/name", 42, filters=filters)
            await collect(client, filters=filters, page_size=7)
        assert [parse_qs(urlsplit(req.path).query) for req in server.requests] == [
            {"cursor": [cursor], "limit": [str(limit)]} for limit in (1, 100, 7)
        ]


@MODES
@pytest.mark.parametrize("bound", ["page_size", "max_pages", "max_items"])
@pytest.mark.parametrize("value", [True, False, 1.5, "1"])
async def test_iter_reviews_rejects_non_integer_bounds_before_requests(
    mode: str, bound: str, value: object
) -> None:
    with Server(lambda request, index: Reply(body=page())) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ValueError) as raised:
                await collect(client, **{bound: value})
            assert str(raised.value) == (
                "Pagination requires page_size 1..100, max_pages 1..1000, max_items 1..100000."
            )
        assert server.requests == []


def test_missing_token(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("PROOFLINE_TOKEN", raising=False)
    with pytest.raises(ValueError) as error:
        ProoflineClient()
    assert str(error.value) == "Pass a Proofline token or set PROOFLINE_TOKEN."


@pytest.mark.parametrize("value", ["", " \t", "example\n", "example token", "example\u00a0token"])
def test_invalid_token_message(monkeypatch: pytest.MonkeyPatch, value: str) -> None:
    expected = (
        "Proofline token must not contain whitespace."
        if value
        else "Pass a Proofline token or set PROOFLINE_TOKEN."
    )
    monkeypatch.setenv("PROOFLINE_TOKEN", TOKEN)
    for token in (value, SecretStr(value)):
        with pytest.raises(ValueError) as error:
            ProoflineClient(token)
        assert str(error.value) == expected

    monkeypatch.setenv("PROOFLINE_TOKEN", value)
    with pytest.raises(ValueError) as error:
        ProoflineClient()
    assert str(error.value) == expected


@pytest.mark.parametrize(
    "value", ["bad\x00token", "bad\x01token", "bad\x7ftoken", "bad\u2014token", "caf\u00e9"]
)
def test_token_rejects_control_and_non_ascii(monkeypatch: pytest.MonkeyPatch, value: str) -> None:
    monkeypatch.setenv("PROOFLINE_TOKEN", TOKEN)
    for token in (value, SecretStr(value)):
        with pytest.raises(ValueError) as error:
            ProoflineClient(token)
        assert str(error.value) == "Proofline token must contain only printable ASCII characters."
        assert value not in str(error.value)


def test_token_environment_and_https_origin_rejection(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("PROOFLINE_TOKEN", TOKEN)
    with ProoflineClient() as client:
        assert client._api.token.get_secret_value() == TOKEN
        assert TOKEN not in repr(client._api)
    for origin in [
        "http://api.example",
        "http://localhost.example",
        "http://api.localhost",
        "http://127.0.0.1.example",
        "https://user:password@example.com",
        "https://example.com?token=secret",
        "https://proofline.sh?",
        "https://proofline.sh#",
        "https://proofline.sh/?",
        "https://proofline.sh/#",
        "https://proofline.sh\x7f",
        "https://example.com/api/v1",
        " https://example.com",
    ]:
        with pytest.raises(ValueError) as error:
            ProoflineClient(TOKEN, base_url=origin)
        assert str(error.value) == "Use an HTTPS origin, or HTTP on localhost or loopback."
    for origin in [
        "https://proofline.sh",
        "http://localhost",
        "http://localhost:8080",
        "http://127.0.0.1:8080",
        "http://[::1]:8080",
    ]:
        for suffix in ("", "/"):
            with ProoflineClient(TOKEN, base_url=origin + suffix) as client:
                assert client._base_url == origin


@MODES
@pytest.mark.parametrize(
    ("environment", "explicit", "warns"),
    [
        (None, None, False),
        ("", None, False),
        ("https://proofline.sh", None, False),
        ("https://PROOFLINE.SH:443/", None, False),
        ("https://other.example", None, True),
        ("https://proofline.sh:8443", None, True),
        ("https://user:secret@[broken", None, True),
        ("https://other.example", "https://proofline.sh", False),
        ("https://other.example", "https://chosen.example", False),
    ],
)
async def test_base_url_environment(
    mode: str,
    monkeypatch: pytest.MonkeyPatch,
    environment: str | None,
    explicit: str | None,
    warns: bool,
) -> None:
    if environment is None:
        monkeypatch.delenv("PROOFLINE_BASE_URL", raising=False)
    else:
        monkeypatch.setenv("PROOFLINE_BASE_URL", environment)

    destinations = []

    def respond(request: httpx2.Request) -> httpx2.Response:
        url = request.url
        destinations.append((url.scheme, url.host, url.port, request.headers["Authorization"]))
        return httpx2.Response(200, json=finding())

    def transport(*args: Any) -> httpx2.MockTransport:
        return httpx2.MockTransport(respond)

    monkeypatch.setattr(_transport, "RetryTransport", transport)
    monkeypatch.setattr(_transport, "AsyncRetryTransport", transport)
    client_type = ProoflineClient if mode == "sync" else AsyncProoflineClient
    kwargs = {} if explicit is None else {"base_url": explicit}
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        client = client_type(TOKEN, **kwargs)
        assert len(caught) == int(warns)
        if warns:
            message = str(caught[0].message)
            assert "PROOFLINE_BASE_URL" in message and "not used" in message
            assert "pass base_url" in message
            assert environment and environment not in message and "secret" not in message
            assert TOKEN not in message

        try:
            await call(client, "get_finding", ORG, FINDING)
        finally:
            await call(client, "close" if mode == "sync" else "aclose")
        assert len(caught) == int(warns)

    expected = urlsplit(explicit or "https://proofline.sh")
    assert destinations == [(expected.scheme, expected.hostname, expected.port, f"Bearer {TOKEN}")]
