"""A fake Proofline server for testing code that uses this SDK.

The clients already accept ``http://127.0.0.1`` as ``base_url``, so a test runs its
own code unchanged, with real HTTP and real parsing::

    with FakeProofline() as fake:
        review_id = fake.add_review(states=("RUNNING", "COMPLETED"))
        with ProoflineClient(TOKEN, base_url=fake.url) as client:
            outcome = client.wait_for_review(ORGANIZATION_ID, review_id)

It covers requesting a pull request review, reading it until it ends, and listing
reviews. Any other endpoint answers 404.
"""

from __future__ import annotations

import json
import re
import threading
from collections.abc import Sequence
from dataclasses import dataclass
from datetime import UTC, datetime, timedelta
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from types import TracebackType
from typing import Any, Self
from urllib.parse import parse_qs, urlsplit
from uuid import UUID, uuid4

from ._generated.models.customer_finding import CustomerFinding
from ._generated.models.customer_review_detail import CustomerReviewDetail
from ._generated.models.review_page import ReviewPage
from ._generated.models.run_now_response import RunNowResponse

__all__ = ["ORGANIZATION_ID", "REPOSITORY_ID", "TOKEN", "FakeProofline", "fake_finding"]

TOKEN = "pln_test_fake_proofline_token"
ORGANIZATION_ID = UUID("00000000-0000-4000-8000-00000000f001")
REPOSITORY_ID = UUID("00000000-0000-4000-8000-00000000f002")
_STATES = ("PENDING", "RUNNING", "COMPLETED", "INCOMPLETE", "FAILED", "STOPPED")
_COMMIT = re.compile(r"[0-9a-f]{40}")
_BASE_COMMIT = "b" * 40
_EPOCH = datetime(2026, 1, 1, tzinfo=UTC)
_REQUEST_PATH = re.compile(r"/v2/orgs/([^/]+)/repos/([^/]+)/pulls/(\d+)/reviews")
_READ_PATH = re.compile(r"/api/v1/organizations/([^/]+)/reviews(?:/([^/]+))?")
_LIST_PARAMETERS = frozenset(("repository", "limit", "cursor"))

