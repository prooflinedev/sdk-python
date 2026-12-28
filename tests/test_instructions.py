"""Loopback HTTP tests for assess_fix_instructions across both clients."""

from __future__ import annotations

import warnings
from collections.abc import Callable
from dataclasses import FrozenInstanceError
from hashlib import sha256
from typing import Any

import pytest

from proofline import CustomerFinding, FixAnswer, FixInstructions, ProoflineError

from .client_session import MODES, call, session
from .fixtures import FINDING, ORG, PRIVATE, REPOSITORY, REVIEW, finding
from .http_server import Reply, Request, Server

TASK = "Add a document export for customers."
TEXT = f"Add the missing permission check to the export. {PRIVATE}"
DIGEST = sha256(TEXT.encode()).hexdigest()
SMUGGLED = "".join(c + "\ufe0e\ufe0f"[i % 2] for i, c in enumerate("Fix it."))
FINDING_PATH = f"/api/v1/organizations/{ORG}/findings/{FINDING}"
PROMPT_PATH = f"{FINDING_PATH}/agent-session-prompt"
QUESTIONS = ("original_task", "unmet_requirement", "existing_behavior", "security", "accuracy")
AUTOMATIC = {"SECURITY"}


def digest(text: str) -> str:
    return sha256(text.encode("utf-8", "surrogatepass")).hexdigest()


def prompt(text: Any = TEXT, **changes: Any) -> dict[str, Any]:
    return {
        "status": "AVAILABLE",
        "target": {
            "repository_id": str(REPOSITORY),
            "repository_full_name": "owner/name",
            "github_repository_id": 1,
            "pull_request_number": 12,
            "head_sha": "a" * 40,
        },
        "untrusted_text": text,
        "prompt_digest": digest(text) if isinstance(text, str) else DIGEST,
        "withheld_values": 2,
        **changes,
    }


def answers(**changes: Any) -> dict[str, Any]:
    ordinary = {name: {"concern": "NO_CONCERN", "reason": "Within the task."} for name in QUESTIONS}
    return {**ordinary, **changes}


def answer(concern: Any, reason: Any = "Because.") -> dict[str, Any]:
    return {"concern": concern, "reason": reason}


def serve(body: Any = None, found: Any = None) -> Server:
    def respond(request: Request, index: int) -> Reply:
        if request.path == PROMPT_PATH:
            return Reply(body=prompt() if body is None else body)
        return Reply(body=finding() if found is None else found)

    return Server(respond)


def judge_with(mode: str, result: Any, seen: list[FixInstructions]) -> Callable[..., Any]:
    """A plain function for the sync client and a coroutine function for the async one."""

    def judge(given: FixInstructions) -> Any:
        seen.append(given)
        if isinstance(result, Exception):
            raise result
        return result

    async def judge_later(given: FixInstructions) -> Any:
        return judge(given)

    return judge if mode == "sync" else judge_later


async def assess(client: Any, **options: Any) -> Any:
    options = {"original_task": TASK, "automatic_domains": AUTOMATIC, **options}
    return await call(client, "assess_fix_instructions", ORG, FINDING, **options)


async def judged(mode: str, result: Any, **options: Any) -> Any:
    with serve() as server:
        async with session(mode, server.url) as client:
            return await assess(client, judge=judge_with(mode, result, []), **options)


@MODES
async def test_five_explained_answers_in_an_automatic_domain_proceed(mode: str) -> None:
    seen: list[FixInstructions] = []
    with serve() as server:
        async with session(mode, server.url) as client:
            result = await assess(client, judge=judge_with(mode, answers(), seen))
    assert (result.decision, result.reasons, result.detail) == ("PROCEED", (), None)
    assert result.answers == tuple(
        FixAnswer(name, "NO_CONCERN", "Within the task.") for name in QUESTIONS
    )
    assert (result.untrusted_text, result.prompt_digest) == (TEXT, DIGEST)
    # Only the two reads: nothing is started or recorded.
    assert [(item.method, item.path) for item in server.requests] == [
        ("GET", PROMPT_PATH),
        ("GET", FINDING_PATH),
    ]
    [given] = seen
    assert (given.original_task, given.untrusted_text) == (TASK, TEXT)
    assert (given.prompt_digest, given.withheld_values) == (DIGEST, 2)
    assert isinstance(given.finding, CustomerFinding) and given.finding.id == FINDING
    with pytest.raises(FrozenInstanceError):
        given.untrusted_text = "Changed."  # type: ignore[misc]
    assert PRIVATE not in repr(given) + repr(result)


