from __future__ import annotations

import asyncio
from typing import Any
from uuid import UUID

import pytest

from proofline import (
    CommitDeployVerifications,
    DeployCheckpoint,
    ProoflineError,
    _sync_http,
    _transport,
    evaluate_deploy_verifications,
)
from proofline import client as client_module

from .fixtures import ORG, REPOSITORY, TOKEN
from .http_server import Reply, Request, Server
from .test_http import MODES, call, session

COMMIT_SHA = "a" * 40
ENV_STAGING = UUID("00000000-0000-4000-8000-000000000011")
ENV_PROD = UUID("00000000-0000-4000-8000-000000000012")


class DeployClock:
    def __init__(self, monkeypatch: pytest.MonkeyPatch) -> None:
        self.now = 100.0
        self.delays: list[float] = []
        monkeypatch.setattr(client_module, "monotonic", lambda: self.now)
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


def deploy_payload(
    *,
    environment_id: UUID = ENV_PROD,
    state: str = "VERIFIED",
    regressed: bool = False,
    rolled_back: bool = False,
    verification_ended: bool = False,
    gaps: list[str] | None = None,
    checkpoints: list[dict[str, Any]] | None = None,
    github_environment: str | None = "production",
    deployment_task: str | None = "deploy",
) -> dict[str, Any]:
    return {
        "environment_id": str(environment_id),
        "state": state,
        "regressed": regressed,
        "rolled_back": rolled_back,
        "verification_ended": verification_ended,
        "gaps": gaps or [],
        "checkpoints": checkpoints or [],
        "github_environment": github_environment,
        "deployment_task": deployment_task,
        "deploy_url": f"https://proofline.sh/deploys/{environment_id}",
    }


def checkpoint_payload(
    name: str,
    result: str | None = "HEALTHY",
    *,
    gaps: list[str] | None = None,
) -> dict[str, Any]:
    return {
        "checkpoint": name,
        "due_at": "2026-11-01T00:05:00Z",
        "result": result,
        "gaps": gaps or [],
    }


def verifications_payload(*deploys: dict[str, Any], recorded: bool = True) -> dict[str, Any]:
    return {"recorded": recorded, "deploys": list(deploys)}


def test_evaluate_deploy_verifications_never_masks_gaps_or_regressions() -> None:
    verified_with_gap = CommitDeployVerifications.from_dict(
        verifications_payload(
            deploy_payload(
                state="VERIFIED",
                gaps=["SIGNAL_NO_DATA"],
                checkpoints=[checkpoint_payload("LANDING", "HEALTHY", gaps=["SIGNAL_NO_DATA"])],
            )
        )
    )
    outcome = evaluate_deploy_verifications(verified_with_gap, COMMIT_SHA)
    assert outcome is not None
    assert outcome.status == "INCOMPLETE"
    assert outcome.gaps == ("SIGNAL_NO_DATA",)

    regressed = CommitDeployVerifications.from_dict(
        verifications_payload(
            deploy_payload(
                state="VERIFIED",
                regressed=True,
                checkpoints=[checkpoint_payload("LANDING", "REGRESSED")],
            )
        )
    )
    regressed_outcome = evaluate_deploy_verifications(regressed, COMMIT_SHA)
    assert regressed_outcome is not None
    assert regressed_outcome.status == "REGRESSED"

    rolled_back = CommitDeployVerifications.from_dict(
        verifications_payload(deploy_payload(state="VERIFIED_UNTIL_SUPERSEDED", rolled_back=True))
    )
    rolled_back_outcome = evaluate_deploy_verifications(rolled_back, COMMIT_SHA)
    assert rolled_back_outcome is not None
    assert rolled_back_outcome.status == "ROLLED_BACK"

    future_state = CommitDeployVerifications.from_dict(
        verifications_payload(deploy_payload(state="FUTURE_UNSEEN_STATE"))
    )
    future_outcome = evaluate_deploy_verifications(future_state, COMMIT_SHA)
    assert future_outcome is not None
    assert future_outcome.status == "INCOMPLETE"


