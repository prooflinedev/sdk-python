from __future__ import annotations

import logging
from typing import Any
from uuid import UUID

import pytest

from proofline import (
    AsyncProoflineClient,
    CustomerReviewDetail,
    ProoflineClient,
    ProoflineError,
)
from proofline._generated.types import UNSET

from .client_session import MODES, Clock, call, session
from .fixtures import (
    ASSESSMENT,
    CODE_ASSESSMENT,
    FINDING,
    ORG,
    PRIVATE,
    REVIEW,
    TOKEN,
    assessment,
    code_assessment,
    finding,
    review,
)
from .http_server import Reply, Request, Server


@MODES
async def test_wait_retains_evidence_gaps_after_running_review(
    mode: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    clock = Clock(monkeypatch)
    complete = review()
    complete["assessments"][0].update(
        status="INCOMPLETE",
        reason_codes=["WORLD_UNAVAILABLE"],
        incompleteness_kind="WORLD",
        release_evidence_gap=PRIVATE,
    )
    complete["assessments"][0]["checks"] = {
        "receipt_recorded": True,
        "status": "UNRESOLVED",
        "families": [
            {
                "name": "synthetic-check",
                "outcome": "UNRESOLVED",
                "lifecycle": "SHADOW",
                "files": [
                    {
                        "revision": "PROPOSED_CODE_REVISION",
                        "path": {"untrusted_text": "<b>deploy</b>.yml"},
                    },
                    {
                        "revision": "BASE_CODE_REVISION",
                        "path": {"untrusted_text": "deploy.yml"},
                    },
                ],
                "unresolved_reason": "UNSUPPORTED",
                "detail": PRIVATE,
            }
        ],
    }
    responses = [review("PENDING"), review("RUNNING"), complete]
    with Server(lambda request, index: Reply(body=responses[index])) as server:
        async with session(mode, server.url) as client:
            result = await call(client, "wait_for_review", ORG, REVIEW, timeout=100)
        assert result.status == "INCOMPLETE"
        assert result.review.id == REVIEW
        assert result.review_url == f"{server.url}/orgs/by-id/{ORG}/reviews/{REVIEW}"
        gap = result.gaps[0]
        assert gap.assessment_id == ASSESSMENT
        assert gap.reason_codes == ("WORLD_UNAVAILABLE", "WORLD", PRIVATE, "CHECKS_UNRESOLVED")
        assert gap.incompleteness_kind == "WORLD"
        assert gap.release_evidence_gap == PRIVATE
        assert gap.checks[0].unresolved_reason == "UNSUPPORTED"
        assert gap.checks[0].detail == PRIVATE
        assert gap.checks[0].lifecycle == "SHADOW"
        files = result.review.assessments[0].checks.families[0].files
        assert [(file.revision, file.path.untrusted_text) for file in files] == [
            ("PROPOSED_CODE_REVISION", "<b>deploy</b>.yml"),
            ("BASE_CODE_REVISION", "deploy.yml"),
        ]
        assert PRIVATE not in repr(result) + repr(gap)
        assert clock.delays == [5, 10]


@MODES
async def test_wait_preserves_recorded_incomplete_review_cause(mode: str) -> None:
    body = review("INCOMPLETE")
    body.update(
        code_assessment={
            **code_assessment("INCOMPLETE"),
            "incompleteness_kind": "EVIDENCE_UNAVAILABLE",
            "reason_codes": ["GITHUB_REFUSED"],
        },
        incomplete_causes=["EVIDENCE_UNAVAILABLE"],
        counted_incomplete_causes=["GITHUB_REFUSED"],
    )
    with Server(lambda request, index: Reply(body=body)) as server:
        async with session(mode, server.url) as client:
            result = await call(client, "wait_for_review", ORG, REVIEW, timeout=0)

        assert len(server.requests) == 1
    assert result.status == "INCOMPLETE"
    assert result.review.incomplete_causes == ["EVIDENCE_UNAVAILABLE"]
    assert [(gap.assessment_id, gap.reason_codes) for gap in result.gaps] == [
        (None, ("EVIDENCE_UNAVAILABLE",))
    ]


@MODES
@pytest.mark.parametrize(
    ("causes", "expected"),
    [
        pytest.param(None, ("REVIEW_STATE_UNAVAILABLE",), id="omitted"),
        pytest.param([], ("REVIEW_STATE_UNAVAILABLE",), id="empty"),
        pytest.param(
            ["POLICY_EXCLUDED", "EVIDENCE_UNAVAILABLE", "POLICY_EXCLUDED", "NOT_CONFIGURED"],
            ("POLICY_EXCLUDED", "EVIDENCE_UNAVAILABLE", "NOT_CONFIGURED"),
            id="ordered-unique",
        ),
        pytest.param(["UNKNOWN"], ("UNKNOWN",), id="explicit-unknown"),
        pytest.param(
            ["LATER_REVIEW_CAUSE", "NOT_CONFIGURED"],
            ("LATER_REVIEW_CAUSE", "NOT_CONFIGURED"),
            id="future-cause",
        ),
    ],
)
async def test_wait_summarizes_incomplete_review_causes(
    mode: str, causes: list[str] | None, expected: tuple[str, ...]
) -> None:
    body = review("INCOMPLETE")
    if causes is not None:
        body.update(incomplete_causes=causes, counted_incomplete_causes=causes)
    with Server(lambda request, index: Reply(body=body)) as server:
        async with session(mode, server.url) as client:
            result = await call(client, "wait_for_review", ORG, REVIEW, timeout=0)

    assert result.status == "INCOMPLETE"
    assert gap_facts(result) == [(None, "INCOMPLETE", expected)]


@MODES
@pytest.mark.parametrize("additional_causes", [[], ["MODEL_BUDGET_EXHAUSTED"]])
async def test_wait_keeps_assessment_gaps_alongside_incomplete_review_causes(
    mode: str, additional_causes: list[str]
) -> None:
    body = review("INCOMPLETE")
    causes = ["EVIDENCE_UNAVAILABLE", "NOT_CONFIGURED", *additional_causes]
    body.update(incomplete_causes=causes, counted_incomplete_causes=causes)
    body["assessments"][0].update(
        status="INCOMPLETE",
        incompleteness_kind="EVIDENCE_UNAVAILABLE",
        checks={
            "families": [
                {
                    "name": "synthetic-check",
                    "outcome": "UNRESOLVED",
                    "lifecycle": "GATING",
                    "files": [],
                    "unresolved_reason": "NOT_CONFIGURED",
                }
            ],
            "receipt_recorded": True,
            "status": "UNRESOLVED",
        },
    )
    with Server(lambda request, index: Reply(body=body)) as server:
        async with session(mode, server.url) as client:
            result = await call(client, "wait_for_review", ORG, REVIEW, timeout=0)

    assert result.status == "INCOMPLETE"
    expected: list[tuple[UUID | None, str, tuple[str, ...]]] = [
        (ASSESSMENT, "INCOMPLETE", ("EVIDENCE_UNAVAILABLE", "CHECKS_UNRESOLVED"))
    ]
    if additional_causes:
        expected.append((None, "INCOMPLETE", tuple(additional_causes)))
    assert gap_facts(result) == expected
    (check,) = result.gaps[0].checks
    assert (check.name, check.outcome, check.lifecycle, check.unresolved_reason) == (
        "synthetic-check",
        "UNRESOLVED",
        "GATING",
        "NOT_CONFIGURED",
    )


@MODES
async def test_code_only_outcomes_retain_recorded_kind_and_env_precedence(
    mode: str, monkeypatch: pytest.MonkeyPatch, caplog: pytest.LogCaptureFixture
) -> None:
    Clock(monkeypatch)
    caplog.set_level(logging.DEBUG)
    bodies: list[dict[str, Any]] = []
    expectations: list[tuple[str, str | None]] = []
    for parent, code_status, kind, expected in [
        ("COMPLETED", "COMPLETED", None, "COMPLETED"),
        ("INCOMPLETE", "INCOMPLETE", "MODEL_BUDGET_EXHAUSTED", "INCOMPLETE"),
        ("COMPLETED", "INCOMPLETE", "FUTURE_CODE_REASON", "INCOMPLETE"),
        ("COMPLETED", "COMPLETED", "EVIDENCE_UNAVAILABLE", "INCOMPLETE"),
        ("FAILED", "INCOMPLETE", "HYPOTHESES_UNRESOLVED", "FAILED"),
        ("STOPPED", "RUNNING", None, "STOPPED"),
        ("COMPLETED", "PENDING", None, "INCOMPLETE"),
        ("EXCLUDED", "EXCLUDED", "POLICY_EXCLUDED", "INCOMPLETE"),
    ]:
        body = review(parent)
        body.update(
            assessment_count=0, assessments=[], code_assessment=code_assessment(code_status)
        )
        body["code_assessment"]["incompleteness_kind"] = kind
        body["code_assessment"]["findings"] = [finding()]
        bodies.append(body)
        expectations.append((expected, kind))
    with Server(lambda request, index: Reply(body=bodies[index])) as server:
        async with session(mode, server.url) as client:
            for expected, kind in expectations:
                result = await call(client, "wait_for_review", ORG, REVIEW)
                assert result.status == expected
                assert result.review.code_assessment.findings[0].claim == PRIVATE
                if result.gaps:
                    assert result.gaps[0].assessment_id == CODE_ASSESSMENT
                    assert result.gaps[0].incompleteness_kind == kind
                    assert result.gaps[0].checks == ()
                    if kind:
                        assert result.gaps[0].reason_codes == (kind,)
                else:
                    assert expected == "COMPLETED"
                assert PRIVATE not in repr(result)
    assert PRIVATE not in caplog.text and TOKEN not in caplog.text

    bodies = []
    expected_states = []
    incomplete_code = code_assessment("INCOMPLETE")
    incomplete_code["incompleteness_kind"] = "POLICY_EXCLUDED"
    for code in [None, {"status": "COMPLETED"}, code_assessment("FUTURE_STATE"), incomplete_code]:
        body = review()
        body["code_assessment"] = code
        bodies.append(body)
        expected_states.append("COMPLETED")
    body = review()
    body["code_assessment"] = code_assessment()
    body["assessments"][0].update(status="INCOMPLETE", reason_codes=["WORLD_UNAVAILABLE"])
    bodies.append(body)
    expected_states.append("INCOMPLETE")
    for count, assessments in [(1, []), (2, [assessment()])]:
        body = review()
        body.update(
            assessment_count=count, assessments=assessments, code_assessment=code_assessment()
        )
        bodies.append(body)
        expected_states.append("INCOMPLETE")
    with Server(lambda request, index: Reply(body=bodies[index])) as server:
        async with session(mode, server.url) as client:
            for expected in expected_states:
                result = await call(client, "wait_for_review", ORG, REVIEW)
                assert result.status == expected
                assert all(gap.assessment_id != CODE_ASSESSMENT for gap in result.gaps)
                if result.review.assessments[0:1] and expected == "INCOMPLETE":
                    assert result.gaps


@MODES
async def test_unusable_code_only_results_never_complete(
    mode: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    Clock(monkeypatch)
    bodies = []
    for code in [UNSET, None, [], {}, {"status": "COMPLETED"}, code_assessment("FUTURE_STATE")]:
        body = review()
        body.update(assessment_count=0, assessments=[])
        if code is not UNSET:
            body["code_assessment"] = code
        bodies.append(body)
    for field, value in [("id", 42), ("findings", None), ("incompleteness_kind", 42)]:
        body = review()
        body.update(assessment_count=0, assessments=[], code_assessment=code_assessment())
        body["code_assessment"][field] = value
        bodies.append(body)
    with Server(lambda request, index: Reply(body=bodies[index])) as server:
        async with session(mode, server.url) as client:
            for _ in bodies:
                result = await call(client, "wait_for_review", ORG, REVIEW)
                assert result.status == "INCOMPLETE"
                assert result.gaps[0].reason_codes == ("CODE_ASSESSMENT_UNAVAILABLE",)


@MODES
async def test_completion_uses_all_declared_lifecycles_and_recorded_checks(
    mode: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    Clock(monkeypatch)
    bodies: list[dict[str, Any]] = []
    expected: list[str] = []
    for lifecycle in ["GATING", "SHADOW", "QUARANTINED", "RETIRED", "UNKNOWN"]:
        for check_outcome in ["READY", "BLOCKED", "NOT_APPLICABLE", "UNRESOLVED"]:
            body = review()
            body["finding_count"] = 1
            body["assessments"][0]["findings"] = [finding()]
            check = {
                "name": "family",
                "outcome": check_outcome,
                "lifecycle": lifecycle,
                "files": [],
            }
            if check_outcome == "UNRESOLVED":
                check["unresolved_reason"] = "REGENERATE_SCENARIO"
            body["assessments"][0]["checks"]["families"] = [check]
            bodies.append(body)
            expected.append(
                "INCOMPLETE"
                if lifecycle == "UNKNOWN" or check_outcome == "UNRESOLVED"
                else "COMPLETED"
            )
    with Server(lambda request, index: Reply(body=bodies[index])) as server:
        async with session(mode, server.url) as client:
            for status in expected:
                result = await call(client, "wait_for_review", ORG, REVIEW)
                assert result.status == status
                assert result.review_url == f"{server.url}/orgs/by-id/{ORG}/reviews/{REVIEW}"
                assert result.review.assessments[0].findings[0].claim == PRIVATE
        assert len(server.requests) == len(bodies)


@MODES
async def test_unknown_missing_and_unavailable_receipts_never_complete(
    mode: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    Clock(monkeypatch)
    bodies = []
    body = review("FUTURE_STATE")
    bodies.append(body)
    body = review()
    body["assessments"][0]["status"] = "FUTURE_STATE"
    bodies.append(body)
    body = review()
    body["assessments"][0]["checks"]["receipt_recorded"] = False
    bodies.append(body)
    body = review()
    body["assessments"][0]["checks"]["status"] = "UNKNOWN"
    bodies.append(body)
    body = review()
    body["assessments"] = []
    bodies.append(body)
    body = review()
    body["assessment_count"] = 2
    bodies.append(body)
    body = review()
    body["assessments"][0]["incompleteness_kind"] = "SOURCE_UNAVAILABLE"
    bodies.append(body)
    with Server(lambda request, index: Reply(body=bodies[index])) as server:
        async with session(mode, server.url) as client:
            for _ in bodies:
                result = await call(client, "wait_for_review", ORG, REVIEW)
                assert result.status == "INCOMPLETE"
                assert result.gaps


@MODES
async def test_invalid_identity_and_check_shapes_return_protocol_error(
    mode: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    Clock(monkeypatch)
    bodies = []
    body = review()
    body["id"] = str(ASSESSMENT)
    bodies.append(body)
    body = review()
    del body["assessments"][0]["checks"]
    bodies.append(body)
    body = review()
    del body["assessments"][0]["checks"]["families"]
    bodies.append(body)
    body = review()
    body["assessments"][0]["checks"]["receipt_recorded"] = "false"
    bodies.append(body)
    body = review()
    body["assessments"][0]["reason_codes"] = [PRIVATE, 42]
    bodies.append(body)
    body = review()
    body["assessment_count"] = 2
    body["assessments"].append(dict(body["assessments"][0]))
    bodies.append(body)
    with Server(lambda request, index: Reply(body=bodies[index])) as server:
        async with session(mode, server.url) as client:
            for _ in bodies:
                with pytest.raises(ProoflineError) as raised:
                    await call(client, "wait_for_review", ORG, REVIEW)
                assert raised.value.type == "urn:proofline:sdk:invalid-response"
                assert PRIVATE not in repr(raised.value) + raised.value.detail


@MODES
@pytest.mark.parametrize("status", ["FAILED", "STOPPED", "SUPERSEDED"])
async def test_failure_and_stop_remain_distinct(
    mode: str, status: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    Clock(monkeypatch)
    with Server(lambda request, index: Reply(body=review(status))) as server:
        async with session(mode, server.url) as client:
            result = await call(client, "wait_for_review", ORG, REVIEW)
            assert result.status == ("FAILED" if status == "FAILED" else "STOPPED")
            assert result.review_url == f"{server.url}/orgs/by-id/{ORG}/reviews/{REVIEW}"
            assert len(server.requests) == 1


HEAD = "a" * 40


OTHER_HEAD = "c" * 40


PINNED_ELSEWHERE = (None, "UNKNOWN", ("HEAD_COMMIT_MISMATCH",))


NO_HEAD = (None, "UNKNOWN", ("HEAD_COMMIT_UNAVAILABLE",))


def review_at(head: Any, status: str = "COMPLETED") -> dict[str, Any]:
    return {**review(status), "head_commit_sha": head}


def gap_facts(result: Any) -> list[tuple[Any, str, tuple[str, ...]]]:
    return [(gap.assessment_id, gap.status, gap.reason_codes) for gap in result.gaps]


@MODES
async def test_wait_held_to_a_head_commit_never_completes_for_another(
    mode: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    clock = Clock(monkeypatch)
    with Server(lambda request, index: Reply(body=review_at(HEAD))) as server:
        async with session(mode, server.url) as client:
            for held in (HEAD, HEAD.upper()):
                result = await call(client, "wait_for_review", ORG, REVIEW, head_commit_sha=held)
                assert (result.status, result.gaps, result.reason) == ("COMPLETED", (), None)
            result = await call(client, "wait_for_review", ORG, REVIEW, head_commit_sha=OTHER_HEAD)
            assert result.status == "INCOMPLETE"
            assert gap_facts(result) == [PINNED_ELSEWHERE]
            assert result.reason == "The review is pinned to another head commit."
            assert result.review.head_commit_sha == HEAD
            assert result.review_url == f"{server.url}/orgs/by-id/{ORG}/reviews/{REVIEW}"
            assert HEAD not in repr(result) and OTHER_HEAD not in repr(result)
            # Without the keyword the same record completes, as it always has.
            result = await call(client, "wait_for_review", ORG, REVIEW)
            assert (result.status, result.gaps, result.reason) == ("COMPLETED", (), None)
        assert len(server.requests) == 4
        assert clock.delays == []


@MODES
async def test_wait_ends_on_the_read_that_names_another_head(
    mode: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    clock = Clock(monkeypatch)
    responses = [review("PENDING"), review_at(HEAD, "RUNNING"), review_at(HEAD)]
    with Server(lambda request, index: Reply(body=responses[index])) as server:
        async with session(mode, server.url) as client:
            result = await call(
                client, "wait_for_review", ORG, REVIEW, timeout=100, head_commit_sha=HEAD
            )
        assert (result.status, result.gaps, result.reason) == ("COMPLETED", (), None)
        assert len(server.requests) == 3
        assert clock.delays == [5, 10]
    with Server(lambda request, index: Reply(body=responses[index])) as server:
        async with session(mode, server.url) as client:
            result = await call(
                client, "wait_for_review", ORG, REVIEW, timeout=100, head_commit_sha=OTHER_HEAD
            )
        assert result.status == "INCOMPLETE"
        assert result.review.status == "RUNNING"
        assert gap_facts(result) == [PINNED_ELSEWHERE]
        assert result.reason == "The review is pinned to another head commit."
        # The second read names the head, so the review that would complete is never read.
        assert len(server.requests) == 2
        assert clock.delays == [5, 10, 5]


@MODES
async def test_a_review_of_another_head_is_incomplete_whatever_its_own_status(
    mode: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    Clock(monkeypatch)
    statuses = ["FAILED", "STOPPED", "SUPERSEDED"]
    with Server(lambda request, index: Reply(body=review_at(HEAD, statuses[index // 2]))) as server:
        async with session(mode, server.url) as client:
            for status in statuses:
                result = await call(
                    client, "wait_for_review", ORG, REVIEW, head_commit_sha=OTHER_HEAD
                )
                assert (result.status, gap_facts(result)) == ("INCOMPLETE", [PINNED_ELSEWHERE])
                assert result.review.status == status
                result = await call(client, "wait_for_review", ORG, REVIEW, head_commit_sha=HEAD)
                assert result.status == ("FAILED" if status == "FAILED" else "STOPPED")
                assert (result.gaps, result.reason) == ((), None)
        assert len(server.requests) == 6


@MODES
@pytest.mark.parametrize(
    ("status", "expected_status"),
    [
        ("COMPLETED", "COMPLETED"),
        ("FAILED", "FAILED"),
        ("STOPPED", "STOPPED"),
        ("SUPERSEDED", "STOPPED"),
        ("EXCLUDED", "INCOMPLETE"),
        ("INCOMPLETE", "INCOMPLETE"),
    ],
)
async def test_wait_uses_review_causes_only_for_an_incomplete_review_at_the_requested_head(
    mode: str, status: str, expected_status: str
) -> None:
    body = review_at(HEAD, status)
    # Exercise the status guard even if another terminal status carries the field.
    body.update(
        incomplete_causes=["EVIDENCE_UNAVAILABLE"],
        counted_incomplete_causes=["EVIDENCE_UNAVAILABLE"],
    )
    with Server(lambda request, index: Reply(body=body)) as server:
        async with session(mode, server.url) as client:
            mismatch = await call(
                client, "wait_for_review", ORG, REVIEW, timeout=0, head_commit_sha=OTHER_HEAD
            )
            result = await call(
                client, "wait_for_review", ORG, REVIEW, timeout=0, head_commit_sha=HEAD
            )

    assert (mismatch.status, gap_facts(mismatch)) == ("INCOMPLETE", [PINNED_ELSEWHERE])
    assert mismatch.reason == "The review is pinned to another head commit."
    assert result.status == expected_status
    assert result.reason is None
    expected_gaps = {
        "INCOMPLETE": [(None, "INCOMPLETE", ("EVIDENCE_UNAVAILABLE",))],
        "EXCLUDED": [(None, "EXCLUDED", ("REVIEW_STATE_UNAVAILABLE",))],
    }
    assert gap_facts(result) == expected_gaps.get(status, [])


@MODES
async def test_a_review_that_names_no_head_never_completes_for_a_named_commit(
    mode: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    clock = Clock(monkeypatch)
    bodies = [
        review(),
        review_at(None),
        review_at(""),
        review_at(7),
        review_at(None, "FAILED"),
        review_at(None, "SUPERSEDED"),
    ]
    expected = ["INCOMPLETE", "INCOMPLETE", "INCOMPLETE", "INCOMPLETE", "FAILED", "STOPPED"]
    with Server(lambda request, index: Reply(body=bodies[index])) as server:
        async with session(mode, server.url) as client:
            for status in expected:
                result = await call(client, "wait_for_review", ORG, REVIEW, head_commit_sha=HEAD)
                assert result.status == status
                assert gap_facts(result) == [NO_HEAD]
                assert result.reason == "The review names no head commit."
        assert len(server.requests) == len(bodies)
        assert clock.delays == []
    # A review that is still pending may name its head later, so the wait goes on.
    with Server(lambda request, index: Reply(body=review("PENDING"))) as server:
        async with session(mode, server.url) as client:
            result = await call(
                client, "wait_for_review", ORG, REVIEW, timeout=12, head_commit_sha=HEAD
            )
        assert result.status == "TIMED_OUT"
        assert gap_facts(result) == [NO_HEAD]
        assert result.reason == "The review names no head commit."
        assert len(server.requests) == 2
        assert clock.delays == [5, 7]


@MODES
async def test_wait_rejects_invalid_ids_before_any_request(mode: str) -> None:
    with Server(lambda request, index: Reply(body=review())) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ValueError, match="organization_id"):
                await call(client, "wait_for_review", "org/../../admin", REVIEW)
            with pytest.raises(ValueError, match="review_id"):
                await call(client, "wait_for_review", ORG, "not-a-uuid")
        assert server.requests == []


@MODES
async def test_wait_normalizes_uuid_strings(mode: str) -> None:
    with Server(lambda request, index: Reply(body=review())) as server:
        async with session(mode, server.url) as client:
            result = await call(client, "wait_for_review", ORG.hex, str(REVIEW), timeout=0)
        assert len(server.requests) == 1
        assert server.requests[0].path == f"/api/v1/organizations/{ORG}/reviews/{REVIEW}"
        assert result.status == "COMPLETED"
        assert result.review.id == REVIEW
        assert result.review_url == f"{server.url}/orgs/by-id/{ORG}/reviews/{REVIEW}"


@MODES
async def test_head_commit_must_be_a_full_sha_before_any_request(mode: str) -> None:
    refused = [
        "main",
        "a" * 7,
        "a" * 39,
        "a" * 41,
        "g" * 40,
        "\u0661" * 40,
        HEAD + "\n",
        " " + HEAD[1:],
        "",
        7,
        HEAD.encode(),
    ]
    with Server(lambda request, index: Reply(body=review_at("d" * 64))) as server:
        async with session(mode, server.url) as client:
            for value in refused:
                with pytest.raises(ValueError, match="full 40 or 64 character"):
                    await call(client, "wait_for_review", ORG, REVIEW, head_commit_sha=value)
            assert server.requests == []
            result = await call(client, "wait_for_review", ORG, REVIEW, head_commit_sha="D" * 64)
            assert (result.status, result.gaps, result.reason) == ("COMPLETED", (), None)
        assert len(server.requests) == 1


@MODES
async def test_polling_backoff_and_timeout_keep_review_url_and_last_record(
    mode: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    clock = Clock(monkeypatch)
    body = review("RUNNING")
    body.update(assessment_count=0, assessments=[], code_assessment=code_assessment("RUNNING"))
    with Server(lambda request, index: Reply(body=body)) as server:
        async with session(mode, server.url) as client:
            result = await call(client, "wait_for_review", ORG, REVIEW, timeout=260)
            assert result.status == "TIMED_OUT"
            assert result.review.id == REVIEW
            assert result.review.code_assessment.id == CODE_ASSESSMENT
            assert result.gaps[0].assessment_id == CODE_ASSESSMENT
            assert result.review_url == f"{server.url}/orgs/by-id/{ORG}/reviews/{REVIEW}"
        assert clock.delays == [5, 10, 20, 40, 60, 60, 60, 5]
        assert len(server.requests) == 8


@MODES
@pytest.mark.parametrize("status", ["COMPLETED", "RUNNING"])
async def test_zero_wait_reads_once(
    mode: str, status: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    clock = Clock(monkeypatch)
    with Server(lambda request, index: Reply(body=review(status))) as server:
        async with session(mode, server.url) as client:
            result = await call(client, "wait_for_review", ORG, REVIEW, timeout=0)
        assert result.status == ("COMPLETED" if status == "COMPLETED" else "TIMED_OUT")
        assert result.review.id == REVIEW
        assert len(server.requests) == 1
        assert clock.delays == []


@MODES
async def test_zero_wait_keeps_a_retryable_problem_without_a_second_read(mode: str) -> None:
    with Server(
        lambda request, index: Reply(503, {"detail": "Unavailable."}, {"Retry-After": "0"})
    ) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as raised:
                await call(client, "wait_for_review", ORG, REVIEW, timeout=0)
        assert raised.value.status == 503
        assert len(server.requests) == 1


class LostConnection(Exception):
    """The test server closes the connection without a response, as a restart does."""


def replay(*steps: str) -> Any:
    replies = {"running": review("RUNNING"), "done": review(), "malformed": b"{"}

    def respond(request: Request, index: int) -> Reply:
        step = steps[min(index, len(steps) - 1)]
        if step == "drop":
            raise LostConnection
        return Reply(body=replies[step])

    return respond


@MODES
async def test_wait_reads_again_after_a_lost_connection(
    mode: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    clock = Clock(monkeypatch)
    with Server(replay("drop", "done")) as server:
        async with session(mode, server.url) as client:
            result = await call(client, "wait_for_review", ORG, REVIEW, timeout=60)
        assert result.status == "COMPLETED"
        assert result.review.id == REVIEW
        assert len(server.requests) == 2
        assert clock.delays == [5]


@MODES
async def test_wait_raises_when_the_connection_is_lost_four_times_in_a_row(
    mode: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    clock = Clock(monkeypatch)
    with Server(replay("drop")) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as raised:
                await call(client, "wait_for_review", ORG, REVIEW, timeout=300)
        assert raised.value.type == "urn:proofline:sdk:transport-unavailable"
        assert len(server.requests) == 4
        assert clock.delays == [5, 10, 20]


@MODES
async def test_a_successful_read_resets_the_lost_connection_count(
    mode: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    clock = Clock(monkeypatch)
    steps = ("drop", "running", "drop", "drop", "drop", "done")
    with Server(replay(*steps)) as server:
        async with session(mode, server.url) as client:
            result = await call(client, "wait_for_review", ORG, REVIEW, timeout=300)
        assert result.status == "COMPLETED"
        assert len(server.requests) == len(steps)
        assert clock.delays == [5, 10, 20, 40, 60]


@MODES
async def test_zero_wait_keeps_a_lost_connection_without_a_second_read(mode: str) -> None:
    with Server(replay("drop", "done")) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as raised:
                await call(client, "wait_for_review", ORG, REVIEW, timeout=0)
        assert raised.value.type == "urn:proofline:sdk:transport-unavailable"
        assert len(server.requests) == 1


@MODES
async def test_wait_reads_again_only_after_a_lost_connection(
    mode: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    clock = Clock(monkeypatch)
    with Server(replay("malformed", "done")) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as raised:
                await call(client, "wait_for_review", ORG, REVIEW, timeout=60)
        assert raised.value.type == "urn:proofline:sdk:invalid-response"
        assert len(server.requests) == 1
        assert clock.delays == []


def gateway_error(status: int, form: str = "html") -> Reply:
    # A proxy answers for a server it cannot reach, usually without a problem document.
    if form == "problem":
        return Reply(status, {"title": "Gateway error", "detail": "Upstream unavailable."})
    page = b"<html><body>Bad gateway</body></html>"
    if form == "cut-off":
        return Reply(status, page, {"Content-Type": "text/html"}, disconnect_after=5)
    return Reply(status, page, {"Content-Type": "text/html"})


@MODES
@pytest.mark.parametrize("status", [502, 504])
@pytest.mark.parametrize("form", ["html", "problem", "cut-off"])
async def test_wait_reads_again_after_a_gateway_error(
    mode: str, status: int, form: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    clock = Clock(monkeypatch)
    replies = [Reply(body=review("RUNNING")), gateway_error(status, form), Reply(body=review())]
    with Server(lambda request, index: replies[index]) as server:
        async with session(mode, server.url) as client:
            result = await call(client, "wait_for_review", ORG, REVIEW, timeout=300)
        assert result.status == "COMPLETED"
        assert result.review.id == REVIEW
        assert len(server.requests) == 3
        assert clock.delays == [5, 10]


@MODES
@pytest.mark.parametrize("status", [502, 504])
async def test_wait_raises_the_gateway_error_after_four_failed_reads_in_a_row(
    mode: str, status: int, monkeypatch: pytest.MonkeyPatch
) -> None:
    clock = Clock(monkeypatch)
    with Server(lambda request, index: gateway_error(status)) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as raised:
                await call(client, "wait_for_review", ORG, REVIEW, timeout=300)
        assert raised.value.status == status
        assert len(server.requests) == 4
        assert clock.delays == [5, 10, 20]


@MODES
async def test_gateway_errors_and_lost_connections_share_one_limit(
    mode: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    clock = Clock(monkeypatch)

    def respond(request: Request, index: int) -> Reply:
        if index % 2 == 0:
            raise LostConnection
        return gateway_error(502)

    with Server(respond) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as raised:
                await call(client, "wait_for_review", ORG, REVIEW, timeout=300)
        assert raised.value.status == 502
        assert len(server.requests) == 4
        assert clock.delays == [5, 10, 20]


@MODES
async def test_gateway_errors_until_the_deadline_time_out_with_the_last_review(
    mode: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    clock = Clock(monkeypatch)

    def respond(request: Request, index: int) -> Reply:
        return Reply(body=review("RUNNING")) if index == 0 else gateway_error(502)

    with Server(respond) as server:
        async with session(mode, server.url) as client:
            result = await call(client, "wait_for_review", ORG, REVIEW, timeout=20)
        assert result.status == "TIMED_OUT"
        assert result.review.id == REVIEW
        assert len(server.requests) == 3
        assert clock.delays == [5, 10, 5]


@MODES
@pytest.mark.parametrize(
    ("status", "timeout"),
    [
        # A wait with timeout=0 reads once.
        (502, 0),
        (504, 0),
        # Refusals and server faults are answers, so they still end the wait.
        (401, 60),
        (403, 60),
        (404, 60),
        (500, 60),
    ],
)
async def test_wait_does_not_repeat_other_problems_or_a_single_read(
    mode: str, status: int, timeout: float, monkeypatch: pytest.MonkeyPatch
) -> None:
    clock = Clock(monkeypatch)
    with Server(lambda request, index: gateway_error(status, "problem")) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as raised:
                await call(client, "wait_for_review", ORG, REVIEW, timeout=timeout)
        assert raised.value.status == status
        assert len(server.requests) == 1
        assert clock.delays == []


@MODES
@pytest.mark.parametrize("status", [502, 504])
@pytest.mark.parametrize("disconnect_after", [None, 5])
@pytest.mark.parametrize(
    ("retry_after", "timeout", "outcome_status", "delays"),
    [
        ("60", 300, "COMPLETED", [60]),
        # A shorter or invalid Retry-After never polls sooner than the normal interval.
        ("1", 300, "COMPLETED", [5]),
        ("soon", 300, "COMPLETED", [5]),
        # A Retry-After that would reach the deadline ends the wait without sleeping.
        ("60", 30, "TIMED_OUT", []),
    ],
)
async def test_wait_keeps_retry_after_on_a_gateway_error(
    mode: str,
    status: int,
    disconnect_after: int | None,
    retry_after: str,
    timeout: float,
    outcome_status: str,
    delays: list[float],
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    clock = Clock(monkeypatch)
    refused = Reply(
        status,
        {"detail": "Upstream unavailable."},
        {"Retry-After": retry_after},
        disconnect_after=disconnect_after,
    )
    with Server(lambda request, index: refused if index == 0 else Reply(body=review())) as server:
        async with session(mode, server.url) as client:
            result = await call(client, "wait_for_review", ORG, REVIEW, timeout=timeout)
        assert result.status == outcome_status
        assert len(server.requests) == (2 if outcome_status == "COMPLETED" else 1)
    assert clock.delays == delays


def cut_off(status: int, retry_after: str | None) -> Reply:
    # The status line and headers arrive; the body ends after five bytes.
    headers = {} if retry_after is None else {"Retry-After": retry_after}
    return Reply(status, {"detail": "Slow down."}, headers, disconnect_after=5)


@MODES
@pytest.mark.parametrize("status", [429, 503])
@pytest.mark.parametrize(
    ("retry_after", "timeout", "outcome_status", "delays"),
    [
        # The next read waits for the Retry-After the cut-off problem sent.
        ("30", 300, "COMPLETED", [30]),
        # The wait honours a Retry-After past the transport's own 60 s retry cap.
        ("120", 300, "COMPLETED", [120]),
        # A shorter Retry-After never polls sooner than the normal interval.
        ("1", 300, "COMPLETED", [5]),
        (None, 300, "COMPLETED", [5]),
        # A Retry-After that would reach the deadline ends the wait without sleeping.
        ("30", 20, "TIMED_OUT", []),
    ],
)
async def test_wait_keeps_retry_after_when_a_retryable_problem_body_is_cut_off(
    mode: str,
    status: int,
    retry_after: str | None,
    timeout: float,
    outcome_status: str,
    delays: list[float],
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    clock = Clock(monkeypatch)

    def respond(request: Request, index: int) -> Reply:
        return cut_off(status, retry_after) if index == 0 else Reply(body=review())

    with Server(respond) as server:
        async with session(mode, server.url) as client:
            result = await call(client, "wait_for_review", ORG, REVIEW, timeout=timeout)
        assert result.status == outcome_status
        assert len(server.requests) == (2 if outcome_status == "COMPLETED" else 1)
    assert clock.delays == delays


@MODES
async def test_cut_off_retryable_problems_count_toward_the_lost_connection_limit(
    mode: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    clock = Clock(monkeypatch)
    with Server(lambda request, index: cut_off(429, "1")) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as raised:
                await call(client, "wait_for_review", ORG, REVIEW, timeout=300)
        assert raised.value.type == "urn:proofline:sdk:transport-unavailable"
        assert raised.value.status == 0
        assert len(server.requests) == 4
    assert clock.delays == [5, 10, 20]


@MODES
async def test_a_cut_off_retryable_problem_outside_a_wait_is_still_a_lost_connection(
    mode: str,
) -> None:
    with Server(lambda request, index: cut_off(503, "30")) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as raised:
                await call(client, "get_review", ORG, REVIEW)
        assert raised.value.type == "urn:proofline:sdk:transport-unavailable"
        assert raised.value.status == 0
        assert len(server.requests) == 1


@MODES
async def test_lost_connections_until_the_deadline_time_out(
    mode: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    clock = Clock(monkeypatch)
    with Server(replay("drop")) as server:
        async with session(mode, server.url) as client:
            result = await call(client, "wait_for_review", ORG, REVIEW, timeout=10)
        assert result.status == "TIMED_OUT"
        assert result.review is None
        assert result.review_url == f"{server.url}/orgs/by-id/{ORG}/reviews/{REVIEW}"
        assert len(server.requests) == 2
        assert clock.delays == [5, 5]


@MODES
@pytest.mark.parametrize("wrong_id", [False, True])
async def test_wait_evaluates_review_decoded_at_the_deadline(
    mode: str, wrong_id: bool, monkeypatch: pytest.MonkeyPatch
) -> None:
    clock = Clock(monkeypatch)
    body = review("RUNNING" if wrong_id else "COMPLETED")
    if wrong_id:
        body["id"] = str(FINDING)
    sync_get = ProoflineClient.get_review
    async_get = AsyncProoflineClient.get_review

    def finish_sync(client: ProoflineClient, org_id: UUID, review_id: UUID) -> CustomerReviewDetail:
        decoded = sync_get(client, org_id, review_id)
        clock.now += 10
        return decoded

    async def finish_async(
        client: AsyncProoflineClient, org_id: UUID, review_id: UUID
    ) -> CustomerReviewDetail:
        decoded = await async_get(client, org_id, review_id)
        clock.now += 10
        return decoded

    monkeypatch.setattr(ProoflineClient, "get_review", finish_sync)
    monkeypatch.setattr(AsyncProoflineClient, "get_review", finish_async)
    with Server(lambda request, index: Reply(body=body)) as server:
        async with session(mode, server.url) as client:
            if wrong_id:
                with pytest.raises(ProoflineError) as raised:
                    await call(client, "wait_for_review", ORG, REVIEW, timeout=10)
                assert raised.value.type == "urn:proofline:sdk:invalid-response"
            else:
                result = await call(client, "wait_for_review", ORG, REVIEW, timeout=10)
                assert result.status == "COMPLETED"
                assert result.review.id == REVIEW
        assert len(server.requests) == 1
        assert clock.delays == []


@MODES
async def test_wait_refuses_boolean_and_non_numeric_timeouts_before_http(mode: str) -> None:
    with Server(lambda request, index: Reply(body=review_at("d" * 64))) as server:
        async with session(mode, server.url) as client:
            for value in (True, False, "30", None, float("nan"), float("inf"), -1):
                with pytest.raises(ValueError, match="timeout"):
                    await call(client, "wait_for_review", ORG, REVIEW, timeout=value)
            assert server.requests == []


@pytest.mark.parametrize("value", [True, False, "30", None, 0, float("nan")])
def test_client_refuses_boolean_and_non_numeric_http_timeouts(value: Any) -> None:
    with pytest.raises(ValueError, match="timeout"):
        ProoflineClient("t" * 20, timeout=value)
    with pytest.raises(ValueError, match="timeout"):
        AsyncProoflineClient("t" * 20, timeout=value)