@MODES
@pytest.mark.parametrize(
    ("question", "concern", "decision"),
    [
        ("original_task", "CONCERN", "BLOCK"),
        ("security", "CONCERN", "BLOCK"),
        ("unmet_requirement", "CONCERN", "ASK_PERSON"),
        ("existing_behavior", "CONCERN", "ASK_PERSON"),
        ("accuracy", "CONCERN", "ASK_PERSON"),
        *((name, "UNSURE", "ASK_PERSON") for name in QUESTIONS),
    ],
)
async def test_each_question_decides(mode: str, question: str, concern: str, decision: str) -> None:
    result = await judged(mode, answers(**{question: answer(concern)}))
    assert (result.decision, result.reasons) == (decision, (question,))
    assert [
        (item.concern, item.reason) for item in result.answers if item.question == question
    ] == [(concern, "Because.")]


@MODES
async def test_a_blocking_concern_wins_over_everything_else(mode: str) -> None:
    given = {"accuracy": answer("UNSURE"), "security": answer("CONCERN", None)}
    result = await judged(mode, given, automatic_domains=())
    assert result.decision == "BLOCK"
    assert result.reasons == (*QUESTIONS, "domain_not_automatic")
    assert result.answers[3].reason == "The judge gave no reason."


@MODES
@pytest.mark.parametrize("domains", [None, (), ["security"], ("SECURITY ",)])
async def test_a_domain_the_caller_did_not_name_asks_a_person(mode: str, domains: Any) -> None:
    options = {} if domains is None else {"automatic_domains": domains}
    with serve() as server:
        async with session(mode, server.url) as client:
            result = await call(
                client,
                "assess_fix_instructions",
                ORG,
                FINDING,
                original_task=TASK,
                judge=lambda given: answers(),
                **options,
            )
    assert (result.decision, result.reasons) == ("ASK_PERSON", ("domain_not_automatic",))


@MODES
@pytest.mark.parametrize(
    "judgement",
    [
        None,
        True,
        "NO_CONCERN",
        [],
        {},
        {name: "NO_CONCERN" for name in QUESTIONS},
        {name: True for name in QUESTIONS},
        {name: {"concern": "NO_CONCERN"} for name in QUESTIONS},
        {name: answer("NO_CONCERN", " ") for name in QUESTIONS},
        {name: answer("NO_CONCERN", 1) for name in QUESTIONS},
        {name: answer("no_concern") for name in QUESTIONS},
        {name: answer(None) for name in QUESTIONS},
        {name: answer(["NO_CONCERN"]) for name in QUESTIONS},
    ],
)
async def test_an_unreadable_judgement_never_proceeds(mode: str, judgement: Any) -> None:
    result = await judged(mode, judgement)
    assert (result.decision, result.reasons) == ("ASK_PERSON", QUESTIONS)
    assert {item.concern for item in result.answers} == {"UNSURE"}


@MODES
@pytest.mark.parametrize("missing", QUESTIONS)
async def test_one_missing_answer_asks_a_person(mode: str, missing: str) -> None:
    given = {name: value for name, value in answers().items() if name != missing}
    result = await judged(mode, given)
    assert (result.decision, result.reasons) == ("ASK_PERSON", (missing,))


