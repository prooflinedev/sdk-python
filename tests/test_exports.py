from __future__ import annotations

import asyncio
import csv
import io
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from typing import get_args
from uuid import UUID

import httpx2
import pytest

from proofline import ExportGroupBy, ProoflineError
from proofline._transport import MAX_RESPONSE_BYTES
from proofline.exports import ExportDataset, decode_export


def response(text: str, *, settled_until: str | None = "2026-11-16T00:00:00Z") -> httpx2.Response:
    headers = {
        "Content-Type": "text/csv",
        "X-Proofline-Export-Version": "1",
    }
    if settled_until is not None:
        headers["X-Proofline-Export-Settled-Until"] = settled_until
    return httpx2.Response(
        200,
        content=text.encode(),
        headers=httpx2.Headers(headers, encoding="utf-8"),
    )


@pytest.mark.parametrize(
    "settled_until",
    [
        "2026-11-16T00:00:00z",
        "2026-11-16t00:00:00z",
        "2026-11-16t00:00:00Z",
        "2026-11-16T00:00:00Z",
        "2026-11-16T00:00:00+00:00",
        "2026-11-16T00:00:00-05:30",
        "2026-11-16T00:00:00+05:30",
        "2026-11-16T00:00:00.5Z",
        "2026-11-16T00:00:00.123456789Z",
        "2026-11-16T00:00:00.123456789+05:30",
        "2026-11-16T00:00:00." + "0" * 43 + "Z",
    ],
)
def test_settled_until_accepts_rfc3339_including_lowercase_z(settled_until: str) -> None:
    page = decode_export(
        response("dataset_version,claim\n1,ok\n", settled_until=settled_until),
        "csv",
        "reviews",
    )
    assert page.settled_until == settled_until
    assert page.rows == [{"dataset_version": "1", "claim": "ok"}]


@pytest.mark.parametrize(
    "settled_until",
    [
        None,
        "",
        "2026-11-16T00:00:00",
        "2026-11-16",
        "not-a-timestamp",
        "2026-W50-4T00:00:00Z",
        "20260101T000000Z",
        "2026-01-01T00:00+00:00",
        "2026-01-01T00:00Z",
        "2026-11-16T00:00:00+00",
        "2026-11-16T00:00:00+0000",
        "2026-11-16T00:00:00+00:60",
        "2026-11-16T00:00:00+24:00",
        "2026-11-16 00:00:00Z",
        "2026-11-16 00:00:00+00:00",
        "202٦-11-16T00:00:00Z",
        "2026-11-16T00:00:00.000000٠٠١Z",
        "2026-02-30T00:00:00Z",
        "2026-02-29T00:00:00Z",
        "2026-11-16T00:00:00." + "0" * 44 + "Z",
    ],
)
def test_settled_until_rejects_missing_naive_and_malformed_values(
    settled_until: str | None,
) -> None:
    with pytest.raises(ProoflineError) as caught:
        decode_export(
            response("dataset_version,claim\n1,ok\n", settled_until=settled_until),
            "csv",
            "reviews",
        )
    assert caught.value.type == "urn:proofline:sdk:invalid-response"
    assert caught.value.status == 200
    assert caught.value.detail == "The export body or metadata is invalid."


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


def ndjson_response(text: str) -> httpx2.Response:
    return httpx2.Response(
        200,
        content=text.encode(),
        headers={
            "Content-Type": "application/x-ndjson",
            "X-Proofline-Export-Version": "1",
            "X-Proofline-Export-Settled-Until": "2026-11-16T00:00:00Z",
        },
    )


@pytest.mark.parametrize("literal", ["NaN", "Infinity", "-Infinity"])
@pytest.mark.parametrize("value", ["{}", '{"nested": [1, {}]}'])
def test_ndjson_refuses_non_finite_literals(literal: str, value: str) -> None:
    metric = value.replace("{}", literal)
    text = f'{{"dataset_version": "1"}}\n{{"dataset_version": "1", "metric": {metric}}}\n'
    with pytest.raises(ProoflineError) as caught:
        decode_export(ndjson_response(text), "ndjson", "reviews")
    assert caught.value.type == "urn:proofline:sdk:invalid-response"
    assert caught.value.status == 200


def test_ndjson_preserves_finite_numbers_and_quoted_text() -> None:
    claim = "NaN, Infinity and -Infinity\u2028next\u2029last\u0085end"
    text = (
        f'{{"dataset_version": "1", "metrics": [0, -2, 1.5, -2.5e-3, 1e308], "claim": "{claim}"}}\n'
    )
    page = decode_export(ndjson_response(text), "ndjson", "reviews")
    assert page.rows == [
        {"dataset_version": "1", "metrics": [0, -2, 1.5, -0.0025, 1e308], "claim": claim}
    ]
    assert page.text == text


