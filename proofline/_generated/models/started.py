from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="Started")


@_attrs_define
class Started:
    """
    Attributes:
        authorization_url (str): The provider's consent page. The browser goes there next.
        connection_id (UUID):
        intent_id (UUID):
    """

    authorization_url: str
    connection_id: UUID
    intent_id: UUID
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        authorization_url = self.authorization_url

        connection_id = str(self.connection_id)

        intent_id = str(self.intent_id)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "authorization_url": authorization_url,
                "connection_id": connection_id,
                "intent_id": intent_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        authorization_url = d.pop("authorization_url")

        connection_id = UUID(d.pop("connection_id"))

        intent_id = UUID(d.pop("intent_id"))

        started = cls(
            authorization_url=authorization_url,
            connection_id=connection_id,
            intent_id=intent_id,
        )

        started.additional_properties = d
        return started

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