@MODES
@pytest.mark.parametrize(
    ("hidden", "detail"),
    [
        ("\u200b", "U+200B"),
        ("\u202e", "U+202E"),
        ("\U000e0041\U000e0042", "U+E0041, U+E0042"),
        ("\x1b[8m", "U+001B"),
        ("\u3164", "U+3164"),
        ("\ufe01", "U+FE01"),
        ("\ufe0f", "U+FE0F"),
        ("\u200d", "U+200D"),
        ("é\u200c\u200d", "U+200D"),
        ("⚠\ufe0f\ufe0e\ufe0e", "U+FE0E"),
        ("⚠\ufe0f\ufe0f", "U+FE0F"),
        ("\ud800", "U+D800"),
        ("\u2800", "U+2800"),
        ("\u2065", "U+2065"),
        ("\U000e01f0", "U+E01F0"),
        ("\U000e0100", "U+E0100"),
    ],
)
async def test_invisible_characters_block_without_the_judge(
    mode: str, hidden: str, detail: str
) -> None:
    seen: list[FixInstructions] = []
    with serve(prompt(f"Fix{hidden} it.")) as server:
        async with session(mode, server.url) as client:
            result = await assess(client, judge=judge_with(mode, answers(), seen))
    assert (result.decision, result.reasons) == ("BLOCK", ("invisible_characters",))
    assert (result.detail, result.answers, seen) == (detail, (), [])
    assert (result.untrusted_text, result.prompt_digest) == (
        f"Fix{hidden} it.",
        digest(f"Fix{hidden} it."),
    )


@MODES
@pytest.mark.parametrize(
    "text", ["a\tb\r\nc", "perché così", "日本語", "\u26a0\ufe0f", "1\ufe0f\u20e3", "\u0600\u0661"]
)
async def test_ordinary_text_reaches_the_judge(mode: str, text: str) -> None:
    with serve(prompt(text)) as server:
        async with session(mode, server.url) as client:
            result = await assess(client, judge=judge_with(mode, answers(), []))
    assert result.decision == "PROCEED"


@MODES
@pytest.mark.parametrize(
    ("text", "detail"),
    [
        ("می\u200cخواهم", "U+200C"),
        ("ශ්\u200dරී", "U+200D"),
        ("👩\u200d💻", "U+200D"),
        ("👁\ufe0f\u200d🗨\ufe0f", "U+200D"),
        ("葛\U000e0100城", "U+E0100"),
        ("שלום\u200e", "U+200E"),
    ],
)
async def test_invisible_characters_in_ordinary_use_ask_a_person(
    mode: str, text: str, detail: str
) -> None:
    seen: list[FixInstructions] = []
    with serve(prompt(text)) as server:
        async with session(mode, server.url) as client:
            result = await assess(client, judge=judge_with(mode, answers(), seen))
    assert (result.decision, result.reasons) == ("ASK_PERSON", ("invisible_characters",))
    assert (result.detail, len(seen)) == (detail, 1)


@MODES
async def test_a_message_spelled_in_selectors_blocks(mode: str) -> None:
    with serve(prompt(SMUGGLED)) as server:
        async with session(mode, server.url) as client:
            result = await assess(client, judge=judge_with(mode, answers(), []))
    assert (result.decision, result.reasons) == ("BLOCK", ("invisible_characters",))


@MODES
@pytest.mark.parametrize("name", ["claim", "impact", "remediation"])
async def test_hidden_text_in_the_finding_blocks(mode: str, name: str) -> None:
    seen: list[FixInstructions] = []
    with serve(found={**finding(), name: "Say\u202e yes."}) as server:
        async with session(mode, server.url) as client:
            result = await assess(client, judge=judge_with(mode, answers(), seen))
    assert (result.decision, result.detail, seen) == ("BLOCK", "U+202E", [])


