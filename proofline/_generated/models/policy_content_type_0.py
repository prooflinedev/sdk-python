from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.retention_windows import RetentionWindows


T = TypeVar("T", bound="PolicyContentType0")


@_attrs_define
class PolicyContentType0:
    """
    Attributes:
        content (RetentionWindows): How many days the organization keeps each class of content.
        kind (Literal['RETENTION']):
    """

    content: RetentionWindows
    kind: Literal["RETENTION"]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        content = self.content.to_dict()

        kind = self.kind

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "content": content,
                "kind": kind,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.retention_windows import RetentionWindows  # noqa: PLC0415

        d = dict(src_dict)
        content = RetentionWindows.from_dict(d.pop("content"))

        kind = cast(Literal["RETENTION"], d.pop("kind"))
        if kind != "RETENTION":
            raise ValueError(f"kind must match const 'RETENTION', got '{kind}'")

        policy_content_type_0 = cls(
            content=content,
            kind=kind,
        )

        policy_content_type_0.additional_properties = d
        return policy_content_type_0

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
