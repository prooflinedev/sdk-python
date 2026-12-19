from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ConsoleTicketDestinationTargetType0")


@_attrs_define
class ConsoleTicketDestinationTargetType0:
    """
    Attributes:
        github_repository_id (int):
        kind (Literal['GITHUB_ISSUES']):
        repository_id (UUID):
        repository_full_name (None | str | Unset): Display metadata at read time; the destination names the IDs.
    """

    github_repository_id: int
    kind: Literal["GITHUB_ISSUES"]
    repository_id: UUID
    repository_full_name: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        github_repository_id = self.github_repository_id

        kind = self.kind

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
                "github_repository_id": github_repository_id,
                "kind": kind,
                "repository_id": repository_id,
            }
        )
        if repository_full_name is not UNSET:
            field_dict["repository_full_name"] = repository_full_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        github_repository_id = d.pop("github_repository_id")

        kind = cast(Literal["GITHUB_ISSUES"], d.pop("kind"))
        if kind != "GITHUB_ISSUES":
            raise ValueError(f"kind must match const 'GITHUB_ISSUES', got '{kind}'")

        repository_id = UUID(d.pop("repository_id"))

        def _parse_repository_full_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        repository_full_name = _parse_repository_full_name(d.pop("repository_full_name", UNSET))

        console_ticket_destination_target_type_0 = cls(
            github_repository_id=github_repository_id,
            kind=kind,
            repository_id=repository_id,
            repository_full_name=repository_full_name,
        )

        console_ticket_destination_target_type_0.additional_properties = d
        return console_ticket_destination_target_type_0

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
