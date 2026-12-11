
from proofline._generated.models import CustomerFinding
from proofline.comparison import compare_findings
from tests.fixtures import finding


def make_finding(fingerprint: str | None, finding_id: str) -> CustomerFinding:
    data = finding()
    data["id"] = finding_id

    if fingerprint is not None:
        data["finding_fingerprint"] = fingerprint

    return CustomerFinding.from_dict(data)


def test_compare_findings_classifies_new_resolved_and_remaining():
    old_a = make_finding("fingerprint-a", "00000000-0000-4000-8000-000000000011")
    old_b = make_finding("fingerprint-b", "00000000-0000-4000-8000-000000000012")
    new_a = make_finding("fingerprint-a", "00000000-0000-4000-8000-000000000013")
    new_c = make_finding("fingerprint-c", "00000000-0000-4000-8000-000000000014")

    result = compare_findings(
        before=(old_a, old_b),
        after=(new_a, new_c),
    )

    assert result.remaining_findings == (new_a,)
    assert result.resolved_findings == (old_b,)
    assert result.new_findings == (new_c,)
    assert result.unmatched_before == ()
    assert result.unmatched_after == ()


def test_compare_findings_keeps_missing_fingerprints_unmatched():
    old_missing = make_finding(
        None, "00000000-0000-4000-8000-000000000021"
    )
    new_missing = make_finding(
        None, "00000000-0000-4000-8000-000000000022"
    )

    result = compare_findings(
        before=(old_missing,),
        after=(new_missing,),
    )

    assert result.unmatched_before == (old_missing,)
    assert result.unmatched_after == (new_missing,)
    assert result.new_findings == ()
    assert result.resolved_findings == ()
    assert result.remaining_findings == ()


def test_compare_findings_handles_duplicate_fingerprints():
    old_first = make_finding(
        "duplicate", "00000000-0000-4000-8000-000000000031"
    )
    old_second = make_finding(
        "duplicate", "00000000-0000-4000-8000-000000000032"
    )
    new_first = make_finding(
        "duplicate", "00000000-0000-4000-8000-000000000033"
    )

    result = compare_findings(
        before=(old_first, old_second),
        after=(new_first,),
    )

    assert result.remaining_findings == (new_first,)
    assert result.resolved_findings == ()
    assert result.new_findings == ()


def test_compare_findings_preserves_input_order():
    old_a = make_finding("a", "00000000-0000-4000-8000-000000000041")
    old_b = make_finding("b", "00000000-0000-4000-8000-000000000042")
    new_b = make_finding("b", "00000000-0000-4000-8000-000000000043")
    new_a = make_finding("a", "00000000-0000-4000-8000-000000000044")

    result = compare_findings(
        before=(old_a, old_b),
        after=(new_b, new_a),
    )

    assert result.remaining_findings == (new_b, new_a)
