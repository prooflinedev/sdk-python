from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.review_run_check import ReviewRunCheck


T = TypeVar("T", bound="ReviewRunChecks")


@_attrs_define
class ReviewRunChecks:
    """An assessment's deterministic checks as the customer review API serves
    them: the receipt status and each check's closed result. World's
    explanation and evaluation details stay out.

       Attributes:
           families (list[ReviewRunCheck]):
           status (str):
    """

    families: list[ReviewRunCheck]
    status: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        families = []
        for families_item_data in self.families:
            families_item = families_item_data.to_dict()
            families.append(families_item)

        status = self.status

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "families": families,
                "status": status,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.review_run_check import ReviewRunCheck  # noqa: PLC0415

        d = dict(src_dict)
        families = []
        _families = d.pop("families")
        for families_item_data in _families:
            families_item = ReviewRunCheck.from_dict(families_item_data)

            families.append(families_item)

        status = d.pop("status")

        review_run_checks = cls(
            families=families,
            status=status,
        )

        review_run_checks.additional_properties = d
        return review_run_checks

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
