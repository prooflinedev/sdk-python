"""summarize_spend: bounded spend totals, cutoff handling, and refusal of partial results."""

from __future__ import annotations

import json
from typing import Any

import pytest

from proofline import ProoflineError
from tests.test_http import MODES, ORG, Reply, Request, Server, call, session


def spend_row(**overrides: Any) -> dict[str, Any]:
    row = {
        "dataset_version": 1,
        "account_kind": "DEPLOYMENT",
        "day": "2026-10-02T00:00:00Z",
        "debits": 2,
        "microcredits": 1_500_000,
        "free_review_microcredits": 0,
        "organization_microcredits": 1_000_000,
        "own_key_microcredits": 500_000,
        "plan_microcredits": 0,
    }
    row.update(overrides)
    return row


def spend_page(rows: list[dict[str, Any]], cursor: str | None, settled: str) -> Reply:
    body = "".join(json.dumps(row) + "\n" for row in rows).encode()
    headers = {
        "Content-Type": "application/x-ndjson",
        "X-Proofline-Export-Version": "1",
        "X-Proofline-Export-Settled-Until": settled,
    }
    if cursor is not None:
        headers["X-Proofline-Export-Next-Cursor"] = cursor
    return Reply(body=body, headers=headers)


@MODES
async def test_summarize_spend_sums_pages_and_reports_cutoff(mode: str) -> None:
    settled = "2026-10-25T00:00:00Z"

    def respond(request: Request, index: int) -> Reply:
        if index == 0:
            rows = [
                spend_row(),
                spend_row(
                    debits=1,
                    microcredits=2_500_000,
                    organization_microcredits=2_500_000,
                    own_key_microcredits=0,
                ),
            ]
            return spend_page(rows, "next", settled)
        return spend_page(
            [
                spend_row(
                    debits=3,
                    microcredits=4_000_000,
                    organization_microcredits=4_000_000,
                    own_key_microcredits=0,
                )
            ],
            None,
            settled,
        )

    with Server(respond) as server:
        async with session(mode, server.url) as client:
            summary = await call(
                client,
                "summarize_spend",
                ORG,
                from_time="2026-10-01T00:00:00Z",
                to_time="2026-10-25T00:00:00Z",
            )
    assert summary.debits == 6
    assert summary.microcredits == 8_000_000
    assert summary.own_key_microcredits == 500_000
    assert summary.credit_microcredits == 7_500_000
    assert summary.organization_microcredits == 7_500_000
    assert summary.free_review_microcredits == 0
    assert summary.plan_microcredits == 0
    assert summary.settled_until == settled
    assert summary.pages == 2


@MODES
async def test_summarize_spend_keeps_cutoff_when_export_is_empty(mode: str) -> None:
    settled = "2026-10-25T00:00:00Z"

    def respond(request: Request, index: int) -> Reply:
        return spend_page([], None, settled)

    with Server(respond) as server:
        async with session(mode, server.url) as client:
            summary = await call(
                client,
                "summarize_spend",
                ORG,
                from_time="2026-10-01T00:00:00Z",
                to_time="2026-10-25T00:00:00Z",
            )
    assert summary.debits == 0
    assert summary.microcredits == 0
    assert summary.credit_microcredits == 0
    assert summary.settled_until == settled
    assert summary.pages == 1


@MODES
@pytest.mark.parametrize("failure", ["cutoff", "funding", "amount"])
async def test_summarize_spend_refuses_partial_totals(mode: str, failure: str) -> None:
    def respond(request: Request, index: int) -> Reply:
        if failure == "cutoff" and index > 0:
            return spend_page([spend_row()], None, "2026-10-26T00:00:00Z")
        rows = [spend_row()]
        if failure == "funding":
            rows = [spend_row(plan_microcredits=1)]
        if failure == "amount":
            rows = [spend_row(microcredits="1500000")]
        return spend_page(rows, "next", "2026-10-25T00:00:00Z")

    with Server(respond) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as caught:
                await call(
                    client,
                    "summarize_spend",
                    ORG,
                    from_time="2026-10-01T00:00:00Z",
                    to_time="2026-10-25T00:00:00Z",
                    max_pages=3,
                )
    expected = (
        "urn:proofline:sdk:unsettled-export"
        if failure == "cutoff"
        else "urn:proofline:sdk:invalid-response"
    )
    assert caught.value.type == expected
