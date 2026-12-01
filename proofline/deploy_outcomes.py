"""Deploy verification evaluation follows recorded deploy states and checkpoints."""

from __future__ import annotations

import datetime
from dataclasses import dataclass, field
from typing import Literal
from uuid import UUID

from ._generated.models.commit_deploy import CommitDeploy
from ._generated.models.commit_deploy_verifications import CommitDeployVerifications
from ._generated.models.deploy_checkpoint import DeployCheckpoint
from ._generated.models.deploy_coverage_checkpoint import DeployCoverageCheckpoint
from ._generated.types import Unset
from ._transport import ProoflineError

DeployOutcomeStatus = Literal[
    "VERIFIED",
    "VERIFIED_UNTIL_SUPERSEDED",
    "CHECKPOINT_VERIFIED",
    "REGRESSED",
    "ROLLED_BACK",
    "FAILED",
    "SUPERSEDED",
    "INCOMPLETE",
    "UNRECORDED",
    "UNVERIFIED",
    "INACTIVE",
    "TIMED_OUT",
]

CHECKPOINT_ORDER: tuple[str, ...] = (
    DeployCheckpoint.LANDING.value,
    DeployCheckpoint.MINUTES_20.value,
    DeployCheckpoint.HOUR_1.value,
    DeployCheckpoint.DAY_1.value,
)

_ADVERSE_STATUSES = frozenset(("REGRESSED", "ROLLED_BACK", "FAILED"))

# Highest severity comes first so multi-environment rollups never hide regressions or gaps.
_STATUS_PRIORITY: dict[str, int] = {
    "REGRESSED": 0,
    "ROLLED_BACK": 1,
    "FAILED": 2,
    "INCOMPLETE": 3,
    "UNRECORDED": 4,
    "TIMED_OUT": 5,
    "UNVERIFIED": 6,
    "INACTIVE": 7,
    "SUPERSEDED": 8,
    "CHECKPOINT_VERIFIED": 9,
    "VERIFIED_UNTIL_SUPERSEDED": 10,
    "VERIFIED": 11,
}


@dataclass(frozen=True)
class DeployCheckpointGap:
    checkpoint: str
    due_at: datetime.datetime
    result: str | None = None
    gaps: tuple[str, ...] = field(default=(), repr=False)


@dataclass(frozen=True)
class DeployEvaluation:
    environment_id: UUID
    status: DeployOutcomeStatus
    state: str
    regressed: bool
    rolled_back: bool
    verification_ended: bool
    gaps: tuple[str, ...] = field(default=(), repr=False)
    checkpoints: tuple[DeployCheckpointGap, ...] = field(default=(), repr=False)
    github_environment: str | None = None
    deployment_task: str | None = None
    deploy_url: str | None = field(default=None, repr=False)
    deploy: CommitDeploy | None = field(default=None, repr=False)


@dataclass(frozen=True)
class DeployVerificationOutcome:
    status: DeployOutcomeStatus
    commit_sha: str
    recorded: bool
    deploys: tuple[DeployEvaluation, ...] = field(default=(), repr=False)
    gaps: tuple[str, ...] = field(default=(), repr=False)
    reason: str | None = None
    verifications: CommitDeployVerifications | None = field(default=None, repr=False)


def normalize_checkpoint(checkpoint: DeployCheckpoint | str | None) -> str | None:
    if checkpoint is None:
        return None
    value = checkpoint.value if isinstance(checkpoint, DeployCheckpoint) else checkpoint
    if not isinstance(value, str) or value not in CHECKPOINT_ORDER:
        raise ValueError("Checkpoint must be one of LANDING, MINUTES_20, HOUR_1, or DAY_1.")
    return value


def _text(value: object) -> str | None:
    return value if isinstance(value, str) and value else None


def _optional_text(value: object) -> bool:
    return value is None or isinstance(value, (str, Unset))


def _flag(value: object) -> bool:
    return value is True


def _invalid() -> ProoflineError:
    return ProoflineError(
        0,
        "urn:proofline:sdk:invalid-response",
        "The deploy verification response has invalid identity or checkpoint metadata.",
    )


def _validate_checkpoint(item: DeployCoverageCheckpoint) -> None:
    if (
        not isinstance(item.checkpoint, (DeployCheckpoint, str))
        or not isinstance(item.due_at, datetime.datetime)
        or not _optional_text(item.result)
    ):
        raise _invalid()
    if not isinstance(item.gaps, Unset) and (
        not isinstance(item.gaps, list) or not all(isinstance(gap, str) for gap in item.gaps)
    ):
        raise _invalid()