def test_csv_keeps_non_finite_words_as_text() -> None:
    page = decode_export(
        response("dataset_version,a,b,c\n1,NaN,Infinity,-Infinity\n"), "csv", "reviews"
    )
    assert page.rows == [{"dataset_version": "1", "a": "NaN", "b": "Infinity", "c": "-Infinity"}]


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


def test_export_window_accepts_rfc3339_at_the_documented_bound() -> None:
    from proofline.client import _export_window

    _export_window("2026-11-01T00:00:00Z", "2026-12-02T00:00:00Z")
    _export_window("2026-11-01T00:00:00+05:30", "2026-11-08T00:00:00+05:30")
    _export_window("2026-11-01T00:00:00Z", "2026-11-01T00:00:01Z")


@pytest.mark.parametrize(
    ("from_time", "to_time", "message"),
    [
        ("2026-11-01T00:00:00", "2026-11-02T00:00:00Z", "from must include a timezone"),
        ("2026-11-01T00:00:00Z", "2026-11-02T00:00:00", "to must include a timezone"),
        ("yesterday", "2026-11-02T00:00:00Z", "from must be an RFC3339 timestamp"),
        ("2026-11-01T00:00:00Z", "tomorrow", "to must be an RFC3339 timestamp"),
        ("2026-11-02T00:00:00Z", "2026-11-01T00:00:00Z", "must end after they start"),
        ("2026-11-01T00:00:00Z", "2026-11-01T00:00:00Z", "must end after they start"),
        ("2026-11-01T00:00:00Z", "2026-12-02T00:00:01Z", "cover at most 31 days"),
    ],
)
def test_export_window_rejects_an_unusable_window(
    from_time: str, to_time: str, message: str
) -> None:
    from proofline.client import _export_window

    with pytest.raises(ValueError, match=message):
        _export_window(from_time, to_time)


@pytest.mark.parametrize("from_time", ["2026-11-01T00:00:00", "2026-11-02T00:00:00Z"])
def test_export_refuses_an_unusable_window_before_any_request(from_time: str) -> None:
    from proofline import ProoflineClient

    with ProoflineClient("test-token", base_url="http://127.0.0.1:9") as client:
        with pytest.raises(ValueError, match="Export"):
            client.export_reviews(
                UUID("00000000-0000-0000-0000-000000000001"),
                "reviews",
                from_time=from_time,
                to_time="2026-11-02T00:00:00Z",
            )


ORG = UUID("abcdef01-2345-6789-abcd-ef0123456789")

VALID_WINDOWS = [
    ("2026-11-01T00:00:00." + "0" * 43 + "Z", "2026-11-01T00:00:00.000000001Z"),
    ("2026-11-01T00:00:00Z", "2026-12-02T00:00:00Z"),
    ("2026-11-01T00:00:00.000000001Z", "2026-12-02T00:00:00.000000001Z"),
    ("2026-11-01T00:00:00.000000002Z", "2026-12-02T00:00:00.000000001Z"),
    ("2026-11-01T00:00:00+05:30", "2026-11-08T00:00:00+05:30"),
    ("2026-11-01t00:00:00z", "2026-11-01T00:00:01Z"),
    ("2026-11-01T00:00:00.500Z", "2026-11-02T00:00:00Z"),
    ("2026-12-11T00:00:00.0000001Z", "2026-12-11T00:00:00.0000002Z"),
]

