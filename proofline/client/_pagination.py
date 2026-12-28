"""Cursor, page-limit and repeated-read policy shared by both clients."""

from __future__ import annotations

from .. import _transport
from .._generated.models.review_page import ReviewPage
from .._transport import ProoflineError
from ..exports import ExportPage


def _next_cursor(page: ReviewPage, seen: set[str]) -> str | None:
    if not isinstance(page.truncated, bool):
        raise _transport.invalid_response()
    if not page.truncated:
        if isinstance(page.next_cursor, str) and page.next_cursor:
            raise _transport.invalid_response()
        return None
    cursor = page.next_cursor
    if not isinstance(cursor, str) or not cursor or cursor in seen:
        raise ProoflineError(
            0,
            "urn:proofline:sdk:invalid-pagination",
            "The review page has no new continuation cursor.",
        )
    seen.add(cursor)
    return cursor


_LOST_CONNECTION = "urn:proofline:sdk:transport-unavailable"
_LOST_CONNECTION_LIMIT = 3


def _read_again(error: ProoflineError, timeout: float, lost: int) -> bool:
    # A review read can be repeated, so a lost connection is polled again while
    # the wait has budget. A few in a row are tolerated; a persistent failure,
    # such as a host that never resolves, still raises.
    return timeout > 0 and error.type == _LOST_CONNECTION and lost < _LOST_CONNECTION_LIMIT


def _retry_after(error: ProoflineError) -> float:
    # The next read waits at least as long as a cut-off 429 or 503 asked.
    if isinstance(error, _transport.RetryableBodyLost) and error.retry_after is not None:
        return error.retry_after
    return 0.0


def _export_retry_delay(error: ProoflineError, lost: int) -> float | None:
    """Seconds before the same export page is read again, or None to raise the error."""
    if error.type != _LOST_CONNECTION or lost >= _LOST_CONNECTION_LIMIT:
        return None
    delay = max(float(2**lost), _retry_after(error))
    return delay if delay <= 60 else None


def _pagination_limit(detail: str) -> ProoflineError:
    return ProoflineError(0, "urn:proofline:sdk:pagination-limit", detail)


def _review_item_limit(max_items: int) -> ProoflineError:
    return _pagination_limit(
        f"Review pagination stopped at max_items={max_items} with more reviews remaining."
    )


def _review_page_limit(max_pages: int) -> ProoflineError:
    return _pagination_limit(
        f"Review pagination stopped at max_pages={max_pages} with more pages remaining."
    )


def _export_pages_exhausted(max_pages: int) -> ProoflineError:
    return _pagination_limit(
        f"Export pagination stopped at max_pages={max_pages} with a cursor remaining; "
        "pass the last page's next_cursor as cursor= to resume."
    )


def _export_next_cursor(page: ExportPage, seen: set[str]) -> str | None:
    cursor = page.next_cursor
    if cursor is None:
        return None
    if not cursor or cursor in seen:
        raise ProoflineError(
            0,
            "urn:proofline:sdk:invalid-pagination",
            "The export page has no new continuation cursor.",
        )
    seen.add(cursor)
    return cursor
