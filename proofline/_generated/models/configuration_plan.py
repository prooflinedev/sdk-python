from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.configuration_error import ConfigurationError
    from ..models.configuration_plan_diff_item import ConfigurationPlanDiffItem
    from ..models.configuration_plan_validation_item import ConfigurationPlanValidationItem


T = TypeVar("T", bound="ConfigurationPlan")


@_attrs_define
class ConfigurationPlan:
    """
    Attributes:
        approval_categories (list[str]):
        diff (list[ConfigurationPlanDiffItem]): Changes in key order. Protected values are masked.
        revision (str): The opaque revision of the configuration before this change.
        validation (list[ConfigurationPlanValidationItem]): Per-key validation and ownership refusals.
        warnings (list[ConfigurationError] | Unset): Nonblocking diagnostics from the repository file at the plan's
            revision.
    """

    approval_categories: list[str]
    diff: list[ConfigurationPlanDiffItem]
    revision: str
    validation: list[ConfigurationPlanValidationItem]
    warnings: list[ConfigurationError] | Unset = UNSET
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

        warnings: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.warnings, Unset):
            warnings = []
            for warnings_item_data in self.warnings:
                warnings_item = warnings_item_data.to_dict()
                warnings.append(warnings_item)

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
        if warnings is not UNSET:
            field_dict["warnings"] = warnings

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.configuration_error import ConfigurationError  # noqa: PLC0415
        from ..models.configuration_plan_diff_item import ConfigurationPlanDiffItem  # noqa: PLC0415
        from ..models.configuration_plan_validation_item import ConfigurationPlanValidationItem  # noqa: PLC0415

        d = dict(src_dict)
        approval_categories = cast(list[str], d.pop("approval_categories"))

        diff = []
        _diff = d.pop("diff")
        for diff_item_data in _diff:
            diff_item = ConfigurationPlanDiffItem.from_dict(diff_item_data)

            diff.append(diff_item)

        revision = d.pop("revision")

        validation = []
        _validation = d.pop("validation")
        for validation_item_data in _validation:
            validation_item = ConfigurationPlanValidationItem.from_dict(validation_item_data)

            validation.append(validation_item)

        _warnings = d.pop("warnings", UNSET)
        warnings: list[ConfigurationError] | Unset = UNSET
        if _warnings is not UNSET:
            warnings = []
            for warnings_item_data in _warnings:
                warnings_item = ConfigurationError.from_dict(warnings_item_data)

                warnings.append(warnings_item)

        configuration_plan = cls(
            approval_categories=approval_categories,
            diff=diff,
            revision=revision,
            validation=validation,
            warnings=warnings,
        )

        configuration_plan.additional_properties = d
        return configuration_plan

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
