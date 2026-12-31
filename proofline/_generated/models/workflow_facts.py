from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.discovered_aws_account import DiscoveredAwsAccount
    from ..models.discovered_eks_cluster import DiscoveredEksCluster
    from ..models.discovered_gke_cluster import DiscoveredGkeCluster
    from ..models.discovered_trigger import DiscoveredTrigger


T = TypeVar("T", bound="WorkflowFacts")


@_attrs_define
class WorkflowFacts:
    """Facts from workflow files at one commit. A null list was not recorded by
    this scan, so a rescan can add it; an empty one was read and found nothing.

       Attributes:
           incomplete (bool): The scan could not read every file, so a fact can be missing.
           scanned_at (datetime.datetime):
           aws_accounts (list[DiscoveredAwsAccount] | None | Unset):
           commit_sha (None | str | Unset): The commit every fact here was read at.
           deploy_triggers (list[DiscoveredTrigger] | None | Unset): The GitHub workflows that deploy and the events that
               start them. A
                GitLab pipeline's rules are not read, so it is never listed.
           eks_clusters (list[DiscoveredEksCluster] | None | Unset):
           gke_clusters (list[DiscoveredGkeCluster] | None | Unset):
    """

    incomplete: bool
    scanned_at: datetime.datetime
    aws_accounts: list[DiscoveredAwsAccount] | None | Unset = UNSET
    commit_sha: None | str | Unset = UNSET
    deploy_triggers: list[DiscoveredTrigger] | None | Unset = UNSET
    eks_clusters: list[DiscoveredEksCluster] | None | Unset = UNSET
    gke_clusters: list[DiscoveredGkeCluster] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        incomplete = self.incomplete

        scanned_at = self.scanned_at.isoformat()

        aws_accounts: list[dict[str, Any]] | None | Unset
        if isinstance(self.aws_accounts, Unset):
            aws_accounts = UNSET
        elif isinstance(self.aws_accounts, list):
            aws_accounts = []
            for aws_accounts_type_0_item_data in self.aws_accounts:
                aws_accounts_type_0_item = aws_accounts_type_0_item_data.to_dict()
                aws_accounts.append(aws_accounts_type_0_item)

        else:
            aws_accounts = self.aws_accounts

        commit_sha: None | str | Unset
        if isinstance(self.commit_sha, Unset):
            commit_sha = UNSET
        else:
            commit_sha = self.commit_sha

        deploy_triggers: list[dict[str, Any]] | None | Unset
        if isinstance(self.deploy_triggers, Unset):
            deploy_triggers = UNSET
        elif isinstance(self.deploy_triggers, list):
            deploy_triggers = []
            for deploy_triggers_type_0_item_data in self.deploy_triggers:
                deploy_triggers_type_0_item = deploy_triggers_type_0_item_data.to_dict()
                deploy_triggers.append(deploy_triggers_type_0_item)

        else:
            deploy_triggers = self.deploy_triggers

        eks_clusters: list[dict[str, Any]] | None | Unset
        if isinstance(self.eks_clusters, Unset):
            eks_clusters = UNSET
        elif isinstance(self.eks_clusters, list):
            eks_clusters = []
            for eks_clusters_type_0_item_data in self.eks_clusters:
                eks_clusters_type_0_item = eks_clusters_type_0_item_data.to_dict()
                eks_clusters.append(eks_clusters_type_0_item)

        else:
            eks_clusters = self.eks_clusters

        gke_clusters: list[dict[str, Any]] | None | Unset
        if isinstance(self.gke_clusters, Unset):
            gke_clusters = UNSET
        elif isinstance(self.gke_clusters, list):
            gke_clusters = []
            for gke_clusters_type_0_item_data in self.gke_clusters:
                gke_clusters_type_0_item = gke_clusters_type_0_item_data.to_dict()
                gke_clusters.append(gke_clusters_type_0_item)

        else:
            gke_clusters = self.gke_clusters

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "incomplete": incomplete,
                "scanned_at": scanned_at,
            }
        )
        if aws_accounts is not UNSET:
            field_dict["aws_accounts"] = aws_accounts
        if commit_sha is not UNSET:
            field_dict["commit_sha"] = commit_sha
        if deploy_triggers is not UNSET:
            field_dict["deploy_triggers"] = deploy_triggers
        if eks_clusters is not UNSET:
            field_dict["eks_clusters"] = eks_clusters
        if gke_clusters is not UNSET:
            field_dict["gke_clusters"] = gke_clusters

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.discovered_aws_account import DiscoveredAwsAccount  # noqa: PLC0415
        from ..models.discovered_eks_cluster import DiscoveredEksCluster  # noqa: PLC0415
        from ..models.discovered_gke_cluster import DiscoveredGkeCluster  # noqa: PLC0415
        from ..models.discovered_trigger import DiscoveredTrigger  # noqa: PLC0415

        d = dict(src_dict)
        incomplete = d.pop("incomplete")

        scanned_at = datetime.datetime.fromisoformat(d.pop("scanned_at"))

        def _parse_aws_accounts(data: object) -> list[DiscoveredAwsAccount] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                aws_accounts_type_0 = []
                _aws_accounts_type_0 = data
                for aws_accounts_type_0_item_data in _aws_accounts_type_0:
                    aws_accounts_type_0_item = DiscoveredAwsAccount.from_dict(
                        aws_accounts_type_0_item_data
                    )

                    aws_accounts_type_0.append(aws_accounts_type_0_item)

                return aws_accounts_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[DiscoveredAwsAccount] | None | Unset, data)

        aws_accounts = _parse_aws_accounts(d.pop("aws_accounts", UNSET))

        def _parse_commit_sha(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        commit_sha = _parse_commit_sha(d.pop("commit_sha", UNSET))

        def _parse_deploy_triggers(data: object) -> list[DiscoveredTrigger] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                deploy_triggers_type_0 = []
                _deploy_triggers_type_0 = data
                for deploy_triggers_type_0_item_data in _deploy_triggers_type_0:
                    deploy_triggers_type_0_item = DiscoveredTrigger.from_dict(
                        deploy_triggers_type_0_item_data
                    )

                    deploy_triggers_type_0.append(deploy_triggers_type_0_item)

                return deploy_triggers_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[DiscoveredTrigger] | None | Unset, data)

        deploy_triggers = _parse_deploy_triggers(d.pop("deploy_triggers", UNSET))

        def _parse_eks_clusters(data: object) -> list[DiscoveredEksCluster] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                eks_clusters_type_0 = []
                _eks_clusters_type_0 = data
                for eks_clusters_type_0_item_data in _eks_clusters_type_0:
                    eks_clusters_type_0_item = DiscoveredEksCluster.from_dict(
                        eks_clusters_type_0_item_data
                    )

                    eks_clusters_type_0.append(eks_clusters_type_0_item)

                return eks_clusters_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[DiscoveredEksCluster] | None | Unset, data)

        eks_clusters = _parse_eks_clusters(d.pop("eks_clusters", UNSET))

        def _parse_gke_clusters(data: object) -> list[DiscoveredGkeCluster] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                gke_clusters_type_0 = []
                _gke_clusters_type_0 = data
                for gke_clusters_type_0_item_data in _gke_clusters_type_0:
                    gke_clusters_type_0_item = DiscoveredGkeCluster.from_dict(
                        gke_clusters_type_0_item_data
                    )

                    gke_clusters_type_0.append(gke_clusters_type_0_item)

                return gke_clusters_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[DiscoveredGkeCluster] | None | Unset, data)

        gke_clusters = _parse_gke_clusters(d.pop("gke_clusters", UNSET))

        workflow_facts = cls(
            incomplete=incomplete,
            scanned_at=scanned_at,
            aws_accounts=aws_accounts,
            commit_sha=commit_sha,
            deploy_triggers=deploy_triggers,
            eks_clusters=eks_clusters,
            gke_clusters=gke_clusters,
        )

        workflow_facts.additional_properties = d
        return workflow_facts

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
