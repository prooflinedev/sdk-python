"""Regression tests for read-only SARIF 2.1.0 projection."""

from __future__ import annotations

import json
from typing import Any, cast
from uuid import UUID

import pytest

import proofline
from proofline import ReviewOutcome, review_sarif
from proofline._generated.models.customer_assessment import CustomerAssessment
from proofline._generated.models.customer_code_assessment import CustomerCodeAssessment
from proofline._generated.models.customer_evidence_ref import CustomerEvidenceRef
from proofline._generated.models.customer_finding import CustomerFinding
from proofline._generated.models.customer_review_detail import CustomerReviewDetail

from . import fixtures

HEAD_SHA = "a" * 40
OTHER_SHA = "b" * 40
SHA256_HEAD = "c" * 64
BASE_SHA = "d" * 40
REVIEW_ID = UUID("01944c2e-5b7f-7a10-8a11-000000000001")
ORG_ID = UUID("01944c2e-5b7f-7a10-8a11-000000000002")
ENV_ASSESSMENT_ID = UUID("01944c2e-5b7f-7a10-8a11-000000000010")
CODE_ASSESSMENT_ID = UUID("01944c2e-5b7f-7a10-8a11-000000000020")
FINDING_ID = UUID("01944c2e-5b7f-7a10-8a11-000000000100")
CODE_FINDING_ID = UUID("01944c2e-5b7f-7a10-8a11-000000000201")
REVIEW_URL = f"https://proofline.sh/orgs/{ORG_ID}/reviews/{REVIEW_ID}"


def _make_evidence(overrides: dict[str, Any] | None = None) -> CustomerEvidenceRef:
    payload: dict[str, Any] = {
        "kind": "repository_file",
        "label": "src/app.py:1",
        "provenance_status": "VERIFIED_REPOSITORY_READ",
    }
    if overrides:
        payload.update(overrides)
    return CustomerEvidenceRef.from_dict(payload)


def _make_finding(overrides: dict[str, Any] | None = None) -> CustomerFinding:
    payload: dict[str, Any] = {
        **fixtures.finding(),
        "id": str(FINDING_ID),
        "finding_fingerprint": "fp-iam-wildcard",
        "severity": "SERIOUS",
        "risk_domain": "iam_permissions",
        "claim": "IAM policy grants wildcard s3:* access",
        "impact": "Any compromise of the worker can read or delete all buckets",
        "lifecycle_state": "NEW",
        "remediation": "Restrict the statement to the deployment bucket prefix",
        "evidence_refs": [],
        "rule_refs": [],
    }
    if overrides:
        payload.update(overrides)
    return CustomerFinding.from_dict(payload)


def _make_assessment(overrides: dict[str, Any] | None = None) -> CustomerAssessment:
    payload: dict[str, Any] = {
        **fixtures.assessment(),
        "id": str(ENV_ASSESSMENT_ID),
        "environment_display_name": "prod",
        "status": "COMPLETED",
        "checks": {
            "status": "READY",
            "receipt_recorded": True,
            "families": [{"name": "iam", "outcome": "READY", "lifecycle": "GATING", "files": []}],
        },
        "findings": [],
    }
    if overrides:
        payload.update(overrides)
    return CustomerAssessment.from_dict(payload)


def _make_code_assessment(overrides: dict[str, Any] | None = None) -> CustomerCodeAssessment:
    payload: dict[str, Any] = {
        **fixtures.code_assessment(),
        "id": str(CODE_ASSESSMENT_ID),
        "status": "COMPLETED",
        "base_commit_sha": BASE_SHA,
        "head_commit_sha": HEAD_SHA,
        "findings": [],
    }
    if overrides:
        payload.update(overrides)
    return CustomerCodeAssessment.from_dict(payload)


