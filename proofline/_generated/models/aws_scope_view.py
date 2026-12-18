from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ecs_target import EcsTarget


T = TypeVar("T", bound="AwsScopeView")


@_attrs_define
class AwsScopeView:
    """One environment's AWS scope as it reads back.

    Separate from [`AwsScope`] because the two contracts differ: a write must
    name a region, and a read cannot promise one. A link written before the
    scope existed carries none, and the page that repairs it has to be able to
    say "not configured" rather than show an invented value.

       Attributes:
           aws_connection_id (UUID):
           ecr_repositories (list[str]):
           ecs_targets (list[EcsTarget]):
           rds_clusters (list[str]):
           rds_instances (list[str]):
           region (None | str | Unset):
    """

    aws_connection_id: UUID
    ecr_repositories: list[str]
    ecs_targets: list[EcsTarget]
    rds_clusters: list[str]
    rds_instances: list[str]
    region: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        aws_connection_id = str(self.aws_connection_id)

        ecr_repositories = self.ecr_repositories

        ecs_targets = []
        for ecs_targets_item_data in self.ecs_targets:
            ecs_targets_item = ecs_targets_item_data.to_dict()
            ecs_targets.append(ecs_targets_item)

        rds_clusters = self.rds_clusters

        rds_instances = self.rds_instances

        region: None | str | Unset
        if isinstance(self.region, Unset):
            region = UNSET
        else:
            region = self.region

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "aws_connection_id": aws_connection_id,
                "ecr_repositories": ecr_repositories,
                "ecs_targets": ecs_targets,
                "rds_clusters": rds_clusters,
                "rds_instances": rds_instances,
            }
        )
        if region is not UNSET:
            field_dict["region"] = region

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ecs_target import EcsTarget  # noqa: PLC0415

        d = dict(src_dict)
        aws_connection_id = UUID(d.pop("aws_connection_id"))

        ecr_repositories = cast(list[str], d.pop("ecr_repositories"))

        ecs_targets = []
        _ecs_targets = d.pop("ecs_targets")
        for ecs_targets_item_data in _ecs_targets:
            ecs_targets_item = EcsTarget.from_dict(ecs_targets_item_data)

            ecs_targets.append(ecs_targets_item)

        rds_clusters = cast(list[str], d.pop("rds_clusters"))

        rds_instances = cast(list[str], d.pop("rds_instances"))

        def _parse_region(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        region = _parse_region(d.pop("region", UNSET))

        aws_scope_view = cls(
            aws_connection_id=aws_connection_id,
            ecr_repositories=ecr_repositories,
            ecs_targets=ecs_targets,
            rds_clusters=rds_clusters,
            rds_instances=rds_instances,
            region=region,
        )

        aws_scope_view.additional_properties = d
        return aws_scope_view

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
