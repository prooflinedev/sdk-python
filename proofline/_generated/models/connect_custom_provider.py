from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="ConnectCustomProvider")


@_attrs_define
class ConnectCustomProvider:
    """
    Attributes:
        api_base (str):
        api_key (str): The write-only API key for the custom provider. Proofline stores it
             encrypted and never returns it in any response or log.
        model (str):
        configuration_revision (None | str | Unset): The API v2 configuration `revision` the form was prepared from.
            When
             present, a save after any later configuration change is refused. It is
             required when an API v2 revision manages the connected endpoint.
        display_name (None | str | Unset):
    """

    api_base: str
    api_key: str
    model: str
    configuration_revision: None | str | Unset = UNSET
    display_name: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        api_base = self.api_base

        api_key = self.api_key

        model = self.model

        configuration_revision: None | str | Unset
        if isinstance(self.configuration_revision, Unset):
            configuration_revision = UNSET
        else:
            configuration_revision = self.configuration_revision

        display_name: None | str | Unset
        if isinstance(self.display_name, Unset):
            display_name = UNSET
        else:
            display_name = self.display_name

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "api_base": api_base,
                "api_key": api_key,
                "model": model,
            }
        )
        if configuration_revision is not UNSET:
            field_dict["configuration_revision"] = configuration_revision
        if display_name is not UNSET:
            field_dict["display_name"] = display_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        api_base = d.pop("api_base")

        api_key = d.pop("api_key")

        model = d.pop("model")

        def _parse_configuration_revision(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        configuration_revision = _parse_configuration_revision(
            d.pop("configuration_revision", UNSET)
        )

        def _parse_display_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        display_name = _parse_display_name(d.pop("display_name", UNSET))

        connect_custom_provider = cls(
            api_base=api_base,
            api_key=api_key,
            model=model,
            configuration_revision=configuration_revision,
            display_name=display_name,
        )

        return connect_custom_provider
