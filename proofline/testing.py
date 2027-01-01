"""A fake Proofline server for testing code that uses this SDK.

The clients already accept ``http://127.0.0.1`` as ``base_url``, so a test runs its
own code unchanged, with real HTTP and real parsing::

    with FakeProofline() as fake:
        review_id = fake.add_review(states=("RUNNING", "COMPLETED"))
        with ProoflineClient(fake.token, base_url=fake.url) as client:
            outcome = client.wait_for_review(fake.organization_id, review_id)

It covers requesting, reading, listing, stopping and rerunning pull request
reviews. ``fail`` queues problem responses, ``route`` answers other endpoints,
and ``requests`` records what the client sent. Anything else answers 404.
"""

from __future__ import annotations

import json
import re
import threading
from collections.abc import Callable, Sequence
from dataclasses import dataclass
from datetime import UTC, datetime, timedelta
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from types import TracebackType
from typing import Any, Self
from urllib.parse import parse_qs, unquote, urlsplit
from uuid import UUID, uuid4

from ._generated.models.customer_finding import CustomerFinding
from ._generated.models.customer_review_detail import CustomerReviewDetail
from ._generated.models.problem import Problem
from ._generated.models.rerun_response import RerunResponse
from ._generated.models.review_page import ReviewPage
from ._generated.models.run_now_response import RunNowResponse
from ._generated.models.stop_response import StopResponse

__all__ = ["FakeProofline", "FakeRequest", "fake_finding"]

_TOKEN = "pln_test_fake_proofline_token"
_ORGANIZATION_ID = UUID("00000000-0000-4000-8000-00000000f001")
_REPOSITORY_ID = UUID("00000000-0000-4000-8000-00000000f002")
_ACTIVE = ("PENDING", "RUNNING")
_METHODS = ("GET", "POST", "PUT", "PATCH", "DELETE")
_STATES = ("PENDING", "RUNNING", "COMPLETED", "INCOMPLETE", "FAILED", "STOPPED")
_COMMIT = re.compile(r"[0-9a-f]{40}")
_BASE_COMMIT = "b" * 40
_EPOCH = datetime(2026, 1, 1, tzinfo=UTC)
_REQUEST_PATH = re.compile(r"/v2/orgs/([^/]+)/repos/([^/]+)/pulls/(\d+)/reviews")
_HISTORY_PATH = re.compile(
    r"/api/v1/organizations/([^/]+)/reviews/pr/([^/]+)/(\d+)(?:/runs/(\d+))?"
)
_REVIEW_PATH = re.compile(r"/api/v1/organizations/([^/]+)/reviews(?:/([^/]+)(?:/(stop|rerun))?)?")
_LIST_PARAMETERS = frozenset(("repository", "limit", "cursor"))

Answer = tuple[int, Any]
Route = Callable[["FakeRequest"], Answer]


@dataclass(frozen=True)
class FakeRequest:
    """One request the fake received. Header names are lowercase."""

    method: str
    path: str
    query: dict[str, list[str]]
    headers: dict[str, str]
    body: bytes


@dataclass
class _Failure:
    status: int
    detail: str
    retry_after: int | None
    method: str | None
    path: str | None
    remaining: int

    def matches(self, request: FakeRequest) -> bool:
        return (
            self.remaining > 0
            and self.method in (None, request.method)
            and self.path in (None, request.path)
        )


def fake_finding(
    *,
    severity: str = "SERIOUS",
    claim: str = "A fake finding.",
    impact: str = "A fake impact.",
    risk_domain: str = "CORRECTNESS",
) -> dict[str, Any]:
    """One finding in the public wire shape, for ``add_review(findings=...)``."""
    return {
        "id": str(uuid4()),
        "severity": severity,
        "risk_domain": risk_domain,
        "claim": claim,
        "impact": impact,
        "symbols": [],
        "lifecycle_state": "NEW",
        "evidence_refs": [],
        "rule_refs": [],
        "comment_reactions": [],
    }


