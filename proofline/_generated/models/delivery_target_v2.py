from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.deployment_task_services_v2 import DeploymentTaskServicesV2
    from ..models.migration_inventory_v2_type_0 import MigrationInventoryV2Type0
    from ..models.migration_inventory_v2_type_1 import MigrationInventoryV2Type1
    from ..models.required_connection_v2_type_0 import RequiredConnectionV2Type0
    from ..models.required_connection_v2_type_1 import RequiredConnectionV2Type1
    from ..models.required_connection_v2_type_2 import RequiredConnectionV2Type2
    from ..models.runtime_workload_v2 import RuntimeWorkloadV2
    from ..models.terraform_plan_gitlab_job_v2 import TerraformPlanGitlabJobV2


T = TypeVar("T", bound="DeliveryTargetV2")


@_attrs_define
class DeliveryTargetV2:
    """
    Attributes:
        id (UUID):
        repository_id (UUID):
        semantic_release_environment (str):
        deployment_task_services (list[DeploymentTaskServicesV2] | Unset): The services each GitHub deployment task
            changes, for programs that
             deploy into one GitHub Environment: services of the target's ECS
             runtime adapter, or approved Cloud Run services or container apps for
             a target without one. Verify reads only a task's services. A read always
             carries it.
             A write that omits it keeps the target's map from the previous
             revision; an empty list clears it.
        github_actions_evidence (bool | Unset): Observe GitHub Actions independently of deployment protection. Defaults
             to the existing observation contract for older clients. Default: True.
        github_actions_workflow_only (bool | Unset): This repository has no GitHub Environment to key deployment
            coverage
             off of (for example, a Terraform-only, tag-triggered, or manually
             dispatched deploy workflow). The target admits
             workflow-run evidence only and never widens into environment-keyed
             deployment coverage; `semantic_release_environment` stays a Proofline-
             facing label rather than a GitHub Environment name, and no
             [`DeliveryProviderBindingV2::GithubActions`] binding may reference this
             target. Mutually exclusive with a GitHub Actions binding. Default: False.
        migration_inventory (MigrationInventoryV2Type0 | MigrationInventoryV2Type1 | None | Unset): Independently
            declared cumulative SQL directory consumed by the release
             runner. Omission preserves the prior declaration; Disabled clears it.
        required_connection (RequiredConnectionV2Type0 | RequiredConnectionV2Type1 | RequiredConnectionV2Type2 | Unset):
            The operator's declaration of the one connection reviews of a target
             require. Reviews ask the connection question only as declared here: a
             configured reachability adapter observes the connection and never declares
             it, so removing the adapter leaves a declared connection unanswered rather
             than unasked.
        runtime_adapter_id (None | Unset | UUID):
        runtime_workloads (list[RuntimeWorkloadV2] | Unset): The Kubernetes workloads this target runs when its runtime
            adapter is
             an EKS cluster: 1 to 16, each in a namespace that adapter selects. A
             target on any other runtime names none. A read always carries it. A
             write that omits it keeps the target's list from the previous
             revision; an empty list clears it.
        terraform_account_id (None | str | Unset):
        terraform_comparison (Literal['NOT_REQUIRED'] | Literal['UNDECLARED'] | Literal['VERSIONED_S3'] | Unset): The
            operator's Terraform state comparison declaration for one target.
             Reviews ask the question only as declared here: a configured state object
             supplies the comparison's evidence, never the question, so removing the
             object leaves a declared comparison unanswered rather than unasked.
        terraform_plan_gitlab_job (None | TerraformPlanGitlabJobV2 | Unset): The GitLab CI job whose artifacts hold this
            environment's Terraform
             plan, for a GitLab repository's merge request review. It requires the
             triple above and excludes `terraform_plan_workflow_id`.
        terraform_plan_workflow_id (int | None | Unset): Which workflow publishes this environment's Terraform *plan*
            artifact,
             so a pull-request or manual review can discover it from its own head
             commit. Independent of the triple above: an
             environment may declare the triple for `state` capture on `DEPLOYMENT`
             reviews without also declaring a plan workflow. The reverse is not
             meaningful — a plan workflow names an artifact with no AWS coordinates
             to bind it to without the triple — so `validate_terraform_target`
             refuses it, mirroring the database's own narrower check constraint.
        terraform_region (None | str | Unset):
        terraform_source_root (None | str | Unset): Exact repository-relative Terraform root for this environment. A dot
             selects the repository root; absence leaves Terraform text unselected.
             This declaration selects source files, not cloud resources or state.
        terraform_workspace (None | str | Unset): This environment's Terraform state workspace, and the AWS account and
             region it describes. Optional, and optional
             together: an environment that leaves all three unset declares no
             Terraform workspace, and nothing reports a gap for it, the same opt-out
             the AWS selector check follows for an environment with no AWS account.
    """

    id: UUID
    repository_id: UUID
    semantic_release_environment: str
    deployment_task_services: list[DeploymentTaskServicesV2] | Unset = UNSET
    github_actions_evidence: bool | Unset = True
    github_actions_workflow_only: bool | Unset = False
    migration_inventory: MigrationInventoryV2Type0 | MigrationInventoryV2Type1 | None | Unset = (
        UNSET
    )
    required_connection: (
        RequiredConnectionV2Type0 | RequiredConnectionV2Type1 | RequiredConnectionV2Type2 | Unset
    ) = UNSET
    runtime_adapter_id: None | Unset | UUID = UNSET
    runtime_workloads: list[RuntimeWorkloadV2] | Unset = UNSET
    terraform_account_id: None | str | Unset = UNSET
    terraform_comparison: (
        Literal["NOT_REQUIRED"] | Literal["UNDECLARED"] | Literal["VERSIONED_S3"] | Unset
    ) = UNSET
    terraform_plan_gitlab_job: None | TerraformPlanGitlabJobV2 | Unset = UNSET
    terraform_plan_workflow_id: int | None | Unset = UNSET
    terraform_region: None | str | Unset = UNSET
    terraform_source_root: None | str | Unset = UNSET
    terraform_workspace: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.migration_inventory_v2_type_0 import MigrationInventoryV2Type0  # noqa: PLC0415
        from ..models.migration_inventory_v2_type_1 import MigrationInventoryV2Type1  # noqa: PLC0415
        from ..models.required_connection_v2_type_0 import RequiredConnectionV2Type0  # noqa: PLC0415
        from ..models.required_connection_v2_type_1 import RequiredConnectionV2Type1  # noqa: PLC0415
        from ..models.terraform_plan_gitlab_job_v2 import TerraformPlanGitlabJobV2  # noqa: PLC0415

        id = str(self.id)

        repository_id = str(self.repository_id)

        semantic_release_environment = self.semantic_release_environment

        deployment_task_services: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.deployment_task_services, Unset):
            deployment_task_services = []
            for deployment_task_services_item_data in self.deployment_task_services:
                deployment_task_services_item = deployment_task_services_item_data.to_dict()
                deployment_task_services.append(deployment_task_services_item)

        github_actions_evidence = self.github_actions_evidence

        github_actions_workflow_only = self.github_actions_workflow_only

        migration_inventory: dict[str, Any] | None | Unset
        if isinstance(self.migration_inventory, Unset):
            migration_inventory = UNSET
        elif isinstance(self.migration_inventory, MigrationInventoryV2Type0):
            migration_inventory = self.migration_inventory.to_dict()
        elif isinstance(self.migration_inventory, MigrationInventoryV2Type1):
            migration_inventory = self.migration_inventory.to_dict()
        else:
            migration_inventory = self.migration_inventory

        required_connection: dict[str, Any] | Unset
        if isinstance(self.required_connection, Unset):
            required_connection = UNSET
        elif isinstance(self.required_connection, RequiredConnectionV2Type0):
            required_connection = self.required_connection.to_dict()
        elif isinstance(self.required_connection, RequiredConnectionV2Type1):
            required_connection = self.required_connection.to_dict()
        else:
            required_connection = self.required_connection.to_dict()

        runtime_adapter_id: None | str | Unset
        if isinstance(self.runtime_adapter_id, Unset):
            runtime_adapter_id = UNSET
        elif isinstance(self.runtime_adapter_id, UUID):
            runtime_adapter_id = str(self.runtime_adapter_id)
        else:
            runtime_adapter_id = self.runtime_adapter_id

        runtime_workloads: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.runtime_workloads, Unset):
            runtime_workloads = []
            for runtime_workloads_item_data in self.runtime_workloads:
                runtime_workloads_item = runtime_workloads_item_data.to_dict()
                runtime_workloads.append(runtime_workloads_item)

        terraform_account_id: None | str | Unset
        if isinstance(self.terraform_account_id, Unset):
            terraform_account_id = UNSET
        else:
            terraform_account_id = self.terraform_account_id

        terraform_comparison: (
            Literal["NOT_REQUIRED"] | Literal["UNDECLARED"] | Literal["VERSIONED_S3"] | Unset
        )
        if isinstance(self.terraform_comparison, Unset):
            terraform_comparison = UNSET
        else:
            terraform_comparison = self.terraform_comparison

        terraform_plan_gitlab_job: dict[str, Any] | None | Unset
        if isinstance(self.terraform_plan_gitlab_job, Unset):
            terraform_plan_gitlab_job = UNSET
        elif isinstance(self.terraform_plan_gitlab_job, TerraformPlanGitlabJobV2):
            terraform_plan_gitlab_job = self.terraform_plan_gitlab_job.to_dict()
        else:
            terraform_plan_gitlab_job = self.terraform_plan_gitlab_job

        terraform_plan_workflow_id: int | None | Unset
        if isinstance(self.terraform_plan_workflow_id, Unset):
            terraform_plan_workflow_id = UNSET
        else:
            terraform_plan_workflow_id = self.terraform_plan_workflow_id

        terraform_region: None | str | Unset
        if isinstance(self.terraform_region, Unset):
            terraform_region = UNSET
        else:
            terraform_region = self.terraform_region

        terraform_source_root: None | str | Unset
        if isinstance(self.terraform_source_root, Unset):
            terraform_source_root = UNSET
        else:
            terraform_source_root = self.terraform_source_root

        terraform_workspace: None | str | Unset
        if isinstance(self.terraform_workspace, Unset):
            terraform_workspace = UNSET
        else:
            terraform_workspace = self.terraform_workspace

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "repository_id": repository_id,
                "semantic_release_environment": semantic_release_environment,
            }
        )
        if deployment_task_services is not UNSET:
            field_dict["deployment_task_services"] = deployment_task_services
        if github_actions_evidence is not UNSET:
            field_dict["github_actions_evidence"] = github_actions_evidence
        if github_actions_workflow_only is not UNSET:
            field_dict["github_actions_workflow_only"] = github_actions_workflow_only
        if migration_inventory is not UNSET:
            field_dict["migration_inventory"] = migration_inventory
        if required_connection is not UNSET:
            field_dict["required_connection"] = required_connection
        if runtime_adapter_id is not UNSET:
            field_dict["runtime_adapter_id"] = runtime_adapter_id
        if runtime_workloads is not UNSET:
            field_dict["runtime_workloads"] = runtime_workloads
        if terraform_account_id is not UNSET:
            field_dict["terraform_account_id"] = terraform_account_id
        if terraform_comparison is not UNSET:
            field_dict["terraform_comparison"] = terraform_comparison
        if terraform_plan_gitlab_job is not UNSET:
            field_dict["terraform_plan_gitlab_job"] = terraform_plan_gitlab_job
        if terraform_plan_workflow_id is not UNSET:
            field_dict["terraform_plan_workflow_id"] = terraform_plan_workflow_id
        if terraform_region is not UNSET:
            field_dict["terraform_region"] = terraform_region
        if terraform_source_root is not UNSET:
            field_dict["terraform_source_root"] = terraform_source_root
        if terraform_workspace is not UNSET:
            field_dict["terraform_workspace"] = terraform_workspace

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.deployment_task_services_v2 import DeploymentTaskServicesV2  # noqa: PLC0415
        from ..models.migration_inventory_v2_type_0 import MigrationInventoryV2Type0  # noqa: PLC0415
        from ..models.migration_inventory_v2_type_1 import MigrationInventoryV2Type1  # noqa: PLC0415
        from ..models.required_connection_v2_type_0 import RequiredConnectionV2Type0  # noqa: PLC0415
        from ..models.required_connection_v2_type_1 import RequiredConnectionV2Type1  # noqa: PLC0415
        from ..models.required_connection_v2_type_2 import RequiredConnectionV2Type2  # noqa: PLC0415
        from ..models.runtime_workload_v2 import RuntimeWorkloadV2  # noqa: PLC0415
        from ..models.terraform_plan_gitlab_job_v2 import TerraformPlanGitlabJobV2  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        repository_id = UUID(d.pop("repository_id"))

        semantic_release_environment = d.pop("semantic_release_environment")

        _deployment_task_services = d.pop("deployment_task_services", UNSET)
        deployment_task_services: list[DeploymentTaskServicesV2] | Unset = UNSET
        if _deployment_task_services is not UNSET:
            deployment_task_services = []
            for deployment_task_services_item_data in _deployment_task_services:
                deployment_task_services_item = DeploymentTaskServicesV2.from_dict(
                    deployment_task_services_item_data
                )

                deployment_task_services.append(deployment_task_services_item)

        github_actions_evidence = d.pop("github_actions_evidence", UNSET)

        github_actions_workflow_only = d.pop("github_actions_workflow_only", UNSET)

        def _parse_migration_inventory(
            data: object,
        ) -> MigrationInventoryV2Type0 | MigrationInventoryV2Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_migration_inventory_v2_type_0 = (
                    MigrationInventoryV2Type0.from_dict(data)
                )

                return componentsschemas_migration_inventory_v2_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_migration_inventory_v2_type_1 = (
                    MigrationInventoryV2Type1.from_dict(data)
                )

                return componentsschemas_migration_inventory_v2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MigrationInventoryV2Type0 | MigrationInventoryV2Type1 | None | Unset, data)

        migration_inventory = _parse_migration_inventory(d.pop("migration_inventory", UNSET))

        def _parse_required_connection(
            data: object,
        ) -> (
            RequiredConnectionV2Type0
            | RequiredConnectionV2Type1
            | RequiredConnectionV2Type2
            | Unset
        ):
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_required_connection_v2_type_0 = (
                    RequiredConnectionV2Type0.from_dict(data)
                )

                return componentsschemas_required_connection_v2_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_required_connection_v2_type_1 = (
                    RequiredConnectionV2Type1.from_dict(data)
                )

                return componentsschemas_required_connection_v2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            componentsschemas_required_connection_v2_type_2 = RequiredConnectionV2Type2.from_dict(
                data
            )

            return componentsschemas_required_connection_v2_type_2

        required_connection = _parse_required_connection(d.pop("required_connection", UNSET))

        def _parse_runtime_adapter_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                runtime_adapter_id_type_0 = UUID(data)

                return runtime_adapter_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        runtime_adapter_id = _parse_runtime_adapter_id(d.pop("runtime_adapter_id", UNSET))

        _runtime_workloads = d.pop("runtime_workloads", UNSET)
        runtime_workloads: list[RuntimeWorkloadV2] | Unset = UNSET
        if _runtime_workloads is not UNSET:
            runtime_workloads = []
            for runtime_workloads_item_data in _runtime_workloads:
                runtime_workloads_item = RuntimeWorkloadV2.from_dict(runtime_workloads_item_data)

                runtime_workloads.append(runtime_workloads_item)

        def _parse_terraform_account_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        terraform_account_id = _parse_terraform_account_id(d.pop("terraform_account_id", UNSET))

        def _parse_terraform_comparison(
            data: object,
        ) -> Literal["NOT_REQUIRED"] | Literal["UNDECLARED"] | Literal["VERSIONED_S3"] | Unset:
            if isinstance(data, Unset):
                return data
            try:
                if not (type(data) is str and data == "UNDECLARED"):
                    raise TypeError()
                componentsschemas_terraform_comparison_v2_type_0 = cast(Literal["UNDECLARED"], data)
                if componentsschemas_terraform_comparison_v2_type_0 != "UNDECLARED":
                    raise ValueError(
                        f"/components/schemas/TerraformComparisonV2_type_0 must match const 'UNDECLARED', got '{componentsschemas_terraform_comparison_v2_type_0}'"
                    )
                return componentsschemas_terraform_comparison_v2_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "NOT_REQUIRED"):
                    raise TypeError()
                componentsschemas_terraform_comparison_v2_type_1 = cast(
                    Literal["NOT_REQUIRED"], data
                )
                if componentsschemas_terraform_comparison_v2_type_1 != "NOT_REQUIRED":
                    raise ValueError(
                        f"/components/schemas/TerraformComparisonV2_type_1 must match const 'NOT_REQUIRED', got '{componentsschemas_terraform_comparison_v2_type_1}'"
                    )
                return componentsschemas_terraform_comparison_v2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "VERSIONED_S3"):
                raise TypeError()
            componentsschemas_terraform_comparison_v2_type_2 = cast(Literal["VERSIONED_S3"], data)
            if componentsschemas_terraform_comparison_v2_type_2 != "VERSIONED_S3":
                raise ValueError(
                    f"/components/schemas/TerraformComparisonV2_type_2 must match const 'VERSIONED_S3', got '{componentsschemas_terraform_comparison_v2_type_2}'"
                )
            return componentsschemas_terraform_comparison_v2_type_2

        terraform_comparison = _parse_terraform_comparison(d.pop("terraform_comparison", UNSET))

        def _parse_terraform_plan_gitlab_job(
            data: object,
        ) -> None | TerraformPlanGitlabJobV2 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                terraform_plan_gitlab_job_type_0 = TerraformPlanGitlabJobV2.from_dict(data)

                return terraform_plan_gitlab_job_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TerraformPlanGitlabJobV2 | Unset, data)

        terraform_plan_gitlab_job = _parse_terraform_plan_gitlab_job(
            d.pop("terraform_plan_gitlab_job", UNSET)
        )

        def _parse_terraform_plan_workflow_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        terraform_plan_workflow_id = _parse_terraform_plan_workflow_id(
            d.pop("terraform_plan_workflow_id", UNSET)
        )

        def _parse_terraform_region(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        terraform_region = _parse_terraform_region(d.pop("terraform_region", UNSET))

        def _parse_terraform_source_root(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        terraform_source_root = _parse_terraform_source_root(d.pop("terraform_source_root", UNSET))

        def _parse_terraform_workspace(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        terraform_workspace = _parse_terraform_workspace(d.pop("terraform_workspace", UNSET))

        delivery_target_v2 = cls(
            id=id,
            repository_id=repository_id,
            semantic_release_environment=semantic_release_environment,
            deployment_task_services=deployment_task_services,
            github_actions_evidence=github_actions_evidence,
            github_actions_workflow_only=github_actions_workflow_only,
            migration_inventory=migration_inventory,
            required_connection=required_connection,
            runtime_adapter_id=runtime_adapter_id,
            runtime_workloads=runtime_workloads,
            terraform_account_id=terraform_account_id,
            terraform_comparison=terraform_comparison,
            terraform_plan_gitlab_job=terraform_plan_gitlab_job,
            terraform_plan_workflow_id=terraform_plan_workflow_id,
            terraform_region=terraform_region,
            terraform_source_root=terraform_source_root,
            terraform_workspace=terraform_workspace,
        )

        delivery_target_v2.additional_properties = d
        return delivery_target_v2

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
