from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.setup_cloud import SetupCloud
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.setup_step import SetupStep


T = TypeVar("T", bound="SetupEnvironment")


@_attrs_define
class SetupEnvironment:
    """
    Attributes:
        key (str):
        steps (list[SetupStep]):
        account (None | str | Unset):
        provider (None | SetupCloud | Unset): The account shown is the one furthest from done.
        region (None | str | Unset):
    """

    key: str
    steps: list[SetupStep]
    account: None | str | Unset = UNSET
    provider: None | SetupCloud | Unset = UNSET
    region: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        steps = []
        for steps_item_data in self.steps:
            steps_item = steps_item_data.to_dict()
            steps.append(steps_item)

        account: None | str | Unset
        if isinstance(self.account, Unset):
            account = UNSET
        else:
            account = self.account

        provider: None | str | Unset
        if isinstance(self.provider, Unset):
            provider = UNSET
        elif isinstance(self.provider, SetupCloud):
            provider = self.provider.value
        else:
            provider = self.provider

        region: None | str | Unset
        if isinstance(self.region, Unset):
            region = UNSET
        else:
            region = self.region

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "key": key,
                "steps": steps,
            }
        )
        if account is not UNSET:
            field_dict["account"] = account
        if provider is not UNSET:
            field_dict["provider"] = provider
        if region is not UNSET:
            field_dict["region"] = region

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.setup_step import SetupStep  # noqa: PLC0415

        d = dict(src_dict)
        key = d.pop("key")

        steps = []
        _steps = d.pop("steps")
        for steps_item_data in _steps:
            steps_item = SetupStep.from_dict(steps_item_data)

            steps.append(steps_item)

        def _parse_account(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        account = _parse_account(d.pop("account", UNSET))

        def _parse_provider(data: object) -> None | SetupCloud | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                provider_type_0 = SetupCloud(data)

                return provider_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SetupCloud | Unset, data)

        provider = _parse_provider(d.pop("provider", UNSET))

        def _parse_region(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        region = _parse_region(d.pop("region", UNSET))

        setup_environment = cls(
            key=key,
            steps=steps,
            account=account,
            provider=provider,
            region=region,
        )

        setup_environment.additional_properties = d
        return setup_environment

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
