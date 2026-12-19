"""A real loopback HTTP peer for the generated sync and async clients."""

from __future__ import annotations

import json
import socket
import ssl
import threading
import time
from collections.abc import Callable
from contextlib import AbstractContextManager
from dataclasses import dataclass, field
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from socketserver import BaseRequestHandler, ThreadingTCPServer
from typing import Any, Self


@dataclass
class Request:
    method: str
    path: str
    headers: dict[str, str]
    body: bytes
    peer_port: int


@dataclass
class Reply:
    status: int = 200
    body: Any = None
    headers: dict[str, str] = field(default_factory=dict)
    split: int | None = None
    pause: float = 0
    chunk_size: int | None = None
    header_pause: float = 0
    first_pause: float = 0


class Server(AbstractContextManager["Server"]):
    def __init__(
        self, respond: Callable[[Request, int], Reply], tls: ssl.SSLContext | None = None
    ) -> None:
        self.requests: list[Request] = []
        self._lock = threading.Lock()
        owner = self

        class Handler(BaseHTTPRequestHandler):
            protocol_version = "HTTP/1.1"

            def log_message(self, format: str, *args: object) -> None:
                pass

            def do_GET(self) -> None:
                self.dispatch()

            def do_POST(self) -> None:
                self.dispatch()

            def do_PUT(self) -> None:
                self.dispatch()

            def dispatch(self) -> None:
                request = Request(
                    self.command,
                    self.path,
                    dict(self.headers),
                    self.rfile.read(int(self.headers.get("Content-Length", 0))),
                    self.client_address[1],
                )
                with owner._lock:
                    owner.requests.append(request)
                    index = len(owner.requests) - 1
                reply = respond(request, index)
                payload = (
                    reply.body if isinstance(reply.body, bytes) else json.dumps(reply.body).encode()
                )
                time.sleep(reply.header_pause)
                self.send_response(reply.status)
                if "Content-Type" not in reply.headers:
                    self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(payload)))
                for key, value in reply.headers.items():
                    self.send_header(key, value)
                self.end_headers()
                try:
                    time.sleep(reply.first_pause)
                    if reply.chunk_size:
                        for start in range(0, len(payload), reply.chunk_size):
                            self.wfile.write(payload[start : start + reply.chunk_size])
                            self.wfile.flush()
                            time.sleep(reply.pause)
                    else:
                        split = len(payload) if reply.split is None else reply.split
                        self.wfile.write(payload[:split])
                        self.wfile.flush()
                        time.sleep(reply.pause)
                        self.wfile.write(payload[split:])
                        self.wfile.flush()
                except (BrokenPipeError, ConnectionResetError):
                    pass

        self._server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        self._server.daemon_threads = True
        if tls is not None:
            self._server.socket = tls.wrap_socket(self._server.socket, server_side=True)
        self._thread = threading.Thread(
            target=self._server.serve_forever, kwargs={"poll_interval": 0.002}, daemon=True
        )
        scheme = "http" if tls is None else "https"
        self.url = f"{scheme}://127.0.0.1:{self._server.server_port}"

    def __enter__(self) -> Self:
        self._thread.start()
        return self

    def __exit__(self, *args: object) -> None:
        self._server.shutdown()
        self._server.server_close()
        self._thread.join(timeout=2)


class TunnelProxy(AbstractContextManager["TunnelProxy"]):
    """A loopback CONNECT proxy that tunnels every target to one local port.

    It records each CONNECT head it reads. A status other than 200 refuses the
    tunnel, and status None reads the head and never answers.
    """

    def __init__(self, target_port: int, status: int | None = 200) -> None:
        self.heads: list[bytes] = []
        owner = self

        class Handler(BaseRequestHandler):
            def handle(self) -> None:
                client: socket.socket = self.request
                head = b""
                while b"\r\n\r\n" not in head:
                    chunk = client.recv(4096)
                    if not chunk:
                        return
                    head += chunk
                owner.heads.append(head)
                if status is None:
                    owner._stop.wait(5)
                    return
                if status != 200:
                    client.sendall(
                        f"HTTP/1.1 {status} Refused\r\nContent-Length: 0\r\n\r\n".encode()
                    )
                    return
                upstream = socket.create_connection(("127.0.0.1", target_port))
                client.sendall(b"HTTP/1.1 200 Connection established\r\n\r\n")

                def pipe(source: socket.socket, sink: socket.socket) -> None:
                    try:
                        while data := source.recv(65536):
                            sink.sendall(data)
                    except OSError:
                        pass
                    finally:
                        for side in (source, sink):
                            try:
                                side.shutdown(socket.SHUT_RDWR)
                            except OSError:
                                pass

                back = threading.Thread(target=pipe, args=(upstream, client), daemon=True)
                back.start()
                pipe(client, upstream)
                back.join(timeout=5)
                upstream.close()

        self._stop = threading.Event()
        self._server = ThreadingTCPServer(("127.0.0.1", 0), Handler)
        self._server.daemon_threads = True
        self._thread = threading.Thread(
            target=self._server.serve_forever, kwargs={"poll_interval": 0.01}, daemon=True
        )
        self.port = self._server.server_address[1]

    def __enter__(self) -> Self:
        self._thread.start()
        return self

    def __exit__(self, *args: object) -> None:
        self._stop.set()
        self._server.shutdown()
        self._server.server_close()
        self._thread.join(timeout=2)
