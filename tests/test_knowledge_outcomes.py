from copy import deepcopy
from typing import Any, cast
from uuid import UUID

import pytest

from proofline import ProoflineError, evaluate_knowledge_result
from proofline._mcp import KnowledgeResult

QUESTION = UUID("0196f3a2-5c1e-7b4d-9a02-3e8f1c6d2b47")
REPO = UUID("8d3c2f10-4a6b-4e9c-b1d7-52f0a9e6c3b8")
SHA = "a" * 40


def receipt(status: str = "ANSWERED") -> dict[str, Any]:
    return {
        "isError": False,
        "content": [],
        "structuredContent": {
            "ok": True,
            "data": {
                "question_id": str(QUESTION),
                "repository_id": str(REPO),
                "commit_sha": SHA,
                "route": "CODE",
                "environment_id": None,
                "world_snapshot_id": None,
                "created_at": "2026-11-22T09:14:03.512Z",
                "status": status,
                "incomplete_reason": "INDEX_MISSING" if status == "INCOMPLETE" else None,
                "answer": {
                    "body_markdown": {"untrusted_text": "Untrusted answer"},
                    "citations": [
                        {
                            "path": {"untrusted_text": "src/main.py"},
                            "start_line": 1,
                            "end_line": 4,
                            "blob_sha": "b" * 40,
                        }
                    ],
                    "concept_citations": [],
                    "verification": "VERIFIED",
                    "removed_claims": 1,
                }
                if status == "ANSWERED"
                else None,
            },
        },
    }


def evaluate(value: dict[str, Any], **kwargs: Any) -> Any:
    return evaluate_knowledge_result(cast(KnowledgeResult, value), **kwargs)


def test_answer_and_receipt_identity() -> None:
    value = receipt()
    original = deepcopy(value)
    result = evaluate(
        value,
        expected_commit_sha=SHA.upper(),
        expected_question_id=QUESTION,
        expected_repository_id=REPO,
    )
    assert result.status == "ANSWERED"
    assert result.question_id == QUESTION
    assert result.identity_status == "MATCHED"
    assert result.checked_identities == ("commit_sha", "question_id", "repository_id")
    assert result.created_at == "2026-11-22T09:14:03.512Z"
    assert result.answer.verification == "VERIFIED"
    assert result.answer.body_markdown.untrusted_text == "Untrusted answer"
    assert result.answer.citations[0].path.untrusted_text == "src/main.py"
    assert result.answer.removed_claims == 1
    assert "Untrusted answer" not in repr(result)
    assert value == original


@pytest.mark.parametrize("status", ["PENDING", "RUNNING", "INCOMPLETE", "FAILED"])
def test_non_answer(status: str) -> None:
    result = evaluate(receipt(status))
    assert result.status == status
    assert result.answer is None
    if status == "INCOMPLETE":
        assert result.reason == "INDEX_MISSING"


def test_unverified_is_not_upgraded() -> None:
    value = receipt()
    value["structuredContent"]["data"]["answer"]["verification"] = "UNVERIFIED"
    assert evaluate(value).answer.verification == "UNVERIFIED"


def test_refusal() -> None:
    value = {
        "isError": True,
        "content": [],
        "structuredContent": {
            "ok": False,
            "error": {"code": "INVALID_INPUT", "message": "Try another commit", "retryable": False},
        },
    }
    result = evaluate(value)
    assert result.status == "REFUSED"
    assert not result.has_answer
    assert not result.has_answer_text
    assert result.refusal_code == "INVALID_INPUT"
    assert result.retryable is False
    assert result.answer is None


@pytest.mark.parametrize(
    "kwargs",
    [
        {"expected_commit_sha": "c" * 40},
        {"expected_question_id": REPO},
        {"expected_repository_id": QUESTION},
    ],
)
def test_mismatch_preserves_answer_with_identity_warning(kwargs: dict[str, Any]) -> None:
    result = evaluate(receipt(), **kwargs)
    assert result.status == "ANSWERED"
    assert result.identity_status == "MISMATCHED"
    assert result.identity_mismatches == (next(iter(kwargs)).removeprefix("expected_"),)
    assert result.answer is not None
    assert result.commit_sha == SHA
    assert result.question_id == QUESTION
    assert result.repository_id == REPO


@pytest.mark.parametrize(
    "field,value",
    [
        ("status", "FUTURE"),
        ("route", "ENVIRONMENT"),
        ("commit_sha", "main"),
        ("question_id", None),
        ("repository_id", "invalid"),
        ("answer", None),
        ("incomplete_reason", "contradiction"),
    ],
)
def test_invalid_receipt(field: str, value: Any) -> None:
    raw = receipt()
    raw["structuredContent"]["data"][field] = value
    with pytest.raises(ProoflineError):
        evaluate(raw)


@pytest.mark.parametrize(
    "field,value",
    [
        ("verification", "UNKNOWN"),
        ("removed_claims", True),
        ("removed_claims", -1),
        ("body_markdown", "unwrapped"),
        ("citations", None),
        ("concept_citations", [False]),
    ],
)
def test_invalid_answer(field: str, value: Any) -> None:
    raw = receipt()
    raw["structuredContent"]["data"]["answer"][field] = value
    with pytest.raises(ProoflineError):
        evaluate(raw)


@pytest.mark.parametrize(
    "field,value",
    [
        ("start_line", True),
        ("start_line", 0),
        ("end_line", -1),
        ("blob_sha", "short"),
        ("path", {"untrusted_text": ""}),
    ],
)
def test_invalid_citation(field: str, value: Any) -> None:
    raw = receipt()
    raw["structuredContent"]["data"]["answer"]["citations"][0][field] = value
    with pytest.raises(ProoflineError):
        evaluate(raw)


