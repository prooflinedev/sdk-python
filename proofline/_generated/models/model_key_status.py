from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ModelKeyStatus")


@_attrs_define
class ModelKeyStatus:
    """
    Attributes:
        configured (bool):
        source (Literal['deployment'] | Literal['organization_credentials']):
        provider_rejected_at (datetime.datetime | None | Unset): When the newest code assessment that used the active
            organization key
             ended because the provider refused it (`PROVIDER_UNUSABLE`), and no
             later assessment with that key completed. A replaced key has a new
             identity, so its status starts without one.
    """

    configured: bool
    source: Literal["deployment"] | Literal["organization_credentials"]
    provider_rejected_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        configured = self.configured

        source: Literal["deployment"] | Literal["organization_credentials"]
        source = self.source

        provider_rejected_at: None | str | Unset
        if isinstance(self.provider_rejected_at, Unset):
            provider_rejected_at = UNSET
        elif isinstance(self.provider_rejected_at, datetime.datetime):
            provider_rejected_at = self.provider_rejected_at.isoformat()
        else:
            provider_rejected_at = self.provider_rejected_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "configured": configured,
                "source": source,
            }
        )
        if provider_rejected_at is not UNSET:
            field_dict["provider_rejected_at"] = provider_rejected_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        configured = d.pop("configured")

        def _parse_source(
            data: object,
        ) -> Literal["deployment"] | Literal["organization_credentials"]:
            try:
                if not (type(data) is str and data == "deployment"):
                    raise TypeError()
                componentsschemas_model_key_status_source_type_0 = cast(Literal["deployment"], data)
                if componentsschemas_model_key_status_source_type_0 != "deployment":
                    raise ValueError(
                        f"/components/schemas/ModelKeyStatusSource_type_0 must match const 'deployment', got '{componentsschemas_model_key_status_source_type_0}'"
                    )
                return componentsschemas_model_key_status_source_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "organization_credentials"):
                raise TypeError()
            componentsschemas_model_key_status_source_type_1 = cast(
                Literal["organization_credentials"], data
            )
            if componentsschemas_model_key_status_source_type_1 != "organization_credentials":
                raise ValueError(
                    f"/components/schemas/ModelKeyStatusSource_type_1 must match const 'organization_credentials', got '{componentsschemas_model_key_status_source_type_1}'"
                )
            return componentsschemas_model_key_status_source_type_1

        source = _parse_source(d.pop("source"))

        def _parse_provider_rejected_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                provider_rejected_at_type_0 = datetime.datetime.fromisoformat(data)

                return provider_rejected_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        provider_rejected_at = _parse_provider_rejected_at(d.pop("provider_rejected_at", UNSET))

        model_key_status = cls(
            configured=configured,
            source=source,
            provider_rejected_at=provider_rejected_at,
        )

        model_key_status.additional_properties = d
        return model_key_status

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
