import pytest

from proofline._generated.models import CustomerFinding
from proofline.comparison import compare_findings
from tests.fixtures import finding


def make_finding(
    fingerprint: str | None, finding_id: str, severity: str = "HIGH"
) -> CustomerFinding:
    data = finding()
    data["id"] = finding_id
    data["severity"] = severity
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
    old_missing = make_finding(None, "00000000-0000-4000-8000-000000000021")
    new_missing = make_finding(None, "00000000-0000-4000-8000-000000000022")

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
    old_first = make_finding("duplicate", "00000000-0000-4000-8000-000000000031")
    old_second = make_finding("duplicate", "00000000-0000-4000-8000-000000000032")
    new_first = make_finding("duplicate", "00000000-0000-4000-8000-000000000033")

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


def test_compare_findings_flags_new_and_recurring_high_severity_findings():
    new_critical = make_finding(
        "critical", "00000000-0000-4000-8000-000000000051", severity="CRITICAL"
    )
    new_low = make_finding("low", "00000000-0000-4000-8000-000000000052", severity="LOW")
    kept_serious = make_finding(
        "serious", "00000000-0000-4000-8000-000000000053", severity="SERIOUS"
    )
    kept_medium = make_finding("medium", "00000000-0000-4000-8000-000000000054", severity="MEDIUM")

    result = compare_findings(
        before=(kept_serious, kept_medium),
        after=(new_critical, new_low, kept_serious, kept_medium),
    )

    assert result.new_high_severity_findings == (new_critical,)
    assert result.recurring_high_severity_findings == (kept_serious,)
    assert result.severity_increases == ()
    assert result.severity_decreases == ()


def test_compare_findings_reports_severity_increases_and_decreases():
    increased = make_finding("increased", "00000000-0000-4000-8000-000000000061", severity="LOW")
    increased_after = make_finding(
        "increased", "00000000-0000-4000-8000-000000000062", severity="CRITICAL"
    )
    decreased = make_finding(
        "decreased", "00000000-0000-4000-8000-000000000063", severity="SERIOUS"
    )
    decreased_after = make_finding(
        "decreased", "00000000-0000-4000-8000-000000000064", severity="MEDIUM"
    )
    stable = make_finding("stable", "00000000-0000-4000-8000-000000000065", severity="HIGH")
    stable_after = make_finding("stable", "00000000-0000-4000-8000-000000000066", severity="HIGH")

    result = compare_findings(
        before=(increased, decreased, stable),
        after=(increased_after, decreased_after, stable_after),
    )

    assert len(result.severity_increases) == 1
    increase = result.severity_increases[0]
    assert increase.fingerprint == "increased"
    assert increase.before_severity == "LOW"
    assert increase.after_severity == "CRITICAL"
    assert increase.before_weight == 1
    assert increase.after_weight == 10
    assert increase.increased is True

    assert len(result.severity_decreases) == 1
    decrease = result.severity_decreases[0]
    assert decrease.fingerprint == "decreased"
    assert decrease.before_weight == 10
    assert decrease.after_weight == 4
    assert decrease.increased is False


def test_compare_findings_scores_risk_over_every_recorded_finding():
    kept_before = make_finding("kept", "00000000-0000-4000-8000-000000000071", severity="MEDIUM")
    kept_after = make_finding("kept", "00000000-0000-4000-8000-000000000072", severity="CRITICAL")
    gone = make_finding("gone", "00000000-0000-4000-8000-000000000073", severity="HIGH")
    fresh = make_finding("fresh", "00000000-0000-4000-8000-000000000074", severity="CRITICAL")
    unmatched_before = make_finding(None, "00000000-0000-4000-8000-000000000075", severity="LOW")
    unmatched_after = make_finding(None, "00000000-0000-4000-8000-000000000076", severity="WARNING")
    unknown_before = make_finding(None, "00000000-0000-4000-8000-000000000077", severity="MYSTERY")
    blank_before = make_finding(None, "00000000-0000-4000-8000-000000000078", severity="")

    result = compare_findings(
        before=(kept_before, gone, unmatched_before, unknown_before, blank_before),
        after=(kept_after, fresh, unmatched_after),
    )

    assert result.risk.before_score == 4 + 7 + 1 + 0
    assert result.risk.after_score == 10 + 10 + 1
    assert result.risk.delta == (10 + 10 + 1) - (4 + 7 + 1 + 0)
    assert result.risk.risk_reduced is False
    assert result.risk.unknown_severity_before == 2
    assert result.risk.unknown_severity_after == 0
    assert result.unmatched_before == (unmatched_before, unknown_before, blank_before)
    assert result.unmatched_after == (unmatched_after,)
    assert result.resolved_findings == (gone,)


