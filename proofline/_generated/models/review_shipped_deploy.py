from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.external_release_operation import ExternalReleaseOperation
    from ..models.review_shipped_rollback import ReviewShippedRollback
    from ..models.review_shipped_rollback_deploy import ReviewShippedRollbackDeploy
    from ..models.review_shipped_verification import ReviewShippedVerification
    from ..models.untrusted import Untrusted


T = TypeVar("T", bound="ReviewShippedDeploy")


@_attrs_define
class ReviewShippedDeploy:
    """One deploy that shipped the pull request, or a rollback that removed it.

    Attributes:
        environment_id (UUID):
        landed_at (datetime.datetime): When it landed, or when its first status was recorded for a deploy
             that never succeeded.
        shipped_as (Literal['CARRIED'] | Literal['DEPLOYED_COMMIT'] | Literal['DEPLOYED_HEAD'] | Literal['MERGED'] |
            Literal['ROLLED_BACK']): How the deploy shipped a pull request.
        verification (ReviewShippedVerification): Where the deploy's verification stands, as its console page counts it.
        workflow_jobs (list[Untrusted]): The Actions jobs that created the deploy's GitHub deployments, each
             once, earliest first: the workflow's text, masked as `untrusted_text`.
             A deploy that groups several jobs of one run lists each under its one
             verification. Absent for an AWS run and where the ledger recorded no
             job.
        console_url (None | str | Unset): The deploy's console page.
        deployed_commit (None | str | Unset): The deployed commit. Absent for an AWS run whose commit is unknown.
        deployment_task (None | Unset | Untrusted): The GitHub deployment's task, such as `deploy:saas`: the deployment
             creator's text, masked. Absent for an AWS run and a deployment
             recorded before the ledger read tasks.
        external_operation (ExternalReleaseOperation | None | Unset): The external operation that rolled the deploy out,
            such as a Cloud
             Build build, from the authenticated relation the releases read groups
             by: deploys that name the same operation are one release, as deploys of
             one run are. An Actions deploy names its run instead, and a deploy with
             no qualified assertion names neither. Webhook admission rebuilds the
             operation from the publisher's configured project and a build UUID, so
             it holds no deployment-creator text.
        github_environment (None | Unset | Untrusted): The GitHub Environment the deployment named: the deployment
            creator's
             text, masked. Absent for an AWS run.
        rerun_attempt (int | None | Unset): The attempt that repeated a job that had already landed. A deploy
             that names it is a release of its own, as `releases::group` reads it,
             also beside another program the same attempt repeated.
        rollback (None | ReviewShippedRollback | Unset): Present when the deploy is a rollback: the previous deploy of
            the same
             task ran a commit that a recorded merge into the deployed commit's
             branch made after the deployed commit. Absent for a forward deploy and
             when either merge is unrecorded.
        rolled_back_by (None | ReviewShippedRollbackDeploy | Unset): The first rollback of the same task within 30 days
            that names a
             regressed deploy or one with an attributed ECS rollout failure in
             `rolls_back`, even if a forward deploy landed in between.
        workflow_run_attempt (int | None | Unset): The attempt of that run; above 1 for a re-run. Absent where the run
             is.
        workflow_run_id (int | None | Unset): The Actions run that created the deploy's deployments. Absent outside
             Actions, for an AWS run and before the ledger read runs.
    """

    environment_id: UUID
    landed_at: datetime.datetime
    shipped_as: (
        Literal["CARRIED"]
        | Literal["DEPLOYED_COMMIT"]
        | Literal["DEPLOYED_HEAD"]
        | Literal["MERGED"]
        | Literal["ROLLED_BACK"]
    )
    verification: ReviewShippedVerification
    workflow_jobs: list[Untrusted]
    console_url: None | str | Unset = UNSET
    deployed_commit: None | str | Unset = UNSET
    deployment_task: None | Unset | Untrusted = UNSET
    external_operation: ExternalReleaseOperation | None | Unset = UNSET
    github_environment: None | Unset | Untrusted = UNSET
    rerun_attempt: int | None | Unset = UNSET
    rollback: None | ReviewShippedRollback | Unset = UNSET
    rolled_back_by: None | ReviewShippedRollbackDeploy | Unset = UNSET
    workflow_run_attempt: int | None | Unset = UNSET
    workflow_run_id: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.external_release_operation import ExternalReleaseOperation  # noqa: PLC0415
        from ..models.review_shipped_rollback import ReviewShippedRollback  # noqa: PLC0415
        from ..models.review_shipped_rollback_deploy import ReviewShippedRollbackDeploy  # noqa: PLC0415
        from ..models.untrusted import Untrusted  # noqa: PLC0415

        environment_id = str(self.environment_id)

        landed_at = self.landed_at.isoformat()

        shipped_as: (
            Literal["CARRIED"]
            | Literal["DEPLOYED_COMMIT"]
            | Literal["DEPLOYED_HEAD"]
            | Literal["MERGED"]
            | Literal["ROLLED_BACK"]
        )
        shipped_as = self.shipped_as

        verification = self.verification.to_dict()

        workflow_jobs = []
        for workflow_jobs_item_data in self.workflow_jobs:
            workflow_jobs_item = workflow_jobs_item_data.to_dict()
            workflow_jobs.append(workflow_jobs_item)

        console_url: None | str | Unset
        if isinstance(self.console_url, Unset):
            console_url = UNSET
        else:
            console_url = self.console_url

        deployed_commit: None | str | Unset
        if isinstance(self.deployed_commit, Unset):
            deployed_commit = UNSET
        else:
            deployed_commit = self.deployed_commit

        deployment_task: dict[str, Any] | None | Unset
        if isinstance(self.deployment_task, Unset):
            deployment_task = UNSET
        elif isinstance(self.deployment_task, Untrusted):
            deployment_task = self.deployment_task.to_dict()
        else:
            deployment_task = self.deployment_task

        external_operation: dict[str, Any] | None | Unset
        if isinstance(self.external_operation, Unset):
            external_operation = UNSET
        elif isinstance(self.external_operation, ExternalReleaseOperation):
            external_operation = self.external_operation.to_dict()
        else:
            external_operation = self.external_operation

        github_environment: dict[str, Any] | None | Unset
        if isinstance(self.github_environment, Unset):
            github_environment = UNSET
        elif isinstance(self.github_environment, Untrusted):
            github_environment = self.github_environment.to_dict()
        else:
            github_environment = self.github_environment

        rerun_attempt: int | None | Unset
        if isinstance(self.rerun_attempt, Unset):
            rerun_attempt = UNSET
        else:
            rerun_attempt = self.rerun_attempt

        rollback: dict[str, Any] | None | Unset
        if isinstance(self.rollback, Unset):
            rollback = UNSET
        elif isinstance(self.rollback, ReviewShippedRollback):
            rollback = self.rollback.to_dict()
        else:
            rollback = self.rollback

        rolled_back_by: dict[str, Any] | None | Unset
        if isinstance(self.rolled_back_by, Unset):
            rolled_back_by = UNSET
        elif isinstance(self.rolled_back_by, ReviewShippedRollbackDeploy):
            rolled_back_by = self.rolled_back_by.to_dict()
        else:
            rolled_back_by = self.rolled_back_by

        workflow_run_attempt: int | None | Unset
        if isinstance(self.workflow_run_attempt, Unset):
            workflow_run_attempt = UNSET
        else:
            workflow_run_attempt = self.workflow_run_attempt

        workflow_run_id: int | None | Unset
        if isinstance(self.workflow_run_id, Unset):
            workflow_run_id = UNSET
        else:
            workflow_run_id = self.workflow_run_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "environment_id": environment_id,
                "landed_at": landed_at,
                "shipped_as": shipped_as,
                "verification": verification,
                "workflow_jobs": workflow_jobs,
            }
        )
        if console_url is not UNSET:
            field_dict["console_url"] = console_url
        if deployed_commit is not UNSET:
            field_dict["deployed_commit"] = deployed_commit
        if deployment_task is not UNSET:
            field_dict["deployment_task"] = deployment_task
        if external_operation is not UNSET:
            field_dict["external_operation"] = external_operation
        if github_environment is not UNSET:
            field_dict["github_environment"] = github_environment
        if rerun_attempt is not UNSET:
            field_dict["rerun_attempt"] = rerun_attempt
        if rollback is not UNSET:
            field_dict["rollback"] = rollback
        if rolled_back_by is not UNSET:
            field_dict["rolled_back_by"] = rolled_back_by
        if workflow_run_attempt is not UNSET:
            field_dict["workflow_run_attempt"] = workflow_run_attempt
        if workflow_run_id is not UNSET:
            field_dict["workflow_run_id"] = workflow_run_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.external_release_operation import ExternalReleaseOperation  # noqa: PLC0415
        from ..models.review_shipped_rollback import ReviewShippedRollback  # noqa: PLC0415
        from ..models.review_shipped_rollback_deploy import ReviewShippedRollbackDeploy  # noqa: PLC0415
        from ..models.review_shipped_verification import ReviewShippedVerification  # noqa: PLC0415
        from ..models.untrusted import Untrusted  # noqa: PLC0415

        d = dict(src_dict)
        environment_id = UUID(d.pop("environment_id"))

        landed_at = datetime.datetime.fromisoformat(d.pop("landed_at"))

        def _parse_shipped_as(
            data: object,
        ) -> (
            Literal["CARRIED"]
            | Literal["DEPLOYED_COMMIT"]
            | Literal["DEPLOYED_HEAD"]
            | Literal["MERGED"]
            | Literal["ROLLED_BACK"]
        ):
            try:
                if not (type(data) is str and data == "DEPLOYED_COMMIT"):
                    raise TypeError()
                componentsschemas_deploy_shipped_as_type_0 = cast(Literal["DEPLOYED_COMMIT"], data)
                if componentsschemas_deploy_shipped_as_type_0 != "DEPLOYED_COMMIT":
                    raise ValueError(
                        f"/components/schemas/DeployShippedAs_type_0 must match const 'DEPLOYED_COMMIT', got '{componentsschemas_deploy_shipped_as_type_0}'"
                    )
                return componentsschemas_deploy_shipped_as_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "CARRIED"):
                    raise TypeError()
                componentsschemas_deploy_shipped_as_type_1 = cast(Literal["CARRIED"], data)
                if componentsschemas_deploy_shipped_as_type_1 != "CARRIED":
                    raise ValueError(
                        f"/components/schemas/DeployShippedAs_type_1 must match const 'CARRIED', got '{componentsschemas_deploy_shipped_as_type_1}'"
                    )
                return componentsschemas_deploy_shipped_as_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "MERGED"):
                    raise TypeError()
                componentsschemas_deploy_shipped_as_type_2 = cast(Literal["MERGED"], data)
                if componentsschemas_deploy_shipped_as_type_2 != "MERGED":
                    raise ValueError(
                        f"/components/schemas/DeployShippedAs_type_2 must match const 'MERGED', got '{componentsschemas_deploy_shipped_as_type_2}'"
                    )
                return componentsschemas_deploy_shipped_as_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "DEPLOYED_HEAD"):
                    raise TypeError()
                componentsschemas_deploy_shipped_as_type_3 = cast(Literal["DEPLOYED_HEAD"], data)
                if componentsschemas_deploy_shipped_as_type_3 != "DEPLOYED_HEAD":
                    raise ValueError(
                        f"/components/schemas/DeployShippedAs_type_3 must match const 'DEPLOYED_HEAD', got '{componentsschemas_deploy_shipped_as_type_3}'"
                    )
                return componentsschemas_deploy_shipped_as_type_3
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "ROLLED_BACK"):
                raise TypeError()
            componentsschemas_deploy_shipped_as_type_4 = cast(Literal["ROLLED_BACK"], data)
            if componentsschemas_deploy_shipped_as_type_4 != "ROLLED_BACK":
                raise ValueError(
                    f"/components/schemas/DeployShippedAs_type_4 must match const 'ROLLED_BACK', got '{componentsschemas_deploy_shipped_as_type_4}'"
                )
            return componentsschemas_deploy_shipped_as_type_4

        shipped_as = _parse_shipped_as(d.pop("shipped_as"))

        verification = ReviewShippedVerification.from_dict(d.pop("verification"))

        workflow_jobs = []
        _workflow_jobs = d.pop("workflow_jobs")
        for workflow_jobs_item_data in _workflow_jobs:
            workflow_jobs_item = Untrusted.from_dict(workflow_jobs_item_data)

            workflow_jobs.append(workflow_jobs_item)

        def _parse_console_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        console_url = _parse_console_url(d.pop("console_url", UNSET))

        def _parse_deployed_commit(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        deployed_commit = _parse_deployed_commit(d.pop("deployed_commit", UNSET))

        def _parse_deployment_task(data: object) -> None | Unset | Untrusted:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                deployment_task_type_0 = Untrusted.from_dict(data)

                return deployment_task_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | Untrusted, data)

        deployment_task = _parse_deployment_task(d.pop("deployment_task", UNSET))

        def _parse_external_operation(data: object) -> ExternalReleaseOperation | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                external_operation_type_0 = ExternalReleaseOperation.from_dict(data)

                return external_operation_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ExternalReleaseOperation | None | Unset, data)

        external_operation = _parse_external_operation(d.pop("external_operation", UNSET))

        def _parse_github_environment(data: object) -> None | Unset | Untrusted:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                github_environment_type_0 = Untrusted.from_dict(data)

                return github_environment_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | Untrusted, data)

        github_environment = _parse_github_environment(d.pop("github_environment", UNSET))

        def _parse_rerun_attempt(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        rerun_attempt = _parse_rerun_attempt(d.pop("rerun_attempt", UNSET))

        def _parse_rollback(data: object) -> None | ReviewShippedRollback | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                rollback_type_0 = ReviewShippedRollback.from_dict(data)

                return rollback_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ReviewShippedRollback | Unset, data)

        rollback = _parse_rollback(d.pop("rollback", UNSET))

        def _parse_rolled_back_by(data: object) -> None | ReviewShippedRollbackDeploy | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                rolled_back_by_type_0 = ReviewShippedRollbackDeploy.from_dict(data)

                return rolled_back_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ReviewShippedRollbackDeploy | Unset, data)

        rolled_back_by = _parse_rolled_back_by(d.pop("rolled_back_by", UNSET))

        def _parse_workflow_run_attempt(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        workflow_run_attempt = _parse_workflow_run_attempt(d.pop("workflow_run_attempt", UNSET))

        def _parse_workflow_run_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        workflow_run_id = _parse_workflow_run_id(d.pop("workflow_run_id", UNSET))

        review_shipped_deploy = cls(
            environment_id=environment_id,
            landed_at=landed_at,
            shipped_as=shipped_as,
            verification=verification,
            workflow_jobs=workflow_jobs,
            console_url=console_url,
            deployed_commit=deployed_commit,
            deployment_task=deployment_task,
            external_operation=external_operation,
            github_environment=github_environment,
            rerun_attempt=rerun_attempt,
            rollback=rollback,
            rolled_back_by=rolled_back_by,
            workflow_run_attempt=workflow_run_attempt,
            workflow_run_id=workflow_run_id,
        )

        review_shipped_deploy.additional_properties = d
        return review_shipped_deploy

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
