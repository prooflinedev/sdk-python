from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="CitationType0")


@_attrs_define
class CitationType0:
    """A World assertion at the document's snapshot.

    Attributes:
        assertion_id (UUID):
        kind (Literal['WORLD_ASSERTION']):
    """

    assertion_id: UUID
    kind: Literal["WORLD_ASSERTION"]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        assertion_id = str(self.assertion_id)

        kind = self.kind

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "assertion_id": assertion_id,
                "kind": kind,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        assertion_id = UUID(d.pop("assertion_id"))

        kind = cast(Literal["WORLD_ASSERTION"], d.pop("kind"))
        if kind != "WORLD_ASSERTION":
            raise ValueError(f"kind must match const 'WORLD_ASSERTION', got '{kind}'")

        citation_type_0 = cls(
            assertion_id=assertion_id,
            kind=kind,
        )

        citation_type_0.additional_properties = d
        return citation_type_0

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
