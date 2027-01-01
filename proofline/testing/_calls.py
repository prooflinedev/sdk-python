"""The review endpoints the fake answers by itself.

A table maps method and path to one handler each: request, list, history, one
run, get, stop and rerun. Anything else answers 404.
"""

from __future__ import annotations

import re
from collections.abc import Callable
from urllib.parse import unquote

from .._generated.models.rerun_response import RerunResponse
from .._generated.models.run_now_response import RunNowResponse
from .._generated.models.stop_response import StopResponse
from ._page import page
from ._review import ACTIVE, EPOCH, Review
from ._store import ReviewStore
from ._wire import ORGANIZATION_ID, Answer, FakeRequest, problem

_ORGANIZATION = r"/api/v1/organizations/(?P<organization>[^/]+)/reviews"
_PULL_REQUEST = _ORGANIZATION + r"/pr/(?P<repository>[^/]+)/(?P<number>\d+)"
_ONE_REVIEW = _ORGANIZATION + r"/(?P<review>[^/]+)"
_REQUEST = (
    r"/v2/orgs/(?P<organization>[^/]+)/repos/(?P<repository>[^/]+)"
    r"/pulls/(?P<number>\d+)/reviews"
)

Parts = dict[str, str]
Call = Callable[[Parts, FakeRequest], Answer]


class ReviewCalls:
    def __init__(self, store: ReviewStore) -> None:
        self._store = store
        self._calls: tuple[tuple[str, re.Pattern[str], Call], ...] = (
            ("POST", re.compile(_REQUEST), self._request),
            ("GET", re.compile(_ORGANIZATION), self._list),
            ("GET", re.compile(_PULL_REQUEST), self._history),
            ("GET", re.compile(_PULL_REQUEST + r"/runs/(?P<run>\d+)"), self._run),
            ("GET", re.compile(_ONE_REVIEW), self._get),
            ("POST", re.compile(_ONE_REVIEW + "/stop"), self._stop),
            ("POST", re.compile(_ONE_REVIEW + "/rerun"), self._rerun),
        )

    def answer(self, request: FakeRequest) -> Answer:
        for method, pattern, call in self._calls:
            match = pattern.fullmatch(request.path)
            if match and method == request.method:
                return self._in_organization(call, match.groupdict(), request)
        return problem(404, f"The fake server does not cover {request.method} {request.path}.")

    def _in_organization(self, call: Call, parts: Parts, request: FakeRequest) -> Answer:
        if parts["organization"] != str(ORGANIZATION_ID):
            return problem(404, "Use fake.organization_id.")
        return call(parts, request)

    def _request(self, parts: Parts, request: FakeRequest) -> Answer:
        runs = self._store.runs(parts["repository"], int(parts["number"]))
        if not runs:
            return problem(404, "Add a review for this pull request with add_review first.")
        response = RunNowResponse(
            automatic_reviews_paused=False,
            existing=True,
            review_id=runs[-1].id,
            run_number=runs[-1].run_number,
        )
        return 200, response.to_dict()

    def _list(self, parts: Parts, request: FakeRequest) -> Answer:
        return page(self._store.latest(), request.query)

    def _history(self, parts: Parts, request: FakeRequest) -> Answer:
        runs = self._store.history(unquote(parts["repository"]), int(parts["number"]))
        return page(runs, request.query)

    def _run(self, parts: Parts, request: FakeRequest) -> Answer:
        wanted = request.query.get("repository")
        for review in self._store.history(unquote(parts["repository"]), int(parts["number"])):
            in_repository = wanted is None or str(review.spec.repository_id) == wanted[0]
            if in_repository and review.run_number == int(parts["run"]):
                return _read(review)
        return problem(404, "This pull request has no such run.")

    def _get(self, parts: Parts, request: FakeRequest) -> Answer:
        review = self._store.find(parts["review"])
        return _read(review) if review else _unknown_review()

    def _stop(self, parts: Parts, request: FakeRequest) -> Answer:
        review = self._store.find(parts["review"])
        if review is None:
            return _unknown_review()
        # Judged by the state the client last saw, not by the next scripted one.
        if review.state() not in ACTIVE:
            return problem(409, "Only a pending or running review can be stopped.")
        review.stopped = True
        document = {
            "review_id": str(review.id),
            "status": "STOPPED",
            "stopped_at": EPOCH.isoformat(),
            "stopped_by": {"github_user_id": 1, "login": "fake-proofline"},
        }
        return 200, StopResponse.from_dict(document).to_dict()

    def _rerun(self, parts: Parts, request: FakeRequest) -> Answer:
        review = self._store.find(parts["review"])
        if review is None:
            return _unknown_review()
        if review.state() in ACTIVE:
            return problem(409, "An active review cannot be rerun.")
        new = self._store.add(review.spec, trigger_origin="RERUN")
        response = RerunResponse(
            public_key=f"rev_{new.id.hex}",
            review_id=new.id,
            pull_request_number=new.spec.pull_request,
            repository_name=new.spec.repository,
            run_number=new.run_number,
        )
        return 200, response.to_dict()


def _read(review: Review) -> Answer:
    """A read moves the review to its next scripted state."""
    review.reads += 1
    return 200, review.detail()


def _unknown_review() -> Answer:
    return problem(404, "No review has this ID.")
