from __future__ import annotations

import asyncio
import csv
import io
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from uuid import UUID

import httpx2
import pytest

from proofline import ProoflineError
from proofline._transport import MAX_RESPONSE_BYTES
from proofline.exports import decode_export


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


ORG = UUID("00000000-0000-0000-0000-000000000001")

VALID_WINDOWS = [
    ("2026-11-01T00:00:00Z", "2026-12-02T00:00:00Z"),
    ("2026-11-01T00:00:00+05:30", "2026-11-08T00:00:00+05:30"),
    ("2026-11-01t00:00:00z", "2026-11-01T00:00:01Z"),
    ("2026-11-01T00:00:00.500Z", "2026-11-02T00:00:00Z"),
    ("2026-12-11T00:00:00.0000001Z", "2026-12-11T00:00:00.0000002Z"),
]

INVALID_WINDOWS = [
    ("2026-11-01T00:00:00", "2026-11-02T00:00:00Z", "from must include a timezone"),
    ("2026-11-01T00:00:00Z", "2026-11-02T00:00:00", "to must include a timezone"),
    ("yesterday", "2026-11-02T00:00:00Z", "from must be an RFC3339 timestamp"),
    ("2026-11-01T00:00:00Z", "tomorrow", "to must be an RFC3339 timestamp"),
    ("2026-W50-4T00:00:00+00:00", "2026-12-02T00:00:00Z", "from must be an RFC3339 timestamp"),
    ("2026-11-01T00:00:00+00:00", "2026-W50-4T00:00:00+00:00", "to must be an RFC3339 timestamp"),
    ("2026-11-01", "2026-11-02", "from must be an RFC3339 timestamp"),
    ("2026-11-01T00:00:00+0000", "2026-11-02T00:00:00Z", "from must be an RFC3339 timestamp"),
    ("2026-02-30T00:00:00Z", "2026-03-02T00:00:00Z", "from must be an RFC3339 timestamp"),
    ("2026-11-02T00:00:00Z", "2026-11-01T00:00:00Z", "must end after they start"),
    ("2026-11-01T00:00:00Z", "2026-11-01T00:00:00Z", "must end after they start"),
    ("2026-11-01T00:00:00Z", "2026-12-02T00:00:01Z", "cover at most 31 days"),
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


def run_sync_client(from_time: str, to_time: str, calls: list[object]) -> None:
    from proofline import ProoflineClient

    def get(url: str, **kwargs: object) -> httpx2.Response:
        calls.append(kwargs.get("params"))
        return export_page()

    with ProoflineClient("test-token", base_url="http://127.0.0.1:9") as client:
        setattr(client._http, "get", get)
        client.export_reviews(ORG, "reviews", from_time=from_time, to_time=to_time)


def run_async_client(from_time: str, to_time: str, calls: list[object]) -> None:
    from proofline import AsyncProoflineClient

    async def get(url: str, **kwargs: object) -> httpx2.Response:
        calls.append(kwargs.get("params"))
        return export_page()

    async def run() -> None:
        async with AsyncProoflineClient("test-token", base_url="http://127.0.0.1:9") as client:
            setattr(client._http, "get", get)
            await client.export_reviews(ORG, "reviews", from_time=from_time, to_time=to_time)

    asyncio.run(run())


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


# === Settled Horizon Validation Tests ===
# Valid RFC3339 timestamps that should be accepted and preserved exactly.
VALID_HORIZONS = [
    "2026-12-12T12:00:00Z",
    "2026-12-12T17:30:00+05:30",
    "2026-12-12T12:00:00-08:00",
    "2026-12-12T12:00:00.5Z",
    "2026-12-12T12:00:00.123456Z",
    "2026-12-12T12:00:00.123456789Z",  # 9 digits, preserved verbatim
    "2026-12-12t12:00:00z",  # lowercase t/z accepted per RFC3339
]

# Invalid timestamps that should be rejected.
INVALID_HORIZONS = [
    ("2026-W50-6T12:00:00Z", "ISO week date not RFC3339"),
    ("20261212T120000Z", "compact format"),
    ("2026-12-12T12:00Z", "missing seconds"),
    ("2026-12-12T12:00:00+00:60", "offset minute 60"),
    ("2026-12-12T12:00:00+05:30:10", "offset seconds not allowed"),
    ("2026-12-12T12:00:00", "no timezone"),
    ("2026-02-30T12:00:00Z", "impossible date"),
    ("2026-12-12T25:00:00Z", "impossible hour"),
    ("2026-12-12T12:60:00Z", "impossible minute"),
    ("2026-12-12T12:00:60Z", "impossible second (no leap second support)"),
    ("2026-12-12T12:00:00+24:00", "offset hour 24"),
    ("2026-12-12T12:00:00+0000", "compact offset"),
    ("2026-12-12 12:00:00Z", "space separator"),
]


def _response_csv(horizon: str) -> httpx2.Response:
    return httpx2.Response(
        200,
        content=b"dataset_version,claim\n1,example\n",
        headers={
            "Content-Type": "text/csv",
            "X-Proofline-Export-Version": "1",
            "X-Proofline-Export-Settled-Until": horizon,
        },
    )


def _response_ndjson(horizon: str) -> httpx2.Response:
    return httpx2.Response(
        200,
        content=b'{"dataset_version": "1"}\n',
        headers={
            "Content-Type": "application/x-ndjson",
            "X-Proofline-Export-Version": "1",
            "X-Proofline-Export-Settled-Until": horizon,
        },
    )


@pytest.mark.parametrize("horizon", VALID_HORIZONS)
def test_valid_export_horizon_is_accepted_and_preserved(horizon: str) -> None:
    page = decode_export(_response_csv(horizon), "csv", "reviews")
    assert page.settled_until == horizon
    assert page.format == "csv"
    assert page.rows == [{"dataset_version": "1", "claim": "example"}]

    page = decode_export(_response_ndjson(horizon), "ndjson", "reviews")
    assert page.settled_until == horizon
    assert page.format == "ndjson"
    assert page.rows == [{"dataset_version": "1"}]


@pytest.mark.parametrize(("horizon", "reason"), INVALID_HORIZONS)
def test_invalid_export_horizon_is_rejected(horizon: str, reason: str) -> None:
    with pytest.raises(ProoflineError) as caught:
        decode_export(_response_csv(horizon), "csv", "reviews")
    assert caught.value.type == "urn:proofline:sdk:invalid-response"
    assert caught.value.status == 200

    with pytest.raises(ProoflineError) as caught:
        decode_export(_response_ndjson(horizon), "ndjson", "reviews")
    assert caught.value.type == "urn:proofline:sdk:invalid-response"
    assert caught.value.status == 200


def run_sync_client_with_horizon(horizon: str) -> httpx2.Response:
    from proofline import ProoflineClient

    def get(url: str, **kwargs: object) -> httpx2.Response:
        return httpx2.Response(
            200,
            content=b"dataset_version,claim\n1,example\n",
            headers={
                "Content-Type": "text/csv",
                "X-Proofline-Export-Version": "1",
                "X-Proofline-Export-Settled-Until": horizon,
            },
        )

    with ProoflineClient("test-token", base_url="http://127.0.0.1:9") as client:
        setattr(client._http, "get", get)
        return client.export_reviews(
            ORG,
            "reviews",
            from_time="2026-11-01T00:00:00Z",
            to_time="2026-11-02T00:00:00Z",
            format="csv",
        )


async def run_async_client_with_horizon(horizon: str) -> httpx2.Response:
    from proofline import AsyncProoflineClient

    async def get(url: str, **kwargs: object) -> httpx2.Response:
        return httpx2.Response(
            200,
            content=b"dataset_version,claim\n1,example\n",
            headers={
                "Content-Type": "text/csv",
                "X-Proofline-Export-Version": "1",
                "X-Proofline-Export-Settled-Until": horizon,
            },
        )

    async with AsyncProoflineClient("test-token", base_url="http://127.0.0.1:9") as client:
        setattr(client._http, "get", get)
        return await client.export_reviews(
            ORG,
            "reviews",
            from_time="2026-11-01T00:00:00Z",
            to_time="2026-11-02T00:00:00Z",
            format="csv",
        )


@pytest.mark.parametrize("horizon", VALID_HORIZONS)
def test_valid_horizon_reaches_transport_in_both_clients(horizon: str) -> None:
    sync_page = run_sync_client_with_horizon(horizon)
    assert sync_page.settled_until == horizon

    import asyncio

    async_page = asyncio.run(run_async_client_with_horizon(horizon))
    assert async_page.settled_until == horizon


@pytest.mark.parametrize(("horizon", "reason"), INVALID_HORIZONS)
def test_invalid_horizon_fails_in_both_clients(horizon: str, reason: str) -> None:
    with pytest.raises(ProoflineError) as caught:
        run_sync_client_with_horizon(horizon)
    assert caught.value.type == "urn:proofline:sdk:invalid-response"
    assert caught.value.status == 200

    import asyncio

    with pytest.raises(ProoflineError) as caught:
        asyncio.run(run_async_client_with_horizon(horizon))
    assert caught.value.type == "urn:proofline:sdk:invalid-response"
    assert caught.value.status == 200


@pytest.mark.parametrize("horizon", VALID_HORIZONS)
def test_valid_horizon_empty_page_is_accepted(horizon: str) -> None:
    # Empty CSV page with valid header
    resp = httpx2.Response(
        200,
        content=b"dataset_version,claim\n",
        headers={
            "Content-Type": "text/csv",
            "X-Proofline-Export-Version": "1",
            "X-Proofline-Export-Settled-Until": horizon,
        },
    )
    page = decode_export(resp, "csv", "reviews")
    assert page.settled_until == horizon
    assert page.rows == []


@pytest.mark.parametrize(("horizon", "reason"), INVALID_HORIZONS)
def test_invalid_horizon_empty_page_is_rejected(horizon: str, reason: str) -> None:
    # Empty CSV page with invalid header
    resp = httpx2.Response(
        200,
        content=b"dataset_version,claim\n",
        headers={
            "Content-Type": "text/csv",
            "X-Proofline-Export-Version": "1",
            "X-Proofline-Export-Settled-Until": horizon,
        },
    )
    with pytest.raises(ProoflineError) as caught:
        decode_export(resp, "csv", "reviews")
    assert caught.value.type == "urn:proofline:sdk:invalid-response"
    assert caught.value.status == 200
