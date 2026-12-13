from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.fix_rule_scope import FixRuleScope


T = TypeVar("T", bound="AutomaticFixRule")


@_attrs_define
class AutomaticFixRule:
    """A current rule's display and policy fields.

    Attributes:
        enabled (bool): True for every live rule. Revoked rules are not listed.
        granted_at (datetime.datetime):
        id (UUID):
        scope (FixRuleScope):
    """

    enabled: bool
    granted_at: datetime.datetime
    id: UUID
    scope: FixRuleScope
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        enabled = self.enabled

        granted_at = self.granted_at.isoformat()

        id = str(self.id)

        scope = self.scope.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "enabled": enabled,
                "granted_at": granted_at,
                "id": id,
                "scope": scope,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.fix_rule_scope import FixRuleScope  # noqa: PLC0415

        d = dict(src_dict)
        enabled = d.pop("enabled")

        granted_at = datetime.datetime.fromisoformat(d.pop("granted_at"))

        id = UUID(d.pop("id"))

        scope = FixRuleScope.from_dict(d.pop("scope"))

        automatic_fix_rule = cls(
            enabled=enabled,
            granted_at=granted_at,
            id=id,
            scope=scope,
        )

        automatic_fix_rule.additional_properties = d
        return automatic_fix_rule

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