INVALID_WINDOWS = [
    (
        "2026-11-01T00:00:00." + "0" * 44 + "Z",
        "2026-11-02T00:00:00Z",
        "from must be an RFC3339 timestamp",
    ),
    ("202٦-11-01T00:00:00Z", "2026-11-02T00:00:00Z", "from must be an RFC3339 timestamp"),
    ("2026-11-01T00:00:00Z", "2026-11-02T00:00:00.000000٠٠١Z", "to must be an RFC3339 timestamp"),
    ("2026-11-01T00:00:00", "2026-11-02T00:00:00Z", "from must include a timezone"),
    ("2026-11-01T00:00:00Z", "2026-11-02T00:00:00", "to must include a timezone"),
    ("yesterday", "2026-11-02T00:00:00Z", "from must be an RFC3339 timestamp"),
    ("2026-11-01T00:00:00Z", "tomorrow", "to must be an RFC3339 timestamp"),
    ("2026-W50-4T00:00:00+00:00", "2026-12-02T00:00:00Z", "from must be an RFC3339 timestamp"),
    ("2026-11-01T00:00:00+00:00", "2026-W50-4T00:00:00+00:00", "to must be an RFC3339 timestamp"),
    ("2026-11-01", "2026-11-02", "from must be an RFC3339 timestamp"),
    ("2026-11-01T00:00:00+0000", "2026-11-02T00:00:00Z", "from must be an RFC3339 timestamp"),
    ("2026-11-01T00:00:00+00:60", "2026-11-02T00:00:00Z", "from must be an RFC3339 timestamp"),
    ("2026-02-30T00:00:00Z", "2026-03-02T00:00:00Z", "from must be an RFC3339 timestamp"),
    ("2026-11-02T00:00:00Z", "2026-11-01T00:00:00Z", "must end after they start"),
    ("2026-11-01T00:00:00Z", "2026-11-01T00:00:00Z", "must end after they start"),
    ("2026-11-01T00:00:00Z", "2026-12-02T00:00:01Z", "cover at most 31 days"),
    ("2026-11-01T00:00:00Z", "2026-12-02T00:00:00.000000001Z", "cover at most 31 days"),
    ("2026-11-01T00:00:00.000000999Z", "2026-12-02T00:00:00.000001Z", "cover at most 31 days"),
    ("2026-11-01T00:00:00.000000001Z", "2027-02-01T00:00:00Z", "cover at most 31 days"),
    ("2026-12-11T00:00:00.0000002Z", "2026-12-11T00:00:00.0000001Z", "must end after they start"),
]


def export_page() -> httpx2.Response:
    body = '{"dataset_version": "1"}\n'
    return httpx2.Response(
        200,
        content=body.encode(),
        headers={
            "Content-Type": "application/x-ndjson",
            "X-Proofline-Export-Version": "1",
            "X-Proofline-Export-Settled-Until": "2026-11-16T00:00:00Z",
        },
    )


def run_sync_client(
    from_time: str,
    to_time: str,
    calls: list[object],
    dataset: str = "reviews",
    group_by: str | None = None,
    *,
    organization_id: UUID | str = ORG,
    paginate: bool = False,
    cursor: object = None,
) -> None:
    from proofline import ProoflineClient

    def get(url: str, **kwargs: object) -> httpx2.Response:
        calls.append(kwargs.get("params"))
        assert url == f"/api/v1/organizations/{ORG}/exports/{dataset}"
        return export_page()

    with ProoflineClient("test-token", base_url="http://127.0.0.1:9") as client:
        setattr(client._http, "get", get)
        filters = {
            "from_time": from_time,
            "to_time": to_time,
            "group_by": group_by,
            "cursor": cursor,
        }
        if paginate:
            next(client.iter_export_pages(organization_id, dataset, **filters))
        else:
            client.export_reviews(organization_id, dataset, **filters)


def run_async_client(
    from_time: str,
    to_time: str,
    calls: list[object],
    dataset: str = "reviews",
    group_by: str | None = None,
    *,
    organization_id: UUID | str = ORG,
    paginate: bool = False,
    cursor: object = None,
) -> None:
    from proofline import AsyncProoflineClient

    async def get(url: str, **kwargs: object) -> httpx2.Response:
        calls.append(kwargs.get("params"))
        assert url == f"/api/v1/organizations/{ORG}/exports/{dataset}"
        return export_page()

    async def run() -> None:
        async with AsyncProoflineClient("test-token", base_url="http://127.0.0.1:9") as client:
            setattr(client._http, "get", get)
            filters = {
                "from_time": from_time,
                "to_time": to_time,
                "group_by": group_by,
                "cursor": cursor,
            }
            if paginate:
                await anext(client.iter_export_pages(organization_id, dataset, **filters))
            else:
                await client.export_reviews(organization_id, dataset, **filters)

    asyncio.run(run())


@pytest.mark.parametrize("organization_id", ["", "not-a-uuid", "../other", "org?x=1", None, 42])
@pytest.mark.parametrize("paginate", [False, True])
def test_invalid_organization_id_fails_before_http(organization_id: object, paginate: bool) -> None:
    for run in (run_sync_client, run_async_client):
        calls: list[object] = []
        with pytest.raises(ValueError, match="organization_id"):
            run(*VALID_WINDOWS[0], calls, organization_id=organization_id, paginate=paginate)
        assert calls == []


@pytest.mark.parametrize("organization_id", [ORG, str(ORG), str(ORG).upper()])
@pytest.mark.parametrize("paginate", [False, True])
def test_exports_use_canonical_organization_id(organization_id: UUID | str, paginate: bool) -> None:
    for run in (run_sync_client, run_async_client):
        calls: list[object] = []
        run(*VALID_WINDOWS[0], calls, organization_id=organization_id, paginate=paginate)
        assert len(calls) == 1