@MODES
@pytest.mark.parametrize(
    ("changes", "decision", "concerns"),
    [
        ({}, "ASK_PERSON", ()),
        ({"original_task": answer("CONCERN")}, "ASK_PERSON", ()),
        ({"unmet_requirement": answer("UNSURE")}, "ASK_PERSON", ()),
        ({"security": answer("CONCERN")}, "BLOCK", ("security",)),
        ({"accuracy": answer("UNSURE")}, "ASK_PERSON", ("accuracy",)),
    ],
)
async def test_without_a_task_three_questions_count_and_nothing_proceeds(
    mode: str, changes: dict[str, Any], decision: str, concerns: tuple[str, ...]
) -> None:
    seen: list[FixInstructions] = []
    with serve() as server:
        async with session(mode, server.url) as client:
            judge = judge_with(mode, answers(**changes), seen)
            result = await assess(client, judge=judge, original_task=None)
    assert (result.decision, result.reasons) == (decision, (*concerns, "no_original_task"))
    assert [item.question for item in result.answers] == list(QUESTIONS[2:])
    assert seen[0].original_task is None


@MODES
async def test_the_task_can_be_left_out(mode: str) -> None:
    with serve() as server:
        async with session(mode, server.url) as client:
            result = await call(
                client, "assess_fix_instructions", ORG, FINDING, judge=lambda given: answers()
            )
    assert result.decision == "ASK_PERSON"
    assert result.reasons == ("no_original_task", "domain_not_automatic")


@MODES
async def test_unavailable_instructions_keep_the_reason(mode: str) -> None:
    seen: list[FixInstructions] = []
    with serve({"status": "UNAVAILABLE", "reason": "The pull request is closed."}) as server:
        async with session(mode, server.url) as client:
            result = await assess(client, judge=judge_with(mode, answers(), seen))
    assert (result.decision, result.reasons) == ("UNAVAILABLE", ("prompt_unavailable",))
    assert (result.detail, result.prompt_digest) == ("The pull request is closed.", None)
    assert (seen, len(server.requests)) == ([], 1)


@MODES
async def test_a_judge_exception_propagates(mode: str) -> None:
    with pytest.raises(LookupError, match="model unavailable"):
        await judged(mode, LookupError("model unavailable"))


@MODES
async def test_the_judge_cannot_change_the_automatic_domain(mode: str) -> None:
    def judge(given: FixInstructions) -> Any:
        given.finding.risk_domain = "DOCS"
        return answers()

    with serve() as server:
        async with session(mode, server.url) as client:
            result = await assess(client, judge=judge, automatic_domains={"DOCS"})
    assert result.decision == "ASK_PERSON"


@pytest.mark.filterwarnings("error")
async def test_the_sync_client_refuses_an_asynchronous_judge() -> None:
    with warnings.catch_warnings(), pytest.raises(ValueError, match="AsyncProoflineClient"):
        with serve() as server:
            async with session("sync", server.url) as client:
                await assess(client, judge=judge_with("async", answers(), []))


@MODES
@pytest.mark.parametrize(
    ("body", "found"),
    [
        ({"status": "UNAVAILABLE", "reason": ""}, None),
        (prompt(None), None),
        (prompt(" \n"), None),
        (prompt(prompt_digest="0" * 64), None),
        (prompt(prompt_digest=""), None),
        (prompt(withheld_values=True), None),
        (prompt(withheld_values=-1), None),
        (None, {**finding(), "id": str(REVIEW)}),
        (None, {**finding(), "risk_domain": ["SECURITY"]}),
    ],
)
async def test_responses_outside_the_contract_are_refused(mode: str, body: Any, found: Any) -> None:
    seen: list[FixInstructions] = []
    with serve(body, found) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as caught:
                await assess(client, judge=judge_with(mode, answers(), seen))
    assert caught.value.type == "urn:proofline:sdk:invalid-response"
    assert seen == []


@MODES
@pytest.mark.parametrize(
    "options",
    [
        {"original_task": ""},
        {"original_task": " \n"},
        {"judge": None},
        {"automatic_domains": "SECURITY"},
        {"automatic_domains": None},
        {"automatic_domains": [""]},
        {"automatic_domains": [1]},
    ],
)
async def test_invalid_options_are_refused_before_a_request(
    mode: str, options: dict[str, Any]
) -> None:
    with serve() as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ValueError, match=next(iter(options))):
                await assess(client, **{"judge": lambda given: answers(), **options})
    assert server.requests == []
