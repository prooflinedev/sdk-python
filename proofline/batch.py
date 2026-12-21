"""Request reviews for several pull requests without one refusal ending the rest.

A loop over `request_review` serializes every round trip and stops at the first
refusal, so a change set that holds one pull request without a linked
environment leaves the pull requests after it unreviewed. The helpers here fan
the requests out with a fixed number in flight, keep the outcomes in the order
the caller gave them, and report what happened to each one.
"""

from __future__ import annotations

from collections.abc import Sequence
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from typing import TYPE_CHECKING, Literal
from uuid import UUID

from anyio import CapacityLimiter, create_task_group

from ._generated.models.run_now_mode import RunNowMode
from ._generated.models.run_now_request import RunNowRequest
from ._generated.types import UNSET, Unset
from ._transport import ProoflineError

if TYPE_CHECKING:
    from .client import AsyncProoflineClient, ProoflineClient

ReviewRequestStatus = Literal["REQUESTED", "EXISTING", "REFUSED", "FAILED"]


@dataclass(frozen=True)
class ReviewRequest:
    """One pull request to request a review of."""

    repository_id: UUID
    pull_request_number: int


@dataclass(frozen=True)
class ReviewRequestOutcome:
    """What one request in a batch produced.

    status is REQUESTED when this batch started a review, EXISTING when the
    pull request's live head already carried one, REFUSED when the server
    answered with a problem that names what to change, and FAILED when no
    verdict arrived, such as a timeout, a dropped connection or an unreadable
    response. A refused or failed outcome carries the error; a requested or
    existing one carries the review and its run number.
    """

    request: ReviewRequest
    status: ReviewRequestStatus
    review_id: UUID | None = None
    run_number: int | None = None
    error: ProoflineError | None = None


def _checked(requests: Sequence[ReviewRequest], concurrency: int) -> tuple[ReviewRequest, ...]:
    """Validate a batch before it spends a request.

    A batch that repeats one pull request, names a number below one, or asks for
    a concurrency the pool cannot run is a caller error, so it is refused before
    any review starts rather than after some of them have.
    """
    targets = tuple(requests)
    if not targets:
        raise ValueError("Give at least one review request.")
    if not isinstance(concurrency, int) or isinstance(concurrency, bool) or concurrency < 1:
        raise ValueError("The concurrency must be a positive integer.")
    seen: set[tuple[UUID, int]] = set()
    for target in targets:
        if not isinstance(target, ReviewRequest):
            raise ValueError("Each review request needs a repository ID and a pull request number.")
        if target.pull_request_number < 1:
            raise ValueError("The pull request number must be one or more.")
        key = (target.repository_id, target.pull_request_number)
        if key in seen:
            raise ValueError(
                "Each pull request appears once in a batch: not the same repository and number."
            )
        seen.add(key)
    return targets


def _body(mode: RunNowMode | Unset) -> RunNowRequest | Unset:
    """The request body the batch sends, carrying the caller's reuse mode."""
    return UNSET if isinstance(mode, Unset) else RunNowRequest(mode=mode)


def _settled(
    target: ReviewRequest, review_id: UUID, run_number: int, existing: bool
) -> ReviewRequestOutcome:
    """A request that produced a review: one this batch started, or one already there."""
    return ReviewRequestOutcome(
        target, "EXISTING" if existing else "REQUESTED", review_id, run_number, None
    )


def _failure(target: ReviewRequest, error: ProoflineError) -> ReviewRequestOutcome:
    """A request that produced no review: a refusal, or a failure with no verdict."""
    return ReviewRequestOutcome(
        target, "FAILED" if error.status == 0 else "REFUSED", None, None, error
    )


def request_reviews(
    client: ProoflineClient,
    organization_id: UUID,
    requests: Sequence[ReviewRequest],
    *,
    concurrency: int = 4,
    mode: RunNowMode | Unset = UNSET,
) -> list[ReviewRequestOutcome]:
    """Request each review with at most `concurrency` requests in flight.

    The outcomes come back in the order of `requests`, one per request, whether
    it started a review, found one, was refused or failed.
    """
    targets = _checked(requests, concurrency)
    payload = _body(mode)
    with ThreadPoolExecutor(max_workers=concurrency, thread_name_prefix="proofline-batch") as pool:
        futures = [
            pool.submit(_one, client, organization_id, target, payload) for target in targets
        ]
        return [future.result() for future in futures]


def _one(
    client: ProoflineClient,
    organization_id: UUID,
    target: ReviewRequest,
    payload: RunNowRequest | Unset,
) -> ReviewRequestOutcome:
    try:
        response = client.request_review(
            organization_id, target.repository_id, target.pull_request_number, body=payload
        )
    except ProoflineError as error:
        return _failure(target, error)
    return _settled(target, response.review_id, response.run_number, response.existing)


async def async_request_reviews(
    client: AsyncProoflineClient,
    organization_id: UUID,
    requests: Sequence[ReviewRequest],
    *,
    concurrency: int = 4,
    mode: RunNowMode | Unset = UNSET,
) -> list[ReviewRequestOutcome]:
    """Request each review with at most `concurrency` requests in flight.

    The limiter holds at most `concurrency` tasks inside a request, so the
    endpoint sees no more than that many reviews starting at once. The batch
    runs on asyncio and Trio alike, and the outcomes keep the order of
    `requests`.
    """
    targets = _checked(requests, concurrency)
    payload = _body(mode)
    outcomes: list[ReviewRequestOutcome | None] = [None] * len(targets)
    limiter = CapacityLimiter(concurrency)

    async def run(index: int, target: ReviewRequest) -> None:
        async with limiter:
            try:
                response = await client.request_review(
                    organization_id,
                    target.repository_id,
                    target.pull_request_number,
                    body=payload,
                )
            except ProoflineError as error:
                outcomes[index] = _failure(target, error)
            else:
                outcomes[index] = _settled(
                    target, response.review_id, response.run_number, response.existing
                )

    async with create_task_group() as group:
        for index, target in enumerate(targets):
            group.start_soon(run, index, target)
    return [result for result in outcomes if result is not None]