Answer = tuple[int, dict[str, Any]]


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
    reads: int = 0

    def state(self) -> str:
        """The state of the latest read, or the first one before any read."""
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
            "trigger_origin": "MANUAL",
            "publication": "WITHHELD",
            "created_at": (_EPOCH + timedelta(seconds=self.sequence)).isoformat(),
            "repository_id": str(self.repository_id),
            "pull_request_number": self.pull_request_number,
            "run_number": self.run_number,
            "head_commit_sha": self.head_commit_sha,
        }

    def detail(self) -> dict[str, Any]:
        state = self.state()
        # A code assessment has no FAILED or STOPPED state: those end as INCOMPLETE.
        assessed = state if state in ("PENDING", "RUNNING", "COMPLETED") else "INCOMPLETE"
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
            "stoppable": state in ("PENDING", "RUNNING"),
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
    """A loopback server that answers review calls from the reviews you add."""

    def __init__(self) -> None:
        self.requests: list[tuple[str, str]] = []
        self._reviews: list[_Review] = []
        self._lock = threading.Lock()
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
        pull_request_number: int = 1,
        repository_id: UUID = REPOSITORY_ID,
        states: Sequence[str] = ("COMPLETED",),
        findings: Sequence[dict[str, Any]] = (),
        head_commit_sha: str = "a" * 40,
    ) -> UUID:
        """Add a run of a pull request review and return its ID.

        Each ``get_review`` returns the next of ``states`` and then repeats the last
        one. Listing shows the latest state read and does not advance it.
        """
        if not states or any(state not in _STATES for state in states):
            raise ValueError(f"states must be a nonempty sequence of {', '.join(_STATES)}.")
        if not _COMMIT.fullmatch(head_commit_sha):
            raise ValueError("head_commit_sha must be 40 lowercase hexadecimal characters.")
        with self._lock:
            previous = self._latest(repository_id, pull_request_number)
            review = _Review(
                id=uuid4(),
                assessment_id=uuid4(),
                repository_id=repository_id,
                pull_request_number=pull_request_number,
                run_number=previous.run_number + 1 if previous else 1,
                states=tuple(states),
                findings=[_checked(finding) for finding in findings],
                head_commit_sha=head_commit_sha,
                sequence=len(self._reviews),
            )
            # The generated model rejects a document the real client could not read.
            CustomerReviewDetail.from_dict(review.detail())
            self._reviews.append(review)
        return review.id

    def _latest(self, repository_id: UUID, pull_request_number: int) -> _Review | None:
        key = (repository_id, pull_request_number)
        for review in reversed(self._reviews):
            if (review.repository_id, review.pull_request_number) == key:
                return review
        return None

    def _answer(self, method: str, target: str, authorization: str | None) -> Answer:
        parts = urlsplit(target)
        with self._lock:
            self.requests.append((method, parts.path))
            if authorization != f"Bearer {TOKEN}":
                return _problem(401, "Use proofline.testing.TOKEN with the fake server.")
            if method == "POST" and (match := _REQUEST_PATH.fullmatch(parts.path)):
                return self._request(match[1], match[2], int(match[3]))
            if method == "GET" and (match := _READ_PATH.fullmatch(parts.path)):
                if match[1] != str(ORGANIZATION_ID):
                    return _problem(404, "Use proofline.testing.ORGANIZATION_ID.")
                if match[2]:
                    return self._read(match[2])
                return self._list(parse_qs(parts.query))
        return _problem(404, f"The fake server does not cover {method} {parts.path}.")

    def _request(self, organization: str, repository: str, number: int) -> Answer:
        review = self._latest(UUID(repository), number)
        if organization != str(ORGANIZATION_ID) or review is None:
            return _problem(404, "Add a review for this pull request with add_review first.")
        response = RunNowResponse(
            automatic_reviews_paused=False,
            existing=True,
            review_id=review.id,
            run_number=review.run_number,
        )
        return 200, response.to_dict()

    def _read(self, review_id: str) -> Answer:
        for review in self._reviews:
            if str(review.id) == review_id:
                review.reads += 1
                return 200, review.detail()
        return _problem(404, "No review has this ID.")

    def _list(self, query: dict[str, list[str]]) -> Answer:
        unsupported = sorted(set(query) - _LIST_PARAMETERS)
        if unsupported:
            return _problem(400, f"The fake server does not filter by {', '.join(unsupported)}.")
        # Like the hosted list: the latest run of each pull request, newest first.
        latest = {
            (review.repository_id, review.pull_request_number): review for review in self._reviews
        }
        reviews = sorted(latest.values(), key=lambda review: review.sequence, reverse=True)
        if "repository" in query:
            reviews = [
                review for review in reviews if str(review.repository_id) == query["repository"][0]
            ]
        # The cursor is the last sequence served, so a new review does not repeat one.
        if "cursor" in query:
            if not query["cursor"][0].isdecimal():
                return _problem(400, "The fake server did not issue this cursor.")
            reviews = [review for review in reviews if review.sequence < int(query["cursor"][0])]
        limit = int(query.get("limit", ["50"])[0])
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


def _problem(status: int, detail: str) -> Answer:
    return status, {"type": "about:blank", "title": detail, "status": status, "detail": detail}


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
            # Drain the body so the connection can be reused.
            self.rfile.read(int(self.headers.get("Content-Length", 0)))
            status, document = fake._answer(
                self.command, self.path, self.headers.get("Authorization")
            )
            payload = json.dumps(document).encode()
            self.send_response(status)
            content_type = "application/json" if status < 400 else "application/problem+json"
            self.send_header("Content-Type", content_type)
            self.send_header("Content-Length", str(len(payload)))
            self.end_headers()
            self.wfile.write(payload)

    return Handler
