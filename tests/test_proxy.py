from __future__ import annotations

import base64
import inspect
import shutil
import socket
import ssl
import subprocess
import time
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Any

import httpcore2
import pytest
from pydantic import SecretStr

from proofline import AsyncProoflineClient, ProoflineClient, ProoflineError

from .fixtures import FINDING, ORG, REVIEW, TOKEN, finding
from .http_server import Reply, Server, TunnelProxy

Client = ProoflineClient | AsyncProoflineClient
MODES = pytest.mark.parametrize("mode", ["sync", "async"])
# The origin's name is resolvable only by the proxy, as on a network whose only
# route out is the proxy.
ORIGIN = "api.proofline.invalid"
PROXY_PASSWORD = "proxy-p@ss"


@asynccontextmanager
async def session(mode: str, **kwargs: Any) -> AsyncIterator[Client]:
    if mode == "sync":
        with ProoflineClient(SecretStr(TOKEN), **kwargs) as client:
            yield client
    else:
        async with AsyncProoflineClient(SecretStr(TOKEN), **kwargs) as async_client:
            yield async_client


async def call(client: Client, name: str, *args: Any, **kwargs: Any) -> Any:
    result = getattr(client, name)(*args, **kwargs)
    return await result if inspect.isawaitable(result) else result


def proxy_url(port: int) -> str:
    return f"http://ci-runner:{PROXY_PASSWORD.replace('@', '%40')}@127.0.0.1:{port}"


@pytest.fixture
def origin_tls(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> ssl.SSLContext:
    """Serve TLS for ORIGIN and make both clients trust only its certificate."""
    openssl = shutil.which("openssl")
    if openssl is None:
        pytest.skip("openssl is required to issue the loopback certificate")
    certificate, key = tmp_path / "origin.pem", tmp_path / "origin.key"
    subprocess.run(
        [
            openssl,
            "req",
            "-x509",
            "-newkey",
            "ec",
            "-pkeyopt",
            "ec_paramgen_curve:prime256v1",
            "-nodes",
            "-days",
            "1",
            "-subj",
            f"/CN={ORIGIN}",
            "-addext",
            f"subjectAltName=DNS:{ORIGIN}",
            "-keyout",
            str(key),
            "-out",
            str(certificate),
        ],
        check=True,
        capture_output=True,
    )
    monkeypatch.setattr(
        httpcore2,
        "default_ssl_context",
        lambda **_: ssl.create_default_context(cafile=str(certificate)),
    )
    server = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    server.load_cert_chain(certificate, key)
    return server


@MODES
async def test_requests_tunnel_through_the_proxy_with_the_token_inside_tls(
    mode: str, origin_tls: ssl.SSLContext, monkeypatch: pytest.MonkeyPatch
) -> None:
    lookups: list[str] = []
    original = socket.getaddrinfo

    def resolve(host: Any, *args: Any, **kwargs: Any) -> Any:
        lookups.append(str(host))
        return original(host, *args, **kwargs)

    monkeypatch.setattr(socket, "getaddrinfo", resolve)
    with Server(lambda request, index: Reply(body=finding()), tls=origin_tls) as server:
        target = int(server.url.rsplit(":", 1)[1])
        with TunnelProxy(target) as proxy:
            async with session(
                mode, base_url=f"https://{ORIGIN}", proxy=proxy_url(proxy.port)
            ) as client:
                first = await call(client, "get_finding", ORG, FINDING)
                second = await call(client, "get_finding", ORG, FINDING)
        assert first.id == second.id == FINDING
        # One tunnel carries both requests; the proxy sees the host and its credentials.
        assert len(proxy.heads) == 1
        head = proxy.heads[0].decode()
        assert head.startswith(f"CONNECT {ORIGIN}:443 HTTP/1.1\r\n")
        credentials = base64.b64encode(f"ci-runner:{PROXY_PASSWORD}".encode()).decode()
        assert f"Proxy-Authorization: Basic {credentials}\r\n" in head
        assert TOKEN not in head
        assert "authorization: bearer" not in head.lower()
        # The origin gets the token and its own host name through the TLS session.
        assert [request.headers["Authorization"] for request in server.requests] == [
            f"Bearer {TOKEN}"
        ] * 2
        assert server.requests[0].headers["Host"] == ORIGIN
        assert server.requests[0].path == f"/api/v1/organizations/{ORG}/findings/{FINDING}"
    assert ORIGIN not in lookups


@MODES
@pytest.mark.parametrize("status", [407, 403])
async def test_a_refused_tunnel_is_a_transport_problem_that_names_only_the_status(
    mode: str, status: int
) -> None:
    with TunnelProxy(target_port=9, status=status) as proxy:
        async with session(
            mode, base_url=f"https://{ORIGIN}", proxy=proxy_url(proxy.port)
        ) as client:
            with pytest.raises(ProoflineError) as raised:
                await call(client, "get_finding", ORG, FINDING)
    error = raised.value
    assert (error.status, error.type) == (0, "urn:proofline:sdk:transport-unavailable")
    assert error.detail == f"The proxy refused the tunnel to the Proofline API with HTTP {status}."
    shown = f"{error.detail} {error} {error!r}"
    assert TOKEN not in shown and PROXY_PASSWORD not in shown and "ci-runner" not in shown
    # A refused tunnel is not a retryable API answer.
    assert len(proxy.heads) == 1


@MODES
async def test_a_silent_proxy_keeps_the_wait_deadline(mode: str) -> None:
    with TunnelProxy(target_port=9, status=None) as proxy:
        async with session(
            mode, base_url=f"https://{ORIGIN}", proxy=proxy_url(proxy.port)
        ) as client:
            started = time.monotonic()
            result = await call(client, "wait_for_review", ORG, REVIEW, timeout=0.3)
            elapsed = time.monotonic() - started
    assert result.status == "TIMED_OUT"
    assert result.review is None
    assert elapsed < 2
    assert len(proxy.heads) == 1


@pytest.mark.parametrize("client_type", [ProoflineClient, AsyncProoflineClient])
@pytest.mark.parametrize(
    "value",
    [
        "socks5://user:secret@127.0.0.1:1080",
        "proxy.internal:3128",
        "http://",
        "http://user:secret@proxy.internal:3128/path",
        "http://user:secret@proxy.internal:3128?mode=1",
        "http://user:secret@proxy.internal:3128#part",
        "http://user:secret@proxy.internal:99999",
        " http://user:secret@proxy.internal:3128",
        "http://user:secret@proxy.internal:3128\n",
        3128,
    ],
)
def test_proxy_urls_are_checked_without_repeating_them(
    client_type: type[Client], value: Any
) -> None:
    with pytest.raises(ValueError) as raised:
        client_type(TOKEN, proxy=value)
    assert "secret" not in str(raised.value)


@pytest.mark.parametrize("client_type", [ProoflineClient, AsyncProoflineClient])
def test_a_proxy_never_carries_a_plain_http_origin(client_type: type[Client]) -> None:
    # The proxy would read a forwarded plain HTTP request, token included.
    with pytest.raises(ValueError, match="HTTPS base URL"):
        client_type(TOKEN, base_url="http://127.0.0.1:8080", proxy="http://127.0.0.1:3128")
    client_type(TOKEN, base_url="http://127.0.0.1:8080")
    client_type(TOKEN, proxy="https://proxy.internal")
