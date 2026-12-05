from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.enterprise_configuration_plan_diff_item import EnterpriseConfigurationPlanDiffItem
    from ..models.enterprise_configuration_plan_validation_item import (
        EnterpriseConfigurationPlanValidationItem,
    )


T = TypeVar("T", bound="EnterpriseConfigurationPlan")


@_attrs_define
class EnterpriseConfigurationPlan:
    """
    Attributes:
        approval_categories (list[str]): Approval categories that apply to the proposed changes.
        diff (list[EnterpriseConfigurationPlanDiffItem]): Changed settings and locks. Protected values are withheld.
        revision (str): Opaque revision of the current configuration snapshot.
        validation (list[EnterpriseConfigurationPlanValidationItem]): Per-key refusals when a proposed change fails
            validation.
    """

    approval_categories: list[str]
    diff: list[EnterpriseConfigurationPlanDiffItem]
    revision: str
    validation: list[EnterpriseConfigurationPlanValidationItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        approval_categories = self.approval_categories

        diff = []
        for diff_item_data in self.diff:
            diff_item = diff_item_data.to_dict()
            diff.append(diff_item)

        revision = self.revision

        validation = []
        for validation_item_data in self.validation:
            validation_item = validation_item_data.to_dict()
            validation.append(validation_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "approval_categories": approval_categories,
                "diff": diff,
                "revision": revision,
                "validation": validation,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.enterprise_configuration_plan_diff_item import (
            EnterpriseConfigurationPlanDiffItem,  # noqa: PLC0415
        )
        from ..models.enterprise_configuration_plan_validation_item import (
            EnterpriseConfigurationPlanValidationItem,  # noqa: PLC0415
        )

        d = dict(src_dict)
        approval_categories = cast(list[str], d.pop("approval_categories"))

        diff = []
        _diff = d.pop("diff")
        for diff_item_data in _diff:
            diff_item = EnterpriseConfigurationPlanDiffItem.from_dict(diff_item_data)

            diff.append(diff_item)

        revision = d.pop("revision")

        validation = []
        _validation = d.pop("validation")
        for validation_item_data in _validation:
            validation_item = EnterpriseConfigurationPlanValidationItem.from_dict(
                validation_item_data
            )

            validation.append(validation_item)

        enterprise_configuration_plan = cls(
            approval_categories=approval_categories,
            diff=diff,
            revision=revision,
            validation=validation,
        )

        enterprise_configuration_plan.additional_properties = d
        return enterprise_configuration_plan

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
