"""A page of the review list.

Filtering by repository, newest first, ``limit`` and ``cursor``. Parameters the
fake does not support answer 400, so a test never passes on an ignored filter.
"""

from __future__ import annotations

from .._generated.models.review_page import ReviewPage
from ._review import Review
from ._wire import Answer, problem

_PARAMETERS = frozenset(("repository", "limit", "cursor"))

Query = dict[str, list[str]]


def page(reviews: list[Review], query: Query) -> Answer:
    refusal = _refusal(query)
    if refusal:
        return problem(400, refusal)
    matching = _matching(reviews, query)
    served = matching[: int(query.get("limit", ["50"])[0])]
    truncated = len(matching) > len(served)
    document = {
        "items": [review.summary() for review in served],
        "filters": {"repositories": [], "environments": [], "authors": []},
        "truncated": truncated,
        "next_cursor": str(served[-1].sequence) if truncated else None,
    }
    return 200, ReviewPage.from_dict(document).to_dict()


def _refusal(query: Query) -> str | None:
    unsupported = sorted(set(query) - _PARAMETERS)
    if unsupported:
        return f"The fake server does not filter by {', '.join(unsupported)}."
    if not query.get("cursor", ["0"])[0].isdecimal():
        return "The fake server did not issue this cursor."
    limit = query.get("limit", ["50"])[0]
    if not limit.isdecimal() or int(limit) < 1:
        return "limit must be a positive number."
    return None


def _matching(reviews: list[Review], query: Query) -> list[Review]:
    """Newest first. The cursor is the last sequence served, so a new run repeats none."""
    newest_first = sorted(reviews, key=lambda review: review.sequence, reverse=True)
    if "repository" in query:
        newest_first = [
            review
            for review in newest_first
            if str(review.spec.repository_id) == query["repository"][0]
        ]
    if "cursor" in query:
        cursor = int(query["cursor"][0])
        newest_first = [review for review in newest_first if review.sequence < cursor]
    return newest_first
