from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.llm_provider import LlmProvider
from ..types import UNSET, Unset

T = TypeVar("T", bound="ModelAvailability")


@_attrs_define
class ModelAvailability:
    """The choices a repository model override has on this deployment.

    Attributes:
        selectable_providers (list[LlmProvider]): The providers an override may name now: the deployment-managed one
            when
             this deployment has one, and each provider the organization holds an
             active key for. Custom also needs the organization's selected endpoint.
        managed_model (None | str | Unset): The display name of the model behind a `DEPLOYMENT` selection.
    """

    selectable_providers: list[LlmProvider]
    managed_model: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        selectable_providers = []
        for selectable_providers_item_data in self.selectable_providers:
            selectable_providers_item = selectable_providers_item_data.value
            selectable_providers.append(selectable_providers_item)

        managed_model: None | str | Unset
        if isinstance(self.managed_model, Unset):
            managed_model = UNSET
        else:
            managed_model = self.managed_model

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "selectable_providers": selectable_providers,
            }
        )
        if managed_model is not UNSET:
            field_dict["managed_model"] = managed_model

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        selectable_providers = []
        _selectable_providers = d.pop("selectable_providers")
        for selectable_providers_item_data in _selectable_providers:
            selectable_providers_item = LlmProvider(selectable_providers_item_data)

            selectable_providers.append(selectable_providers_item)

        def _parse_managed_model(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        managed_model = _parse_managed_model(d.pop("managed_model", UNSET))

        model_availability = cls(
            selectable_providers=selectable_providers,
            managed_model=managed_model,
        )

        model_availability.additional_properties = d
        return model_availability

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
