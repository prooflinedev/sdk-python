from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="EvidenceAdapterV2Type17")


@_attrs_define
class EvidenceAdapterV2Type17:
    """One resource group of the Azure connection's subscription and the 1
    to 100 container apps an administrator approved in it. It bounds what
    a delivery target binds, never what the connection reads.

       Attributes:
           azure_connection_id (UUID):
           container_apps (list[str]):
           id (UUID):
           kind (Literal['AZURE_CONTAINER_APPS_EXPLICIT']):
           resource_group (str):
    """

    azure_connection_id: UUID
    container_apps: list[str]
    id: UUID
    kind: Literal["AZURE_CONTAINER_APPS_EXPLICIT"]
    resource_group: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        azure_connection_id = str(self.azure_connection_id)

        container_apps = self.container_apps

        id = str(self.id)

        kind = self.kind

        resource_group = self.resource_group

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "azure_connection_id": azure_connection_id,
                "container_apps": container_apps,
                "id": id,
                "kind": kind,
                "resource_group": resource_group,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        azure_connection_id = UUID(d.pop("azure_connection_id"))

        container_apps = cast(list[str], d.pop("container_apps"))

        id = UUID(d.pop("id"))

        kind = cast(Literal["AZURE_CONTAINER_APPS_EXPLICIT"], d.pop("kind"))
        if kind != "AZURE_CONTAINER_APPS_EXPLICIT":
            raise ValueError(f"kind must match const 'AZURE_CONTAINER_APPS_EXPLICIT', got '{kind}'")

        resource_group = d.pop("resource_group")

        evidence_adapter_v2_type_17 = cls(
            azure_connection_id=azure_connection_id,
            container_apps=container_apps,
            id=id,
            kind=kind,
            resource_group=resource_group,
        )

        evidence_adapter_v2_type_17.additional_properties = d
        return evidence_adapter_v2_type_17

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
