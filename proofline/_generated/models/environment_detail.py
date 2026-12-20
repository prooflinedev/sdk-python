from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.environment_cloud_provider_type_0 import EnvironmentCloudProviderType0
from ..models.environment_status import EnvironmentStatus
from ..models.evidence_kind import EvidenceKind
from ..models.trigger_policy import TriggerPolicy
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.aws_scope_view import AwsScopeView
    from ..models.environment_setup import EnvironmentSetup
    from ..models.repository_scope import RepositoryScope
    from ..models.setup_run import SetupRun


T = TypeVar("T", bound="EnvironmentDetail")


@_attrs_define
class EnvironmentDetail:
    """One environment together with the state of the setup its current
    configuration generation enqueued.

    The two answer different questions and neither substitutes for the other:
    the environment says what setup concluded, the run says whether setup for
    this configuration has finished concluding it.

       Attributes:
           alarm_intake_enabled (bool): Whether this environment takes in alerts from `CloudWatch`, Cloud
                Monitoring, Azure Monitor and Sentry.
           aws_connections (list[AwsScopeView]): The AWS accounts and regions the environment links: the latest
                delivery configuration revision's AWS evidence adapters once the
                environment has one, and its environment-editor links before that.
           cloud_providers (list[EnvironmentCloudProviderType0 | Literal['NON_CLOUD']]): The cloud providers this
               environment is bound to: those its
                administrator declared, and every provider it links or declares
                evidence for. Provider checks run only for these. `NON_CLOUD` stands
                alone, for a release target no cloud hosts; empty means nothing is
                declared or linked.
           declared_google_cloud_evidence (list[EvidenceKind]): The Google Cloud kinds this environment declared it reads.
               A declared
                kind without a connection keeps the environment from reading
                evidence-ready until it is connected or withdrawn.
           delivery_mechanism (Literal['AWS_AMPLIFY'] | Literal['AWS_CODEDEPLOY'] | Literal['AWS_CODEPIPELINE'] |
               Literal['CLOUD_BUILD'] | Literal['CLOUDFLARE'] | Literal['GITHUB_ACTIONS'] | Literal['UNREAD'] |
               Literal['VERCEL']): The delivery mechanism an environment declares.
           deploy_checks_enabled (bool): Whether a deploy that lands in this environment starts a deploy
                verification. Off starts none; verifications already started run to
                their last check.
           deployment_reviews_enabled (bool): Controls deployment review admission for this environment only.
           display_name (str):
           evidence_rechecks_enabled (bool): Whether a re-check of a watched assessment whose cited Kian records
                changed sends a requirement that no longer holds to the
                environment's Slack channel and the Inbox, and reports a gap it
                could not establish as a setup task. Off by default; the
                environment's page still lists its re-checks.
           expectation_reports_enabled (bool): Whether a deploy regression report names each review expectation its
                reporting check observed regress: the finding, the signal, the
                service and the compared windows. Off by default; the report then
                says only what regressed.
           external_key (str): The stable machine key. A rename leaves it unchanged.
           id (UUID):
           repositories (list[RepositoryScope]):
           rollout_checks_enabled (bool): Whether a watched GitHub deployment's first `in_progress` status
                starts a rollout check, which compares the deployment's Cloud Run
                revisions with the others while they split traffic. Off by default;
                the landed deploy's verification still starts at `success`.
           setup (EnvironmentSetup): One environment's setup, as every page shows it.

                The environment list, the environment's Setup page, Installation and a
                repository's readiness all show this value, so they cannot disagree about
                one environment. `READY` alone is not the answer: setup makes
                an environment `READY` before the cloud it declares is connected.
           setup_generation (int): The configuration generation setup last ran for. It names the durable
                run that carries the outcome, so a reader can tell a result for
                the current configuration from one for a superseded one.
           slug (str): The environment's address in console links: its current name in key
                form, or its key when that form is not unique. Either one opens it.
           status (EnvironmentStatus): Setup health of an environment. Setup applied on a configuration
                transaction writes READY. Only a setup run an earlier build queued leaves
                INITIALIZING, and DEGRADED records a failure: such a run that died, or a
                retired fixture preparation.
           trigger_policy (TriggerPolicy): Compatibility metadata. It does not control review admission,
                which reads each repository link's `pull_request_reviews_enabled` and
                the environment's `deployment_reviews_enabled`.
           verification_check_runs_enabled (bool): Whether a deploy whose four checks all found every compared signal
                within tolerance, with no gap, leaves one neutral check run on its
                commit naming those signals and windows. Off by default; such a
                deploy then writes nothing to GitHub.
           world_workspace_key (str):
           setup_run (None | SetupRun | Unset): Absent once retention has pruned a finished run, never as a
                stand-in for "nothing was enqueued" — every configuration write
                enqueues setup in its own transaction.
           status_detail (None | str | Unset): Why the status is not READY, in the words setup recorded. Server
                text: renderers must treat it as text, never as markup.
    """

    alarm_intake_enabled: bool
    aws_connections: list[AwsScopeView]
    cloud_providers: list[EnvironmentCloudProviderType0 | Literal["NON_CLOUD"]]
    declared_google_cloud_evidence: list[EvidenceKind]
    delivery_mechanism: (
        Literal["AWS_AMPLIFY"]
        | Literal["AWS_CODEDEPLOY"]
        | Literal["AWS_CODEPIPELINE"]
        | Literal["CLOUD_BUILD"]
        | Literal["CLOUDFLARE"]
        | Literal["GITHUB_ACTIONS"]
        | Literal["UNREAD"]
        | Literal["VERCEL"]
    )
    deploy_checks_enabled: bool
    deployment_reviews_enabled: bool
    display_name: str
    evidence_rechecks_enabled: bool
    expectation_reports_enabled: bool
    external_key: str
    id: UUID
    repositories: list[RepositoryScope]
    rollout_checks_enabled: bool
    setup: EnvironmentSetup
    setup_generation: int
    slug: str
    status: EnvironmentStatus
    trigger_policy: TriggerPolicy
    verification_check_runs_enabled: bool
    world_workspace_key: str
    setup_run: None | SetupRun | Unset = UNSET
    status_detail: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.setup_run import SetupRun  # noqa: PLC0415

        alarm_intake_enabled = self.alarm_intake_enabled

        aws_connections = []
        for aws_connections_item_data in self.aws_connections:
            aws_connections_item = aws_connections_item_data.to_dict()
            aws_connections.append(aws_connections_item)

        cloud_providers = []
        for cloud_providers_item_data in self.cloud_providers:
            cloud_providers_item: Literal["NON_CLOUD"] | str
            if isinstance(cloud_providers_item_data, EnvironmentCloudProviderType0):
                cloud_providers_item = cloud_providers_item_data.value
            else:
                cloud_providers_item = cloud_providers_item_data
            cloud_providers.append(cloud_providers_item)

        declared_google_cloud_evidence = []
        for declared_google_cloud_evidence_item_data in self.declared_google_cloud_evidence:
            declared_google_cloud_evidence_item = declared_google_cloud_evidence_item_data.value
            declared_google_cloud_evidence.append(declared_google_cloud_evidence_item)

        delivery_mechanism: (
            Literal["AWS_AMPLIFY"]
            | Literal["AWS_CODEDEPLOY"]
            | Literal["AWS_CODEPIPELINE"]
            | Literal["CLOUD_BUILD"]
            | Literal["CLOUDFLARE"]
            | Literal["GITHUB_ACTIONS"]
            | Literal["UNREAD"]
            | Literal["VERCEL"]
        )
        delivery_mechanism = self.delivery_mechanism

        deploy_checks_enabled = self.deploy_checks_enabled

        deployment_reviews_enabled = self.deployment_reviews_enabled

        display_name = self.display_name

        evidence_rechecks_enabled = self.evidence_rechecks_enabled

        expectation_reports_enabled = self.expectation_reports_enabled

        external_key = self.external_key

        id = str(self.id)

        repositories = []
        for repositories_item_data in self.repositories:
            repositories_item = repositories_item_data.to_dict()
            repositories.append(repositories_item)

        rollout_checks_enabled = self.rollout_checks_enabled

        setup = self.setup.to_dict()

        setup_generation = self.setup_generation

        slug = self.slug

        status = self.status.value

        trigger_policy = self.trigger_policy.value

        verification_check_runs_enabled = self.verification_check_runs_enabled

        world_workspace_key = self.world_workspace_key

        setup_run: dict[str, Any] | None | Unset
        if isinstance(self.setup_run, Unset):
            setup_run = UNSET
        elif isinstance(self.setup_run, SetupRun):
            setup_run = self.setup_run.to_dict()
        else:
            setup_run = self.setup_run

        status_detail: None | str | Unset
        if isinstance(self.status_detail, Unset):
            status_detail = UNSET
        else:
            status_detail = self.status_detail

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "alarm_intake_enabled": alarm_intake_enabled,
                "aws_connections": aws_connections,
                "cloud_providers": cloud_providers,
                "declared_google_cloud_evidence": declared_google_cloud_evidence,
                "delivery_mechanism": delivery_mechanism,
                "deploy_checks_enabled": deploy_checks_enabled,
                "deployment_reviews_enabled": deployment_reviews_enabled,
                "display_name": display_name,
                "evidence_rechecks_enabled": evidence_rechecks_enabled,
                "expectation_reports_enabled": expectation_reports_enabled,
                "external_key": external_key,
                "id": id,
                "repositories": repositories,
                "rollout_checks_enabled": rollout_checks_enabled,
                "setup": setup,
                "setup_generation": setup_generation,
                "slug": slug,
                "status": status,
                "trigger_policy": trigger_policy,
                "verification_check_runs_enabled": verification_check_runs_enabled,
                "world_workspace_key": world_workspace_key,
            }
        )
        if setup_run is not UNSET:
            field_dict["setup_run"] = setup_run
        if status_detail is not UNSET:
            field_dict["status_detail"] = status_detail

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.aws_scope_view import AwsScopeView  # noqa: PLC0415
        from ..models.environment_setup import EnvironmentSetup  # noqa: PLC0415
        from ..models.repository_scope import RepositoryScope  # noqa: PLC0415
        from ..models.setup_run import SetupRun  # noqa: PLC0415

        d = dict(src_dict)
        alarm_intake_enabled = d.pop("alarm_intake_enabled")

        aws_connections = []
        _aws_connections = d.pop("aws_connections")
        for aws_connections_item_data in _aws_connections:
            aws_connections_item = AwsScopeView.from_dict(aws_connections_item_data)

            aws_connections.append(aws_connections_item)

        cloud_providers = []
        _cloud_providers = d.pop("cloud_providers")
        for cloud_providers_item_data in _cloud_providers:

            def _parse_cloud_providers_item(
                data: object,
            ) -> EnvironmentCloudProviderType0 | Literal["NON_CLOUD"]:
                try:
                    if not isinstance(data, str):
                        raise TypeError()
                    componentsschemas_environment_cloud_provider_type_0 = (
                        EnvironmentCloudProviderType0(data)
                    )

                    return componentsschemas_environment_cloud_provider_type_0
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                if not (type(data) is str and data == "NON_CLOUD"):
                    raise TypeError()
                componentsschemas_environment_cloud_provider_type_1 = cast(
                    Literal["NON_CLOUD"], data
                )
                if componentsschemas_environment_cloud_provider_type_1 != "NON_CLOUD":
                    raise ValueError(
                        f"/components/schemas/EnvironmentCloudProvider_type_1 must match const 'NON_CLOUD', got '{componentsschemas_environment_cloud_provider_type_1}'"
                    )
                return componentsschemas_environment_cloud_provider_type_1

            cloud_providers_item = _parse_cloud_providers_item(cloud_providers_item_data)

            cloud_providers.append(cloud_providers_item)

        declared_google_cloud_evidence = []
        _declared_google_cloud_evidence = d.pop("declared_google_cloud_evidence")
        for declared_google_cloud_evidence_item_data in _declared_google_cloud_evidence:
            declared_google_cloud_evidence_item = EvidenceKind(
                declared_google_cloud_evidence_item_data
            )

            declared_google_cloud_evidence.append(declared_google_cloud_evidence_item)

        def _parse_delivery_mechanism(
            data: object,
        ) -> (
            Literal["AWS_AMPLIFY"]
            | Literal["AWS_CODEDEPLOY"]
            | Literal["AWS_CODEPIPELINE"]
            | Literal["CLOUD_BUILD"]
            | Literal["CLOUDFLARE"]
            | Literal["GITHUB_ACTIONS"]
            | Literal["UNREAD"]
            | Literal["VERCEL"]
        ):
            try:
                if not (type(data) is str and data == "GITHUB_ACTIONS"):
                    raise TypeError()
                componentsschemas_delivery_mechanism_type_0 = cast(Literal["GITHUB_ACTIONS"], data)
                if componentsschemas_delivery_mechanism_type_0 != "GITHUB_ACTIONS":
                    raise ValueError(
                        f"/components/schemas/DeliveryMechanism_type_0 must match const 'GITHUB_ACTIONS', got '{componentsschemas_delivery_mechanism_type_0}'"
                    )
                return componentsschemas_delivery_mechanism_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "CLOUD_BUILD"):
                    raise TypeError()
                componentsschemas_delivery_mechanism_type_1 = cast(Literal["CLOUD_BUILD"], data)
                if componentsschemas_delivery_mechanism_type_1 != "CLOUD_BUILD":
                    raise ValueError(
                        f"/components/schemas/DeliveryMechanism_type_1 must match const 'CLOUD_BUILD', got '{componentsschemas_delivery_mechanism_type_1}'"
                    )
                return componentsschemas_delivery_mechanism_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "AWS_CODEPIPELINE"):
                    raise TypeError()
                componentsschemas_delivery_mechanism_type_2 = cast(
                    Literal["AWS_CODEPIPELINE"], data
                )
                if componentsschemas_delivery_mechanism_type_2 != "AWS_CODEPIPELINE":
                    raise ValueError(
                        f"/components/schemas/DeliveryMechanism_type_2 must match const 'AWS_CODEPIPELINE', got '{componentsschemas_delivery_mechanism_type_2}'"
                    )
                return componentsschemas_delivery_mechanism_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "AWS_CODEDEPLOY"):
                    raise TypeError()
                componentsschemas_delivery_mechanism_type_3 = cast(Literal["AWS_CODEDEPLOY"], data)
                if componentsschemas_delivery_mechanism_type_3 != "AWS_CODEDEPLOY":
                    raise ValueError(
                        f"/components/schemas/DeliveryMechanism_type_3 must match const 'AWS_CODEDEPLOY', got '{componentsschemas_delivery_mechanism_type_3}'"
                    )
                return componentsschemas_delivery_mechanism_type_3
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "AWS_AMPLIFY"):
                    raise TypeError()
                componentsschemas_delivery_mechanism_type_4 = cast(Literal["AWS_AMPLIFY"], data)
                if componentsschemas_delivery_mechanism_type_4 != "AWS_AMPLIFY":
                    raise ValueError(
                        f"/components/schemas/DeliveryMechanism_type_4 must match const 'AWS_AMPLIFY', got '{componentsschemas_delivery_mechanism_type_4}'"
                    )
                return componentsschemas_delivery_mechanism_type_4
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "VERCEL"):
                    raise TypeError()
                componentsschemas_delivery_mechanism_type_5 = cast(Literal["VERCEL"], data)
                if componentsschemas_delivery_mechanism_type_5 != "VERCEL":
                    raise ValueError(
                        f"/components/schemas/DeliveryMechanism_type_5 must match const 'VERCEL', got '{componentsschemas_delivery_mechanism_type_5}'"
                    )
                return componentsschemas_delivery_mechanism_type_5
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "CLOUDFLARE"):
                    raise TypeError()
                componentsschemas_delivery_mechanism_type_6 = cast(Literal["CLOUDFLARE"], data)
                if componentsschemas_delivery_mechanism_type_6 != "CLOUDFLARE":
                    raise ValueError(
                        f"/components/schemas/DeliveryMechanism_type_6 must match const 'CLOUDFLARE', got '{componentsschemas_delivery_mechanism_type_6}'"
                    )
                return componentsschemas_delivery_mechanism_type_6
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "UNREAD"):
                raise TypeError()
            componentsschemas_delivery_mechanism_type_7 = cast(Literal["UNREAD"], data)
            if componentsschemas_delivery_mechanism_type_7 != "UNREAD":
                raise ValueError(
                    f"/components/schemas/DeliveryMechanism_type_7 must match const 'UNREAD', got '{componentsschemas_delivery_mechanism_type_7}'"
                )
            return componentsschemas_delivery_mechanism_type_7

        delivery_mechanism = _parse_delivery_mechanism(d.pop("delivery_mechanism"))

        deploy_checks_enabled = d.pop("deploy_checks_enabled")

        deployment_reviews_enabled = d.pop("deployment_reviews_enabled")

        display_name = d.pop("display_name")

        evidence_rechecks_enabled = d.pop("evidence_rechecks_enabled")

        expectation_reports_enabled = d.pop("expectation_reports_enabled")

        external_key = d.pop("external_key")

        id = UUID(d.pop("id"))

        repositories = []
        _repositories = d.pop("repositories")
        for repositories_item_data in _repositories:
            repositories_item = RepositoryScope.from_dict(repositories_item_data)

            repositories.append(repositories_item)

        rollout_checks_enabled = d.pop("rollout_checks_enabled")

        setup = EnvironmentSetup.from_dict(d.pop("setup"))

        setup_generation = d.pop("setup_generation")

        slug = d.pop("slug")

        status = EnvironmentStatus(d.pop("status"))

        trigger_policy = TriggerPolicy(d.pop("trigger_policy"))

        verification_check_runs_enabled = d.pop("verification_check_runs_enabled")

        world_workspace_key = d.pop("world_workspace_key")

        def _parse_setup_run(data: object) -> None | SetupRun | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                setup_run_type_0 = SetupRun.from_dict(data)

                return setup_run_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SetupRun | Unset, data)

        setup_run = _parse_setup_run(d.pop("setup_run", UNSET))

        def _parse_status_detail(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status_detail = _parse_status_detail(d.pop("status_detail", UNSET))

        environment_detail = cls(
            alarm_intake_enabled=alarm_intake_enabled,
            aws_connections=aws_connections,
            cloud_providers=cloud_providers,
            declared_google_cloud_evidence=declared_google_cloud_evidence,
            delivery_mechanism=delivery_mechanism,
            deploy_checks_enabled=deploy_checks_enabled,
            deployment_reviews_enabled=deployment_reviews_enabled,
            display_name=display_name,
            evidence_rechecks_enabled=evidence_rechecks_enabled,
            expectation_reports_enabled=expectation_reports_enabled,
            external_key=external_key,
            id=id,
            repositories=repositories,
            rollout_checks_enabled=rollout_checks_enabled,
            setup=setup,
            setup_generation=setup_generation,
            slug=slug,
            status=status,
            trigger_policy=trigger_policy,
            verification_check_runs_enabled=verification_check_runs_enabled,
            world_workspace_key=world_workspace_key,
            setup_run=setup_run,
            status_detail=status_detail,
        )

        environment_detail.additional_properties = d
        return environment_detail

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