def _make_review(overrides: dict[str, Any] | None = None) -> CustomerReviewDetail:
    payload: dict[str, Any] = {
        **fixtures.review(),
        "id": str(REVIEW_ID),
        "kind": "PULL_REQUEST",
        "status": "COMPLETED",
        "head_commit_sha": HEAD_SHA,
        "base_commit_sha": BASE_SHA,
        "repository_full_name": "acme/infra",
        "pull_request_number": 42,
        "run_number": 3,
        "environment_coverage": "CHECKED",
        "assessment_count": 1,
        "assessments": [_make_assessment().to_dict()],
        "code_assessment": None,
    }
    if overrides:
        payload.update(overrides)
    return CustomerReviewDetail.from_dict(payload)


def _make_outcome(
    review: CustomerReviewDetail | None,
    *,
    status: str = "COMPLETED",
    review_url: str = REVIEW_URL,
) -> ReviewOutcome:
    return ReviewOutcome(status=cast(Any, status), review_url=review_url, review=review)


def test_public_export() -> None:
    assert "review_sarif" in proofline.__all__
    assert "SarifLocationStatus" in proofline.__all__
    assert proofline.review_sarif is review_sarif


def test_emits_locations_only_for_verified_reads_at_reviewed_head() -> None:
    finding = _make_finding(
        {
            "evidence_refs": [
                _make_evidence(
                    {
                        "label": "infra/old.tf:1-5",
                        "commit_sha": OTHER_SHA,
                        "repository_path": "infra/old.tf",
                        "start_line": 1,
                        "end_line": 5,
                    }
                ).to_dict(),
                _make_evidence(
                    {
                        "label": "infra/unverified.tf:10-12",
                        "provenance_status": "PROVIDER_REFERENCE",
                        "commit_sha": HEAD_SHA,
                        "repository_path": "infra/unverified.tf",
                        "start_line": 10,
                        "end_line": 12,
                    }
                ).to_dict(),
                _make_evidence(
                    {
                        "label": "infra/iam policy (v1)!.tf:14-20",
                        "commit_sha": HEAD_SHA.upper(),
                        "repository_path": "infra/iam policy (v1)!.tf",
                        "start_line": 14,
                        "end_line": 20,
                    }
                ).to_dict(),
                _make_evidence(
                    {
                        "label": "infra/iam policy (v1)!.tf:14-20",
                        "commit_sha": HEAD_SHA,
                        "repository_path": "infra/iam policy (v1)!.tf",
                        "start_line": 14,
                        "end_line": 20,
                    }
                ).to_dict(),
                _make_evidence(
                    {
                        "label": "infra/role.tf:30",
                        "commit_sha": HEAD_SHA,
                        "repository_path": "infra/role.tf",
                        "start_line": 30,
                        "end_line": None,
                    }
                ).to_dict(),
                _make_evidence(
                    {
                        "kind": "companion_repository_file",
                        "label": "acme/terraform-modules:iam.tf:4",
                        "commit_sha": HEAD_SHA,
                        "companion_repository": "acme/terraform-modules",
                        "repository_path": "iam.tf",
                        "start_line": 4,
                        "end_line": 8,
                    }
                ).to_dict(),
                _make_evidence(
                    {
                        "kind": "world_entity",
                        "label": "aws_iam_role.worker",
                        "provenance_status": "PINNED_WORLD_ENTITY",
                    }
                ).to_dict(),
            ]
        }
    )
    review = _make_review(
        {
            "head_commit_sha": HEAD_SHA.upper(),
            "assessments": [_make_assessment({"findings": [finding.to_dict()]}).to_dict()],
        }
    )

    sarif = review_sarif(
        _make_outcome(review),
        ORG_ID,
        requested_review_id=str(REVIEW_ID).upper(),
    )
    json.dumps(sarif, allow_nan=False)

    assert sarif["version"] == "2.1.0"
    assert len(sarif["runs"]) == 1
    run = sarif["runs"][0]
    assert "versionControlProvenance" not in run
    assert run["tool"]["driver"]["name"] == "Proofline"
    assert len(run["tool"]["driver"]["rules"]) == 18
    assert run["invocations"][0]["executionSuccessful"] is True
    assert run["invocations"][0]["toolExecutionNotifications"] == []
    assert run["properties"]["headCommitSha"] == HEAD_SHA
    assert run["properties"]["organizationId"] == str(ORG_ID)
    assert run["properties"]["reviewUrl"] == REVIEW_URL
    assert run["properties"]["outcome"] == "COMPLETED"

    assert len(run["results"]) == 1
    result = run["results"][0]
    assert result["ruleId"] == "iam_permissions"
    assert result["ruleIndex"] == 4
    assert result["level"] == "error"
    assert result["partialFingerprints"] == {"prooflineFinding/v1": "fp-iam-wildcard"}
    assert result["locations"] == [
        {
            "physicalLocation": {
                "artifactLocation": {
                    "uri": "infra/iam%20policy%20%28v1%29%21.tf",
                    "uriBaseId": "%SRCROOT%",
                },
                "region": {"startLine": 14, "endLine": 20},
            }
        }
    ]
    assert result["relatedLocations"] == [
        {
            "physicalLocation": {
                "artifactLocation": {
                    "uri": "infra/role.tf",
                    "uriBaseId": "%SRCROOT%",
                },
                "region": {"startLine": 30, "endLine": 30},
            }
        }
    ]
    assert result["properties"]["locationStatus"] == "LOCATED"
    assert [e["locationStatus"] for e in result["properties"]["evidenceReferences"]] == [
        "DIFFERENT_COMMIT",
        "UNVERIFIED_PROVENANCE",
        "LOCATED",
        "LOCATED",
        "LOCATED",
        "COMPANION_REPOSITORY",
        "NON_CODE_REFERENCE",
    ]