def _validate_verifications(verifications: CommitDeployVerifications) -> None:
    if type(verifications.recorded) is not bool or not isinstance(verifications.deploys, list):
        raise _invalid()
    for deploy in verifications.deploys:
        if (
            not isinstance(deploy.environment_id, UUID)
            or not isinstance(deploy.state, str)
            or type(deploy.regressed) is not bool
            or not isinstance(deploy.gaps, list)
            or not all(isinstance(gap, str) for gap in deploy.gaps)
            or not isinstance(deploy.checkpoints, list)
            or (not isinstance(deploy.rolled_back, Unset) and type(deploy.rolled_back) is not bool)
            or (
                not isinstance(deploy.verification_ended, Unset)
                and type(deploy.verification_ended) is not bool
            )
            or not _optional_text(deploy.github_environment)
            or not _optional_text(deploy.deployment_task)
            or not _optional_text(deploy.deploy_url)
        ):
            raise _invalid()
        for checkpoint in deploy.checkpoints:
            _validate_checkpoint(checkpoint)


def _matches_filters(
    deploy: CommitDeploy,
    *,
    environment_id: UUID | None,
    github_environment: str | None,
    deployment_task: str | None,
) -> bool:
    if environment_id is not None and deploy.environment_id != environment_id:
        return False
    if github_environment is not None and deploy.github_environment != github_environment:
        return False
    if deployment_task is not None and deploy.deployment_task != deployment_task:
        return False
    return True


def _dedupe(items: list[str]) -> tuple[str, ...]:
    return tuple(dict.fromkeys(items))


def _checkpoint_records(
    deploy: CommitDeploy,
) -> list[tuple[str, datetime.datetime, str | None, tuple[str, ...]]]:
    records: list[tuple[str, datetime.datetime, str | None, tuple[str, ...]]] = []
    for item in deploy.checkpoints:
        name = (
            item.checkpoint.value
            if isinstance(item.checkpoint, DeployCheckpoint)
            else str(item.checkpoint)
        )
        result = _text(item.result)
        gaps = tuple(item.gaps) if isinstance(item.gaps, list) else ()
        records.append((name, item.due_at, result, gaps))
    return records


def _evaluate_single_deploy(
    deploy: CommitDeploy,
    *,
    until_checkpoint: str | None,
    forced: DeployOutcomeStatus | None,
) -> DeployEvaluation | None:
    rolled_back = _flag(deploy.rolled_back)
    verification_ended = _flag(deploy.verification_ended)
    records = _checkpoint_records(deploy)
    regressed = deploy.regressed or any(result == "REGRESSED" for _, _, result, _ in records)

    all_gaps: list[str] = list(deploy.gaps)
    checkpoint_gaps: list[DeployCheckpointGap] = []
    for name, due_at, result, cp_gaps in records:
        all_gaps.extend(cp_gaps)
        if cp_gaps or result in ("REGRESSED", "INCOMPLETE") or result is None:
            checkpoint_gaps.append(DeployCheckpointGap(name, due_at, result, cp_gaps))
    deduped_gaps = _dedupe(all_gaps)

    status: DeployOutcomeStatus | None = None
    if regressed:
        status = "REGRESSED"
    elif rolled_back:
        status = "ROLLED_BACK"
    elif deploy.state == "FAILED":
        status = "FAILED"
    elif deploy.state == "SUPERSEDED":
        status = "SUPERSEDED"
    elif deploy.state == "INCOMPLETE":
        status = "INCOMPLETE"
    elif deploy.state == "INACTIVE":
        status = "INACTIVE"
    elif deploy.state == "UNVERIFIED":
        status = "UNVERIFIED"
    elif deploy.state == "VERIFIED":
        status = "INCOMPLETE" if deduped_gaps else "VERIFIED"
    elif deploy.state == "VERIFIED_UNTIL_SUPERSEDED":
        status = "INCOMPLETE" if deduped_gaps else "VERIFIED_UNTIL_SUPERSEDED"
    elif deploy.state == "UNRECORDED":
        if verification_ended:
            status = "UNRECORDED"
        elif forced is not None:
            status = forced
    elif deploy.state == "NOT_YET_DUE":
        if until_checkpoint is not None:
            target_names = CHECKPOINT_ORDER[: CHECKPOINT_ORDER.index(until_checkpoint) + 1]
            by_name = {name: (result, cp_gaps) for name, _, result, cp_gaps in records}
            if all(name in by_name and by_name[name][0] is not None for name in target_names):
                target_results = [by_name[name][0] for name in target_names]
                target_gaps = [
                    gap
                    for name in target_names
                    for gap in by_name[name][1]
                    if by_name[name][0] != "SUPERSEDED"
                ]
                if "INCOMPLETE" in target_results or target_gaps:
                    status = "INCOMPLETE"
                elif "SUPERSEDED" in target_results:
                    status = "SUPERSEDED"
                elif all(result == "HEALTHY" for result in target_results):
                    status = "CHECKPOINT_VERIFIED"
                else:
                    status = "INCOMPLETE"
        if status is None and forced is not None:
            status = forced
    else:
        # Unknown future states never silently claim verification.
        status = "INCOMPLETE"

    if status is None:
        return None

    return DeployEvaluation(
        environment_id=deploy.environment_id,
        status=status,
        state=deploy.state,
        regressed=regressed,
        rolled_back=rolled_back,
        verification_ended=verification_ended,
        gaps=deduped_gaps,
        checkpoints=tuple(checkpoint_gaps),
        github_environment=_text(deploy.github_environment),
        deployment_task=_text(deploy.deployment_task),
        deploy_url=_text(deploy.deploy_url),
        deploy=deploy,
    )


