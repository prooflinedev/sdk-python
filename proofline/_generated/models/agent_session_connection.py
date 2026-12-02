from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.agent_vendor import AgentVendor
from ..types import UNSET, Unset

T = TypeVar("T", bound="AgentSessionConnection")


@_attrs_define
class AgentSessionConnection:
    """A vendor connection a session on the previewed target may use.

    Attributes:
        id (UUID): The connection's ID, which a start names as `connection_id`.
        vendor (AgentVendor):
        billing_account (None | str | Unset): The non-secret billing account name shown to organization members.
        credential_generation (None | Unset | UUID): Echo this generation at start to confirm the account shown.
    """

    id: UUID
    vendor: AgentVendor
    billing_account: None | str | Unset = UNSET
    credential_generation: None | Unset | UUID = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        vendor = self.vendor.value

        billing_account: None | str | Unset
        if isinstance(self.billing_account, Unset):
            billing_account = UNSET
        else:
            billing_account = self.billing_account

        credential_generation: None | str | Unset
        if isinstance(self.credential_generation, Unset):
            credential_generation = UNSET
        elif isinstance(self.credential_generation, UUID):
            credential_generation = str(self.credential_generation)
        else:
            credential_generation = self.credential_generation

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "vendor": vendor,
            }
        )
        if billing_account is not UNSET:
            field_dict["billing_account"] = billing_account
        if credential_generation is not UNSET:
            field_dict["credential_generation"] = credential_generation

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        vendor = AgentVendor(d.pop("vendor"))

        def _parse_billing_account(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        billing_account = _parse_billing_account(d.pop("billing_account", UNSET))

        def _parse_credential_generation(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                credential_generation_type_0 = UUID(data)

                return credential_generation_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        credential_generation = _parse_credential_generation(d.pop("credential_generation", UNSET))

        agent_session_connection = cls(
            id=id,
            vendor=vendor,
            billing_account=billing_account,
            credential_generation=credential_generation,
        )

        agent_session_connection.additional_properties = d
        return agent_session_connection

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