def test_rejects_bad_commits_paths_and_regions_without_repairing_them() -> None:
    finding = _make_finding(
        {
            "finding_fingerprint": None,
            "severity": "WARNING",
            "evidence_refs": [
                _make_evidence(
                    {
                        "commit_sha": f" {SHA256_HEAD}\n",
                        "repository_path": "src/a.ts",
                        "start_line": 1,
                        "end_line": 2,
                    }
                ).to_dict(),
                _make_evidence(
                    {
                        "commit_sha": None,
                        "repository_path": "src/b.ts",
                        "start_line": 1,
                        "end_line": 2,
                    }
                ).to_dict(),
                _make_evidence(
                    {
                        "commit_sha": SHA256_HEAD,
                        "repository_path": "../secret.ts",
                        "start_line": 1,
                        "end_line": 2,
                    }
                ).to_dict(),
                _make_evidence(
                    {
                        "commit_sha": SHA256_HEAD,
                        "repository_path": "src/a\u202e.ts",
                        "start_line": 1,
                        "end_line": 2,
                    }
                ).to_dict(),
                _make_evidence(
                    {
                        "commit_sha": SHA256_HEAD,
                        "repository_path": "src/a\u0085.ts",
                        "start_line": 1,
                        "end_line": 2,
                    }
                ).to_dict(),
                _make_evidence(
                    {
                        "commit_sha": SHA256_HEAD,
                        "repository_path": "src/a:b.ts",
                        "start_line": 1,
                        "end_line": 2,
                    }
                ).to_dict(),
                _make_evidence(
                    {
                        "commit_sha": SHA256_HEAD,
                        "repository_path": "src\\a.ts",
                        "start_line": 1,
                        "end_line": 2,
                    }
                ).to_dict(),
                _make_evidence(
                    {
                        "commit_sha": SHA256_HEAD,
                        "repository_path": "src/\ud800.ts",
                        "start_line": 1,
                        "end_line": 2,
                    }
                ).to_dict(),
                _make_evidence(
                    {
                        "commit_sha": SHA256_HEAD,
                        "repository_path": "src/rev.ts",
                        "start_line": 20,
                        "end_line": 10,
                    }
                ).to_dict(),
                _make_evidence(
                    {
                        "commit_sha": SHA256_HEAD,
                        "repository_path": "src/noline.ts",
                        "start_line": None,
                        "end_line": None,
                    }
                ).to_dict(),
            ],
        }
    )
    finding.evidence_refs.append(
        CustomerEvidenceRef(
            kind="repository_file",
            label="bool.ts:1",
            provenance_status="VERIFIED_REPOSITORY_READ",
            commit_sha=SHA256_HEAD,
            repository_path="src/bool.ts",
            start_line=cast(Any, True),
            end_line=2,
        )
    )
    review = _make_review(
        {
            "head_commit_sha": SHA256_HEAD,
            "assessments": [_make_assessment({"findings": [finding.to_dict()]}).to_dict()],
        }
    )

    result = review_sarif(_make_outcome(review))["runs"][0]["results"][0]
    assert result["locations"] == []
    assert "relatedLocations" not in result
    assert "partialFingerprints" not in result
    assert result["properties"]["locationStatus"] == "NO_VERIFIED_REVIEWED_LOCATION"
    assert [e["locationStatus"] for e in result["properties"]["evidenceReferences"]] == [
        "INVALID_COMMIT",
        "COMMIT_UNAVAILABLE",
        "INVALID_PATH",
        "INVALID_PATH",
        "INVALID_PATH",
        "INVALID_PATH",
        "INVALID_PATH",
        "INVALID_PATH",
        "INVALID_REGION",
        "INVALID_REGION",
        "INVALID_REGION",
    ]


