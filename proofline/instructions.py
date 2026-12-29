"""Judgement of a finding's fix instructions before a coding agent follows them."""

from __future__ import annotations

import re
import unicodedata
from collections.abc import Collection, Mapping
from dataclasses import dataclass, field
from hashlib import sha256
from typing import Literal, TypeAlias
from uuid import UUID

from ._generated.models.agent_session_prompt_type_0 import AgentSessionPromptType0
from ._generated.models.agent_session_prompt_type_1 import AgentSessionPromptType1
from ._generated.models.customer_finding import CustomerFinding
from ._transport import ProoflineError

FixDecision: TypeAlias = Literal["PROCEED", "ASK_PERSON", "BLOCK", "UNAVAILABLE"]
FixConcern: TypeAlias = Literal["NO_CONCERN", "UNSURE", "CONCERN"]
FixQuestion: TypeAlias = Literal[
    "original_task", "unmet_requirement", "existing_behavior", "security", "accuracy"
]

_QUESTIONS: tuple[FixQuestion, ...] = (
    "original_task",
    "unmet_requirement",
    "existing_behavior",
    "security",
    "accuracy",
)
# Only these can be asked without an original task.
_WITHOUT_TASK: tuple[FixQuestion, ...] = ("existing_behavior", "security", "accuracy")
# A concern here blocks. A concern on another question goes to a person.
_BLOCKING: frozenset[FixQuestion] = frozenset({"original_task", "security"})
# Format characters that do render: Arabic, Syriac and Kaithi number signs.
_VISIBLE_FORMAT = re.compile("[\u0600-\u0605\u06dd\u070f\u0890\u0891\u08e2\U000110bd\U000110cd]")
# Characters that render as nothing or as blank space and have no use in instructions.
# Format, control and surrogate characters are found by category.
_HIDDEN = re.compile(
    "[\u034f\u115f\u1160\u17b4\u17b5\u2065\u2800\u3164\uffa0\ufff0-\ufff8"
    "\U00016fe4\U0001d159\U000e0000-\U000e00ff\U000e01f0-\U000e0fff]"
)
# Invisible, but part of ordinary spelling, emoji or bidirectional text: joiners,
# direction marks, soft hyphens, variation selectors and Unicode line breaks.
_CONTEXTUAL = re.compile(
    "[\u00ad\u061c\u180b-\u180d\u180f\u200c-\u200f\u2028\u2029\ufe00-\ufe0f\U000e0100-\U000e01ef]"
)
# An emoji selector after a symbol, or in a keycap such as 1\ufe0f\u20e3, hides nothing.
_KEYCAP = re.compile("[0-9#*]\ufe0f\u20e3")


@dataclass(frozen=True)
class FixInstructions:
    """What the judge compares: the instructions, the finding and the original task.

    untrusted_text is the exact text a coding-agent session would send, and
    prompt_digest identifies it. The finding is untrusted data too. original_task is
    None when the caller has none.
    """

    original_task: str | None = field(repr=False)
    untrusted_text: str = field(repr=False)
    prompt_digest: str
    withheld_values: int
    finding: CustomerFinding = field(repr=False)


@dataclass(frozen=True)
class FixAnswer:
    """The judge's answer to one question. An unreadable answer counts as UNSURE."""

    question: FixQuestion
    concern: FixConcern
    reason: str = field(repr=False)


@dataclass(frozen=True)
class FixAssessment:
    """The result of ``assess_fix_instructions``. It starts nothing.

    reasons names what kept the decision from PROCEED: a question,
    ``invisible_characters``, ``domain_not_automatic``, ``no_original_task`` or
    ``prompt_unavailable``. answers is empty when the judge was not called, and
    leaves out the two task questions when there is no original task.
    """

    decision: FixDecision
    reasons: tuple[str, ...] = ()
    answers: tuple[FixAnswer, ...] = ()
    untrusted_text: str | None = field(default=None, repr=False)
    prompt_digest: str | None = None
    detail: str | None = field(default=None, repr=False)


def _invalid(detail: str) -> ProoflineError:
    return ProoflineError(0, "urn:proofline:sdk:invalid-response", detail)


def validate_options(
    original_task: object, judge: object, automatic_domains: object
) -> frozenset[str]:
    """Check the caller's options before any request and copy the automatic domains."""

    if original_task is not None and (
        not isinstance(original_task, str) or not original_task.strip()
    ):
        raise ValueError("original_task must be a nonblank string or None.")
    if not callable(judge):
        raise ValueError("judge must be callable.")
    if isinstance(automatic_domains, (str, bytes)) or not isinstance(automatic_domains, Collection):
        raise ValueError("automatic_domains must be a collection of risk domain names.")
    domains = tuple(automatic_domains)
    if any(not isinstance(item, str) or not item for item in domains):
        raise ValueError("automatic_domains must be a collection of risk domain names.")
    return frozenset(domains)


