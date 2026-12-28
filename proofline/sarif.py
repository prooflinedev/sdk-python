"""Read-only SARIF 2.1.0 projection matching ``proofline findings --sarif``."""

from __future__ import annotations

import re
from typing import Any, Literal
from uuid import UUID

from ._generated.models.customer_assessment import CustomerAssessment
from ._generated.models.customer_code_assessment import CustomerCodeAssessment
from ._generated.models.customer_review_detail import CustomerReviewDetail
from ._generated.types import Unset
from ._transport import VERSION as SDK_VERSION
from .outcomes import COMPLETE_CHECKS, COMPLETE_LIFECYCLES, ReviewOutcome

_SCHEMA = (
    "https://docs.oasis-open.org/sarif/sarif/v2.1.0/errata01/os/schemas/sarif-schema-2.1.0.json"
)

# Public domains-v5 catalog, in the exact order of prooflinedev/cli/src/sarif.rs.
_DOMAINS: tuple[str, ...] = (
    "artifact_identity",
    "deployment_workflow",
    "runtime_configuration",
    "network_reachability",
    "iam_permissions",
    "datastore_compatibility",
    "resource_capacity",
    "rollout_topology",
    "runtime_architecture",
    "environment_binding",
    "dependency_reachability",
    "data_integrity",
    "external_side_effects",
    "application_security",
    "scalability",
    "availability_resilience",
    "observability",
    "source_coverage",
)

# Baseline, quality, and deterministic CODE categories in CLI order so ruleIndex aligns.
_CODE_DOMAINS: tuple[str, ...] = (
    "logic",
    "edge_case",
    "error_handling",
    "state_transition",
    "concurrency",
    "resource_lifecycle",
    "credential_exposure",
    "authorization",
    "injection",
    "test_quality",
    "api_contract",
    "prompt_instruction",
    "doc_drift",
    "ci_workflow",
    "performance",
    "maintainability",
    "test_marker",
    "removed_assertion",
    "debug_residue",
    "committed_secret",
    "architecture_rule",
    "deleted_test",
    "duplicate_logic",
    "license_policy",
    "migration_compatibility",
    "removed_import",
    "repository_rule",
    "stale_doc_comment",
    "workflow_injection",
)

_DOMAIN_INDEX: dict[str, int] = {domain: index for index, domain in enumerate(_DOMAINS)}
_CODE_DOMAIN_INDEX: dict[str, int] = {domain: index for index, domain in enumerate(_CODE_DOMAINS)}

_KNOWN_ASSESSMENTS = frozenset(
    ("PENDING", "RUNNING", "COMPLETED", "INCOMPLETE", "FAILED", "STOPPED", "SUPERSEDED", "EXCLUDED")
)
_KNOWN_CODE_STATUSES = frozenset(("PENDING", "RUNNING", "COMPLETED", "INCOMPLETE", "EXCLUDED"))
_KNOWN_COVERAGE = frozenset(("CHECKED", "NOT_CHECKED", "UNKNOWN"))
_WITHHELD_MARKER = "[withheld: environment value]"

_UUID_RE = re.compile(
    r"^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$",
    re.IGNORECASE | re.ASCII,
)
_HEX_SHA_RE = re.compile(r"^(?:[0-9a-fA-F]{40}|[0-9a-fA-F]{64})$", re.ASCII)
_HEX_DIGITS = "0123456789ABCDEF"
_UINT32_MAX = 0xFFFF_FFFF

SarifLocationStatus = Literal[
    "LOCATED",
    "NO_VERIFIED_REVIEWED_LOCATION",
    "NON_CODE_REFERENCE",
    "COMPANION_REPOSITORY",
    "UNVERIFIED_PROVENANCE",
    "COMMIT_UNAVAILABLE",
    "INVALID_COMMIT",
    "DIFFERENT_COMMIT",
    "INVALID_PATH",
    "INVALID_REGION",
]

_SarifLevel = Literal["error", "warning", "note"]
_TerminalOutcome = Literal["COMPLETED", "INCOMPLETE", "FAILED", "STOPPED"]


def _is_unset_or_none(value: object) -> bool:
    return value is None or isinstance(value, Unset)