def _worst_status(statuses: list[DeployOutcomeStatus]) -> DeployOutcomeStatus:
    return min(statuses, key=lambda item: _STATUS_PRIORITY.get(item, 3))


def _reason_for(
    status: DeployOutcomeStatus,
    recorded: bool,
    matched_count: int,
    *,
    until_checkpoint: str | None,
) -> str | None:
    if not recorded:
        return "No deploy of this commit has been recorded."
    if matched_count == 0:
        return "No recorded deploy matched the requested environment or task filters."
    if status == "REGRESSED":
        return "At least one deploy verification check recorded REGRESSED."
    if status == "ROLLED_BACK":
        return "A deploy verification check observed the service serving an earlier commit."
    if status == "FAILED":
        return "A deployment failed before verification completed."
    if status == "TIMED_OUT":
        if until_checkpoint is not None:
            return f"Timed out waiting for checkpoint {until_checkpoint} to record a result."
        return "Timed out waiting for deploy verifications to settle."
    if status == "CHECKPOINT_VERIFIED" and until_checkpoint is not None:
        return f"All checks through {until_checkpoint} recorded HEALTHY with no gaps."
    return None


def evaluate_deploy_verifications(
    verifications: CommitDeployVerifications | None,
    commit_sha: str,
    forced: DeployOutcomeStatus | None = None,
    *,
    environment_id: UUID | None = None,
    github_environment: str | None = None,
    deployment_task: str | None = None,
    until_checkpoint: DeployCheckpoint | str | None = None,
    fail_fast: bool = True,
) -> DeployVerificationOutcome | None:
    """Evaluate recorded deploy verifications without masking regressions or gaps.

    Returns None while matching deploys are still pending unless forced is set
    (for example TIMED_OUT when a polling deadline expires) or fail_fast is true
    and an adverse state (REGRESSED, ROLLED_BACK, FAILED) is already recorded.
    """
    target_checkpoint = normalize_checkpoint(until_checkpoint)
    if verifications is None:
        if forced is None:
            return None
        return DeployVerificationOutcome(
            status=forced,
            commit_sha=commit_sha,
            recorded=False,
            reason="No deploy verification response was recorded before the deadline expired.",
        )

    _validate_verifications(verifications)
    matching = [
        deploy
        for deploy in verifications.deploys
        if _matches_filters(
            deploy,
            environment_id=environment_id,
            github_environment=github_environment,
            deployment_task=deployment_task,
        )
    ]

    if not verifications.recorded or not matching:
        if forced is None:
            return None
        return DeployVerificationOutcome(
            status=forced,
            commit_sha=commit_sha,
            recorded=verifications.recorded,
            reason=_reason_for(
                forced,
                verifications.recorded,
                len(matching),
                until_checkpoint=target_checkpoint,
            ),
            verifications=verifications,
        )

    evaluated: list[DeployEvaluation] = []
    pending = False
    for deploy in matching:
        item = _evaluate_single_deploy(
            deploy,
            until_checkpoint=target_checkpoint,
            forced=forced,
        )
        if item is None:
            pending = True
        else:
            evaluated.append(item)

    if pending:
        adverse = [item for item in evaluated if item.status in _ADVERSE_STATUSES]
        if not (fail_fast and adverse):
            return None
        # Fill remaining pending deploys with TIMED_OUT snapshot only if forced; otherwise keep only
        # the already-evaluated deploys so callers never misread pending deploys as settled.
        status = _worst_status([item.status for item in adverse])
        gaps = _dedupe([gap for item in evaluated for gap in item.gaps])
        return DeployVerificationOutcome(
            status=status,
            commit_sha=commit_sha,
            recorded=verifications.recorded,
            deploys=tuple(evaluated),
            gaps=gaps,
            reason=_reason_for(
                status,
                verifications.recorded,
                len(matching),
                until_checkpoint=target_checkpoint,
            ),
            verifications=verifications,
        )

    status = _worst_status([item.status for item in evaluated])
    gaps = _dedupe([gap for item in evaluated for gap in item.gaps])
    return DeployVerificationOutcome(
        status=status,
        commit_sha=commit_sha,
        recorded=verifications.recorded,
        deploys=tuple(evaluated),
        gaps=gaps,
        reason=_reason_for(
            status,
            verifications.recorded,
            len(matching),
            until_checkpoint=target_checkpoint,
        ),
        verifications=verifications,
    )