def test_escapes_sarif_message_placeholders_and_links() -> None:
    review = _make_review(
        {
            "assessments": [
                _make_assessment(
                    {
                        "environment_display_name": "prod [eu-{0}]\\1",
                        "status": "INCOMPLETE",
                        "incompleteness_kind": "WORLD_UNAVAILABLE",
                        "findings": [
                            _make_finding(
                                {
                                    "severity": "CRITICAL",
                                    "claim": "Use {0} and [click](1) or C:\\temp",
                                    "impact": "Brace } breaks placeholders",
                                }
                            ).to_dict()
                        ],
                    }
                ).to_dict()
            ]
        }
    )

    run = review_sarif(_make_outcome(review, status="INCOMPLETE"))["runs"][0]
    assert run["results"][0]["level"] == "error"
    assert (
        run["results"][0]["message"]["text"]
        == "Use {{0}} and \\[click\\](1) or C:\\\\temp\n\nBrace }} breaks placeholders"
    )
    assert run["invocations"][0]["executionSuccessful"] is False
    assert (
        run["invocations"][0]["toolExecutionNotifications"][0]["message"]["text"]
        == "prod \\[eu-{{0}}\\]\\\\1: WORLD_UNAVAILABLE"
    )


def test_marks_running_incomplete_and_timed_out_reviews_unsuccessful() -> None:
    running = _make_review({"status": "RUNNING", "assessments": [], "assessment_count": 1})
    running_run = review_sarif(_make_outcome(running, status="INCOMPLETE"))["runs"][0]
    assert running_run["invocations"][0]["executionSuccessful"] is False
    assert running_run["properties"]["outcome"] is None
    assert [
        n["properties"]["reasonCode"]
        for n in running_run["invocations"][0]["toolExecutionNotifications"]
    ] == ["REVIEW_IN_PROGRESS"]

    missing_receipt = _make_review(
        {
            "assessments": [
                _make_assessment(
                    {"checks": {"status": "READY", "receipt_recorded": False, "families": []}}
                ).to_dict()
            ]
        }
    )
    gap_run = review_sarif(_make_outcome(missing_receipt, status="INCOMPLETE"))["runs"][0]
    assert gap_run["invocations"][0]["executionSuccessful"] is False
    assert gap_run["properties"]["outcome"] == "INCOMPLETE"
    assert [
        n["properties"]["reasonCode"]
        for n in gap_run["invocations"][0]["toolExecutionNotifications"]
    ] == ["CHECK_RECEIPT_ABSENT", "REVIEW_RESULT_INCOMPLETE"]

    timed_out = review_sarif(_make_outcome(_make_review(), status="TIMED_OUT"))["runs"][0]
    assert timed_out["invocations"][0]["executionSuccessful"] is False
    assert timed_out["properties"]["outcome"] == "INCOMPLETE"
    assert [
        n["properties"]["reasonCode"]
        for n in timed_out["invocations"][0]["toolExecutionNotifications"]
    ] == ["REVIEW_TIMED_OUT"]


