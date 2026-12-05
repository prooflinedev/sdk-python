from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.plan_method import PlanMethod

if TYPE_CHECKING:
    from ..models.enterprise_configuration_plan_request_input import (
        EnterpriseConfigurationPlanRequestInput,
    )


T = TypeVar("T", bound="EnterpriseConfigurationPlanRequest")


@_attrs_define
class EnterpriseConfigurationPlanRequest:
    """
    Attributes:
        input_ (EnterpriseConfigurationPlanRequestInput): PUT takes a settings map with an optional locks array. PATCH
            takes optional
             set, unset and locks members. A supplied locks array replaces the whole list.
        method (PlanMethod):
    """

    input_: EnterpriseConfigurationPlanRequestInput
    method: PlanMethod

    def to_dict(self) -> dict[str, Any]:
        input_ = self.input_.to_dict()

        method = self.method.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "input": input_,
                "method": method,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.enterprise_configuration_plan_request_input import (
            EnterpriseConfigurationPlanRequestInput,  # noqa: PLC0415
        )

        d = dict(src_dict)
        input_ = EnterpriseConfigurationPlanRequestInput.from_dict(d.pop("input"))

        method = PlanMethod(d.pop("method"))

        enterprise_configuration_plan_request = cls(
            input_=input_,
            method=method,
        )

        return enterprise_configuration_plan_request
