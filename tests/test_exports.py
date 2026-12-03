from __future__ import annotations

import copy
import csv
import io
import json
from collections.abc import Callable
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from typing import Any
from urllib.parse import parse_qs, urlsplit

import httpx2
import pytest

from proofline import ProoflineError
from proofline._transport import MAX_RESPONSE_BYTES
from proofline.exports import decode_export
from proofline.finding_outcomes import finding_outcome_group

from .fixtures import ORG
from .http_server import Reply, Request, Server
from .test_http import MODES, session


def response(text: str) -> httpx2.Response:
    return httpx2.Response(
        200,
        content=text.encode(),
        headers={
            "Content-Type": "text/csv",
            "X-Proofline-Export-Version": "1",
            "X-Proofline-Export-Settled-Until": "2026-11-16T00:00:00Z",
        },
    )


@pytest.mark.parametrize("size", [131_072, 131_073, 150_000])
def test_large_csv_field_preserved(size: int) -> None:
    claim = 'é, "quoted"\r\n' + "x" * size
    stream = io.StringIO(newline="")
    writer = csv.writer(stream)
    writer.writerow(["dataset_version", "claim"])
    writer.writerow(["1", claim])
    text = stream.getvalue()
    page = decode_export(response(text), "csv", "reviews")
    assert page.rows == [{"dataset_version": "1", "claim": claim}]
    assert page.text == text


@pytest.mark.parametrize("extra", [0, 1])
def test_csv_response_byte_bound(extra: int) -> None:
    prefix = "dataset_version,claim\n1,"
    text = prefix + "x" * (MAX_RESPONSE_BYTES - len(prefix) + extra)
    if extra:
        with pytest.raises(ProoflineError, match="HTTP 200") as caught:
            decode_export(response(text), "csv", "reviews")
        assert caught.value.type == "urn:proofline:sdk:invalid-response"
    else:
        assert len(decode_export(response(text), "csv", "reviews").rows[0]["claim"]) == (
            MAX_RESPONSE_BYTES - len(prefix)
        )


@pytest.mark.parametrize(
    "text",
    [
        "",
        'dataset_version,claim\n1,"unfinished',
        'dataset_version,claim\n1,"closed"junk',
        "dataset_version,claim,claim\n1,a,b",
        "dataset_version,claim\n1",
        "dataset_version,claim\n1,a,b",
        "dataset_version,claim\n\n",
    ],
)
def test_invalid_csv_retains_typed_error(text: str) -> None:
    with pytest.raises(ProoflineError) as caught:
        decode_export(response(text), "csv", "reviews")
    assert caught.value.type == "urn:proofline:sdk:invalid-response"
    assert caught.value.status == 200


def test_csv_parser_matches_standard_dialect() -> None:
    from proofline._csv import parse_csv

    # Exhaust short combinations to exercise transitions, including malformed quoting.
    samples = ("".join(chars) for length in range(6) for chars in product('a,"\r\n', repeat=length))
    for text in samples:
        try:
            expected = list(csv.reader(io.StringIO(text, newline=""), strict=True))
        except csv.Error:
            with pytest.raises(ValueError):
                parse_csv(text)
        else:
            assert parse_csv(text) == expected, repr(text)
    for text in ['a,"é,\r\n""quote""",\r\n', "a,b\r1,2", 'a,""', "a,b\n"]:
        assert parse_csv(text) == list(csv.reader(io.StringIO(text, newline=""), strict=True))


def test_concurrent_decoding_preserves_global_csv_limit() -> None:
    before = csv.field_size_limit()

    def decode(index: int) -> str:
        if index % 2:
            with pytest.raises(ProoflineError):
                decode_export(response('dataset_version,claim\n1,"unfinished'), "csv", "reviews")
        else:
            text = "dataset_version,claim\n1," + "x" * 150_000
            assert decode_export(response(text), "csv", "reviews")
        return str(csv.field_size_limit())

    with ThreadPoolExecutor(max_workers=4) as pool:
        assert set(pool.map(decode, range(12))) == {str(before)}
    assert csv.field_size_limit() == before


HUMAN = ("FIXED", "CONFIRMED", "ACCEPTED_RISK", "DISMISSED")


def outcome_row(
    key: str, name: str, outcomes: dict[str, int], code_changed: int, post_merge: dict[str, int]
) -> dict[str, Any]:
    def drilldown(selector: str, outcome: str | None = None, post: str | None = None) -> Any:
        return {"selector": selector, "outcome": outcome, "post_merge": post, "group_key": key}

    return {
        "dataset_version": 1,
        "organization_id": str(ORG),
        "from": "2026-10-01T00:00:00Z",
        "to": "2026-10-25T00:00:00Z",
        "group_by": "repository",
        "key": key,
        "name": name,
        "published": sum(outcomes.values()),
        "external_validation_denominator": sum(outcomes[outcome] for outcome in HUMAN),
        "outcomes": [
            {
                "outcome": outcome,
                "count": count,
                "validation_sources": {
                    "console": count if outcome in HUMAN else 0,
                    "github_reply": 0,
                    "proofline": count if outcome == "ALREADY_COVERED" else 0,
                },
                "drilldown": drilldown("outcome", outcome),
            }
            for outcome, count in outcomes.items()
        ],
        "code_changed": {"count": code_changed, "drilldown": drilldown("code_changed")},
        "post_merge": {
            "judged": sum(post_merge.values()),
            "outcomes": [
                {
                    "outcome": outcome,
                    "count": count,
                    "drilldown": drilldown("post_merge", post=outcome),
                }
                for outcome, count in post_merge.items()
            ],
        },
        "limitations": [
            "Some older findings have no verified publication date and are outside these counts.",
            "Deployment findings have no recurring finding identity and are outside these counts.",
        ],
    }


