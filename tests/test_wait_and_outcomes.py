from __future__ import annotations

import asyncio
import inspect
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from typing import Any

import pytest
from pydantic import SecretStr

from proofline import (
    AsyncProoflineClient,
    DomainCoverage,
    ProoflineClient,
    ProoflineError,
    RecordedFinding,
    ReviewOutcome,
    _sync_http,
    _transport,
)
from proofline import client as client_module
from proofline._generated.models.customer_review_detail import CustomerReviewDetail
from proofline.outcomes import outcome

from .fixtures import (
    ASSESSMENT,
    CODE_ASSESSMENT,
    FINDING,
    ORG,
    REVIEW,
    TOKEN,
    assessment,
    code_assessment,
    finding,
    review,
)
from .http_server import Reply, Request, Server

MODES = pytest.mark.parametrize("mode", ["sync", "async"])


@asynccontextmanager
async def session(mode: str, url: str) -> AsyncIterator[ProoflineClient | AsyncProoflineClient]:
    if mode == "sync":
        with ProoflineClient(SecretStr(TOKEN), base_url=url) as client:
            yield client
    else:
        async with AsyncProoflineClient(SecretStr(TOKEN), base_url=url) as client:
            yield client


async def invoke(
    client: ProoflineClient | AsyncProoflineClient,
    *args: Any,
    **kwargs: Any,
) -> ReviewOutcome:
    result = client.wait_for_review(*args, **kwargs)
    return await result if inspect.isawaitable(result) else result


class LocalClock:
    def __init__(self, monkeypatch: pytest.MonkeyPatch) -> None:
        self.now = 100.0
        self.delays: list[float] = []
        monkeypatch.setattr(_transport, "monotonic", lambda: self.now)
        monkeypatch.setattr(_sync_http, "monotonic", lambda: self.now)
        monkeypatch.setattr(client_module, "sleep", self.sleep)
        monkeypatch.setattr(_transport, "sleep", self.sleep)
        monkeypatch.setattr(client_module, "async_sleep", self.async_sleep)
        monkeypatch.setattr(_transport, "async_sleep", self.async_sleep)

    def sleep(self, delay: float) -> None:
        self.delays.append(delay)
        self.now += delay

    async def async_sleep(self, delay: float) -> None:
        self.sleep(delay)
        await asyncio.sleep(0)