def _optional_str(value: object) -> bool:
    return _is_unset_or_none(value) or isinstance(value, str)


def _optional_strs(value: object) -> bool:
    return _is_unset_or_none(value) or (
        isinstance(value, list) and all(isinstance(item, str) for item in value)
    )


def _is_uuid_value(value: object) -> bool:
    return isinstance(value, UUID) or (isinstance(value, str) and bool(_UUID_RE.fullmatch(value)))


def _is_id_value(value: object) -> bool:
    return isinstance(value, UUID) or (isinstance(value, str) and bool(value))


def _is_full_hex_sha(value: object) -> bool:
    return isinstance(value, str) and bool(_HEX_SHA_RE.fullmatch(value))


def _is_positive_uint32(value: object) -> bool:
    return type(value) is int and 1 <= value <= _UINT32_MAX


def _one_line(raw: object) -> str:
    text = raw if isinstance(raw, str) else str(raw)
    out: list[str] = []
    for ch in text:
        code = ord(ch)
        if code in (0x0A, 0x0D, 0x09):
            out.append(" ")
        elif (
            code <= 0x1F
            or 0x7F <= code <= 0x9F
            or code in (0x200E, 0x200F)
            or 0x202A <= code <= 0x202E
            or 0x2066 <= code <= 0x2069
        ):
            out.append("\ufffd")
        else:
            out.append(ch)
    return re.sub(r" +", " ", "".join(out)).strip()


def _literal_message(raw: str) -> dict[str, str]:
    # SARIF 2.1.0 sections 3.11.5-6 parse braces and bracket links even in message.text.
    out: list[str] = []
    for ch in raw:
        if ch == "{":
            out.append("{{")
        elif ch == "}":
            out.append("}}")
        elif ch in ("\\", "[", "]"):
            out.append(f"\\{ch}")
        else:
            out.append(ch)
    return {"text": "".join(out)}


def _is_forbidden_path_char(code: int) -> bool:
    # Reject C0, DEL, C1 controls, lone surrogates, backslashes, colons, and bidi controls.
    return (
        code <= 0x1F
        or 0x7F <= code <= 0x9F
        or 0xD800 <= code <= 0xDFFF
        or code in (0x5C, 0x3A, 0x200E, 0x200F)
        or 0x202A <= code <= 0x202E
        or 0x2066 <= code <= 0x2069
    )


def _valid_path(path: str) -> bool:
    if not path:
        return False
    for part in path.split("/"):
        if part in ("", ".", ".."):
            return False
    return not any(_is_forbidden_path_char(ord(ch)) for ch in path)


def _path_uri(path: str) -> str:
    # RFC 3986 unreserved characters plus '/', matching CLI path_uri byte for byte.
    out: list[str] = []
    for byte in path.encode("utf-8"):
        if (
            0x30 <= byte <= 0x39
            or 0x41 <= byte <= 0x5A
            or 0x61 <= byte <= 0x7A
            or byte in (0x2D, 0x2E, 0x5F, 0x7E, 0x2F)
        ):
            out.append(chr(byte))
        else:
            out.append(f"%{_HEX_DIGITS[byte >> 4]}{_HEX_DIGITS[byte & 0x0F]}")
    return "".join(out)


def _same_sha(recorded: object, actual: str) -> bool:
    if _is_unset_or_none(recorded):
        return True
    return isinstance(recorded, str) and recorded.lower() == actual.lower()


def _has_valid_code_finding_shape(value: object) -> bool:
    return (
        value is not None
        and _is_uuid_value(getattr(value, "id", None))
        and isinstance(getattr(value, "severity", None), str)
        and isinstance(getattr(value, "risk_domain", None), str)
        and isinstance(getattr(value, "claim", None), str)
        and isinstance(getattr(value, "impact", None), str)
        and isinstance(getattr(value, "lifecycle_state", None), str)
        and isinstance(getattr(value, "evidence_refs", None), list)
    )