# Rows rebuilt from the counts of the two example rows in https://proofline.sh/docs/exports.
# Keys and validation sources are simplified; only the counts match the docs.
PAYMENTS = outcome_row(
    "payments",
    "example/payments",
    {
        "FIXED": 3,
        "CONFIRMED": 1,
        "ACCEPTED_RISK": 1,
        "DISMISSED": 1,
        "ALREADY_COVERED": 2,
        "NO_RECORDED_OUTCOME": 4,
    },
    5,
    {"ADDRESSED": 2, "NOT_ADDRESSED": 1, "INCOMPLETE": 0},
)
WEB = outcome_row(
    "web",
    "example/web",
    {
        "FIXED": 0,
        "CONFIRMED": 0,
        "ACCEPTED_RISK": 0,
        "DISMISSED": 0,
        "ALREADY_COVERED": 1,
        "NO_RECORDED_OUTCOME": 1,
    },
    0,
    {"ADDRESSED": 0, "NOT_ADDRESSED": 0, "INCOMPLETE": 0},
)


def test_docs_rows_give_the_docs_table() -> None:
    groups = [finding_outcome_group(PAYMENTS), finding_outcome_group(WEB)]
    assert [
        (
            group.name,
            str(group.human_rate("DISMISSED")),
            str(group.post_merge_rate("ADDRESSED")),
            str(group.code_changed_rate()),
        )
        for group in groups
    ] == [
        ("example/payments", "1 of 6 (17%)", "2 of 3 (67%)", "5 of 12 (42%)"),
        ("example/web", "0 of 0, no rate", "0 of 0, no rate", "0 of 2 (0%)"),
    ]
    assert groups[1].human_rate("DISMISSED").value is None
    assert groups[1].code_changed_rate().value == 0
    for outcome in ("ALREADY_COVERED", "NO_RECORDED_OUTCOME", "UNKNOWN"):
        with pytest.raises(ValueError):
            groups[0].human_rate(outcome)
    with pytest.raises(ValueError):
        groups[0].post_merge_rate("UNKNOWN")
    with pytest.raises(TypeError):
        groups[0].outcomes["DISMISSED"] = 99  # type: ignore[index]
    with pytest.raises(TypeError):
        groups[0].post_merge["ADDRESSED"] = 99  # type: ignore[index]


def test_zero_published_has_no_code_changed_rate() -> None:
    row = copy.deepcopy(WEB)
    for item in row["outcomes"]:
        item["count"] = 0
    row["published"] = 0
    assert str(finding_outcome_group(row).code_changed_rate()) == "0 of 0, no rate"


def test_finding_outcome_row_accepts_unknown_fields_and_empty_limitations() -> None:
    row = copy.deepcopy(PAYMENTS)
    row["future_field"] = {"nested": True}
    row["outcomes"][0]["future_field"] = 1
    row["post_merge"]["future_field"] = 1
    row["limitations"] = []
    assert finding_outcome_group(row).limitations == ()


# Each change breaks exactly one documented invariant of the payments row.
BROKEN: dict[str, Callable[[dict[str, Any]], object]] = {
    "missing_outcome": lambda row: (row["outcomes"].pop(), row.update(published=8)),
    "duplicate_outcome": lambda row: row["outcomes"].insert(0, dict(row["outcomes"][0], count=0)),
    "published_sum": lambda row: row.update(published=13),
    "external_denominator": lambda row: row.update(external_validation_denominator=5),
    "missing_post_merge_outcome": lambda row: row["post_merge"]["outcomes"].pop(),
    "post_merge_judged": lambda row: row["post_merge"].update(judged=4),
    "code_changed_over_published": lambda row: row["code_changed"].update(count=13),
    "negative_count": lambda row: (
        row["post_merge"]["outcomes"][0].update(count=3),
        row["post_merge"]["outcomes"][2].update(count=-1),
    ),
    "judged_over_published": lambda row: (
        row["outcomes"][5].update(count=0),
        row.update(published=8),
        row["code_changed"].update(count=2),
        row["post_merge"].update(judged=9),
        row["post_merge"]["outcomes"][0].update(count=8),
    ),
    # Counts whose value passes every sum, so only the type check rejects them.
    "bool_count": lambda row: row["outcomes"][1].update(count=True),
    "float_count": lambda row: row.update(published=12.0),
    "string_count": lambda row: row["code_changed"].update(count="5"),
    "null_count": lambda row: row["post_merge"].update(judged=None),
    "unknown_outcome": lambda row: row["outcomes"][0].update(outcome="REVERTED"),
    "lowercase_outcome": lambda row: row["outcomes"][0].update(outcome="fixed"),
    "unknown_post_merge_outcome": lambda row: row["post_merge"]["outcomes"][0].update(
        outcome="REVERTED"
    ),
    "missing_field": lambda row: row.pop("key"),
    "null_code_changed": lambda row: row.update(code_changed=None),
    "null_post_merge": lambda row: row.update(post_merge=None),
    "integer_organization": lambda row: row.update(organization_id=7),
    "bad_organization": lambda row: row.update(organization_id="not-a-uuid"),
    "bad_timestamp": lambda row: row.update(to="yesterday"),
    "naive_timestamp": lambda row: row.update(**{"from": "2026-10-01T00:00:00"}),
    "unknown_group_by": lambda row: row.update(group_by="team"),
    "uppercase_group_by": lambda row: row.update(group_by="REPOSITORY"),
    "limitations_not_list": lambda row: row.update(limitations="none"),
    "limitations_not_strings": lambda row: row.update(limitations=[1]),
}


