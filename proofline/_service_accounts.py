"""Join a service account inventory that the API splits across pages."""

from __future__ import annotations

from uuid import UUID

from ._generated.models.service_account_inventory_item import ServiceAccountInventoryItem
from ._generated.models.service_account_inventory_page import ServiceAccountInventoryPage
from ._generated.types import Unset
from ._transport import ProoflineError, invalid_response


def page_limits(page_size: int, max_pages: int) -> None:
    if (
        isinstance(page_size, bool)
        or not isinstance(page_size, int)
        or not 1 <= page_size <= 100
        or isinstance(max_pages, bool)
        or not isinstance(max_pages, int)
        or not 1 <= max_pages <= 1_000
    ):
        raise ValueError("Service account pagination requires page_size 1..100, max_pages 1..1000.")


def _invalid_pagination(detail: str) -> ProoflineError:
    return ProoflineError(0, "urn:proofline:sdk:invalid-pagination", detail)


class Inventory:
    """Accounts arrive in ascending ID order, and only the last account on a page
    can continue on the next one. An account is complete once a later account or
    the last page follows it, so it is held back until then.
    """

    def __init__(self) -> None:
        self._pending: ServiceAccountInventoryItem | None = None
        self._seen: set[str] = set()

    def next_cursor(self, page: ServiceAccountInventoryPage) -> str | None:
        cursor = page.next_cursor
        # The field is null or absent on the last page.
        if cursor is None or isinstance(cursor, Unset):
            return None
        if not isinstance(cursor, str):
            raise invalid_response()
        if not cursor or cursor in self._seen:
            raise _invalid_pagination("The service account page has no new continuation cursor.")
        self._seen.add(cursor)
        return cursor

    def add(self, page: ServiceAccountInventoryPage) -> list[ServiceAccountInventoryItem]:
        """Return the accounts this page completes; the last one may still continue."""
        complete: list[ServiceAccountInventoryItem] = []
        for position, item in enumerate(page.items):
            pending = self._pending
            if position == 0 and pending is not None and item.id == pending.id:
                if item.name != pending.name or item.enabled != pending.enabled:
                    raise _invalid_pagination(
                        "A service account changed between pages; read the inventory again."
                    )
                pending.keys.extend(item.keys)
                pending.repository_grants.extend(item.repository_grants)
                _check(pending)
                continue
            if pending is not None:
                if item.id <= pending.id:
                    raise _invalid_pagination("Service accounts are not in ascending ID order.")
                complete.append(pending)
            _check(item)
            self._pending = item
        return complete

    def finish(self) -> list[ServiceAccountInventoryItem]:
        pending, self._pending = self._pending, None
        return [] if pending is None else [pending]


def _ascending(values: list[UUID]) -> bool:
    return all(earlier < later for earlier, later in zip(values, values[1:], strict=False))


def _check(account: ServiceAccountInventoryItem) -> None:
    # Keys come in ascending key ID order and grants in ascending repository ID
    # order, so a key or repository that repeats or goes backwards, on one page
    # or where two pages meet, means the pages overlap or the inventory changed
    # between them. Joining them would report access the account no longer has,
    # such as both a revoked READ grant and its replacement WRITE grant.
    if not _ascending([key.id for key in account.keys]) or not _ascending(
        [grant.repository_id for grant in account.repository_grants]
    ):
        raise _invalid_pagination(
            "Service account keys or repository grants repeat or are out of order."
        )
