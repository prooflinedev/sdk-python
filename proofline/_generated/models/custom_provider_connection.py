from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CustomProviderConnection")


@_attrs_define
class CustomProviderConnection:
    """
    Attributes:
        api_base (str):
        display_name (str):
        model (str):
        credential_version (int | None | Unset):
        tested_at (datetime.datetime | None | Unset):
    """

    api_base: str
    display_name: str
    model: str
    credential_version: int | None | Unset = UNSET
    tested_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        api_base = self.api_base

        display_name = self.display_name

        model = self.model

        credential_version: int | None | Unset
        if isinstance(self.credential_version, Unset):
            credential_version = UNSET
        else:
            credential_version = self.credential_version

        tested_at: None | str | Unset
        if isinstance(self.tested_at, Unset):
            tested_at = UNSET
        elif isinstance(self.tested_at, datetime.datetime):
            tested_at = self.tested_at.isoformat()
        else:
            tested_at = self.tested_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "api_base": api_base,
                "display_name": display_name,
                "model": model,
            }
        )
        if credential_version is not UNSET:
            field_dict["credential_version"] = credential_version
        if tested_at is not UNSET:
            field_dict["tested_at"] = tested_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        api_base = d.pop("api_base")

        display_name = d.pop("display_name")

        model = d.pop("model")

        def _parse_credential_version(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        credential_version = _parse_credential_version(d.pop("credential_version", UNSET))

        def _parse_tested_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                tested_at_type_0 = datetime.datetime.fromisoformat(data)

                return tested_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        tested_at = _parse_tested_at(d.pop("tested_at", UNSET))

        custom_provider_connection = cls(
            api_base=api_base,
            display_name=display_name,
            model=model,
            credential_version=credential_version,
            tested_at=tested_at,
        )

        custom_provider_connection.additional_properties = d
        return custom_provider_connection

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