@pytest.mark.parametrize("change", BROKEN.values(), ids=list(BROKEN))
def test_broken_finding_outcome_invariant(change: Callable[[dict[str, Any]], object]) -> None:
    row = copy.deepcopy(PAYMENTS)
    change(row)
    with pytest.raises(ProoflineError) as caught:
        finding_outcome_group(row)
    assert caught.value.type == "urn:proofline:sdk:invalid-response"


def test_finding_outcome_row_must_be_an_object() -> None:
    with pytest.raises(ProoflineError):
        finding_outcome_group([PAYMENTS])


@MODES
async def test_iter_finding_outcomes_reads_two_pages(mode: str) -> None:
    def respond(request: Request, index: int) -> Reply:
        assert request.path.startswith(f"/api/v1/organizations/{ORG}/exports/finding_outcomes?")
        query = parse_qs(urlsplit(request.path).query)
        assert query["format"] == ["ndjson"]
        assert query["group_by"] == ["repository"]
        assert query["cursor"] == (["resume"] if index == 0 else ["next"])
        return outcome_reply([PAYMENTS], "next") if index == 0 else outcome_reply([WEB])

    with Server(respond) as server:
        async with session(mode, server.url) as client:
            groups = await collect(client, cursor="resume", max_pages=2)
        assert len(server.requests) == 2
    assert [str(group.code_changed_rate()) for group in groups] == ["5 of 12 (42%)", "0 of 2 (0%)"]


async def collect(client: Any, groups: list[Any] | None = None, **kwargs: Any) -> list[Any]:
    groups = [] if groups is None else groups
    iterator = client.iter_finding_outcomes(
        ORG, from_time="2026-10-01T00:00:00Z", to_time="2026-10-25T00:00:00Z", **kwargs
    )
    if hasattr(iterator, "__aiter__"):
        async for group in iterator:
            groups.append(group)
    else:
        for group in iterator:
            groups.append(group)
    return groups


def outcome_reply(rows: list[dict[str, Any]], cursor: str | None = None) -> Reply:
    headers = {
        "Content-Type": "application/x-ndjson",
        "X-Proofline-Export-Version": "1",
        "X-Proofline-Export-Settled-Until": "2026-10-25T00:00:00Z",
    }
    if cursor:
        headers["X-Proofline-Export-Next-Cursor"] = cursor
    return Reply(body="".join(json.dumps(row) + "\n" for row in rows).encode(), headers=headers)


@MODES
async def test_bad_row_on_second_page_yields_none_of_that_page(mode: str) -> None:
    bad = dict(PAYMENTS, published=13)
    pages = [outcome_reply([PAYMENTS], "next"), outcome_reply([WEB, bad, PAYMENTS])]

    with Server(lambda request, index: pages[index]) as server:
        async with session(mode, server.url) as client:
            groups: list[Any] = []
            with pytest.raises(ProoflineError) as caught:
                await collect(client, groups)
    assert caught.value.type == "urn:proofline:sdk:invalid-response"
    assert [group.name for group in groups] == ["example/payments"]


@MODES
async def test_iter_finding_outcomes_forwards_group_by_and_max_pages(mode: str) -> None:
    def respond(request: Request, index: int) -> Reply:
        assert parse_qs(urlsplit(request.path).query)["group_by"] == ["severity"]
        return outcome_reply([dict(PAYMENTS, group_by="severity", key="HIGH")], f"next-{index}")

    with Server(respond) as server:
        async with session(mode, server.url) as client:
            groups: list[Any] = []
            with pytest.raises(ProoflineError) as caught:
                await collect(client, groups, group_by="severity", max_pages=1)
        assert len(server.requests) == 1
    assert caught.value.type == "urn:proofline:sdk:pagination-limit"
    assert [(group.group_by, group.key) for group in groups] == [("severity", "HIGH")]