def test_compare_findings_reports_risk_reduction_for_empty_after_review():
    gone = make_finding("gone", "00000000-0000-4000-8000-000000000081", severity="SERIOUS")

    result = compare_findings(before=(gone,), after=())

    assert result.new_findings == ()
    assert result.remaining_findings == ()
    assert result.resolved_findings == (gone,)
    assert result.new_high_severity_findings == ()
    assert result.recurring_high_severity_findings == ()
    assert result.risk.before_score == 10
    assert result.risk.after_score == 0
    assert result.risk.delta == -10
    assert result.risk.risk_reduced is True
    assert result.risk.unknown_severity_before == 0
    assert result.risk.unknown_severity_after == 0


def _review_detail(findings: list[dict], repository_id: str | None) -> dict:
    from tests.fixtures import review

    detail = review()
    detail["assessments"][0]["findings"] = findings
    if repository_id is not None:
        detail["repository_id"] = repository_id
    return detail


def test_compare_reviews_rejects_different_repositories(
    monkeypatch,
):
    from uuid import UUID

    from pydantic import SecretStr

    from proofline import CustomerReviewDetail, ProoflineClient
    from tests.fixtures import ORG, REPOSITORY, REVIEW, TOKEN, review

    other_repository = UUID("00000000-0000-4000-8000-000000000099")
    after_review_id = UUID("00000000-0000-4000-8000-000000000098")

    before = CustomerReviewDetail.from_dict({**review(), "repository_id": str(REPOSITORY)})
    after = CustomerReviewDetail.from_dict({**review(), "repository_id": str(other_repository)})

    def fake_get_review(self, organization_id, review_id):
        if review_id == REVIEW:
            return before
        return after

    monkeypatch.setattr(ProoflineClient, "get_review", fake_get_review)

    with ProoflineClient(SecretStr(TOKEN)) as client:
        with pytest.raises(ValueError, match="same repository"):
            client.compare_reviews(ORG, REVIEW, after_review_id)


async def test_async_compare_reviews_rejects_different_repositories(
    monkeypatch,
):
    from uuid import UUID

    from pydantic import SecretStr

    from proofline import AsyncProoflineClient, CustomerReviewDetail
    from tests.fixtures import ORG, REPOSITORY, REVIEW, TOKEN, review

    other_repository = UUID("00000000-0000-4000-8000-000000000099")
    after_review_id = UUID("00000000-0000-4000-8000-000000000098")

    before = CustomerReviewDetail.from_dict({**review(), "repository_id": str(REPOSITORY)})
    after = CustomerReviewDetail.from_dict({**review(), "repository_id": str(other_repository)})

    async def fake_get_review(self, organization_id, review_id):
        if review_id == REVIEW:
            return before
        return after

    monkeypatch.setattr(AsyncProoflineClient, "get_review", fake_get_review)

    async with AsyncProoflineClient(SecretStr(TOKEN)) as client:
        with pytest.raises(ValueError, match="same repository"):
            await client.compare_reviews(ORG, REVIEW, after_review_id)


def test_compare_reviews_rejects_missing_repository_ids(monkeypatch):
    from uuid import UUID

    from pydantic import SecretStr

    from proofline import CustomerReviewDetail, ProoflineClient
    from tests.fixtures import ORG, REPOSITORY, REVIEW, TOKEN, review

    after_review_id = UUID("00000000-0000-4000-8000-000000000098")

    before = CustomerReviewDetail.from_dict(review())
    after = CustomerReviewDetail.from_dict({**review(), "repository_id": str(REPOSITORY)})

    def fake_get_review(self, organization_id, review_id):
        if review_id == REVIEW:
            return before
        return after

    monkeypatch.setattr(ProoflineClient, "get_review", fake_get_review)

    with ProoflineClient(SecretStr(TOKEN)) as client:
        with pytest.raises(ValueError, match="repository ID"):
            client.compare_reviews(ORG, REVIEW, after_review_id)


async def test_async_compare_reviews_rejects_missing_repository_ids(monkeypatch):
    from uuid import UUID

    from pydantic import SecretStr

    from proofline import AsyncProoflineClient, CustomerReviewDetail
    from tests.fixtures import ORG, REPOSITORY, REVIEW, TOKEN, review

    after_review_id = UUID("00000000-0000-4000-8000-000000000098")

    before = CustomerReviewDetail.from_dict(review())
    after = CustomerReviewDetail.from_dict({**review(), "repository_id": str(REPOSITORY)})

    async def fake_get_review(self, organization_id, review_id):
        if review_id == REVIEW:
            return before
        return after

    monkeypatch.setattr(AsyncProoflineClient, "get_review", fake_get_review)

    async with AsyncProoflineClient(SecretStr(TOKEN)) as client:
        with pytest.raises(ValueError, match="repository ID"):
            await client.compare_reviews(ORG, REVIEW, after_review_id)


def _finding_payload(fingerprint: str | None, finding_id: str, severity: str) -> dict:
    data = finding()
    data["id"] = finding_id
    data["severity"] = severity
    if fingerprint is not None:
        data["finding_fingerprint"] = fingerprint
    return data