def _usable_code_assessment(review: CustomerReviewDetail) -> CustomerCodeAssessment | None:
    # Read code_assessment independently of ENV assessments so mixed reviews keep both lanes.
    code = getattr(review, "code_assessment", None)
    if _is_unset_or_none(code):
        return None
    if not isinstance(code, CustomerCodeAssessment):
        return None
    status = code.status
    if (
        not _is_uuid_value(code.id)
        or not isinstance(code.base_commit_sha, str)
        or not code.base_commit_sha
        or not isinstance(code.head_commit_sha, str)
        or not code.head_commit_sha
        or not isinstance(code.findings, list)
        or any(not _has_valid_code_finding_shape(finding) for finding in code.findings)
        or not isinstance(status, str)
        or str(status) not in _KNOWN_CODE_STATUSES
        or not _optional_str(code.incompleteness_kind)
        or not _optional_strs(code.reason_codes)
    ):
        return None
    if (
        not _same_sha(review.head_commit_sha, code.head_commit_sha)
        or not _same_sha(review.base_commit_sha, code.base_commit_sha)
        or any(finding.risk_domain == _WITHHELD_MARKER for finding in code.findings)
    ):
        return None
    return code


def _code_unavailable(review: CustomerReviewDetail, code: CustomerCodeAssessment | None) -> bool:
    if code is not None:
        return False
    raw_code = getattr(review, "code_assessment", None)
    return not _is_unset_or_none(raw_code) or (
        review.assessment_count == 0 and len(review.assessments) == 0
    )


def _code_gap(code: CustomerCodeAssessment) -> list[str] | None:
    reasons = list(code.reason_codes) if isinstance(code.reason_codes, list) else []
    if isinstance(code.incompleteness_kind, str) and code.incompleteness_kind:
        reasons.append(code.incompleteness_kind)
    if not reasons and str(code.status) != "COMPLETED":
        reasons.append("CODE_ASSESSMENT_STATE_UNAVAILABLE")
    return reasons or None


def _assessment_gap(assessment: CustomerAssessment) -> list[str] | None:
    checks = getattr(assessment, "checks", None)
    receipt_recorded = getattr(checks, "receipt_recorded", None)
    checks_status = getattr(checks, "status", None)
    families = getattr(checks, "families", None)
    check_gap = (
        checks is None
        or type(receipt_recorded) is not bool
        or not isinstance(checks_status, str)
        or not isinstance(families, list)
        or not receipt_recorded
        or checks_status not in COMPLETE_CHECKS
        or any(
            check is None
            or not isinstance(getattr(check, "outcome", None), str)
            or not isinstance(getattr(check, "lifecycle", None), str)
            or check.outcome not in COMPLETE_CHECKS
            or check.lifecycle not in COMPLETE_LIFECYCLES
            for check in families
        )
    )
    reasons = list(assessment.reason_codes) if isinstance(assessment.reason_codes, list) else []
    kind = assessment.incompleteness_kind
    release_gap = assessment.release_evidence_gap
    has_kind = isinstance(kind, str) and bool(kind)
    has_release_gap = isinstance(release_gap, str) and bool(release_gap)
    if (
        assessment.status == "COMPLETED"
        and not check_gap
        and not reasons
        and not has_release_gap
        and not has_kind
    ):
        return None
    if has_kind:
        assert isinstance(kind, str)
        reasons.append(kind)
    if has_release_gap:
        assert isinstance(release_gap, str)
        reasons.append(release_gap)
    if check_gap:
        reasons.append("CHECKS_UNRESOLVED" if receipt_recorded is True else "CHECK_RECEIPT_ABSENT")
    if not reasons:
        reasons.append(
            "ASSESSMENT_RESULT_UNAVAILABLE"
            if assessment.status in _KNOWN_ASSESSMENTS
            else "UNKNOWN_ASSESSMENT_STATUS"
        )
    return reasons


def _review_terminal(
    review: CustomerReviewDetail,
    code: CustomerCodeAssessment | None,
) -> _TerminalOutcome | None:
    if review.status in ("PENDING", "RUNNING"):
        return None
    if review.status == "FAILED":
        return "FAILED"
    if review.status in ("STOPPED", "SUPERSEDED"):
        return "STOPPED"
    if review.status == "COMPLETED" and review.assessment_count == len(review.assessments):
        if len(review.assessments) == 0:
            complete = code is not None and _code_gap(code) is None
        else:
            complete = all(_assessment_gap(a) is None for a in review.assessments)
        return "COMPLETED" if complete else "INCOMPLETE"
    return "INCOMPLETE"


