"""Waiting for a recorded review outcome for the synchronous client."""

from __future__ import annotations

from time import sleep
from uuid import UUID

from ... import _transport
from ..._generated.models.customer_review_detail import CustomerReviewDetail
from ..._transport import ProoflineError, path_uuid
from ...outcomes import ReviewOutcome, outcome
from .._pagination import _read_again, _retry_after
from .._validation import _finite_seconds, _head_commit, _review_url
from .reviews import ReviewMethods


class WaitMethods(ReviewMethods):
    def wait_for_review(
        self,
        organization_id: UUID | str,
        review_id: UUID | str,
        *,
        timeout: float = 300,
        head_commit_sha: str | None = None,
    ) -> ReviewOutcome:
        """Wait for recorded review completion or return TIMED_OUT.

        A name lookup still running at the deadline returns TIMED_OUT; it never
        reports completion.

        head_commit_sha holds the outcome to that commit. A review pinned to
        another head ends the wait on that read and is never COMPLETED.

        A read whose connection is lost is repeated at the next poll, up to three
        times in a row; a fourth raises ProoflineError with type
        urn:proofline:sdk:transport-unavailable. A lost 429 or 503 body keeps its
        Retry-After: the next read waits at least that long, and a Retry-After
        that would reach the deadline returns TIMED_OUT. A wait with timeout=0
        reads once.
        """

        if not _finite_seconds(timeout) or timeout < 0:
            raise ValueError("The review timeout must be a finite nonnegative number of seconds.")
        _head_commit(head_commit_sha)
        organization_id = path_uuid("organization_id", organization_id)
        review_id = path_uuid("review_id", review_id)
        url = _review_url(self._base_url, organization_id, review_id)
        last: CustomerReviewDetail | None = None
        interval = 5.0
        lost = 0
        with _transport.review_wait_budget(timeout):
            while timeout == 0 or (_transport.remaining() or 0) > 0:
                try:
                    last = self.get_review(organization_id, review_id)
                except _transport.RetryDeadlineExceeded:
                    break
                except ProoflineError as error:
                    if (
                        timeout > 0
                        and error.type == "urn:proofline:sdk:timeout"
                        and (_transport.remaining() or 0) <= 0.001
                    ):
                        break
                    if not _read_again(error, timeout, lost):
                        raise
                    lost += 1
                    hold = _retry_after(error)
                else:
                    lost = 0
                    hold = 0.0
                    result = outcome(
                        last, url, review_id=review_id, head_commit_sha=head_commit_sha
                    )
                    if result is not None:
                        return result
                budget = _transport.remaining()
                # A Retry-After that reaches the deadline ends the wait without sleeping.
                if timeout == 0 or not budget or hold >= budget:
                    break
                sleep(min(max(interval, hold), budget))
                interval = min(60, interval * 2)
            timed_out = outcome(
                last, url, "TIMED_OUT", review_id=review_id, head_commit_sha=head_commit_sha
            )
            return timed_out or ReviewOutcome("TIMED_OUT", url)
