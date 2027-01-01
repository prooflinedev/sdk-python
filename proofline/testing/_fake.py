"""``FakeProofline``, the object a test builds and configures.

It owns the server lifecycle and the lock, logs each request, and decides who
answers: authentication, then queued failures, then routes, then the built-in
review calls.
"""

from __future__ import annotations

import threading
from collections.abc import Sequence
from types import TracebackType
from typing import Any, Self
from uuid import UUID

from ._calls import ReviewCalls
from ._script import Failure, Script, run_route
from ._server import server
from ._spec import ReviewSpec
from ._store import ReviewStore
from ._wire import (
    ORGANIZATION_ID,
    REPOSITORY_ID,
    TOKEN,
    FakeRequest,
    Reply,
    Route,
    problem,
)


class FakeProofline:
    """A loopback server that answers review calls from the reviews you add.

    Build the client with ``token`` and ``url``, and pass ``organization_id``.
    """

    token = TOKEN
    organization_id = ORGANIZATION_ID
    repository_id = REPOSITORY_ID

    def __init__(self) -> None:
        self.requests: list[FakeRequest] = []
        self._store = ReviewStore()
        self._calls = ReviewCalls(self._store)
        self._script = Script()
        self._lock = threading.RLock()
        self._server = server(self._answer)
        self._thread = threading.Thread(
            target=self._server.serve_forever, kwargs={"poll_interval": 0.01}, daemon=True
        )
        self.url = f"http://127.0.0.1:{self._server.server_port}"

    def __enter__(self) -> Self:
        self._thread.start()
        return self

    def __exit__(
        self,
        exception_type: type[BaseException] | None,
        exception: BaseException | None,
        traceback: TracebackType | None,
    ) -> None:
        self._server.shutdown()
        self._server.server_close()
        self._thread.join(timeout=2)

    def add_review(
        self,
        *,
        pull_request: int = 1,
        repository_id: UUID = REPOSITORY_ID,
        repository: str | None = None,
        states: Sequence[str] = ("COMPLETED",),
        findings: Sequence[dict[str, Any]] = (),
        head_commit_sha: str = "a" * 40,
    ) -> UUID:
        """Add a run of a pull request review and return its ID.

        Each ``get_review`` returns the next of ``states`` and then repeats the last
        one. Listing shows the latest state read and does not advance it.
        ``repository`` is the leaf name that the pull request history calls take.
        It is ``"repository"`` for ``fake.repository_id`` and derived from any other ID.
        """
        spec = ReviewSpec(
            pull_request, repository_id, repository, states, findings, head_commit_sha
        )
        with self._lock:
            return self._store.add(spec).id

    def fail(
        self,
        status: int,
        *,
        times: int = 1,
        retry_after: int | None = None,
        detail: str | None = None,
        method: str | None = None,
        path: str | None = None,
    ) -> None:
        """Answer the next ``times`` matching requests with a problem response.

        ``method`` and ``path`` narrow which requests match; by default any does.
        """
        failure = Failure(status, times, retry_after, detail, method, path)
        with self._lock:
            self._script.fail(failure)

    def route(self, method: str, path: str, handler: Route) -> None:
        """Answer ``method`` and ``path`` with ``handler(request) -> (status, document)``.

        A route replaces the built-in answer. The document is sent as JSON as it is.
        """
        with self._lock:
            self._script.route(method, path, handler)

    def _answer(self, request: FakeRequest) -> Reply:
        with self._lock:
            self.requests.append(request)
            if request.headers.get("authorization") != f"Bearer {TOKEN}":
                return *problem(401, "Use fake.token with the fake server."), {}
            failed = self._script.next_failure(request)
            if failed:
                return failed
            route = self._script.route_for(request)
            if route is None:
                return *self._calls.answer(request), {}
        # A route runs outside the lock so it may call back into the fake.
        return run_route(route, request)