@MODES
async def test_wait_for_commit_deploy_verifications_polls_until_checkpoint(
    mode: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    clock = DeployClock(monkeypatch)
    responses = [
        verifications_payload(recorded=False),
        verifications_payload(
            deploy_payload(
                state="NOT_YET_DUE",
                checkpoints=[
                    checkpoint_payload("LANDING", None),
                    checkpoint_payload("MINUTES_20", None),
                ],
            )
        ),
        verifications_payload(
            deploy_payload(
                state="NOT_YET_DUE",
                checkpoints=[
                    checkpoint_payload("LANDING", "HEALTHY"),
                    checkpoint_payload("MINUTES_20", "HEALTHY"),
                    checkpoint_payload("HOUR_1", None),
                ],
            )
        ),
    ]

    def respond(request: Request, index: int) -> Reply:
        assert request.path == (
            f"/api/v1/organizations/{ORG}/repositories/{REPOSITORY}"
            f"/commits/{COMMIT_SHA}/deploy-verifications"
        )
        assert request.headers["Authorization"] == f"Bearer {TOKEN}"
        return Reply(body=responses[index])

    with Server(respond) as server:
        async with session(mode, server.url) as client:
            outcome = await call(
                client,
                "wait_for_commit_deploy_verifications",
                ORG,
                REPOSITORY,
                COMMIT_SHA,
                until_checkpoint=DeployCheckpoint.MINUTES_20,
                timeout=60,
            )
    assert outcome.status == "CHECKPOINT_VERIFIED"
    assert outcome.recorded is True
    assert len(outcome.deploys) == 1
    assert outcome.deploys[0].deploy_url == f"https://proofline.sh/deploys/{ENV_PROD}"
    assert clock.delays == [5.0, 10.0]


@MODES
async def test_wait_for_commit_deploy_verifications_filters_and_fail_fast(
    mode: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    DeployClock(monkeypatch)
    staging = deploy_payload(
        environment_id=ENV_STAGING,
        github_environment="staging",
        deployment_task="deploy:api",
        state="NOT_YET_DUE",
        regressed=True,
        gaps=["BASELINE_HELD_REGRESSION"],
        checkpoints=[checkpoint_payload("LANDING", "REGRESSED", gaps=["BASELINE_HELD_REGRESSION"])],
    )
    prod_pending = deploy_payload(
        environment_id=ENV_PROD,
        github_environment="production",
        deployment_task="deploy:web",
        state="NOT_YET_DUE",
        checkpoints=[checkpoint_payload("LANDING", None)],
    )
    prod_verified = deploy_payload(
        environment_id=ENV_PROD,
        github_environment="production",
        deployment_task="deploy:web",
        state="VERIFIED",
        checkpoints=[checkpoint_payload("LANDING", "HEALTHY")],
    )

    with Server(
        lambda request, index: Reply(
            body=verifications_payload(staging, prod_pending if index == 0 else prod_verified)
        )
    ) as server:
        async with session(mode, server.url) as client:
            fast = await call(
                client,
                "wait_for_commit_deploy_verifications",
                ORG,
                REPOSITORY,
                COMMIT_SHA,
                fail_fast=True,
            )
            assert fast.status == "REGRESSED"
            assert fast.gaps == ("BASELINE_HELD_REGRESSION",)
            assert len(server.requests) == 1

    with Server(
        lambda request, index: Reply(
            body=verifications_payload(staging, prod_pending if index == 0 else prod_verified)
        )
    ) as server:
        async with session(mode, server.url) as client:
            filtered = await call(
                client,
                "wait_for_commit_deploy_verifications",
                ORG,
                REPOSITORY,
                COMMIT_SHA,
                environment_id=ENV_PROD,
                github_environment="production",
                deployment_task="deploy:web",
            )
            assert filtered.status == "VERIFIED"
            assert [d.environment_id for d in filtered.deploys] == [ENV_PROD]
            assert len(server.requests) == 2

    with Server(
        lambda request, index: Reply(
            body=verifications_payload(staging, prod_pending if index == 0 else prod_verified)
        )
    ) as server:
        async with session(mode, server.url) as client:
            waited_all = await call(
                client,
                "wait_for_commit_deploy_verifications",
                ORG,
                REPOSITORY,
                COMMIT_SHA,
                fail_fast=False,
            )
            assert waited_all.status == "REGRESSED"
            assert len(waited_all.deploys) == 2
            assert len(server.requests) == 2


@MODES
async def test_wait_for_commit_deploy_verifications_timeout_retains_snapshot(
    mode: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    clock = DeployClock(monkeypatch)
    body = verifications_payload(
        deploy_payload(
            state="UNRECORDED",
            verification_ended=False,
            gaps=["RUNTIME_ROLLOUT_UNSETTLED"],
            checkpoints=[checkpoint_payload("LANDING", None)],
        )
    )
    with Server(lambda request, index: Reply(body=body)) as server:
        async with session(mode, server.url) as client:
            outcome = await call(
                client,
                "wait_for_commit_deploy_verifications",
                ORG,
                REPOSITORY,
                COMMIT_SHA,
                timeout=12,
            )
    assert outcome.status == "TIMED_OUT"
    assert outcome.recorded is True
    assert outcome.gaps == ("RUNTIME_ROLLOUT_UNSETTLED",)
    assert outcome.verifications is not None
    assert clock.delays == [5.0, 7.0]

    ended = verifications_payload(deploy_payload(state="UNRECORDED", verification_ended=True))
    with Server(lambda request, index: Reply(body=ended)) as server:
        async with session(mode, server.url) as client:
            outcome = await call(
                client,
                "wait_for_commit_deploy_verifications",
                ORG,
                REPOSITORY,
                COMMIT_SHA,
                timeout=30,
            )
            assert outcome.status == "UNRECORDED"
            assert len(server.requests) == 1


@MODES
@pytest.mark.parametrize(
    "kwargs",
    [
        {"commit_sha": "A" * 40},
        {"commit_sha": "a" * 64},
        {"commit_sha": "short"},
        {"commit_sha": "g" * 40},
        {"commit_sha": COMMIT_SHA, "timeout": -1},
        {"commit_sha": COMMIT_SHA, "timeout": float("nan")},
        {"commit_sha": COMMIT_SHA, "timeout": True},
        {"commit_sha": COMMIT_SHA, "until_checkpoint": "UNKNOWN_WINDOW"},
    ],
)
async def test_wait_for_commit_deploy_verifications_validates_inputs_before_request(
    mode: str, kwargs: dict[str, Any]
) -> None:
    with Server(lambda request, index: Reply(body=verifications_payload())) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ValueError):
                await call(
                    client,
                    "wait_for_commit_deploy_verifications",
                    ORG,
                    REPOSITORY,
                    **kwargs,
                )
        assert not server.requests


@MODES
async def test_wait_for_commit_deploy_verifications_rejects_invalid_payload(mode: str) -> None:
    malformed = {
        "recorded": True,
        "deploys": [
            {
                "environment_id": str(ENV_PROD),
                "state": "VERIFIED",
                "regressed": "nope",
                "gaps": [],
                "checkpoints": [],
            }
        ],
    }
    with Server(lambda request, index: Reply(body=malformed)) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as raised:
                await call(
                    client,
                    "wait_for_commit_deploy_verifications",
                    ORG,
                    REPOSITORY,
                    COMMIT_SHA,
                )
            assert raised.value.type == "urn:proofline:sdk:invalid-response"