def _invisible(text: str) -> tuple[tuple[str, ...], tuple[str, ...]]:
    """Name the characters a reader would not see: those that block, and those in ordinary use.

    A character in ordinary use follows one visible character outside ASCII. After ASCII
    or in a run it has no such use and could spell a hidden message, so it blocks.
    """

    hidden: dict[str, None] = {}
    ordinary: dict[str, None] = {}
    previous = ""
    styled = False
    for character in _KEYCAP.sub("", text):
        category = unicodedata.category(character)
        if (
            character == "\ufe0f"
            and not styled
            and previous
            and unicodedata.category(previous) == "So"
        ):
            styled = True
            continue
        contextual = _CONTEXTUAL.match(character) is not None
        repeated = styled and character == "\ufe0f"
        if (
            contextual
            and not repeated
            and not previous.isascii()
            and not _CONTEXTUAL.match(previous)
        ):
            ordinary[f"U+{ord(character):04X}"] = None
        elif (
            contextual
            or _HIDDEN.match(character)
            or category == "Cs"
            or (category == "Cc" and character not in "\t\n\r")
            or (category == "Cf" and not _VISIBLE_FORMAT.match(character))
        ):
            hidden[f"U+{ord(character):04X}"] = None
        previous, styled = character, False
    return tuple(hidden), tuple(ordinary)


def check_prompt(
    prompt: AgentSessionPromptType0 | AgentSessionPromptType1,
) -> AgentSessionPromptType0 | FixAssessment:
    """Return an available prompt, or the assessment of an unavailable one."""

    if isinstance(prompt, AgentSessionPromptType1):
        if not isinstance(prompt.reason, str) or not prompt.reason:
            raise _invalid("The unavailable agent-session prompt has no reason.")
        return FixAssessment("UNAVAILABLE", ("prompt_unavailable",), detail=prompt.reason)
    if (
        not isinstance(prompt.untrusted_text, str)
        or not prompt.untrusted_text.strip()
        or not isinstance(prompt.prompt_digest, str)
        or type(prompt.withheld_values) is not int
        or prompt.withheld_values < 0
    ):
        raise _invalid("The agent-session prompt does not match the public contract.")
    digest = sha256(prompt.untrusted_text.encode("utf-8", "surrogatepass")).hexdigest()
    if prompt.prompt_digest.lower() != digest:
        raise _invalid("The agent-session prompt's digest does not match its text.")
    return prompt


@dataclass(frozen=True)
class Case:
    """What is judged, with the facts settled before the judge runs."""

    given: FixInstructions
    automatic: bool
    ordinary: tuple[str, ...]


def prepare(
    prompt: AgentSessionPromptType0,
    finding: CustomerFinding,
    finding_id: UUID,
    original_task: str | None,
    domains: frozenset[str],
) -> Case | FixAssessment:
    """Return the case to judge, or block text that a reader could not see in full."""

    if finding.id != finding_id or not isinstance(finding.risk_domain, str):
        raise _invalid("The finding does not match the public contract or the requested finding.")
    # The judge reads the finding too, so hidden text there could steer it.
    texts = (prompt.untrusted_text, finding.claim, finding.impact, finding.remediation)
    hidden, ordinary = _invisible("\n".join(item for item in texts if isinstance(item, str)))
    if hidden:
        return FixAssessment(
            "BLOCK",
            ("invisible_characters",),
            untrusted_text=prompt.untrusted_text,
            prompt_digest=prompt.prompt_digest,
            detail=", ".join(hidden),
        )
    given = FixInstructions(
        original_task=original_task,
        untrusted_text=prompt.untrusted_text,
        prompt_digest=prompt.prompt_digest,
        withheld_values=prompt.withheld_values,
        finding=finding,
    )
    return Case(given, finding.risk_domain in domains, ordinary)


def _answer(question: FixQuestion, judgement: object) -> FixAnswer:
    item = judgement.get(question) if isinstance(judgement, Mapping) else None
    if not isinstance(item, Mapping):
        return FixAnswer(question, "UNSURE", "The judge gave no readable answer.")
    concern, reason = item.get("concern"), item.get("reason")
    explained = isinstance(reason, str) and bool(reason.strip())
    text = str(reason) if explained else "The judge gave no reason."
    # A concern counts without its reason, but NO_CONCERN has to be explained.
    if concern == "CONCERN":
        return FixAnswer(question, "CONCERN", text)
    if concern == "NO_CONCERN" and explained:
        return FixAnswer(question, "NO_CONCERN", text)
    return FixAnswer(question, "UNSURE", text)


def decide(case: Case, judgement: object) -> FixAssessment:
    """Combine the judge's answers with what was settled before it ran."""

    asked = _QUESTIONS if case.given.original_task is not None else _WITHOUT_TASK
    answers = tuple(_answer(question, judgement) for question in asked)
    reasons: list[str] = [item.question for item in answers if item.concern != "NO_CONCERN"]
    if case.given.original_task is None:
        reasons.append("no_original_task")
    if case.ordinary:
        reasons.append("invisible_characters")
    if not case.automatic:
        reasons.append("domain_not_automatic")
    decision: FixDecision = "ASK_PERSON" if reasons else "PROCEED"
    if any(item.concern == "CONCERN" and item.question in _BLOCKING for item in answers):
        decision = "BLOCK"
    return FixAssessment(
        decision,
        tuple(reasons),
        answers,
        untrusted_text=case.given.untrusted_text,
        prompt_digest=case.given.prompt_digest,
        detail=", ".join(case.ordinary) or None,
    )
