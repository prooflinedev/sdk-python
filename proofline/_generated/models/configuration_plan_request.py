from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.configuration_plan_method import ConfigurationPlanMethod
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.configuration_plan_request_input import ConfigurationPlanRequestInput
    from ..models.filter_bot_app_reference import FilterBotAppReference


T = TypeVar("T", bound="ConfigurationPlanRequest")


@_attrs_define
class ConfigurationPlanRequest:
    """
    Attributes:
        input_ (ConfigurationPlanRequestInput): A replacement override map for PUT, or a patch with `set` and `unset`
            for PATCH.
        method (ConfigurationPlanMethod):
        filter_bot_apps (list[FilterBotAppReference] | Unset): Public slugs used to verify newly allowed GitHub App IDs
            in a PATCH.
    """

    input_: ConfigurationPlanRequestInput
    method: ConfigurationPlanMethod
    filter_bot_apps: list[FilterBotAppReference] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        input_ = self.input_.to_dict()

        method = self.method.value

        filter_bot_apps: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.filter_bot_apps, Unset):
            filter_bot_apps = []
            for filter_bot_apps_item_data in self.filter_bot_apps:
                filter_bot_apps_item = filter_bot_apps_item_data.to_dict()
                filter_bot_apps.append(filter_bot_apps_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "input": input_,
                "method": method,
            }
        )
        if filter_bot_apps is not UNSET:
            field_dict["filter_bot_apps"] = filter_bot_apps

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.configuration_plan_request_input import ConfigurationPlanRequestInput  # noqa: PLC0415
        from ..models.filter_bot_app_reference import FilterBotAppReference  # noqa: PLC0415

        d = dict(src_dict)
        input_ = ConfigurationPlanRequestInput.from_dict(d.pop("input"))

        method = ConfigurationPlanMethod(d.pop("method"))

        _filter_bot_apps = d.pop("filter_bot_apps", UNSET)
        filter_bot_apps: list[FilterBotAppReference] | Unset = UNSET
        if _filter_bot_apps is not UNSET:
            filter_bot_apps = []
            for filter_bot_apps_item_data in _filter_bot_apps:
                filter_bot_apps_item = FilterBotAppReference.from_dict(filter_bot_apps_item_data)

                filter_bot_apps.append(filter_bot_apps_item)

        configuration_plan_request = cls(
            input_=input_,
            method=method,
            filter_bot_apps=filter_bot_apps,
        )

        return configuration_plan_request