@dataclass
class _Review:
    id: UUID
    assessment_id: UUID
    repository_id: UUID
    pull_request_number: int
    run_number: int
    states: tuple[str, ...]
    findings: list[dict[str, Any]]
    head_commit_sha: str
    sequence: int
    repository: str
    trigger_origin: str = "MANUAL"
    reads: int = 0
    stopped: bool = False

    def state(self) -> str:
        """The state of the latest read, or the first one before any read."""
        if self.stopped:
            return "STOPPED"
        return self.states[max(0, min(self.reads, len(self.states)) - 1)]

    def summary(self) -> dict[str, Any]:
        return {
            "id": str(self.id),
            "public_key": f"rev_{self.id.hex}",
            "kind": "PULL_REQUEST",
            "status": self.state(),
            "assessment_count": 0,
            "environment_display_names": [],
            "finding_count": len(self.findings),
            "trigger_origin": self.trigger_origin,
            "publication": "WITHHELD",
            "created_at": (_EPOCH + timedelta(seconds=self.sequence)).isoformat(),
            "repository_id": str(self.repository_id),
            "repository_name": self.repository,
            "pull_request_number": self.pull_request_number,
            "run_number": self.run_number,
            "head_commit_sha": self.head_commit_sha,
        }

    def detail(self) -> dict[str, Any]:
        state = self.state()
        # A code assessment has no FAILED or STOPPED state: those end as INCOMPLETE.
        assessed = state if state in (*_ACTIVE, "COMPLETED") else "INCOMPLETE"
        return {
            **self.summary(),
            "base_commit_sha": _BASE_COMMIT,
            "assessments": [],
            "code_assessment": {
                "id": str(self.assessment_id),
                "status": assessed,
                "base_commit_sha": _BASE_COMMIT,
                "head_commit_sha": self.head_commit_sha,
                "findings": self.findings,
            },
            "stoppable": state in _ACTIVE,
            "related_reviews": [],
            "subjects": [],
            "actions": {
                "promote_findings": False,
                "publish": False,
                "rerun": False,
                "stop": False,
                "validate_findings": False,
            },
        }


