from __future__ import annotations

import csv
import io
from concurrent.futures import ThreadPoolExecutor
from datetime import UTC, datetime, timedelta
from itertools import product

import httpx2
import pytest

from proofline import ProoflineError
from proofline._transport import MAX_RESPONSE_BYTES
from proofline.exports import EXPORT_WINDOW, ExportWindow, decode_export, export_windows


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


def instant(value: str) -> datetime:
    return datetime.fromisoformat(value.replace("Z", "+00:00"))


def test_export_windows_split_a_range_without_gaps_or_overlaps() -> None:
    windows = export_windows("reviews", "2026-01-01T00:00:00Z", "2026-04-01T00:00:00Z", 100)
    assert windows == (
        ExportWindow("2026-01-01T00:00:00Z", "2026-02-01T00:00:00Z"),
        ExportWindow("2026-02-01T00:00:00Z", "2026-03-04T00:00:00Z"),
        ExportWindow("2026-03-04T00:00:00Z", "2026-04-01T00:00:00Z"),
    )


@pytest.mark.parametrize(
    ("from_time", "to_time", "expected"),
    [
        # A range of exactly 31 days is one request, and one microsecond more is two.
        ("2026-01-01T00:00:00Z", "2026-02-01T00:00:00Z", ["2026-02-01T00:00:00Z"]),
        (
            "2026-01-01T00:00:00Z",
            "2026-02-01T00:00:00.000001Z",
            ["2026-02-01T00:00:00Z", "2026-02-01T00:00:00.000001Z"],
        ),
        ("2026-01-01T00:00:00Z", "2026-01-01T00:00:00.000001Z", ["2026-01-01T00:00:00.000001Z"]),
        # Caller offsets and fractions stay as written; inner boundaries are UTC.
        (
            "2026-01-01T05:30:00.25+05:30",
            "2026-03-01t00:00:00-08:00",
            ["2026-02-01T00:00:00.250000Z", "2026-03-01t00:00:00-08:00"],
        ),
        # Days are elapsed time, so a range across a leap day still steps by 31 x 24 hours.
        (
            "2028-02-01T00:00:00Z",
            "2028-04-01T00:00:00Z",
            ["2028-03-03T00:00:00Z", "2028-04-01T00:00:00Z"],
        ),
    ],
)
def test_export_windows_keep_caller_bounds_and_exact_spans(
    from_time: str, to_time: str, expected: list[str]
) -> None:
    windows = export_windows("findings", from_time, to_time, 100)
    assert [window.to_time for window in windows] == expected
    assert windows[0].from_time == from_time
    assert windows[-1].to_time == to_time
    for previous, current in zip(windows, windows[1:], strict=False):
        assert previous.to_time == current.from_time
    spans = [instant(w.to_time) - instant(w.from_time) for w in windows]
    assert all(timedelta(0) < span <= EXPORT_WINDOW for span in spans)
    assert all(span == EXPORT_WINDOW for span in spans[:-1])
    assert sum(spans, timedelta(0)) == instant(to_time) - instant(from_time)


def test_export_windows_cover_long_ranges_exactly() -> None:
    start = datetime(2024, 2, 29, 23, 59, 59, 999_999, tzinfo=UTC)
    for days in (1, 30, 31, 32, 62, 365, 366, 3_100):
        for extra in (timedelta(0), timedelta(microseconds=1), timedelta(hours=7)):
            end = start + timedelta(days=days) + extra
            from_time = start.isoformat().replace("+00:00", "Z")
            to_time = end.isoformat().replace("+00:00", "Z")
            windows = export_windows("spend", from_time, to_time, 1_000)
            spans = [instant(w.to_time) - instant(w.from_time) for w in windows]
            assert len(windows) == -(-(end - start) // EXPORT_WINDOW)
            assert all(span == EXPORT_WINDOW for span in spans[:-1])
            assert timedelta(0) < spans[-1] <= EXPORT_WINDOW
            assert sum(spans, timedelta(0)) == end - start


@pytest.mark.parametrize(
    "value",
    [
        "2026-01-01",
        "2026-01-01T00:00:00",
        "2026-01-01T00:00Z",
        "2026-01-01 00:00:00Z",
        "20260101T000000Z",
        "2026-W01-1T00:00:00Z",
        "2026-02-30T00:00:00Z",
        "2026-13-01T00:00:00Z",
        "2026-01-01T24:00:00Z",
        "2026-01-01T23:60:00Z",
        "2026-01-01T23:59:60Z",
        "2026-01-01T00:00:00.Z",
        "2026-01-01T00:00:00.1234567Z",
        "2026-01-01T00:00:00+24:00",
        "2026-01-01T00:00:00+05:60",
        "2026-01-01T00:00:00+0530",
        "0000-01-01T00:00:00Z",
        "0001-01-01T00:00:00+01:00",
        "\uff12026-01-01T00:00:00Z",
        " 2026-01-01T00:00:00Z",
        "2026-01-01T00:00:00Z\n",
        "",
        None,
        1767225600,
        datetime(2026, 1, 1, tzinfo=UTC),
    ],
)
def test_export_windows_refuse_times_that_are_not_rfc3339(value: object) -> None:
    for from_time, to_time, name in (
        (value, "2027-01-01T00:00:00Z", "from_time"),
        ("2025-01-01T00:00:00Z", value, "to_time"),
    ):
        with pytest.raises(ValueError, match=f"^{name} must be an RFC 3339"):
            export_windows("reviews", from_time, to_time, 100)  # type: ignore[arg-type]


@pytest.mark.parametrize(
    ("from_time", "to_time"),
    [
        ("2026-01-01T00:00:00Z", "2026-01-01T00:00:00Z"),
        ("2026-01-01T05:30:00+05:30", "2026-01-01T00:00:00Z"),
        ("2026-02-01T00:00:00Z", "2026-01-01T00:00:00Z"),
    ],
)
def test_export_windows_refuse_empty_ranges(from_time: str, to_time: str) -> None:
    with pytest.raises(ValueError, match="later than from_time"):
        export_windows("reviews", from_time, to_time, 100)


@pytest.mark.parametrize("bound", [0, -1, 1001, True, 1.5, "2", None])
def test_export_windows_validate_the_window_bound(bound: object) -> None:
    with pytest.raises(ValueError, match="max_windows 1..1000"):
        export_windows(
            "reviews",
            "2026-01-01T00:00:00Z",
            "2026-02-01T00:00:00Z",
            bound,  # type: ignore[arg-type]
        )


def test_export_windows_refuse_a_range_beyond_the_window_bound() -> None:
    assert len(export_windows("reviews", "2026-01-01T00:00:00Z", "2026-03-04T00:00:00Z", 2)) == 2
    with pytest.raises(ValueError, match="needs 3 windows of 31 days, more than max_windows=2"):
        export_windows("reviews", "2026-01-01T00:00:00Z", "2026-03-04T00:00:00.000001Z", 2)
    # The bound is checked before any window is built, even for an extreme range.
    with pytest.raises(ValueError, match="more than max_windows=1000"):
        export_windows("reviews", "0001-01-01T00:00:00Z", "9999-12-31T23:59:59Z", 1_000)


def test_export_windows_refuse_finding_outcomes() -> None:
    with pytest.raises(ValueError, match="finding_outcomes groups rows per window"):
        export_windows("finding_outcomes", "2026-01-01T00:00:00Z", "2026-01-02T00:00:00Z", 100)