def _normalize_id(value: UUID | str | None, name: str) -> str | None:
    if value is None:
        return None
    if isinstance(value, UUID):
        return str(value)
    if isinstance(value, str):
        if not value:
            raise ValueError(f"{name} must be a non-empty string or UUID")
        return value
    raise TypeError(f"{name} must be a string or UUID")


def _validate_options(
    organization_id: UUID | str | None,
    requested_review_id: UUID | str | None,
    review_url: str | None,
    tool_version: str | None,
) -> tuple[str | None, str | None, str | None, str]:
    org_id = _normalize_id(organization_id, "organization_id")
    req_review_id = _normalize_id(requested_review_id, "requested_review_id")
    if review_url is not None and not isinstance(review_url, str):
        raise TypeError("review_url must be a string")
    if tool_version is not None:
        if not isinstance(tool_version, str):
            raise TypeError("tool_version must be a non-empty string")
        if not tool_version:
            raise ValueError("tool_version must be a non-empty string")
    return org_id, req_review_id, review_url, tool_version or SDK_VERSION


def _validate_assessments(review: CustomerReviewDetail) -> None:
    for assessment in review.assessments:
        if (
            assessment is None
            or not _is_id_value(getattr(assessment, "id", None))
            or not isinstance(getattr(assessment, "status", None), str)
            or not isinstance(getattr(assessment, "findings", None), list)
            or not _optional_strs(getattr(assessment, "reason_codes", None))
            or not _optional_str(getattr(assessment, "incompleteness_kind", None))
            or not _optional_str(getattr(assessment, "release_evidence_gap", None))
        ):
            raise ValueError(
                f"review {_one_line(review.id)} contains a malformed assessment; "
                "SARIF export refused"
            )


def _validate_subject(
    review: CustomerReviewDetail,
    requested_review_id: str | None,
) -> str:
    review_id = getattr(review, "id", None)
    if not _is_id_value(review_id):
        raise ValueError("review must include an id")
    review_id_text = str(review_id)
    if requested_review_id is not None and review_id_text.lower() != requested_review_id.lower():
        raise ValueError(
            f"requested review {_one_line(requested_review_id)}, "
            f"but the server returned review {_one_line(review_id_text)}; SARIF export refused"
        )
    review_kind = getattr(review, "kind", None)
    if review_kind != "PULL_REQUEST":
        raise ValueError(
            f"review {_one_line(review_id_text)} has kind {_one_line(review_kind)}; "
            "SARIF export requires a retained pull-request review"
        )
    head = getattr(review, "head_commit_sha", None)
    if not _is_full_hex_sha(head):
        raise ValueError(
            f"review {_one_line(review_id_text)} does not record a full commit SHA; "
            "SARIF export requires an immutable pull-request head"
        )
    status = getattr(review, "status", None)
    if not isinstance(status, str) or not status:
        raise ValueError(f"review {_one_line(review_id_text)} does not record a status")
    count = getattr(review, "assessment_count", None)
    assessments = getattr(review, "assessments", None)
    if type(count) is not int or count < 0 or not isinstance(assessments, list):
        raise ValueError(
            f"review {_one_line(review_id_text)} does not record a valid assessment list"
        )
    _validate_assessments(review)
    assert isinstance(head, str)
    return head.lower()