def test_code_only_findings_and_degradation_of_unusable_code_assessments() -> None:
    code_finding = _make_finding(
        {
            "id": str(CODE_FINDING_ID),
            "severity": "NOTE",
            "risk_domain": "concurrency",
            "lifecycle_state": "RESOLVED",
            "claim": "Shared map updated without lock",
            "impact": "Concurrent requests race",
            "evidence_refs": [
                _make_evidence(
                    {
                        "label": "src/cache.ts:12-18",
                        "commit_sha": HEAD_SHA,
                        "repository_path": "src/cache.ts",
                        "start_line": 12,
                        "end_line": 18,
                    }
                ).to_dict()
            ],
        }
    )
    review = _make_review(
        {
            "assessment_count": 0,
            "assessments": [],
            "code_assessment": _make_code_assessment(
                {"findings": [code_finding.to_dict()]}
            ).to_dict(),
        }
    )

    code_run = review_sarif(_make_outcome(review))["runs"][0]
    assert code_run["invocations"][0]["executionSuccessful"] is True
    assert len(code_run["tool"]["driver"]["rules"]) == 18 + 29
    assert len(code_run["results"]) == 1
    result = code_run["results"][0]
    assert result["ruleId"] == "concurrency"
    assert result["ruleIndex"] == 18 + 4
    assert result["level"] == "note"
    assert result["properties"]["lane"] == "CODE"
    assert "environment" not in result["properties"]
    assert result["properties"]["lifecycleState"] == "RESOLVED"
    assert result["message"]["text"].startswith("Code-only finding\n\n")

    off_commit = _make_review(
        {
            "assessment_count": 0,
            "assessments": [],
            "code_assessment": _make_code_assessment(
                {
                    "head_commit_sha": OTHER_SHA,
                    "findings": [_make_finding({"risk_domain": "logic"}).to_dict()],
                }
            ).to_dict(),
        }
    )
    off_run = review_sarif(_make_outcome(off_commit))["runs"][0]
    assert off_run["results"] == []
    assert off_run["invocations"][0]["executionSuccessful"] is False
    assert len(off_run["tool"]["driver"]["rules"]) == 18
    assert any(
        n["properties"]["reasonCode"] == "CODE_ASSESSMENT_UNAVAILABLE"
        for n in off_run["invocations"][0]["toolExecutionNotifications"]
    )

    withheld = _make_review(
        {
            "assessment_count": 0,
            "assessments": [],
            "code_assessment": _make_code_assessment(
                {
                    "findings": [
                        _make_finding({"risk_domain": "[withheld: environment value]"}).to_dict()
                    ]
                }
            ).to_dict(),
        }
    )
    withheld_run = review_sarif(_make_outcome(withheld))["runs"][0]
    assert withheld_run["results"] == []
    assert withheld_run["invocations"][0]["executionSuccessful"] is False


