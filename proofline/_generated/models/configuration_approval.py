from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ConfigurationApproval")


@_attrs_define
class ConfigurationApproval:
    """
    Attributes:
        approval_categories (list[str]): Why the change needs approval, as registry category names.
        base_revision (str): The configuration revision the change was planned against.
        changes (Any): The change by setting key, with protected values masked. Each entry
             holds `before`, `after` or both; a missing side means the key was
             absent on that side.
        expires_at (datetime.datetime):
        id (UUID):
        status (Literal['expired'] | Literal['pending']):
        repository_id (None | Unset | UUID): The repository whose configuration the change targets. Absent for the
             organization's configuration.
    """

    approval_categories: list[str]
    base_revision: str
    changes: Any
    expires_at: datetime.datetime
    id: UUID
    status: Literal["expired"] | Literal["pending"]
    repository_id: None | Unset | UUID = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        approval_categories = self.approval_categories

        base_revision = self.base_revision

        changes = self.changes

        expires_at = self.expires_at.isoformat()

        id = str(self.id)

        status: Literal["expired"] | Literal["pending"]
        status = self.status

        repository_id: None | str | Unset
        if isinstance(self.repository_id, Unset):
            repository_id = UNSET
        elif isinstance(self.repository_id, UUID):
            repository_id = str(self.repository_id)
        else:
            repository_id = self.repository_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "approval_categories": approval_categories,
                "base_revision": base_revision,
                "changes": changes,
                "expires_at": expires_at,
                "id": id,
                "status": status,
            }
        )
        if repository_id is not UNSET:
            field_dict["repository_id"] = repository_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        approval_categories = cast(list[str], d.pop("approval_categories"))

        base_revision = d.pop("base_revision")

        changes = d.pop("changes")

        expires_at = datetime.datetime.fromisoformat(d.pop("expires_at"))

        id = UUID(d.pop("id"))

        def _parse_status(data: object) -> Literal["expired"] | Literal["pending"]:
            try:
                if not (type(data) is str and data == "pending"):
                    raise TypeError()
                componentsschemas_approval_state_type_0 = cast(Literal["pending"], data)
                if componentsschemas_approval_state_type_0 != "pending":
                    raise ValueError(
                        f"/components/schemas/ApprovalState_type_0 must match const 'pending', got '{componentsschemas_approval_state_type_0}'"
                    )
                return componentsschemas_approval_state_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "expired"):
                raise TypeError()
            componentsschemas_approval_state_type_1 = cast(Literal["expired"], data)
            if componentsschemas_approval_state_type_1 != "expired":
                raise ValueError(
                    f"/components/schemas/ApprovalState_type_1 must match const 'expired', got '{componentsschemas_approval_state_type_1}'"
                )
            return componentsschemas_approval_state_type_1

        status = _parse_status(d.pop("status"))

        def _parse_repository_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                repository_id_type_0 = UUID(data)

                return repository_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        repository_id = _parse_repository_id(d.pop("repository_id", UNSET))

        configuration_approval = cls(
            approval_categories=approval_categories,
            base_revision=base_revision,
            changes=changes,
            expires_at=expires_at,
            id=id,
            status=status,
            repository_id=repository_id,
        )

        configuration_approval.additional_properties = d
        return configuration_approval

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
