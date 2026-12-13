from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.agent_vendor import AgentVendor
from ..types import UNSET, Unset

T = TypeVar("T", bound="AgentVendorConnection")


@_attrs_define
class AgentVendorConnection:
    """
    Attributes:
        created_at (datetime.datetime): When the connection was made.
        github_repository_ids (list[int]): Stable GitHub IDs of the repositories sessions may target.
        id (UUID): The connection's ID.
        status (str): `ACTIVE`, or `DISABLED` after a disconnect.
        vendor (AgentVendor):
        billing_account (None | str | Unset): The confirmation label. Only customer administrators see it in the
            connection directory.
        devin_organization_id (None | str | Unset): Devin's organization ID. Absent for other vendors.
    """

    created_at: datetime.datetime
    github_repository_ids: list[int]
    id: UUID
    status: str
    vendor: AgentVendor
    billing_account: None | str | Unset = UNSET
    devin_organization_id: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        created_at = self.created_at.isoformat()

        github_repository_ids = self.github_repository_ids

        id = str(self.id)

        status = self.status

        vendor = self.vendor.value

        billing_account: None | str | Unset
        if isinstance(self.billing_account, Unset):
            billing_account = UNSET
        else:
            billing_account = self.billing_account

        devin_organization_id: None | str | Unset
        if isinstance(self.devin_organization_id, Unset):
            devin_organization_id = UNSET
        else:
            devin_organization_id = self.devin_organization_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "created_at": created_at,
                "github_repository_ids": github_repository_ids,
                "id": id,
                "status": status,
                "vendor": vendor,
            }
        )
        if billing_account is not UNSET:
            field_dict["billing_account"] = billing_account
        if devin_organization_id is not UNSET:
            field_dict["devin_organization_id"] = devin_organization_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        github_repository_ids = cast(list[int], d.pop("github_repository_ids"))

        id = UUID(d.pop("id"))

        status = d.pop("status")

        vendor = AgentVendor(d.pop("vendor"))

        def _parse_billing_account(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        billing_account = _parse_billing_account(d.pop("billing_account", UNSET))

        def _parse_devin_organization_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        devin_organization_id = _parse_devin_organization_id(d.pop("devin_organization_id", UNSET))

        agent_vendor_connection = cls(
            created_at=created_at,
            github_repository_ids=github_repository_ids,
            id=id,
            status=status,
            vendor=vendor,
            billing_account=billing_account,
            devin_organization_id=devin_organization_id,
        )

        agent_vendor_connection.additional_properties = d
        return agent_vendor_connection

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