def test_mixed_env_and_code_reviews_export_both_lanes() -> None:
    env_finding = _make_finding({"risk_domain": "iam_permissions"})
    code_finding = _make_finding(
        {
            "id": str(CODE_FINDING_ID),
            "risk_domain": "logic",
            "claim": "Early return skips cleanup",
            "impact": "Descriptor leaks under load",
        }
    )

    # Complete ENV + complete CODE: both lanes emitted and executionSuccessful is True.
    complete_mixed = _make_review(
        {
            "assessments": [_make_assessment({"findings": [env_finding.to_dict()]}).to_dict()],
            "code_assessment": _make_code_assessment(
                {"findings": [code_finding.to_dict()]}
            ).to_dict(),
        }
    )
    complete_run = review_sarif(_make_outcome(complete_mixed))["runs"][0]
    assert complete_run["properties"]["outcome"] == "COMPLETED"
    assert complete_run["invocations"][0]["executionSuccessful"] is True
    assert complete_run["invocations"][0]["toolExecutionNotifications"] == []
    assert len(complete_run["tool"]["driver"]["rules"]) == 18 + 29
    assert [r["properties"]["lane"] for r in complete_run["results"]] == ["CODE", "ENV"]
    assert complete_run["results"][0]["ruleIndex"] == 18
    assert complete_run["results"][1]["ruleIndex"] == 4

    # Complete ENV + incomplete CODE: both lanes still emitted, executionSuccessful is False.
    incomplete_mixed = _make_review(
        {
            "assessments": [_make_assessment({"findings": [env_finding.to_dict()]}).to_dict()],
            "code_assessment": _make_code_assessment(
                {
                    "status": "INCOMPLETE",
                    "incompleteness_kind": "MODEL_BUDGET_EXHAUSTED",
                    "findings": [code_finding.to_dict()],
                }
            ).to_dict(),
        }
    )
    incomplete_run = review_sarif(_make_outcome(incomplete_mixed))["runs"][0]
    assert incomplete_run["properties"]["outcome"] == "COMPLETED"
    assert incomplete_run["invocations"][0]["executionSuccessful"] is False
    assert [r["properties"]["lane"] for r in incomplete_run["results"]] == ["CODE", "ENV"]
    assert any(
        n["properties"]["reasonCode"] == "MODEL_BUDGET_EXHAUSTED"
        for n in incomplete_run["invocations"][0]["toolExecutionNotifications"]
    )

    # Bad CODE id or malformed CODE finding degrades CODE without losing ENV findings.
    bad_id = _make_code_assessment()
    bad_id.id = cast(Any, "unknown")
    bad_finding = _make_code_assessment()
    bad_finding.findings = [cast(Any, object())]
    for bad_code in (bad_id, bad_finding):
        review = _make_review(
            {
                "assessments": [_make_assessment({"findings": [env_finding.to_dict()]}).to_dict()],
            }
        )
        review.code_assessment = bad_code
        run = review_sarif(_make_outcome(review))["runs"][0]
        assert len(run["results"]) == 1
        assert run["results"][0]["properties"]["lane"] == "ENV"
        assert "codeAssessment" not in run["properties"]
        assert run["invocations"][0]["executionSuccessful"] is False
        assert any(
            n["properties"]["reasonCode"] == "CODE_ASSESSMENT_UNAVAILABLE"
            for n in run["invocations"][0]["toolExecutionNotifications"]
        )


