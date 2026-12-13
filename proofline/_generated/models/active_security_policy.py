from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.active_security_policy_revision import ActiveSecurityPolicyRevision


T = TypeVar("T", bound="ActiveSecurityPolicy")


@_attrs_define
class ActiveSecurityPolicy:
    """
    Attributes:
        active (ActiveSecurityPolicyRevision | None | Unset): The revision new reviews capture and the next revision
            replaces. Null
             while the organization has stated no revision.
    """

    active: ActiveSecurityPolicyRevision | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.active_security_policy_revision import ActiveSecurityPolicyRevision  # noqa: PLC0415

        active: dict[str, Any] | None | Unset
        if isinstance(self.active, Unset):
            active = UNSET
        elif isinstance(self.active, ActiveSecurityPolicyRevision):
            active = self.active.to_dict()
        else:
            active = self.active

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if active is not UNSET:
            field_dict["active"] = active

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.active_security_policy_revision import ActiveSecurityPolicyRevision  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_active(data: object) -> ActiveSecurityPolicyRevision | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                active_type_0 = ActiveSecurityPolicyRevision.from_dict(data)

                return active_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ActiveSecurityPolicyRevision | None | Unset, data)

        active = _parse_active(d.pop("active", UNSET))

        active_security_policy = cls(
            active=active,
        )

        active_security_policy.additional_properties = d
        return active_security_policy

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
