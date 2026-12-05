from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.configuration_plan_method import ConfigurationPlanMethod

if TYPE_CHECKING:
    from ..models.configuration_plan_request_input import ConfigurationPlanRequestInput


T = TypeVar("T", bound="ConfigurationPlanRequest")


@_attrs_define
class ConfigurationPlanRequest:
    """
    Attributes:
        input_ (ConfigurationPlanRequestInput): A replacement override map for PUT, or a patch with `set` and `unset`
            for PATCH.
        method (ConfigurationPlanMethod):
    """

    input_: ConfigurationPlanRequestInput
    method: ConfigurationPlanMethod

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
        from ..models.configuration_plan_request_input import ConfigurationPlanRequestInput  # noqa: PLC0415

        d = dict(src_dict)
        input_ = ConfigurationPlanRequestInput.from_dict(d.pop("input"))

        method = ConfigurationPlanMethod(d.pop("method"))

        configuration_plan_request = cls(
            input_=input_,
            method=method,
        )

        return configuration_plan_request