def _classify_evidence(
    reference: object,
    head: str,
) -> tuple[Literal[True], str, int, int] | tuple[Literal[False], SarifLocationStatus]:
    kind = getattr(reference, "kind", None)
    companion = getattr(reference, "companion_repository", None)
    if kind == "companion_repository_file" or not _is_unset_or_none(companion):
        return False, "COMPANION_REPOSITORY"
    if kind != "repository_file":
        return False, "NON_CODE_REFERENCE"
    if getattr(reference, "provenance_status", None) != "VERIFIED_REPOSITORY_READ":
        return False, "UNVERIFIED_PROVENANCE"
    commit_sha = getattr(reference, "commit_sha", None)
    if not isinstance(commit_sha, str):
        return False, "COMMIT_UNAVAILABLE"
    if not _is_full_hex_sha(commit_sha):
        return False, "INVALID_COMMIT"
    if commit_sha.lower() != head:
        return False, "DIFFERENT_COMMIT"
    repo_path = getattr(reference, "repository_path", None)
    if not isinstance(repo_path, str) or not _valid_path(repo_path):
        return False, "INVALID_PATH"
    start_line = getattr(reference, "start_line", None)
    if not _is_positive_uint32(start_line):
        return False, "INVALID_REGION"
    assert isinstance(start_line, int)
    raw_end = getattr(reference, "end_line", None)
    end_line = start_line if _is_unset_or_none(raw_end) else raw_end
    if not _is_positive_uint32(end_line):
        return False, "INVALID_REGION"
    assert isinstance(end_line, int)
    if end_line < start_line:
        return False, "INVALID_REGION"
    return True, repo_path, start_line, end_line


def _map_severity(finding: object, finding_id: str) -> _SarifLevel:
    severity = getattr(finding, "severity", None)
    if severity in ("CRITICAL", "SERIOUS"):
        return "error"
    if severity == "WARNING":
        return "warning"
    if severity == "NOTE":
        return "note"
    raise ValueError(
        f"finding {_one_line(finding_id)} has unsupported severity "
        f"{_one_line(severity)}; SARIF export refused"
    )


def _build_finding_result(
    finding: object,
    *,
    lane: Literal["ENV", "CODE"],
    assessment_id: str,
    head: str,
    environment: str | None = None,
) -> dict[str, Any]:
    raw_id = getattr(finding, "id", None)
    if finding is None or not _is_id_value(raw_id):
        raise ValueError("review contains a malformed finding; SARIF export refused")
    finding_id = str(raw_id)
    level = _map_severity(finding, finding_id)
    risk_domain = getattr(finding, "risk_domain", None)
    domain_map = _DOMAIN_INDEX if lane == "ENV" else _CODE_DOMAIN_INDEX
    domain_index = domain_map.get(risk_domain) if isinstance(risk_domain, str) else None
    if domain_index is None:
        raise ValueError(
            f"finding {_one_line(finding_id)} has unsupported risk domain "
            f"{_one_line(risk_domain)}; SARIF export refused"
        )
    if lane == "ENV":
        rule_id = _DOMAINS[domain_index]
        rule_index = domain_index
    else:
        rule_id = _CODE_DOMAINS[domain_index]
        rule_index = len(_DOMAINS) + domain_index

    all_locations: list[dict[str, Any]] = []
    seen_locations: set[tuple[str, int, int]] = set()
    raw_refs = getattr(finding, "evidence_refs", None)
    evidence_refs = raw_refs if isinstance(raw_refs, list) else []
    evidence_properties: list[dict[str, Any]] = []

    for reference in evidence_refs:
        ref_kind = getattr(reference, "kind", None)
        if reference is None or not isinstance(ref_kind, str):
            continue
        classified = _classify_evidence(reference, head)
        if classified[0]:
            _, repo_path, start_line, end_line = classified
            key = (repo_path, start_line, end_line)
            if key not in seen_locations:
                seen_locations.add(key)
                all_locations.append(
                    {
                        "physicalLocation": {
                            "artifactLocation": {
                                "uri": _path_uri(repo_path),
                                "uriBaseId": "%SRCROOT%",
                            },
                            "region": {
                                "startLine": start_line,
                                "endLine": end_line,
                            },
                        }
                    }
                )
            ref_location_status: SarifLocationStatus = "LOCATED"
        else:
            ref_location_status = classified[1]

        prov = getattr(reference, "provenance_status", None)
        commit_sha = getattr(reference, "commit_sha", None)
        companion = getattr(reference, "companion_repository", None)
        ref_path = getattr(reference, "repository_path", None)
        ref_start = getattr(reference, "start_line", None)
        ref_end = getattr(reference, "end_line", None)
        evidence_properties.append(
            {
                "kind": ref_kind,
                "provenanceStatus": prov if isinstance(prov, str) else None,
                "commitSha": commit_sha if isinstance(commit_sha, str) else None,
                "companionRepository": companion if isinstance(companion, str) else None,
                "repositoryPath": ref_path if isinstance(ref_path, str) else None,
                "startLine": ref_start if type(ref_start) is int else None,
                "endLine": ref_end if type(ref_end) is int else None,
                "locationStatus": ref_location_status,
            }
        )

    primary_locations = all_locations[:1]
    related_locations = all_locations[1:]
    location_status: Literal["LOCATED", "NO_VERIFIED_REVIEWED_LOCATION"] = (
        "LOCATED" if primary_locations else "NO_VERIFIED_REVIEWED_LOCATION"
    )

    raw_claim = getattr(finding, "claim", None)
    raw_impact = getattr(finding, "impact", None)
    claim = raw_claim if isinstance(raw_claim, str) else ""
    impact = raw_impact if isinstance(raw_impact, str) else ""
    raw_message = (
        f"Code-only finding\n\n{claim}\n\n{impact}" if lane == "CODE" else f"{claim}\n\n{impact}"
    )

    raw_lifecycle = getattr(finding, "lifecycle_state", None)
    result_properties: dict[str, Any] = {
        "findingId": finding_id,
        "assessmentId": assessment_id,
        "lane": lane,
    }
    if lane == "ENV":
        result_properties["environment"] = environment if environment is not None else ""
    result_properties["lifecycleState"] = raw_lifecycle if isinstance(raw_lifecycle, str) else ""
    result_properties["locationStatus"] = location_status
    remediation = getattr(finding, "remediation", None)
    if isinstance(remediation, str):
        result_properties["remediation"] = remediation
    result_properties["evidenceReferences"] = evidence_properties

    result: dict[str, Any] = {
        "ruleId": rule_id,
        "ruleIndex": rule_index,
        "level": level,
        "message": _literal_message(raw_message),
        "locations": primary_locations,
        "properties": result_properties,
    }
    fingerprint = getattr(finding, "finding_fingerprint", None)
    if isinstance(fingerprint, str) and fingerprint:
        result["partialFingerprints"] = {"prooflineFinding/v1": fingerprint}
    if related_locations:
        result["relatedLocations"] = related_locations
    return result