def test_compare_reviews_reports_lifecycle_regressions_and_risk(monkeypatch):
    from uuid import UUID

    from pydantic import SecretStr

    from proofline import CustomerReviewDetail, ProoflineClient
    from tests.fixtures import ORG, REPOSITORY, REVIEW, TOKEN

    after_review_id = UUID("00000000-0000-4000-8000-000000000098")

    before_findings = [
        _finding_payload("kept", "00000000-0000-4000-8000-0000000000a1", "MEDIUM"),
        _finding_payload("gone", "00000000-0000-4000-8000-0000000000a2", "HIGH"),
        _finding_payload(None, "00000000-0000-4000-8000-0000000000a3", "LOW"),
        _finding_payload(None, "00000000-0000-4000-8000-0000000000a4", "MYSTERY"),
    ]
    after_findings = [
        _finding_payload("kept", "00000000-0000-4000-8000-0000000000a5", "CRITICAL"),
        _finding_payload("fresh", "00000000-0000-4000-8000-0000000000a6", "CRITICAL"),
        _finding_payload(None, "00000000-0000-4000-8000-0000000000a7", "LOW"),
    ]

    before = CustomerReviewDetail.from_dict(_review_detail(before_findings, str(REPOSITORY)))
    after = CustomerReviewDetail.from_dict(_review_detail(after_findings, str(REPOSITORY)))

    def fake_get_review(self, organization_id, review_id):
        if review_id == REVIEW:
            return before
        return after

    monkeypatch.setattr(ProoflineClient, "get_review", fake_get_review)

    with ProoflineClient(SecretStr(TOKEN)) as client:
        result = client.compare_reviews(ORG, REVIEW, after_review_id)

    assert tuple(finding.finding_fingerprint for finding in result.new_findings) == ("fresh",)
    assert tuple(finding.finding_fingerprint for finding in result.resolved_findings) == ("gone",)
    assert tuple(finding.finding_fingerprint for finding in result.remaining_findings) == ("kept",)
    assert len(result.unmatched_before) == 2
    assert len(result.unmatched_after) == 1
    assert tuple(finding.finding_fingerprint for finding in result.new_high_severity_findings) == (
        "fresh",
    )
    assert tuple(
        finding.finding_fingerprint for finding in result.recurring_high_severity_findings
    ) == ("kept",)
    assert [change.fingerprint for change in result.severity_increases] == ["kept"]
    assert result.severity_increases[0].before_severity == "MEDIUM"
    assert result.severity_increases[0].after_severity == "CRITICAL"
    assert result.severity_decreases == ()
    assert result.risk.before_score == 4 + 7 + 1 + 0
    assert result.risk.after_score == 10 + 10 + 1
    assert result.risk.delta == 9
    assert result.risk.unknown_severity_before == 1
    assert result.risk.unknown_severity_after == 0


async def test_async_compare_reviews_reports_lifecycle_regressions_and_risk(
    monkeypatch,
):
    from uuid import UUID

    from pydantic import SecretStr

    from proofline import AsyncProoflineClient, CustomerReviewDetail
    from tests.fixtures import ORG, REPOSITORY, REVIEW, TOKEN

    after_review_id = UUID("00000000-0000-4000-8000-000000000098")

    before_findings = [
        _finding_payload("kept", "00000000-0000-4000-8000-0000000000b1", "MEDIUM"),
        _finding_payload("gone", "00000000-0000-4000-8000-0000000000b2", "HIGH"),
        _finding_payload(None, "00000000-0000-4000-8000-0000000000b3", "LOW"),
    ]
    after_findings = [
        _finding_payload("kept", "00000000-0000-4000-8000-0000000000b4", "MEDIUM"),
        _finding_payload(None, "00000000-0000-4000-8000-0000000000b5", "LOW"),
    ]

    before = CustomerReviewDetail.from_dict(_review_detail(before_findings, str(REPOSITORY)))
    after = CustomerReviewDetail.from_dict(_review_detail(after_findings, str(REPOSITORY)))

    async def fake_get_review(self, organization_id, review_id):
        if review_id == REVIEW:
            return before
        return after

    monkeypatch.setattr(AsyncProoflineClient, "get_review", fake_get_review)

    async with AsyncProoflineClient(SecretStr(TOKEN)) as client:
        result = await client.compare_reviews(ORG, REVIEW, after_review_id)

    assert tuple(finding.finding_fingerprint for finding in result.new_findings) == ()
    assert tuple(finding.finding_fingerprint for finding in result.resolved_findings) == ("gone",)
    assert tuple(finding.finding_fingerprint for finding in result.remaining_findings) == ("kept",)
    assert len(result.unmatched_before) == 1
    assert len(result.unmatched_after) == 1
    assert result.new_high_severity_findings == ()
    assert result.recurring_high_severity_findings == ()
    assert result.severity_increases == ()
    assert result.severity_decreases == ()
    assert result.risk.before_score == 4 + 7 + 1
    assert result.risk.after_score == 4 + 1
    assert result.risk.delta == -7
    assert result.risk.risk_reduced is True
    assert result.risk.unknown_severity_before == 0
    assert result.risk.unknown_severity_after == 0
