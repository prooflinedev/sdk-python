from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ConsoleTicketDestinationTargetType3")


@_attrs_define
class ConsoleTicketDestinationTargetType3:
    """
    Attributes:
        kind (Literal['GITLAB_ISSUES']):
        provider_host (str):
        provider_object_id (str):
        repository_id (UUID):
        repository_full_name (None | str | Unset):
    """

    kind: Literal["GITLAB_ISSUES"]
    provider_host: str
    provider_object_id: str
    repository_id: UUID
    repository_full_name: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind

        provider_host = self.provider_host

        provider_object_id = self.provider_object_id

        repository_id = str(self.repository_id)

        repository_full_name: None | str | Unset
        if isinstance(self.repository_full_name, Unset):
            repository_full_name = UNSET
        else:
            repository_full_name = self.repository_full_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "kind": kind,
                "provider_host": provider_host,
                "provider_object_id": provider_object_id,
                "repository_id": repository_id,
            }
        )
        if repository_full_name is not UNSET:
            field_dict["repository_full_name"] = repository_full_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = cast(Literal["GITLAB_ISSUES"], d.pop("kind"))
        if kind != "GITLAB_ISSUES":
            raise ValueError(f"kind must match const 'GITLAB_ISSUES', got '{kind}'")

        provider_host = d.pop("provider_host")

        provider_object_id = d.pop("provider_object_id")

        repository_id = UUID(d.pop("repository_id"))

        def _parse_repository_full_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        repository_full_name = _parse_repository_full_name(d.pop("repository_full_name", UNSET))

        console_ticket_destination_target_type_3 = cls(
            kind=kind,
            provider_host=provider_host,
            provider_object_id=provider_object_id,
            repository_id=repository_id,
            repository_full_name=repository_full_name,
        )

        console_ticket_destination_target_type_3.additional_properties = d
        return console_ticket_destination_target_type_3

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
