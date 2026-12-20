from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.environment_cloud_provider_type_0 import EnvironmentCloudProviderType0
from ..models.trigger_policy import TriggerPolicy
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.aws_scope import AwsScope
    from ..models.repository_scope import RepositoryScope


T = TypeVar("T", bound="UpdateEnvironmentRequest")


@_attrs_define
class UpdateEnvironmentRequest:
    """
    Attributes:
        alarm_intake_enabled (bool | None | Unset): Enable or stop this environment's alert intake for `CloudWatch`,
             Cloud Monitoring, Azure Monitor and Sentry. Turning it off keeps the
             provider connections linked.
        aws_connections (list[AwsScope] | None | Unset): When present, replaces the linked AWS connection set and its
            scopes.
        cloud_providers (list[EnvironmentCloudProviderType0 | Literal['NON_CLOUD']] | None | Unset): The cloud providers
            this environment runs on, replacing the stored
             declaration: any of `AWS`, `GCP` and `AZURE`, or `NON_CLOUD` alone for a
             release target no cloud hosts. Provider checks run only for bound
             providers, and a provider the environment links stays bound whatever
             this says. Naming `NON_CLOUD` beside a provider returns 400.
        delivery_mechanism (Literal['AWS_AMPLIFY'] | Literal['AWS_CODEDEPLOY'] | Literal['AWS_CODEPIPELINE'] |
            Literal['CLOUD_BUILD'] | Literal['CLOUDFLARE'] | Literal['GITHUB_ACTIONS'] | Literal['UNREAD'] |
            Literal['VERCEL'] | None | Unset): What delivers this environment. A Cloud Build deployment gate admits
             builds only while it is Cloud Build, and GitHub Actions deployments
             start reviews only while it is GitHub Actions. A change keeps the
             repository links, connections and recorded gate decisions. Setup runs
             again only when the change adds or retires a GitHub Actions source.
        deploy_checks_enabled (bool | None | Unset): Whether a deploy that lands in this environment starts a deploy
             verification. Off starts none; verifications already started run to
             their last check. Repository links and reviews are unchanged. Turning
             it on is refused with 403 for an organization outside the Verify
             private beta; turning it off is not.
        deployment_reviews_enabled (bool | None | Unset):
        display_name (None | str | Unset):
        evidence_rechecks_enabled (bool | None | Unset): Whether a re-check of a watched assessment whose cited Kian
            records
             changed sends a requirement that no longer holds to the
             environment's Slack channel and the Inbox, and reports a gap as a
             setup task. Off by default.
        expectation_reports_enabled (bool | None | Unset): Whether a deploy regression report names each expectation of
            a cited
             review's verification plan that its reporting check observed
             regress: the finding, the signal, the service and the compared
             windows. Off by default. Turning it on is refused with 403 for an
             organization outside the Verify private beta; turning it off is not.
        expected_repositories (list[RepositoryScope] | None | Unset): The repository set the editor read, including
            participation, GitHub
             Environment names and workflow-only selections. With `repositories`,
             a different stored set returns a conflict. Order is immaterial.
        repositories (list[RepositoryScope] | None | Unset): When present, replaces the linked repository set and its
            GitHub
             Environment selections.
        rollout_checks_enabled (bool | None | Unset): Whether a watched GitHub deployment's first `in_progress` status
             starts a rollout check, which compares the deployment's Cloud Run
             revisions with the others while they split traffic. Off by default.
             Turning it on is refused with 403 for an organization outside the
             Verify private beta; turning it off is not.
        trigger_policy (None | TriggerPolicy | Unset): Legacy metadata; does not control PR or deployment review
            admission.
        verification_check_runs_enabled (bool | None | Unset): Whether a deploy whose four checks all found every
            compared signal
             within tolerance, with no gap, leaves one neutral check run on its
             commit naming those signals and windows. Off by default. Turning it on
             is refused with 403 for an organization outside the Verify private beta;
             turning it off is not.
    """

    alarm_intake_enabled: bool | None | Unset = UNSET
    aws_connections: list[AwsScope] | None | Unset = UNSET
    cloud_providers: list[EnvironmentCloudProviderType0 | Literal["NON_CLOUD"]] | None | Unset = (
        UNSET
    )
    delivery_mechanism: (
        Literal["AWS_AMPLIFY"]
        | Literal["AWS_CODEDEPLOY"]
        | Literal["AWS_CODEPIPELINE"]
        | Literal["CLOUD_BUILD"]
        | Literal["CLOUDFLARE"]
        | Literal["GITHUB_ACTIONS"]
        | Literal["UNREAD"]
        | Literal["VERCEL"]
        | None
        | Unset
    ) = UNSET
    deploy_checks_enabled: bool | None | Unset = UNSET
    deployment_reviews_enabled: bool | None | Unset = UNSET
    display_name: None | str | Unset = UNSET
    evidence_rechecks_enabled: bool | None | Unset = UNSET
    expectation_reports_enabled: bool | None | Unset = UNSET
    expected_repositories: list[RepositoryScope] | None | Unset = UNSET
    repositories: list[RepositoryScope] | None | Unset = UNSET
    rollout_checks_enabled: bool | None | Unset = UNSET
    trigger_policy: None | TriggerPolicy | Unset = UNSET
    verification_check_runs_enabled: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        alarm_intake_enabled: bool | None | Unset
        if isinstance(self.alarm_intake_enabled, Unset):
            alarm_intake_enabled = UNSET
        else:
            alarm_intake_enabled = self.alarm_intake_enabled

        aws_connections: list[dict[str, Any]] | None | Unset
        if isinstance(self.aws_connections, Unset):
            aws_connections = UNSET
        elif isinstance(self.aws_connections, list):
            aws_connections = []
            for aws_connections_type_0_item_data in self.aws_connections:
                aws_connections_type_0_item = aws_connections_type_0_item_data.to_dict()
                aws_connections.append(aws_connections_type_0_item)

        else:
            aws_connections = self.aws_connections

        cloud_providers: list[Literal["NON_CLOUD"] | str] | None | Unset
        if isinstance(self.cloud_providers, Unset):
            cloud_providers = UNSET
        elif isinstance(self.cloud_providers, list):
            cloud_providers = []
            for cloud_providers_type_0_item_data in self.cloud_providers:
                cloud_providers_type_0_item: Literal["NON_CLOUD"] | str
                if isinstance(cloud_providers_type_0_item_data, EnvironmentCloudProviderType0):
                    cloud_providers_type_0_item = cloud_providers_type_0_item_data.value
                else:
                    cloud_providers_type_0_item = cloud_providers_type_0_item_data
                cloud_providers.append(cloud_providers_type_0_item)

        else:
            cloud_providers = self.cloud_providers

        delivery_mechanism: (
            Literal["AWS_AMPLIFY"]
            | Literal["AWS_CODEDEPLOY"]
            | Literal["AWS_CODEPIPELINE"]
            | Literal["CLOUD_BUILD"]
            | Literal["CLOUDFLARE"]
            | Literal["GITHUB_ACTIONS"]
            | Literal["UNREAD"]
            | Literal["VERCEL"]
            | None
            | Unset
        )
        if isinstance(self.delivery_mechanism, Unset):
            delivery_mechanism = UNSET
        else:
            delivery_mechanism = self.delivery_mechanism

        deploy_checks_enabled: bool | None | Unset
        if isinstance(self.deploy_checks_enabled, Unset):
            deploy_checks_enabled = UNSET
        else:
            deploy_checks_enabled = self.deploy_checks_enabled

        deployment_reviews_enabled: bool | None | Unset
        if isinstance(self.deployment_reviews_enabled, Unset):
            deployment_reviews_enabled = UNSET
        else:
            deployment_reviews_enabled = self.deployment_reviews_enabled

        display_name: None | str | Unset
        if isinstance(self.display_name, Unset):
            display_name = UNSET
        else:
            display_name = self.display_name

        evidence_rechecks_enabled: bool | None | Unset
        if isinstance(self.evidence_rechecks_enabled, Unset):
            evidence_rechecks_enabled = UNSET
        else:
            evidence_rechecks_enabled = self.evidence_rechecks_enabled

        expectation_reports_enabled: bool | None | Unset
        if isinstance(self.expectation_reports_enabled, Unset):
            expectation_reports_enabled = UNSET
        else:
            expectation_reports_enabled = self.expectation_reports_enabled

        expected_repositories: list[dict[str, Any]] | None | Unset
        if isinstance(self.expected_repositories, Unset):
            expected_repositories = UNSET
        elif isinstance(self.expected_repositories, list):
            expected_repositories = []
            for expected_repositories_type_0_item_data in self.expected_repositories:
                expected_repositories_type_0_item = expected_repositories_type_0_item_data.to_dict()
                expected_repositories.append(expected_repositories_type_0_item)

        else:
            expected_repositories = self.expected_repositories

        repositories: list[dict[str, Any]] | None | Unset
        if isinstance(self.repositories, Unset):
            repositories = UNSET
        elif isinstance(self.repositories, list):
            repositories = []
            for repositories_type_0_item_data in self.repositories:
                repositories_type_0_item = repositories_type_0_item_data.to_dict()
                repositories.append(repositories_type_0_item)

        else:
            repositories = self.repositories

        rollout_checks_enabled: bool | None | Unset
        if isinstance(self.rollout_checks_enabled, Unset):
            rollout_checks_enabled = UNSET
        else:
            rollout_checks_enabled = self.rollout_checks_enabled

        trigger_policy: None | str | Unset
        if isinstance(self.trigger_policy, Unset):
            trigger_policy = UNSET
        elif isinstance(self.trigger_policy, TriggerPolicy):
            trigger_policy = self.trigger_policy.value
        else:
            trigger_policy = self.trigger_policy

        verification_check_runs_enabled: bool | None | Unset
        if isinstance(self.verification_check_runs_enabled, Unset):
            verification_check_runs_enabled = UNSET
        else:
            verification_check_runs_enabled = self.verification_check_runs_enabled

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if alarm_intake_enabled is not UNSET:
            field_dict["alarm_intake_enabled"] = alarm_intake_enabled
        if aws_connections is not UNSET:
            field_dict["aws_connections"] = aws_connections
        if cloud_providers is not UNSET:
            field_dict["cloud_providers"] = cloud_providers
        if delivery_mechanism is not UNSET:
            field_dict["delivery_mechanism"] = delivery_mechanism
        if deploy_checks_enabled is not UNSET:
            field_dict["deploy_checks_enabled"] = deploy_checks_enabled
        if deployment_reviews_enabled is not UNSET:
            field_dict["deployment_reviews_enabled"] = deployment_reviews_enabled
        if display_name is not UNSET:
            field_dict["display_name"] = display_name
        if evidence_rechecks_enabled is not UNSET:
            field_dict["evidence_rechecks_enabled"] = evidence_rechecks_enabled
        if expectation_reports_enabled is not UNSET:
            field_dict["expectation_reports_enabled"] = expectation_reports_enabled
        if expected_repositories is not UNSET:
            field_dict["expected_repositories"] = expected_repositories
        if repositories is not UNSET:
            field_dict["repositories"] = repositories
        if rollout_checks_enabled is not UNSET:
            field_dict["rollout_checks_enabled"] = rollout_checks_enabled
        if trigger_policy is not UNSET:
            field_dict["trigger_policy"] = trigger_policy
        if verification_check_runs_enabled is not UNSET:
            field_dict["verification_check_runs_enabled"] = verification_check_runs_enabled

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.aws_scope import AwsScope  # noqa: PLC0415
        from ..models.repository_scope import RepositoryScope  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_alarm_intake_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        alarm_intake_enabled = _parse_alarm_intake_enabled(d.pop("alarm_intake_enabled", UNSET))

        def _parse_aws_connections(data: object) -> list[AwsScope] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                aws_connections_type_0 = []
                _aws_connections_type_0 = data
                for aws_connections_type_0_item_data in _aws_connections_type_0:
                    aws_connections_type_0_item = AwsScope.from_dict(
                        aws_connections_type_0_item_data
                    )

                    aws_connections_type_0.append(aws_connections_type_0_item)

                return aws_connections_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[AwsScope] | None | Unset, data)

        aws_connections = _parse_aws_connections(d.pop("aws_connections", UNSET))

        def _parse_cloud_providers(
            data: object,
        ) -> list[EnvironmentCloudProviderType0 | Literal["NON_CLOUD"]] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                cloud_providers_type_0 = []
                _cloud_providers_type_0 = data
                for cloud_providers_type_0_item_data in _cloud_providers_type_0:

                    def _parse_cloud_providers_type_0_item(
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

                    cloud_providers_type_0_item = _parse_cloud_providers_type_0_item(
                        cloud_providers_type_0_item_data
                    )

                    cloud_providers_type_0.append(cloud_providers_type_0_item)

                return cloud_providers_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                list[EnvironmentCloudProviderType0 | Literal["NON_CLOUD"]] | None | Unset, data
            )

        cloud_providers = _parse_cloud_providers(d.pop("cloud_providers", UNSET))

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
            | None
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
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
            try:
                if not (type(data) is str and data == "UNREAD"):
                    raise TypeError()
                componentsschemas_delivery_mechanism_type_7 = cast(Literal["UNREAD"], data)
                if componentsschemas_delivery_mechanism_type_7 != "UNREAD":
                    raise ValueError(
                        f"/components/schemas/DeliveryMechanism_type_7 must match const 'UNREAD', got '{componentsschemas_delivery_mechanism_type_7}'"
                    )
                return componentsschemas_delivery_mechanism_type_7
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                Literal["AWS_AMPLIFY"]
                | Literal["AWS_CODEDEPLOY"]
                | Literal["AWS_CODEPIPELINE"]
                | Literal["CLOUD_BUILD"]
                | Literal["CLOUDFLARE"]
                | Literal["GITHUB_ACTIONS"]
                | Literal["UNREAD"]
                | Literal["VERCEL"]
                | None
                | Unset,
                data,
            )

        delivery_mechanism = _parse_delivery_mechanism(d.pop("delivery_mechanism", UNSET))

        def _parse_deploy_checks_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        deploy_checks_enabled = _parse_deploy_checks_enabled(d.pop("deploy_checks_enabled", UNSET))

        def _parse_deployment_reviews_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        deployment_reviews_enabled = _parse_deployment_reviews_enabled(
            d.pop("deployment_reviews_enabled", UNSET)
        )

        def _parse_display_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        display_name = _parse_display_name(d.pop("display_name", UNSET))

        def _parse_evidence_rechecks_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        evidence_rechecks_enabled = _parse_evidence_rechecks_enabled(
            d.pop("evidence_rechecks_enabled", UNSET)
        )

        def _parse_expectation_reports_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        expectation_reports_enabled = _parse_expectation_reports_enabled(
            d.pop("expectation_reports_enabled", UNSET)
        )

        def _parse_expected_repositories(data: object) -> list[RepositoryScope] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                expected_repositories_type_0 = []
                _expected_repositories_type_0 = data
                for expected_repositories_type_0_item_data in _expected_repositories_type_0:
                    expected_repositories_type_0_item = RepositoryScope.from_dict(
                        expected_repositories_type_0_item_data
                    )

                    expected_repositories_type_0.append(expected_repositories_type_0_item)

                return expected_repositories_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[RepositoryScope] | None | Unset, data)

        expected_repositories = _parse_expected_repositories(d.pop("expected_repositories", UNSET))

        def _parse_repositories(data: object) -> list[RepositoryScope] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                repositories_type_0 = []
                _repositories_type_0 = data
                for repositories_type_0_item_data in _repositories_type_0:
                    repositories_type_0_item = RepositoryScope.from_dict(
                        repositories_type_0_item_data
                    )

                    repositories_type_0.append(repositories_type_0_item)

                return repositories_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[RepositoryScope] | None | Unset, data)

        repositories = _parse_repositories(d.pop("repositories", UNSET))

        def _parse_rollout_checks_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        rollout_checks_enabled = _parse_rollout_checks_enabled(
            d.pop("rollout_checks_enabled", UNSET)
        )

        def _parse_trigger_policy(data: object) -> None | TriggerPolicy | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                trigger_policy_type_0 = TriggerPolicy(data)

                return trigger_policy_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TriggerPolicy | Unset, data)

        trigger_policy = _parse_trigger_policy(d.pop("trigger_policy", UNSET))

        def _parse_verification_check_runs_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        verification_check_runs_enabled = _parse_verification_check_runs_enabled(
            d.pop("verification_check_runs_enabled", UNSET)
        )

        update_environment_request = cls(
            alarm_intake_enabled=alarm_intake_enabled,
            aws_connections=aws_connections,
            cloud_providers=cloud_providers,
            delivery_mechanism=delivery_mechanism,
            deploy_checks_enabled=deploy_checks_enabled,
            deployment_reviews_enabled=deployment_reviews_enabled,
            display_name=display_name,
            evidence_rechecks_enabled=evidence_rechecks_enabled,
            expectation_reports_enabled=expectation_reports_enabled,
            expected_repositories=expected_repositories,
            repositories=repositories,
            rollout_checks_enabled=rollout_checks_enabled,
            trigger_policy=trigger_policy,
            verification_check_runs_enabled=verification_check_runs_enabled,
        )

        update_environment_request.additional_properties = d
        return update_environment_request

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