def test_conflicting_envelope() -> None:
    raw = receipt()
    raw["isError"] = True
    with pytest.raises(ProoflineError):
        evaluate(raw)


@pytest.mark.parametrize("is_error", [False, True])
def test_envelope_cannot_carry_both_data_and_error(is_error: bool) -> None:
    raw = receipt()
    raw["isError"] = is_error
    reply = raw["structuredContent"]
    reply["ok"] = not is_error
    reply["error"] = {"code": "INVALID_INPUT", "message": "Try another commit", "retryable": False}
    with pytest.raises(ProoflineError):
        evaluate(raw)


def test_pending_cannot_carry_answer() -> None:
    raw = receipt()
    raw["structuredContent"]["data"]["status"] = "PENDING"
    with pytest.raises(ProoflineError):
        evaluate(raw)


def test_caller_error() -> None:
    with pytest.raises(ValueError):
        evaluate(receipt(), expected_commit_sha="main")


def test_missing_structured_content() -> None:
    with pytest.raises(ProoflineError):
        evaluate({"content": []})


def test_opaque_concept_citations_are_copied() -> None:
    raw = receipt()
    concepts = raw["structuredContent"]["data"]["answer"]["concept_citations"]
    concepts.append({"key": {"untrusted_text": "original"}})
    answer = evaluate(raw).answer
    concepts[0]["key"]["untrusted_text"] = "mutated"
    assert answer.concept_citations[0]["key"]["untrusted_text"] == "original"


def test_omitted_is_error_on_success() -> None:
    raw = receipt()
    del raw["isError"]
    assert evaluate(raw).status == "ANSWERED"


def test_sha256_receipt() -> None:
    raw = receipt()
    raw["structuredContent"]["data"]["commit_sha"] = "a" * 64
    assert evaluate(raw, expected_commit_sha="A" * 64).status == "ANSWERED"


def test_unchecked_identity_is_not_matched() -> None:
    result = evaluate(receipt())
    assert result.identity_status == "NOT_CHECKED"
    assert result.checked_identities == ()


def test_all_mismatches_are_preserved() -> None:
    result = evaluate(
        receipt(),
        expected_commit_sha="c" * 40,
        expected_question_id=REPO,
        expected_repository_id=QUESTION,
    )
    assert result.identity_mismatches == ("commit_sha", "question_id", "repository_id")


def test_incomplete_reason_survives_identity_mismatch() -> None:
    result = evaluate(receipt("INCOMPLETE"), expected_commit_sha="c" * 40)
    assert result.status == "INCOMPLETE"
    assert result.reason == "INDEX_MISSING"
    assert result.identity_status == "MISMATCHED"


@pytest.mark.parametrize("remove_field", [False, True])
def test_retention_can_clear_text_without_clearing_receipt(remove_field: bool) -> None:
    raw = receipt()
    answer = raw["structuredContent"]["data"]["answer"]
    if remove_field:
        del answer["body_markdown"]
    else:
        answer["body_markdown"] = None
    result = evaluate(raw, expected_commit_sha=SHA)
    assert result.status == "ANSWERED"
    assert result.answer.body_markdown is None
    assert result.answer.verification == "VERIFIED"
    assert len(result.answer.citations) == 1
    assert result.identity_status == "MATCHED"


@pytest.mark.parametrize("detail", ["Ask with a personal grant.", None])
def test_environment_pointer(detail: str | None) -> None:
    data: dict[str, Any] = {"environment_question": True}
    if detail is not None:
        data["detail"] = detail
    result = evaluate(
        {"isError": False, "content": [], "structuredContent": {"ok": True, "data": data}},
        expected_commit_sha=SHA,
    )
    assert not result.has_answer
    assert not result.has_answer_text
    assert result.status == "ENVIRONMENT_QUESTION"
    assert result.reason == detail
    assert result.identity_status == "NOT_CHECKED"
    assert result.answer is None


def test_conflicting_environment_pointer() -> None:
    raw = receipt()
    raw["structuredContent"]["data"]["environment_question"] = True
    with pytest.raises(ProoflineError):
        evaluate(raw)


def test_malformed_environment_pointer() -> None:
    raw = receipt()
    raw["structuredContent"]["data"]["environment_question"] = "true"
    with pytest.raises(ProoflineError):
        evaluate(raw)


@pytest.mark.parametrize("status", ["ANSWERED", "PENDING", "RUNNING", "INCOMPLETE", "FAILED"])
def test_answer_presence_is_independent_of_execution_policy(status: str) -> None:
    result = evaluate(receipt(status))
    assert result.has_answer is (status == "ANSWERED")
    assert result.has_answer_text is (status == "ANSWERED")


@pytest.mark.parametrize("verification", ["VERIFIED", "UNVERIFIED"])
@pytest.mark.parametrize("expected", [None, SHA, "c" * 40])
def test_presence_does_not_imply_verification_or_identity(
    verification: str, expected: str | None
) -> None:
    raw = receipt()
    raw["structuredContent"]["data"]["answer"]["verification"] = verification
    result = evaluate(raw, expected_commit_sha=expected)
    assert result.has_answer
    assert result.has_answer_text
    assert result.answer.verification == verification


@pytest.mark.parametrize("body, present", [(None, False), ({"untrusted_text": ""}, True)])
def test_presence_distinguishes_absent_and_empty_text(body: Any, present: bool) -> None:
    raw = receipt()
    raw["structuredContent"]["data"]["answer"]["body_markdown"] = body
    result = evaluate(raw)
    assert result.has_answer
    assert result.has_answer_text is present