class FakeProofline:
    """A loopback server that answers review calls from the reviews you add.

    Build the client with ``token`` and ``url``, and pass ``organization_id``.
    """

    token = _TOKEN
    organization_id = _ORGANIZATION_ID
    repository_id = _REPOSITORY_ID

    def __init__(self) -> None:
        self.requests: list[FakeRequest] = []
        self._reviews: list[_Review] = []
        self._failures: list[_Failure] = []
        self._routes: dict[tuple[str, str], Route] = {}
        self._lock = threading.RLock()
        self._server = ThreadingHTTPServer(("127.0.0.1", 0), _handler(self))
        self._server.daemon_threads = True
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
        repository_id: UUID = _REPOSITORY_ID,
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
        if not _is_whole(pull_request) or pull_request < 1:
            raise ValueError("pull_request must be a positive whole number.")
        if not isinstance(repository_id, UUID):
            raise ValueError("repository_id must be a UUID.")
        if repository is None:
            default = repository_id == _REPOSITORY_ID
            repository = "repository" if default else f"repository-{repository_id.hex}"
        if not repository or "/" in repository:
            raise ValueError("repository must be a leaf name, such as 'api'.")
        if not states or any(state not in _STATES for state in states):
            raise ValueError(f"states must be a nonempty sequence of {', '.join(_STATES)}.")
        if not _COMMIT.fullmatch(head_commit_sha):
            raise ValueError("head_commit_sha must be 40 lowercase hexadecimal characters.")
        checked = [_checked(finding) for finding in findings]
        with self._lock:
            if any(
                (review.repository == repository) != (review.repository_id == repository_id)
                for review in self._reviews
            ):
                raise ValueError("Each repository_id needs one repository name of its own.")
            return self._add(
                repository_id=repository_id,
                repository=repository,
                pull_request_number=pull_request,
                states=tuple(states),
                findings=checked,
                head_commit_sha=head_commit_sha,
            ).id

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
        if not (_is_whole(status) and 400 <= status <= 599 and _is_whole(times) and times >= 1):
            raise ValueError("Use an error status from 400 to 599 and times of at least 1.")
        if method is not None:
            method = _method(method)
        if path is not None:
            _check_path(path)
        # The client only honors a whole number of seconds.
        if retry_after is not None and (not _is_whole(retry_after) or retry_after < 0):
            raise ValueError("retry_after must be a whole number of seconds, 0 or more.")
        with self._lock:
            self._failures.append(
                _Failure(
                    status,
                    detail or f"The fake server answered {status}.",
                    retry_after,
                    method,
                    path,
                    times,
                )
            )

    def route(self, method: str, path: str, handler: Route) -> None:
        """Answer ``method`` and ``path`` with ``handler(request) -> (status, document)``.

        A route replaces the built-in answer. The document is sent as JSON as it is.
        """
        method = _method(method)
        _check_path(path)
        with self._lock:
            self._routes[method, path] = handler

    def _add(self, **fields: Any) -> _Review:
        previous = self._runs(fields["repository_id"], fields["pull_request_number"])
        review = _Review(
            id=uuid4(),
            assessment_id=uuid4(),
            run_number=len(previous) + 1,
            sequence=len(self._reviews),
            **fields,
        )
        # The generated model rejects a document the real client could not read.
        CustomerReviewDetail.from_dict(review.detail())
        self._reviews.append(review)
        return review

    def _runs(self, repository_id: UUID, pull_request_number: int) -> list[_Review]:
        key = (repository_id, pull_request_number)
        return [
            review
            for review in self._reviews
            if (review.repository_id, review.pull_request_number) == key
        ]

    def _answer(self, request: FakeRequest) -> tuple[int, Any, dict[str, str]]:
        with self._lock:
            self.requests.append(request)
            if request.headers.get("authorization") != f"Bearer {_TOKEN}":
                return *_problem(401, "Use fake.token with the fake server."), {}
            for failure in self._failures:
                if failure.matches(request):
                    failure.remaining -= 1
                    headers = {}
                    if failure.retry_after is not None:
                        headers["Retry-After"] = str(failure.retry_after)
                    return *_problem(failure.status, failure.detail), headers
            route = self._routes.get((request.method, request.path))
            if route is None:
                return *self._builtin(request), {}
        # A route runs outside the lock so it may call back into the fake.
        try:
            status, document = route(request)
            if not _is_whole(status):
                raise TypeError(f"The status must be a whole number, not {status!r}.")
            json.dumps(document)
        except Exception as error:
            return *_problem(500, f"The route failed: {error!r}."), {}
        return status, document, {}

    def _builtin(self, request: FakeRequest) -> Answer:
        method, path = request.method, request.path
        if method == "POST" and (match := _REQUEST_PATH.fullmatch(path)):
            return self._request(match[1], match[2], int(match[3]))
        match = _HISTORY_PATH.fullmatch(path) or _REVIEW_PATH.fullmatch(path)
        if match is None:
            return _problem(404, f"The fake server does not cover {method} {path}.")
        if match[1] != str(_ORGANIZATION_ID):
            return _problem(404, "Use fake.organization_id.")
        if match.re is _HISTORY_PATH and method == "GET":
            return self._history(unquote(match[2]), int(match[3]), match[4], request.query)
        if match.re is _REVIEW_PATH:
            return self._review(method, match[2], match[3], request.query)
        return _problem(404, f"The fake server does not cover {method} {path}.")

    def _review(
        self, method: str, review_id: str | None, action: str | None, query: dict[str, list[str]]
    ) -> Answer:
        if method == "GET" and review_id is None and action is None:
            # Like the hosted list: the latest run of each pull request.
            latest = {
                (review.repository_id, review.pull_request_number): review
                for review in self._reviews
            }
            return self._page(list(latest.values()), query)
        review = next((item for item in self._reviews if str(item.id) == review_id), None)
        if review is None:
            return _problem(404, "No review has this ID.")
        if method == "GET" and action is None:
            review.reads += 1
            return 200, review.detail()
        if method == "POST" and action == "stop":
            return self._stop(review)
        if method == "POST" and action == "rerun":
            return self._rerun(review)
        return _problem(404, "The fake server does not cover this review call.")

    def _history(
        self, repository: str, number: int, run: str | None, query: dict[str, list[str]]
    ) -> Answer:
        runs = [
            review
            for review in self._reviews
            if (review.repository, review.pull_request_number) == (repository, number)
        ]
        if "repository" in query:
            runs = [
                review for review in runs if str(review.repository_id) == query["repository"][0]
            ]
        if run is None:
            return self._page(runs, query)
        for review in runs:
            if review.run_number == int(run):
                review.reads += 1
                return 200, review.detail()
        return _problem(404, "This pull request has no such run.")

    def _request(self, organization: str, repository: str, number: int) -> Answer:
        # Compared as text, so an ID that is not a UUID is only one that matches nothing.
        runs = [
            review
            for review in self._reviews
            if (str(review.repository_id), review.pull_request_number) == (repository, number)
        ]
        if organization != str(_ORGANIZATION_ID) or not runs:
            return _problem(404, "Add a review for this pull request with add_review first.")
        response = RunNowResponse(
            automatic_reviews_paused=False,
            existing=True,
            review_id=runs[-1].id,
            run_number=runs[-1].run_number,
        )
        return 200, response.to_dict()

    def _stop(self, review: _Review) -> Answer:
        # Judged by the state the client last saw, not by the next scripted one.
        if review.state() not in _ACTIVE:
            return _problem(409, "Only a pending or running review can be stopped.")
        review.stopped = True
        document = {
            "review_id": str(review.id),
            "status": "STOPPED",
            "stopped_at": _EPOCH.isoformat(),
            "stopped_by": {"github_user_id": 1, "login": "fake-proofline"},
        }
        return 200, StopResponse.from_dict(document).to_dict()

    def _rerun(self, review: _Review) -> Answer:
        if review.state() in _ACTIVE:
            return _problem(409, "An active review cannot be rerun.")
        new = self._add(
            repository_id=review.repository_id,
            repository=review.repository,
            pull_request_number=review.pull_request_number,
            states=review.states,
            findings=review.findings,
            head_commit_sha=review.head_commit_sha,
            trigger_origin="RERUN",
        )
        response = RerunResponse(
            public_key=f"rev_{new.id.hex}",
            review_id=new.id,
            pull_request_number=new.pull_request_number,
            repository_name=new.repository,
            run_number=new.run_number,
        )
        return 200, response.to_dict()

    def _page(self, reviews: list[_Review], query: dict[str, list[str]]) -> Answer:
        unsupported = sorted(set(query) - _LIST_PARAMETERS)
        if unsupported:
            return _problem(400, f"The fake server does not filter by {', '.join(unsupported)}.")
        reviews = sorted(reviews, key=lambda review: review.sequence, reverse=True)
        if "repository" in query:
            reviews = [
                review for review in reviews if str(review.repository_id) == query["repository"][0]
            ]
        # The cursor is the last sequence served, so a new review does not repeat one.
        if "cursor" in query:
            if not query["cursor"][0].isdecimal():
                return _problem(400, "The fake server did not issue this cursor.")
            reviews = [review for review in reviews if review.sequence < int(query["cursor"][0])]
        requested = query.get("limit", ["50"])[0]
        if not requested.isdecimal() or int(requested) < 1:
            return _problem(400, "limit must be a positive number.")
        limit = int(requested)
        page = reviews[:limit]
        truncated = len(reviews) > len(page)
        document = {
            "items": [review.summary() for review in page],
            "filters": {"repositories": [], "environments": [], "authors": []},
            "truncated": truncated,
            "next_cursor": str(page[-1].sequence) if truncated else None,
        }
        return 200, ReviewPage.from_dict(document).to_dict()


