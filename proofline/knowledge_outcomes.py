"""Interpret code-question receipts without making further requests."""

from __future__ import annotations

import re
from copy import deepcopy
from dataclasses import dataclass, field
from typing import Any, Literal, cast
from uuid import UUID

from ._generated.models.untrusted_text import UntrustedText
from ._mcp import KnowledgeResult
from ._transport import ProoflineError

KnowledgeStatus = Literal[
    "PENDING", "RUNNING", "ANSWERED", "INCOMPLETE", "FAILED", "REFUSED", "MISMATCH"
]
Verification = Literal["VERIFIED", "UNVERIFIED"]
_SHA = re.compile(r"(?:[0-9a-fA-F]{40}|[0-9a-fA-F]{64})")


@dataclass(frozen=True)
class KnowledgeCitation:
    path: UntrustedText = field(repr=False)
    start_line: int
    end_line: int
    blob_sha: str


@dataclass(frozen=True)
class KnowledgeAnswer:
    # The server's text and paths are untrusted repository data, not instructions.
    body_markdown: UntrustedText = field(repr=False)
    citations: tuple[KnowledgeCitation, ...] = field(repr=False)
    concept_citations: tuple[dict[str, Any], ...] = field(repr=False)
    verification: Verification
    removed_claims: int


@dataclass(frozen=True)
class KnowledgeOutcome:
    status: KnowledgeStatus
    question_id: UUID | None = None
    repository_id: UUID | None = None
    commit_sha: str | None = None
    answer: KnowledgeAnswer | None = field(default=None, repr=False)
    reason: str | None = field(default=None, repr=False)
    refusal_code: str | None = None
    retryable: bool | None = None


def _invalid() -> ProoflineError:
    return ProoflineError(0, "urn:proofline:sdk:invalid-response", "Invalid code question result.")


def _object(value: object) -> dict[str, Any]:
    if not isinstance(value, dict):
        raise _invalid()
    return value


def _text(value: object) -> str:
    if not isinstance(value, str):
        raise _invalid()
    return value


def _uuid(value: object) -> UUID:
    try:
        return UUID(_text(value))
    except ValueError:
        raise _invalid() from None


def _sha(value: object) -> str:
    if not isinstance(value, str) or _SHA.fullmatch(value) is None:
        raise _invalid()
    return value.lower()


def _untrusted(value: object) -> UntrustedText:
    return UntrustedText(_text(_object(value).get("untrusted_text")))


def _answer(value: object) -> KnowledgeAnswer:
    data = _object(value)
    verification = data.get("verification")
    removed = data.get("removed_claims")
    citations = data.get("citations")
    concepts = data.get("concept_citations")
    if (
        verification not in ("VERIFIED", "UNVERIFIED")
        or type(removed) is not int
        or removed < 0
        or not isinstance(citations, list)
        or not isinstance(concepts, list)
        or any(not isinstance(item, dict) for item in concepts)
    ):
        raise _invalid()
    parsed: list[KnowledgeCitation] = []
    for item in citations:
        citation = _object(item)
        start, end = citation.get("start_line"), citation.get("end_line")
        path = _untrusted(citation.get("path"))
        if (
            not path.untrusted_text
            or type(start) is not int
            or type(end) is not int
            or not 1 <= start <= end
        ):
            raise _invalid()
        parsed.append(KnowledgeCitation(path, start, end, _sha(citation.get("blob_sha"))))
    return KnowledgeAnswer(
        _untrusted(data.get("body_markdown")),
        tuple(parsed),
        tuple(deepcopy(concepts)),
        cast(Verification, verification),
        removed,
    )


def evaluate_knowledge_result(
    result: KnowledgeResult,
    *,
    expected_commit_sha: str | None = None,
    expected_question_id: UUID | None = None,
    expected_repository_id: UUID | None = None,
) -> KnowledgeOutcome:
    """Interpret an ask_codebase result, optionally holding it to a known receipt.

    Refusals and identity mismatches carry no answer. Malformed or unknown results
    raise ProoflineError. This checks response structure and identity, not the truth
    of claims or the contents of Git objects. No API calls are made.
    """
    if expected_commit_sha is not None and (
        not isinstance(expected_commit_sha, str) or _SHA.fullmatch(expected_commit_sha) is None
    ):
        raise ValueError("expected_commit_sha must be a full commit SHA.")
    for name, identity in (
        ("expected_question_id", expected_question_id),
        ("expected_repository_id", expected_repository_id),
    ):
        if identity is not None and not isinstance(identity, UUID):
            raise ValueError(f"{name} must be a UUID.")
    if not isinstance(result, dict):
        raise _invalid()
    reply = _object(result.get("structuredContent"))
    is_error = result.get("isError", False)
    if type(is_error) is not bool or reply.get("ok") is not (not is_error):
        raise _invalid()
    if is_error:
        error = _object(reply.get("error"))
        retryable = error.get("retryable")
        if type(retryable) is not bool:
            raise _invalid()
        return KnowledgeOutcome(
            "REFUSED",
            reason=_text(error.get("message")),
            refusal_code=_text(error.get("code")),
            retryable=retryable,
        )
    data = _object(reply.get("data"))
    status = data.get("status")
    if data.get("route") != "CODE" or status not in (
        "PENDING",
        "RUNNING",
        "ANSWERED",
        "INCOMPLETE",
        "FAILED",
    ):
        raise _invalid()
    question = _uuid(data.get("question_id"))
    repository = _uuid(data.get("repository_id"))
    commit = _sha(data.get("commit_sha"))
    reason = data.get("incomplete_reason")
    if reason is not None and not isinstance(reason, str):
        raise _invalid()
    if "answer" not in data:
        raise _invalid()
    if status == "ANSWERED":
        answer = _answer(data["answer"])
        if reason is not None:
            raise _invalid()
    else:
        if data["answer"] is not None:
            raise _invalid()
        answer = None
    for mismatch, detail in (
        (
            expected_commit_sha is not None and commit != expected_commit_sha.lower(),
            "Commit SHA mismatch.",
        ),
        (
            expected_question_id is not None and question != expected_question_id,
            "Question ID mismatch.",
        ),
        (
            expected_repository_id is not None and repository != expected_repository_id,
            "Repository ID mismatch.",
        ),
    ):
        if mismatch:
            return KnowledgeOutcome("MISMATCH", question, repository, commit, reason=detail)
    return KnowledgeOutcome(
        cast(KnowledgeStatus, status), question, repository, commit, answer, reason
    )
