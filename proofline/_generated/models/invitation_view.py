from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="InvitationView")


@_attrs_define
class InvitationView:
    """An invitation the enterprise sent, before anyone accepted it. It names
    the organization only by the id the enterprise itself supplied: nothing
    of the tenant is disclosed until its owner accepts.

       Attributes:
           invited_at (datetime.datetime):
           link_id (UUID):
           organization_id (UUID):
           status (Literal['ACTIVE'] | Literal['INVITED']): Where a link stands. An unlinked row is history and is never
               shown.
    """

    invited_at: datetime.datetime
    link_id: UUID
    organization_id: UUID
    status: Literal["ACTIVE"] | Literal["INVITED"]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        invited_at = self.invited_at.isoformat()

        link_id = str(self.link_id)

        organization_id = str(self.organization_id)

        status: Literal["ACTIVE"] | Literal["INVITED"]
        status = self.status

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "invited_at": invited_at,
                "link_id": link_id,
                "organization_id": organization_id,
                "status": status,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        invited_at = datetime.datetime.fromisoformat(d.pop("invited_at"))

        link_id = UUID(d.pop("link_id"))

        organization_id = UUID(d.pop("organization_id"))

        def _parse_status(data: object) -> Literal["ACTIVE"] | Literal["INVITED"]:
            try:
                if not (type(data) is str and data == "INVITED"):
                    raise TypeError()
                componentsschemas_link_status_type_0 = cast(Literal["INVITED"], data)
                if componentsschemas_link_status_type_0 != "INVITED":
                    raise ValueError(
                        f"/components/schemas/LinkStatus_type_0 must match const 'INVITED', got '{componentsschemas_link_status_type_0}'"
                    )
                return componentsschemas_link_status_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "ACTIVE"):
                raise TypeError()
            componentsschemas_link_status_type_1 = cast(Literal["ACTIVE"], data)
            if componentsschemas_link_status_type_1 != "ACTIVE":
                raise ValueError(
                    f"/components/schemas/LinkStatus_type_1 must match const 'ACTIVE', got '{componentsschemas_link_status_type_1}'"
                )
            return componentsschemas_link_status_type_1

        status = _parse_status(d.pop("status"))

        invitation_view = cls(
            invited_at=invited_at,
            link_id=link_id,
            organization_id=organization_id,
            status=status,
        )

        invitation_view.additional_properties = d
        return invitation_view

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
