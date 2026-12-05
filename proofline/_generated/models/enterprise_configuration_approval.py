from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="EnterpriseConfigurationApproval")


@_attrs_define
class EnterpriseConfigurationApproval:
    """
    Attributes:
        approval_categories (list[str]): Why the change needs approval, as registry category names.
        changes (Any): The change by setting key, with protected values masked. Each entry
             holds `before`, `after` or both; a missing side means the key was
             absent on that side.
        expires_at (datetime.datetime):
        id (UUID):
        status (Literal['applied'] | Literal['expired'] | Literal['pending'] | Literal['rejected']):
        decided_at (datetime.datetime | None | Unset): When the proposal was applied or rejected. Absent without a
            decision.
    """

    approval_categories: list[str]
    changes: Any
    expires_at: datetime.datetime
    id: UUID
    status: Literal["applied"] | Literal["expired"] | Literal["pending"] | Literal["rejected"]
    decided_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        approval_categories = self.approval_categories

        changes = self.changes

        expires_at = self.expires_at.isoformat()

        id = str(self.id)

        status: Literal["applied"] | Literal["expired"] | Literal["pending"] | Literal["rejected"]
        status = self.status

        decided_at: None | str | Unset
        if isinstance(self.decided_at, Unset):
            decided_at = UNSET
        elif isinstance(self.decided_at, datetime.datetime):
            decided_at = self.decided_at.isoformat()
        else:
            decided_at = self.decided_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "approval_categories": approval_categories,
                "changes": changes,
                "expires_at": expires_at,
                "id": id,
                "status": status,
            }
        )
        if decided_at is not UNSET:
            field_dict["decided_at"] = decided_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        approval_categories = cast(list[str], d.pop("approval_categories"))

        changes = d.pop("changes")

        expires_at = datetime.datetime.fromisoformat(d.pop("expires_at"))

        id = UUID(d.pop("id"))

        def _parse_status(
            data: object,
        ) -> Literal["applied"] | Literal["expired"] | Literal["pending"] | Literal["rejected"]:
            try:
                if not (type(data) is str and data == "pending"):
                    raise TypeError()
                componentsschemas_enterprise_approval_state_type_0 = cast(Literal["pending"], data)
                if componentsschemas_enterprise_approval_state_type_0 != "pending":
                    raise ValueError(
                        f"/components/schemas/EnterpriseApprovalState_type_0 must match const 'pending', got '{componentsschemas_enterprise_approval_state_type_0}'"
                    )
                return componentsschemas_enterprise_approval_state_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "expired"):
                    raise TypeError()
                componentsschemas_enterprise_approval_state_type_1 = cast(Literal["expired"], data)
                if componentsschemas_enterprise_approval_state_type_1 != "expired":
                    raise ValueError(
                        f"/components/schemas/EnterpriseApprovalState_type_1 must match const 'expired', got '{componentsschemas_enterprise_approval_state_type_1}'"
                    )
                return componentsschemas_enterprise_approval_state_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "applied"):
                    raise TypeError()
                componentsschemas_enterprise_approval_state_type_2 = cast(Literal["applied"], data)
                if componentsschemas_enterprise_approval_state_type_2 != "applied":
                    raise ValueError(
                        f"/components/schemas/EnterpriseApprovalState_type_2 must match const 'applied', got '{componentsschemas_enterprise_approval_state_type_2}'"
                    )
                return componentsschemas_enterprise_approval_state_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "rejected"):
                raise TypeError()
            componentsschemas_enterprise_approval_state_type_3 = cast(Literal["rejected"], data)
            if componentsschemas_enterprise_approval_state_type_3 != "rejected":
                raise ValueError(
                    f"/components/schemas/EnterpriseApprovalState_type_3 must match const 'rejected', got '{componentsschemas_enterprise_approval_state_type_3}'"
                )
            return componentsschemas_enterprise_approval_state_type_3

        status = _parse_status(d.pop("status"))

        def _parse_decided_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                decided_at_type_0 = datetime.datetime.fromisoformat(data)

                return decided_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        decided_at = _parse_decided_at(d.pop("decided_at", UNSET))

        enterprise_configuration_approval = cls(
            approval_categories=approval_categories,
            changes=changes,
            expires_at=expires_at,
            id=id,
            status=status,
            decided_at=decided_at,
        )

        enterprise_configuration_approval.additional_properties = d
        return enterprise_configuration_approval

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