def _checked(finding: dict[str, Any]) -> dict[str, Any]:
    try:
        return CustomerFinding.from_dict(dict(finding)).to_dict()
    except (KeyError, TypeError, ValueError) as error:
        raise ValueError(f"The finding does not match the public contract: {error!r}") from None


def _is_whole(value: object) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def _method(method: str) -> str:
    if method.upper() not in _METHODS:
        raise ValueError(f"method must be one of {', '.join(_METHODS)}.")
    return method.upper()


def _check_path(path: str) -> None:
    if not path.startswith("/") or "?" in path or "#" in path:
        raise ValueError("path must start with '/' and leave out the query and fragment.")


def _problem(status: int, detail: str) -> Answer:
    problem = Problem.from_dict({"status": status, "title": detail, "detail": detail})
    return status, problem.to_dict()


def _handler(fake: FakeProofline) -> type[BaseHTTPRequestHandler]:
    class Handler(BaseHTTPRequestHandler):
        protocol_version = "HTTP/1.1"

        def log_message(self, format: str, *args: object) -> None:
            pass

        def do_GET(self) -> None:
            self._dispatch()

        def do_POST(self) -> None:
            self._dispatch()

        def do_PUT(self) -> None:
            self._dispatch()

        def do_PATCH(self) -> None:
            self._dispatch()

        def do_DELETE(self) -> None:
            self._dispatch()

        def _dispatch(self) -> None:
            parts = urlsplit(self.path)
            request = FakeRequest(
                self.command,
                parts.path,
                parse_qs(parts.query),
                {name.lower(): value for name, value in self.headers.items()},
                self.rfile.read(int(self.headers.get("Content-Length", 0))),
            )
            status, document, headers = fake._answer(request)
            payload = json.dumps(document).encode()
            self.send_response(status)
            content_type = "application/json" if status < 400 else "application/problem+json"
            self.send_header("Content-Type", content_type)
            self.send_header("Content-Length", str(len(payload)))
            for name, value in headers.items():
                self.send_header(name, value)
            self.end_headers()
            self.wfile.write(payload)

    return Handler
