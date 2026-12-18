from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="EcsTarget")


@_attrs_define
class EcsTarget:
    """One ECS discovery boundary: a cluster and the exact services inside it
    that Kian's build-provenance read and Verify read.

    Services are named exhaustively, so a service that is gone is an observed
    absence, rather than a silence that could equally mean "not looked at".

    The name grammar is the one kept from retired World's ECS source; a name
    outside it fails the request that configures it.

       Attributes:
           cluster (str):
           services (list[str]):
           containers_built_elsewhere (list[str] | Unset): Containers of the listed services that the repository does not
               build,
                such as a metrics agent or log router. A deploy check still reads them
                but needs no commit binding for them.
           task_definition_families (list[str] | Unset): Explicit registered-revision inventory, independent of running
               services.
                An omitted list observes no task-definition families.
    """

    cluster: str
    services: list[str]
    containers_built_elsewhere: list[str] | Unset = UNSET
    task_definition_families: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cluster = self.cluster

        services = self.services

        containers_built_elsewhere: list[str] | Unset = UNSET
        if not isinstance(self.containers_built_elsewhere, Unset):
            containers_built_elsewhere = self.containers_built_elsewhere

        task_definition_families: list[str] | Unset = UNSET
        if not isinstance(self.task_definition_families, Unset):
            task_definition_families = self.task_definition_families

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "cluster": cluster,
                "services": services,
            }
        )
        if containers_built_elsewhere is not UNSET:
            field_dict["containers_built_elsewhere"] = containers_built_elsewhere
        if task_definition_families is not UNSET:
            field_dict["task_definition_families"] = task_definition_families

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        cluster = d.pop("cluster")

        services = cast(list[str], d.pop("services"))

        containers_built_elsewhere = cast(list[str], d.pop("containers_built_elsewhere", UNSET))

        task_definition_families = cast(list[str], d.pop("task_definition_families", UNSET))

        ecs_target = cls(
            cluster=cluster,
            services=services,
            containers_built_elsewhere=containers_built_elsewhere,
            task_definition_families=task_definition_families,
        )

        ecs_target.additional_properties = d
        return ecs_target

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
