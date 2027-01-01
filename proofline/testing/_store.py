"""The review runs the server holds, in the order they were added.

It numbers the runs of each pull request and answers the lookups: by ID, by
repository and pull request, and the latest run of each.
"""

from __future__ import annotations

from uuid import uuid4

from .._generated.models.customer_review_detail import CustomerReviewDetail
from ._review import Review
from ._spec import ReviewSpec


class ReviewStore:
    def __init__(self) -> None:
        self._reviews: list[Review] = []

    def add(self, spec: ReviewSpec, trigger_origin: str = "MANUAL") -> Review:
        self._check_name(spec)
        review = Review(
            id=uuid4(),
            assessment_id=uuid4(),
            spec=spec,
            run_number=len(self.runs(str(spec.repository_id), spec.pull_request)) + 1,
            sequence=len(self._reviews),
            trigger_origin=trigger_origin,
        )
        # The generated model rejects a document the real client could not read.
        CustomerReviewDetail.from_dict(review.detail())
        self._reviews.append(review)
        return review

    def find(self, review_id: str) -> Review | None:
        return next((review for review in self._reviews if str(review.id) == review_id), None)

    def runs(self, repository_id: str, pull_request: int) -> list[Review]:
        """Runs by repository ID, compared as text so a malformed ID matches nothing."""
        return [
            review
            for review in self._reviews
            if (str(review.spec.repository_id), review.spec.pull_request)
            == (repository_id, pull_request)
        ]

    def history(self, repository: str, pull_request: int) -> list[Review]:
        """Runs by repository name, as the pull request history calls ask for them."""
        return [
            review
            for review in self._reviews
            if (review.spec.repository, review.spec.pull_request) == (repository, pull_request)
        ]

    def latest(self) -> list[Review]:
        """The latest run of each pull request."""
        return list(
            {
                (review.spec.repository_id, review.spec.pull_request): review
                for review in self._reviews
            }.values()
        )

    def _check_name(self, spec: ReviewSpec) -> None:
        for review in self._reviews:
            same_name = review.spec.repository == spec.repository
            if same_name != (review.spec.repository_id == spec.repository_id):
                raise ValueError("Each repository_id needs one repository name of its own.")
