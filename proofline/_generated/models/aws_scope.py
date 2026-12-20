from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ecs_target import EcsTarget


T = TypeVar("T", bound="AwsScope")


@_attrs_define
class AwsScope:
    """The AWS scope one environment reads from one connected account.

    Proofline cannot discover this. One account routinely holds both staging
    and production, so the account cannot say which resources belong to this
    environment, and AWS has no notion of an account's region. Both are
    operator input, held here as the environment's source selector.

       Attributes:
           aws_connection_id (UUID):
           region (str): Canonical AWS region, in AWS's region grammar. Optional in the
                type and required by validation, so a link made before the scope
                existed reports "not configured" instead of an invented region.
           ecr_repositories (list[str] | Unset): ECR repository names, unqualified, at most 1000: the operator-input
                ceiling the other selectors use.

                Defaulted, like `rds_clusters`: an omitted list means this connection
                contributes nothing of that kind, which is exactly what every scope
                written before these fields existed meant. A client that has never
                heard of them keeps working, and an absent list is never read as
                "every repository in the account".
           ecs_targets (list[EcsTarget] | Unset): Each list may be empty: a connection to the account that holds only
                the image registry contributes repositories and no services, and one
                the onboarding wizard links names its region alone, which the typed
                configuration keeps as a resource inventory adapter.
           rds_clusters (list[str] | Unset): RDS cluster identifiers — not ARNs. Aurora and Multi-AZ DB cluster
                deployments (docs/aws-permission-manifest.md).
           rds_instances (list[str] | Unset): RDS DB-instance identifiers — not ARNs, and not cluster identifiers:
                a plain single-instance RDS deployment with no cluster resource at
                all. Same naming grammar as `rds_clusters`.
    """

    aws_connection_id: UUID
    region: str
    ecr_repositories: list[str] | Unset = UNSET
    ecs_targets: list[EcsTarget] | Unset = UNSET
    rds_clusters: list[str] | Unset = UNSET
    rds_instances: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        aws_connection_id = str(self.aws_connection_id)

        region = self.region

        ecr_repositories: list[str] | Unset = UNSET
        if not isinstance(self.ecr_repositories, Unset):
            ecr_repositories = self.ecr_repositories

        ecs_targets: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.ecs_targets, Unset):
            ecs_targets = []
            for ecs_targets_item_data in self.ecs_targets:
                ecs_targets_item = ecs_targets_item_data.to_dict()
                ecs_targets.append(ecs_targets_item)

        rds_clusters: list[str] | Unset = UNSET
        if not isinstance(self.rds_clusters, Unset):
            rds_clusters = self.rds_clusters

        rds_instances: list[str] | Unset = UNSET
        if not isinstance(self.rds_instances, Unset):
            rds_instances = self.rds_instances

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "aws_connection_id": aws_connection_id,
                "region": region,
            }
        )
        if ecr_repositories is not UNSET:
            field_dict["ecr_repositories"] = ecr_repositories
        if ecs_targets is not UNSET:
            field_dict["ecs_targets"] = ecs_targets
        if rds_clusters is not UNSET:
            field_dict["rds_clusters"] = rds_clusters
        if rds_instances is not UNSET:
            field_dict["rds_instances"] = rds_instances

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ecs_target import EcsTarget  # noqa: PLC0415

        d = dict(src_dict)
        aws_connection_id = UUID(d.pop("aws_connection_id"))

        region = d.pop("region")

        ecr_repositories = cast(list[str], d.pop("ecr_repositories", UNSET))

        _ecs_targets = d.pop("ecs_targets", UNSET)
        ecs_targets: list[EcsTarget] | Unset = UNSET
        if _ecs_targets is not UNSET:
            ecs_targets = []
            for ecs_targets_item_data in _ecs_targets:
                ecs_targets_item = EcsTarget.from_dict(ecs_targets_item_data)

                ecs_targets.append(ecs_targets_item)

        rds_clusters = cast(list[str], d.pop("rds_clusters", UNSET))

        rds_instances = cast(list[str], d.pop("rds_instances", UNSET))

        aws_scope = cls(
            aws_connection_id=aws_connection_id,
            region=region,
            ecr_repositories=ecr_repositories,
            ecs_targets=ecs_targets,
            rds_clusters=rds_clusters,
            rds_instances=rds_instances,
        )

        aws_scope.additional_properties = d
        return aws_scope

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