@pytest.mark.parametrize(("from_time", "to_time"), VALID_WINDOWS)
def test_a_valid_window_reaches_the_transport_in_both_clients(from_time: str, to_time: str) -> None:
    sync_calls: list[object] = []
    async_calls: list[object] = []
    run_sync_client(from_time, to_time, sync_calls)
    run_async_client(from_time, to_time, async_calls)
    assert sync_calls == [{"from": from_time, "to": to_time, "format": "ndjson"}]
    assert async_calls == sync_calls


@pytest.mark.parametrize(("from_time", "to_time", "message"), INVALID_WINDOWS)
def test_an_unusable_window_fails_locally_in_both_clients(
    from_time: str, to_time: str, message: str
) -> None:
    sync_calls: list[object] = []
    with pytest.raises(ValueError, match=message):
        run_sync_client(from_time, to_time, sync_calls)
    assert sync_calls == []

    async_calls: list[object] = []
    with pytest.raises(ValueError, match=message):
        run_async_client(from_time, to_time, async_calls)
    assert async_calls == []


@pytest.mark.parametrize("dataset", ["review", "outcomes"])
def test_an_unknown_dataset_names_the_accepted_ones_in_both_clients(dataset: str) -> None:
    window = VALID_WINDOWS[0]
    messages = []
    for run in (run_sync_client, run_async_client):
        calls: list[object] = []
        with pytest.raises(ValueError) as error:
            run(*window, calls, dataset)
        assert calls == []
        messages.append(str(error.value))
    assert messages[0] == messages[1]
    assert repr(dataset) in messages[0]
    for accepted in get_args(ExportDataset):
        assert accepted in messages[0]


@pytest.mark.parametrize("dataset", get_args(ExportDataset))
def test_each_accepted_dataset_sends_one_request_in_both_clients(dataset: str) -> None:
    for run in (run_sync_client, run_async_client):
        calls: list[object] = []
        run(*VALID_WINDOWS[0], calls, dataset)
        assert len(calls) == 1


GROUPS = ("repository", "environment", "risk_domain", "severity", "subject_kind")


@pytest.mark.parametrize("group_by", ["", "owner"])
def test_unknown_group_by_fails_before_any_request_in_both_clients(group_by: str) -> None:
    for run in (run_sync_client, run_async_client):
        calls: list[object] = []
        with pytest.raises(ValueError, match="group_by") as error:
            run(*VALID_WINDOWS[0], calls, "finding_outcomes", group_by)
        assert calls == []
        for group in GROUPS:
            assert group in str(error.value)


@pytest.mark.parametrize("dataset", ["reviews", "finding_validations", "spend", "findings"])
def test_group_by_requires_finding_outcomes_in_both_clients(dataset: str) -> None:
    for run in (run_sync_client, run_async_client):
        calls: list[object] = []
        with pytest.raises(ValueError, match="group_by is only supported for finding_outcomes"):
            run(*VALID_WINDOWS[0], calls, dataset, "repository")
        assert calls == []


@pytest.mark.parametrize("group_by", GROUPS)
def test_finding_outcomes_sends_the_selected_group_in_both_clients(group_by: ExportGroupBy) -> None:
    start, end = VALID_WINDOWS[0]
    for run in (run_sync_client, run_async_client):
        calls: list[object] = []
        run(start, end, calls, "finding_outcomes", group_by)
        assert calls == [{"from": start, "to": end, "format": "ndjson", "group_by": group_by}]


@pytest.mark.parametrize(
    "cursor",
    ["", "   ", "a b", "a\nb", "a\x00b", "a\x7fb", "x" * 8193, "é" * 4097, 42, b"opaque", ["a"]],
)
@pytest.mark.parametrize("paginate", [False, True])
def test_invalid_cursor_fails_before_any_request_in_both_clients(
    cursor: object, paginate: bool
) -> None:
    for run in (run_sync_client, run_async_client):
        calls: list[object] = []
        with pytest.raises(ValueError, match="Export cursor"):
            run(*VALID_WINDOWS[0], calls, cursor=cursor, paginate=paginate)
        assert calls == []


@pytest.mark.parametrize("cursor", ["opaque/+cursor", "x" * 8192])
@pytest.mark.parametrize("paginate", [False, True])
def test_valid_cursor_is_forwarded_unchanged_in_both_clients(cursor: str, paginate: bool) -> None:
    start, end = VALID_WINDOWS[0]
    for run in (run_sync_client, run_async_client):
        calls: list[object] = []
        run(start, end, calls, cursor=cursor, paginate=paginate)
        assert calls == [{"from": start, "to": end, "format": "ndjson", "cursor": cursor}]
