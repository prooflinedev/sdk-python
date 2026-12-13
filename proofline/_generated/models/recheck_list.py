from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.recheck_result import RecheckResult


T = TypeVar("T", bound="RecheckList")


@_attrs_define
class RecheckList:
    """The re-checks of one subject, newest first, at most [`LISTED`].

    Attributes:
        rechecks (list[RecheckResult]):
    """

    rechecks: list[RecheckResult]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        rechecks = []
        for rechecks_item_data in self.rechecks:
            rechecks_item = rechecks_item_data.to_dict()
            rechecks.append(rechecks_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "rechecks": rechecks,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.recheck_result import RecheckResult  # noqa: PLC0415

        d = dict(src_dict)
        rechecks = []
        _rechecks = d.pop("rechecks")
        for rechecks_item_data in _rechecks:
            rechecks_item = RecheckResult.from_dict(rechecks_item_data)

            rechecks.append(rechecks_item)

        recheck_list = cls(
            rechecks=rechecks,
        )

        recheck_list.additional_properties = d
        return recheck_list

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
