from __future__ import annotations

from typing import Any
from uuid import UUID

import pytest
from pydantic import SecretStr

from proofline import (
    AsyncProoflineClient,
    CaseResult,
    CustomerReviewDetail,
    EvalCase,
    FindingPattern,
    ProoflineClient,
    evaluate,
    evaluate_async,
)

from .fixtures import ORG, REVIEW, TOKEN, code_assessment, finding, review
from .http_server import Reply, Request, Server

MODES = pytest.mark.parametrize("mode", ["sync", "async"])
LOCAL = "http://127.0.0.1:9"
IDA = UUID("00000000-0000-4000-8000-0000000000a1")
IDB = UUID("00000000-0000-4000-8000-0000000000a2")


def make_finding(
    fid: UUID,
    *,
    rule: str | None = "no-sync-io",
    category: str = "SECURITY",
    severity: str = "SERIOUS",
    path: str | None = None,
    evidence: bool = True,
) -> dict[str, Any]:
    data = finding()
    data["id"] = str(fid)
    data["risk_domain"] = category
    data["severity"] = severity
    data["rule_refs"] = [{"key": rule, "revisions": []}] if rule else []
    refs = []
    if evidence:
        ref: dict[str, Any] = {
            "kind": "repository_file",
            "label": "src",
            "provenance_status": "VERIFIED_REPOSITORY_READ",
        }
        if path is not None:
            ref["repository_path"] = path
        refs.append(ref)
    data["evidence_refs"] = refs
    return data


def review_dict(findings: list[dict[str, Any]], status: str = "COMPLETED") -> dict[str, Any]:
    data = review(status)
    data["assessments"][0]["findings"] = findings
    return data


def make_review(
    findings: list[dict[str, Any]], code: list[dict[str, Any]] | None = None
) -> CustomerReviewDetail:
    data = review_dict(findings)
    if code is not None:
        data["code_assessment"] = {**code_assessment(), "findings": code}
    return CustomerReviewDetail.from_dict(data)


def score(cases: list[EvalCase]) -> Any:
    with ProoflineClient(SecretStr(TOKEN), base_url=LOCAL) as client:
        return evaluate(client, cases)


async def run_eval(mode: str, url: str, cases: list[EvalCase], **kwargs: Any) -> Any:
    if mode == "sync":
        with ProoflineClient(SecretStr(TOKEN), base_url=url) as client:
            return evaluate(client, cases, **kwargs)
    async with AsyncProoflineClient(SecretStr(TOKEN), base_url=url) as client:
        return await evaluate_async(client, cases, **kwargs)


def test_passes_when_required_present_and_every_finding_cites_evidence() -> None:
    review_obj = make_review([make_finding(IDA, path="src/app.py")])
    case = EvalCase("gate", review=review_obj, required=[FindingPattern(rule="no-sync-io")])
    report = score([case])
    assert report.satisfied
    assert report.results[0] == CaseResult("gate", True)


def test_missing_required_finding_fails() -> None:
    review_obj = make_review([make_finding(IDA, rule="other-rule")])
    want = FindingPattern(rule="no-sync-io")
    report = score([EvalCase("gate", review=review_obj, required=[want])])
    assert not report.satisfied
    assert report.results[0].missing == (want,)


def test_forbidden_finding_present_fails() -> None:
    review_obj = make_review([make_finding(IDA, category="STYLE")])
    bad = FindingPattern(category="STYLE")
    report = score([EvalCase("gate", review=review_obj, forbidden=[bad])])
    assert not report.satisfied
    assert report.results[0].forbidden_hits == (bad,)


def test_unsupported_finding_fails_then_passes_when_evidence_not_required() -> None:
    review_obj = make_review([make_finding(IDA, evidence=False)])
    strict = score([EvalCase("gate", review=review_obj)])
    assert not strict.satisfied
    assert strict.results[0].unsupported == (IDA,)
    relaxed = score([EvalCase("gate", review=review_obj, require_evidence=False)])
    assert relaxed.satisfied


@pytest.mark.parametrize(("glob", "hit"), [("src/*.py", True), ("lib/*.py", False)])
def test_path_pattern_globs_the_cited_evidence_path(glob: str, hit: bool) -> None:
    review_obj = make_review([make_finding(IDA, path="src/app.py")])
    report = score([EvalCase("gate", review=review_obj, required=[FindingPattern(path=glob)])])
    assert report.satisfied is hit


def test_findings_read_from_code_and_environment_without_duplicates() -> None:
    shared = make_finding(IDA, path="src/app.py")
    review_obj = make_review([shared], code=[shared, make_finding(IDB, rule="race")])
    report = score(
        [
            EvalCase(
                "gate",
                review=review_obj,
                required=[FindingPattern(rule="no-sync-io"), FindingPattern(rule="race")],
            )
        ]
    )
    assert report.satisfied


def test_empty_review_passes_without_requirements_and_misses_a_required_pattern() -> None:
    empty = make_review([])
    assert score([EvalCase("gate", review=empty)]).satisfied
    want = FindingPattern(category="SECURITY")
    failed = score([EvalCase("gate", review=empty, required=[want])])
    assert not failed.satisfied
    assert failed.results[0].missing == (want,)


@MODES
async def test_evaluate_reads_a_review_by_id(mode: str) -> None:
    body = review_dict([make_finding(REVIEW, path="src/app.py")])

    def respond(request: Request, index: int) -> Reply:
        return Reply(body=body)

    with Server(respond) as server:
        report = await run_eval(
            mode,
            server.url,
            [EvalCase("gate", review_id=REVIEW, required=[FindingPattern(category="SECURITY")])],
            organization_id=ORG,
        )
    assert report.satisfied
    assert server.requests[0].path.endswith(f"/reviews/{REVIEW}")


def test_a_review_id_case_needs_an_organization() -> None:
    with pytest.raises(ValueError, match="organization_id"):
        score([EvalCase("gate", review_id=REVIEW)])


def test_a_case_names_exactly_one_source() -> None:
    with pytest.raises(ValueError, match="exactly one"):
        EvalCase("gate")
    with pytest.raises(ValueError, match="exactly one"):
        EvalCase("gate", review_id=REVIEW, review=make_review([]))


def test_a_pattern_sets_at_least_one_field() -> None:
    with pytest.raises(ValueError, match="at least one"):
        FindingPattern()