@MODES
async def test_wait_custom_poll_interval_and_on_poll_callback(
    mode: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    clock = LocalClock(monkeypatch)
    statuses = ["PENDING", "RUNNING", "RUNNING", "RUNNING", "COMPLETED"]
    seen_statuses: list[str] = []

    def respond(request: Request, index: int) -> Reply:
        current = statuses[index] if index < len(statuses) else "COMPLETED"
        body = review(current)
        if current != "COMPLETED":
            body["assessments"] = [assessment("RUNNING")]
        return Reply(body=body)

    def on_poll(snapshot: CustomerReviewDetail) -> None:
        seen_statuses.append(snapshot.status)

    with Server(respond) as server:
        async with session(mode, server.url) as client:
            result = await invoke(
                client,
                ORG,
                REVIEW,
                timeout=30,
                poll_interval=1.0,
                max_poll_interval=4.0,
                on_poll=on_poll,
            )
            assert result.status == "COMPLETED"
            assert seen_statuses == ["PENDING", "RUNNING", "RUNNING", "RUNNING"]
            assert clock.delays == [1.0, 2.0, 4.0, 4.0]
            assert len(server.requests) == 5

            zero_calls: list[str] = []
            completed = await invoke(
                client,
                ORG,
                REVIEW,
                timeout=0,
                poll_interval=1.0,
                max_poll_interval=2.0,
                on_poll=lambda snap: zero_calls.append(snap.status),
            )
            assert completed.status == "COMPLETED"
            assert zero_calls == []
            assert len(server.requests) == 6


async def test_async_wait_supports_awaitable_on_poll_and_deadline_expiry(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    clock = LocalClock(monkeypatch)
    seen: list[str] = []

    async def on_poll(snapshot: CustomerReviewDetail) -> None:
        await asyncio.sleep(0)
        seen.append(snapshot.status)
        clock.now += 10.0

    with Server(lambda request, index: Reply(body=review("RUNNING"))) as server:
        async with AsyncProoflineClient(SecretStr(TOKEN), base_url=server.url) as client:
            result = await client.wait_for_review(
                ORG,
                REVIEW,
                timeout=5.0,
                poll_interval=1.0,
                max_poll_interval=2.0,
                on_poll=on_poll,
            )
            assert result.status == "TIMED_OUT"
            assert result.review is not None
            assert seen == ["RUNNING"]
            assert clock.delays == []
            assert len(server.requests) == 1


@MODES
@pytest.mark.parametrize(
    "kwargs",
    [
        {"timeout": True},
        {"poll_interval": 0},
        {"poll_interval": -1.0},
        {"poll_interval": float("nan")},
        {"poll_interval": True},
        {"max_poll_interval": float("inf")},
        {"poll_interval": 10.0, "max_poll_interval": 5.0},
        {"max_poll_interval": True},
    ],
)
async def test_wait_validates_poll_arguments_before_requests(
    mode: str, kwargs: dict[str, Any]
) -> None:
    with Server(lambda request, index: Reply(body=review())) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ValueError):
                await invoke(client, ORG, REVIEW, **kwargs)
        assert not server.requests


def test_recorded_findings_orders_by_severity_and_preserves_provenance() -> None:
    f_warn = {
        **finding(),
        "id": "00000000-0000-4000-8000-000000000011",
        "severity": "WARNING",
        "lifecycle_state": "NEW",
    }
    f_serious_resolved = {
        **finding(),
        "id": "00000000-0000-4000-8000-000000000012",
        "severity": "SERIOUS",
        "lifecycle_state": "RESOLVED",
    }
    f_serious_open = {
        **finding(),
        "id": "00000000-0000-4000-8000-000000000013",
        "severity": "SERIOUS",
        "lifecycle_state": "REINTRODUCED",
    }
    env_a = {
        **assessment(),
        "id": str(ASSESSMENT),
        "environment_display_name": "staging",
        "findings": [f_warn, f_serious_resolved],
    }
    env_b_id = "00000000-0000-4000-8000-000000000099"
    env_b = {
        **assessment(),
        "id": env_b_id,
        "environment_display_name": "production",
        "findings": [f_serious_open],
    }
    payload = review()
    payload["assessment_count"] = 2
    payload["assessments"] = [env_a, env_b]

    detail = CustomerReviewDetail.from_dict(payload)
    parsed = outcome(detail, f"https://proofline.sh/orgs/by-id/{ORG}/reviews/{REVIEW}")
    assert parsed is not None

    all_findings = parsed.recorded_findings()
    assert [str(item.finding.id) for item in all_findings] == [
        "00000000-0000-4000-8000-000000000013",
        "00000000-0000-4000-8000-000000000012",
        "00000000-0000-4000-8000-000000000011",
    ]
    assert all_findings[0] == RecordedFinding(
        finding=all_findings[0].finding,
        assessment_id=parsed.review.assessments[1].id if parsed.review else None,
        environment_display_name="production",
        from_code_assessment=False,
    )
    unresolved_serious = parsed.recorded_findings(severity="SERIOUS", unresolved_only=True)
    assert [str(item.finding.id) for item in unresolved_serious] == [
        "00000000-0000-4000-8000-000000000013"
    ]


def test_recorded_findings_sorts_unknown_severity_last() -> None:
    known = {
        **finding(),
        "id": "00000000-0000-4000-8000-000000000021",
        "severity": "WARNING",
        "lifecycle_state": "NEW",
    }
    unknown = {
        **finding(),
        "id": "00000000-0000-4000-8000-000000000022",
        "severity": "FUTURE_LABEL",
        "lifecycle_state": "NEW",
    }
    payload = review()
    payload["assessment_count"] = 1
    payload["assessments"] = [{**assessment(), "findings": [unknown, known]}]

    parsed = outcome(
        CustomerReviewDetail.from_dict(payload),
        f"https://proofline.sh/orgs/by-id/{ORG}/reviews/{REVIEW}",
    )
    assert parsed is not None
    assert [item.finding.severity for item in parsed.recorded_findings()] == [
        "WARNING",
        "FUTURE_LABEL",
    ]


def test_recorded_findings_respects_code_only_precedence_and_withheld_guard() -> None:
    code_payload = review()
    code_payload["assessment_count"] = 0
    code_payload["assessments"] = []
    code_payload["code_assessment"] = {**code_assessment(), "findings": [finding()]}

    parsed = outcome(
        CustomerReviewDetail.from_dict(code_payload),
        f"https://proofline.sh/orgs/by-id/{ORG}/reviews/{REVIEW}",
    )
    assert parsed is not None
    items = parsed.recorded_findings()
    assert len(items) == 1
    assert items[0].from_code_assessment is True
    assert str(items[0].assessment_id) == str(CODE_ASSESSMENT)
    assert items[0].environment_display_name is None
    assert str(items[0].finding.id) == str(FINDING)

    # Withheld environment-protected code findings must never surface.
    withheld_payload = dict(code_payload)
    withheld_payload["code_assessment"] = {
        **code_assessment(),
        "findings": [{**finding(), "risk_domain": "[withheld: environment value]"}],
    }
    parsed_withheld = outcome(
        CustomerReviewDetail.from_dict(withheld_payload),
        f"https://proofline.sh/orgs/by-id/{ORG}/reviews/{REVIEW}",
    )
    assert parsed_withheld is not None
    assert parsed_withheld.recorded_findings() == ()

    # Missing assessments never fall back to code_assessment.
    mixed_payload = dict(code_payload)
    mixed_payload["assessment_count"] = 1
    parsed_mixed = outcome(
        CustomerReviewDetail.from_dict(mixed_payload),
        f"https://proofline.sh/orgs/by-id/{ORG}/reviews/{REVIEW}",
    )
    assert parsed_mixed is not None
    assert parsed_mixed.recorded_findings() == ()
    assert parsed_mixed.gap_codes == ("ASSESSMENT_HISTORY_UNAVAILABLE",)
    assert ReviewOutcome("TIMED_OUT", "https://proofline.sh/r/1").recorded_findings() == ()


def test_gap_attributes_environment_domains_and_check_evidence() -> None:
    payload = review("COMPLETED")
    payload["assessments"][0].update(
        status="INCOMPLETE",
        environment_display_name="production",
        reason_codes=["WORLD_UNAVAILABLE"],
        domains=[
            {
                "domain": "SECURITY",
                "status": "SKIPPED",
                "reason": "No authentication change observed.",
            },
            {
                "domain": "PERFORMANCE",
                "status": "CONSIDERED",
                "reason": "Reviewed the query path.",
            },
        ],
        checks={
            "families": [
                {
                    "name": "Unit tests",
                    "outcome": "UNRESOLVED",
                    "lifecycle": "GATING",
                    "unresolved_reason": "NEEDS_EVIDENCE",
                    "evaluated_at": "2026-01-01T00:00:00Z",
                    "files": [
                        {
                            "revision": "PROPOSED_CODE_REVISION",
                            "path": {"untrusted_text": "src/app.py"},
                        },
                        {
                            "revision": "BASE_CODE_REVISION",
                            "path": {"untrusted_text": "src/app.py"},
                        },
                    ],
                }
            ],
            "receipt_recorded": True,
            "status": "READY",
        },
    )

    parsed = outcome(CustomerReviewDetail.from_dict(payload), "https://proofline.sh/r/1")
    assert parsed is not None
    assert parsed.status == "INCOMPLETE"

    gap = parsed.gaps[0]
    assert gap.environment == "production"
    assert parsed.environments == ("production",)
    assert gap.domains == (
        DomainCoverage("SECURITY", "SKIPPED", "No authentication change observed."),
        DomainCoverage("PERFORMANCE", "CONSIDERED", "Reviewed the query path."),
    )

    check = gap.checks[0]
    assert (check.name, check.outcome, check.lifecycle) == ("Unit tests", "UNRESOLVED", "GATING")
    assert check.unresolved_reason == "NEEDS_EVIDENCE"
    assert check.evaluated_at == "2026-01-01T00:00:00Z"
    assert [(f.revision, f.path.untrusted_text) for f in check.files] == [
        ("PROPOSED_CODE_REVISION", "src/app.py"),
        ("BASE_CODE_REVISION", "src/app.py"),
    ]


def test_withheld_environment_and_domains_are_not_exposed() -> None:
    payload = review("COMPLETED")
    payload["assessments"][0].update(
        status="INCOMPLETE",
        environment_display_name="[withheld: environment value]",
        reason_codes=["WORLD_UNAVAILABLE"],
        domains=[
            {
                "domain": "[withheld: environment value]",
                "status": "CONSIDERED",
                "reason": "Withheld.",
            },
            {"domain": "SECURITY", "status": "SKIPPED", "reason": "Out of scope."},
        ],
    )

    parsed = outcome(CustomerReviewDetail.from_dict(payload), "https://proofline.sh/r/1")
    assert parsed is not None

    gap = parsed.gaps[0]
    assert gap.environment is None
    assert parsed.environments == ()
    assert [domain.domain for domain in gap.domains] == ["SECURITY"]


def test_recorded_findings_never_expose_withheld_environment() -> None:
    payload = review()
    payload["assessment_count"] = 1
    payload["assessments"] = [
        {
            **assessment(),
            "environment_display_name": "[withheld: environment value]",
            "findings": [finding()],
        }
    ]

    parsed = outcome(
        CustomerReviewDetail.from_dict(payload),
        f"https://proofline.sh/orgs/by-id/{ORG}/reviews/{REVIEW}",
    )
    assert parsed is not None

    items = parsed.recorded_findings()
    assert len(items) == 1
    assert items[0].environment_display_name is None


@MODES
@pytest.mark.parametrize(
    "assessment_override",
    [
        {
            "checks": {
                "families": [
                    {
                        "name": "Unit tests",
                        "outcome": "UNRESOLVED",
                        "lifecycle": "GATING",
                        "unresolved_reason": "NEEDS_EVIDENCE",
                        "evaluated_at": 42,
                        "files": [],
                    }
                ],
                "receipt_recorded": True,
                "status": "READY",
            }
        },
        {
            "domains": [{"domain": "SECURITY", "status": "SKIPPED", "reason": 7}],
        },
        {"environment_display_name": 5},
    ],
)
async def test_invalid_gap_metadata_is_refused(
    mode: str, assessment_override: dict[str, Any]
) -> None:
    payload = review("COMPLETED")
    payload["assessments"][0].update(status="INCOMPLETE", reason_codes=["WORLD_UNAVAILABLE"])
    payload["assessments"][0].update(assessment_override)

    with Server(lambda request, index: Reply(body=payload)) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as error:
                await invoke(client, ORG, REVIEW, timeout=5)
    assert error.value.type == "urn:proofline:sdk:invalid-response"
