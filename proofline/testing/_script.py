"""What a test scripts on top of the built-in answers.

The failures queued with ``fail`` and the handlers registered with ``route``,
with their validation. A route that raises becomes a 500.
"""

from __future__ import annotations

import json
from dataclasses import dataclass

from ._wire import FakeRequest, Reply, Route, is_whole, problem

_METHODS = ("GET", "POST", "PUT", "PATCH", "DELETE")


@dataclass
class Failure:
    """The arguments of ``fail``."""

    status: int
    times: int
    retry_after: int | None
    detail: str | None
    method: str | None
    path: str | None

    def __post_init__(self) -> None:
        self._check_answer()
        self._check_match()

    def _check_answer(self) -> None:
        if not is_whole(self.status) or not 400 <= self.status <= 599:
            raise ValueError("Use an error status from 400 to 599.")
        if not is_whole(self.times) or self.times < 1:
            raise ValueError("times must be a whole number, 1 or more.")
        # The client only honors a whole number of seconds.
        seconds = self.retry_after
        if seconds is not None and (not is_whole(seconds) or seconds < 0):
            raise ValueError("retry_after must be a whole number of seconds, 0 or more.")

    def _check_match(self) -> None:
        if self.method is not None:
            self.method = _method(self.method)
        if self.path is not None:
            _check_path(self.path)

    def matches(self, request: FakeRequest) -> bool:
        return (
            self.times > 0
            and self.method in (None, request.method)
            and self.path in (None, request.path)
        )

    def use(self) -> Reply:
        self.times -= 1
        headers = {} if self.retry_after is None else {"Retry-After": str(self.retry_after)}
        detail = self.detail or f"The fake server answered {self.status}."
        return *problem(self.status, detail), headers


class Script:
    def __init__(self) -> None:
        self._failures: list[Failure] = []
        self._routes: dict[tuple[str, str], Route] = {}

    def fail(self, failure: Failure) -> None:
        self._failures.append(failure)

    def route(self, method: str, path: str, handler: Route) -> None:
        method = _method(method)
        _check_path(path)
        self._routes[method, path] = handler

    def next_failure(self, request: FakeRequest) -> Reply | None:
        failure = next((item for item in self._failures if item.matches(request)), None)
        return failure.use() if failure else None

    def route_for(self, request: FakeRequest) -> Route | None:
        return self._routes.get((request.method, request.path))


def run_route(route: Route, request: FakeRequest) -> Reply:
    """A route that raises or returns something unsendable becomes a 500."""
    try:
        status, document = route(request)
        if not is_whole(status):
            raise TypeError(f"The status must be a whole number, not {status!r}.")
        json.dumps(document)
    except Exception as error:
        return *problem(500, f"The route failed: {error!r}."), {}
    return status, document, {}


def _method(method: str) -> str:
    if method.upper() not in _METHODS:
        raise ValueError(f"method must be one of {', '.join(_METHODS)}.")
    return method.upper()


def _check_path(path: str) -> None:
    if not path.startswith("/") or "?" in path or "#" in path:
        raise ValueError("path must start with '/' and leave out the query and fragment.")