def review_sarif(
    outcome: ReviewOutcome,
    organization_id: UUID | str | None = None,
    *,
    requested_review_id: UUID | str | None = None,
    review_url: str | None = None,
    tool_version: str | None = None,
) -> dict[str, Any]:
    """Project a retained pull-request ``ReviewOutcome`` into a SARIF 2.1.0 document.

    A primary or related SARIF location is emitted only for an evidence reference
    with ``kind == "repository_file"``, ``provenance_status == "VERIFIED_REPOSITORY_READ"``,
    a valid repository-relative path and line region, and a full ``commit_sha`` matching
    the review's ``head_commit_sha``. Mismatched, companion, malformed, and unverified
    references stay in ``properties.evidenceReferences`` with their ``locationStatus``.

    Both ``code_assessment`` and environment ``assessments`` are exported when present.
    """
    if not isinstance(outcome, ReviewOutcome):
        raise TypeError("review_sarif requires a ReviewOutcome")
    org_id, req_review_id, explicit_url, version = _validate_options(
        organization_id, requested_review_id, review_url, tool_version
    )
    review = outcome.review
    if review is None:
        raise ValueError("No review result is available; SARIF export refused")

    head = _validate_subject(review, req_review_id)
    code = _usable_code_assessment(review)
    state = _review_terminal(review, code)
    results: list[dict[str, Any]] = []
    notifications: list[dict[str, Any]] = []
    assessments_props: list[dict[str, Any]] = []

    code_assessment_props: dict[str, Any] | None = None
    if code is not None:
        code_id = str(code.id)
        for finding in code.findings:
            results.append(
                _build_finding_result(
                    finding,
                    lane="CODE",
                    assessment_id=code_id,
                    head=head,
                )
            )
        code_reasons = _code_gap(code) or []
        for reason in code_reasons:
            notifications.append(
                {
                    "level": "error",
                    "message": _literal_message(f"Code-only: {reason}"),
                    "properties": {
                        "assessmentId": code_id,
                        "reasonCode": reason,
                    },
                }
            )
        code_assessment_props = {
            "id": code_id,
            "status": str(code.status),
            "baseCommitSha": code.base_commit_sha,
            "headCommitSha": code.head_commit_sha,
            "gapReasons": code_reasons,
        }

    for assessment in review.assessments:
        assessment_id = str(assessment.id)
        env_name = (
            assessment.environment_display_name
            if isinstance(assessment.environment_display_name, str)
            else ""
        )
        for finding in assessment.findings:
            results.append(
                _build_finding_result(
                    finding,
                    lane="ENV",
                    assessment_id=assessment_id,
                    environment=env_name,
                    head=head,
                )
            )
        unique_reasons = sorted(set(_assessment_gap(assessment) or ()))
        for reason in unique_reasons:
            notifications.append(
                {
                    "level": "error",
                    "message": _literal_message(f"{env_name}: {reason}"),
                    "properties": {
                        "assessmentId": assessment_id,
                        "reasonCode": reason,
                    },
                }
            )
        assessments_props.append(
            {
                "id": assessment_id,
                "environment": env_name,
                "status": assessment.status,
                "gapReasons": unique_reasons,
            }
        )

    if state != "COMPLETED":
        if state is None:
            reason = "REVIEW_IN_PROGRESS"
        elif state == "FAILED":
            reason = "REVIEW_FAILED"
        elif state == "STOPPED":
            reason = "REVIEW_STOPPED"
        else:
            reason = "REVIEW_RESULT_INCOMPLETE"
        notifications.append(
            {
                "level": "error",
                "message": _literal_message(f"Review {review.id}: {reason}"),
                "properties": {"reasonCode": reason},
            }
        )
    elif outcome.status == "TIMED_OUT":
        state = "INCOMPLETE"
        notifications.append(
            {
                "level": "error",
                "message": _literal_message(f"Review {review.id}: REVIEW_TIMED_OUT"),
                "properties": {"reasonCode": "REVIEW_TIMED_OUT"},
            }
        )

    if _code_unavailable(review, code):
        notifications.append(
            {
                "level": "error",
                "message": _literal_message("Code-only: CODE_ASSESSMENT_UNAVAILABLE"),
                "properties": {"reasonCode": "CODE_ASSESSMENT_UNAVAILABLE"},
            }
        )

    rules: list[dict[str, str]] = [{"id": domain} for domain in _DOMAINS]
    if code is not None:
        rules.extend({"id": domain} for domain in _CODE_DOMAINS)

    raw_coverage = getattr(review, "environment_coverage", None)
    coverage = (
        raw_coverage
        if isinstance(raw_coverage, str) and raw_coverage in _KNOWN_COVERAGE
        else "UNKNOWN"
    )

    resolved_url = explicit_url if explicit_url is not None else (outcome.review_url or None)
    properties: dict[str, Any] = {
        "reviewId": str(review.id),
    }
    if org_id is not None:
        properties["organizationId"] = org_id
    if resolved_url:
        properties["reviewUrl"] = resolved_url
    repo = getattr(review, "repository_full_name", None)
    pr_number = getattr(review, "pull_request_number", None)
    run_number = getattr(review, "run_number", None)
    properties["headCommitSha"] = head
    properties["repository"] = repo if isinstance(repo, str) else None
    properties["pullRequestNumber"] = pr_number if type(pr_number) is int else None
    properties["runNumber"] = run_number if type(run_number) is int else None
    properties["reviewStatus"] = review.status
    properties["outcome"] = state
    properties["environmentCoverage"] = coverage
    properties["assessmentCount"] = review.assessment_count
    properties["assessments"] = assessments_props
    if code_assessment_props is not None:
        properties["codeAssessment"] = code_assessment_props

    return {
        "$schema": _SCHEMA,
        "version": "2.1.0",
        "runs": [
            {
                "tool": {
                    "driver": {
                        "name": "Proofline",
                        "version": version,
                        "rules": rules,
                    }
                },
                "invocations": [
                    {
                        "executionSuccessful": state == "COMPLETED" and not notifications,
                        "toolExecutionNotifications": notifications,
                    }
                ],
                "results": results,
                "properties": properties,
            }
        ],
    }