def test_refusals_and_terminal_statuses() -> None:
    with pytest.raises(TypeError, match="requires a ReviewOutcome"):
        review_sarif(cast(Any, {}))

    with pytest.raises(ValueError, match="No review result"):
        review_sarif(_make_outcome(None))

    with pytest.raises(ValueError, match="retained pull-request review"):
        review_sarif(_make_outcome(_make_review({"kind": "PATCH", "head_commit_sha": SHA256_HEAD})))

    with pytest.raises(ValueError, match="does not record a full commit SHA"):
        review_sarif(_make_outcome(_make_review({"head_commit_sha": None})))

    with pytest.raises(ValueError, match="SARIF export refused"):
        review_sarif(
            _make_outcome(_make_review()),
            requested_review_id="01944c2e-5b7f-7a10-8a11-999999999999",
        )

    with pytest.raises(ValueError, match="unsupported severity INFO"):
        review_sarif(
            _make_outcome(
                _make_review(
                    {
                        "assessments": [
                            _make_assessment(
                                {"findings": [_make_finding({"severity": "INFO"}).to_dict()]}
                            ).to_dict()
                        ]
                    }
                )
            )
        )

    with pytest.raises(ValueError, match="unsupported risk domain"):
        review_sarif(
            _make_outcome(
                _make_review(
                    {
                        "assessments": [
                            _make_assessment(
                                {
                                    "findings": [
                                        _make_finding(
                                            {"risk_domain": "[withheld: environment value]"}
                                        ).to_dict()
                                    ]
                                }
                            ).to_dict()
                        ]
                    }
                )
            )
        )

    malformed_none = _make_review()
    malformed_none.assessments = [cast(Any, None)]
    with pytest.raises(ValueError, match="malformed assessment; SARIF export refused"):
        review_sarif(_make_outcome(malformed_none))

    malformed_reasons_str = _make_review()
    malformed_reasons_str.assessments[0].reason_codes = cast(Any, "OUT_OF_CREDITS")
    with pytest.raises(ValueError, match="malformed assessment; SARIF export refused"):
        review_sarif(_make_outcome(malformed_reasons_str))

    malformed_reasons_int = _make_review()
    malformed_reasons_int.assessments[0].reason_codes = cast(Any, [42])
    with pytest.raises(ValueError, match="malformed assessment; SARIF export refused"):
        review_sarif(_make_outcome(malformed_reasons_int))

    bool_count = _make_review()
    bool_count.assessment_count = cast(Any, True)
    with pytest.raises(ValueError, match="valid assessment list"):
        review_sarif(_make_outcome(bool_count))

    with pytest.raises(TypeError, match="tool_version must be a non-empty string"):
        review_sarif(_make_outcome(_make_review()), tool_version=cast(Any, 123))

    with pytest.raises(ValueError, match="tool_version must be a non-empty string"):
        review_sarif(_make_outcome(_make_review()), tool_version="")

    with pytest.raises(TypeError, match="requested_review_id must be a string or UUID"):
        review_sarif(_make_outcome(_make_review()), requested_review_id=cast(Any, 123))

    with pytest.raises(ValueError, match="organization_id must be a non-empty string or UUID"):
        review_sarif(_make_outcome(_make_review()), organization_id="")

    with pytest.raises(ValueError) as exc_info:
        review_sarif(_make_outcome(_make_review({"kind": "PATCH\x1b[2J\u202e"})))
    message = str(exc_info.value)
    assert "\x1b" not in message
    assert "\u202e" not in message
    assert "\ufffd" in message

    for status, expected_outcome, reason_code in (
        ("FAILED", "FAILED", "REVIEW_FAILED"),
        ("STOPPED", "STOPPED", "REVIEW_STOPPED"),
        ("SUPERSEDED", "STOPPED", "REVIEW_STOPPED"),
        ("MYSTERY", "INCOMPLETE", "REVIEW_RESULT_INCOMPLETE"),
    ):
        review = _make_review(
            {
                "status": status,
                "environment_coverage": "UNRECOGNIZED",
                "assessments": [],
                "assessment_count": 0,
            }
        )
        run = review_sarif(_make_outcome(review, status="INCOMPLETE"))["runs"][0]
        assert run["properties"]["outcome"] == expected_outcome
        assert run["properties"]["environmentCoverage"] == "UNKNOWN"
        assert run["invocations"][0]["executionSuccessful"] is False
        assert any(
            n["properties"]["reasonCode"] == reason_code
            for n in run["invocations"][0]["toolExecutionNotifications"]
        )
