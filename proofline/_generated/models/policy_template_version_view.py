from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.policy_content_type_0 import PolicyContentType0
    from ..models.policy_content_type_1 import PolicyContentType1


T = TypeVar("T", bound="PolicyTemplateVersionView")


@_attrs_define
class PolicyTemplateVersionView:
    """
    Attributes:
        created_at (datetime.datetime):
        display_name (str):
        policy (PolicyContentType0 | PolicyContentType1): One version's policy, typed by its kind.
        version (int):
    """

    created_at: datetime.datetime
    display_name: str
    policy: PolicyContentType0 | PolicyContentType1
    version: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.policy_content_type_0 import PolicyContentType0  # noqa: PLC0415

        created_at = self.created_at.isoformat()

        display_name = self.display_name

        policy: dict[str, Any]
        if isinstance(self.policy, PolicyContentType0):
            policy = self.policy.to_dict()
        else:
            policy = self.policy.to_dict()

        version = self.version

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "created_at": created_at,
                "display_name": display_name,
                "policy": policy,
                "version": version,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.policy_content_type_0 import PolicyContentType0  # noqa: PLC0415
        from ..models.policy_content_type_1 import PolicyContentType1  # noqa: PLC0415

        d = dict(src_dict)
        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        display_name = d.pop("display_name")

        def _parse_policy(data: object) -> PolicyContentType0 | PolicyContentType1:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_policy_content_type_0 = PolicyContentType0.from_dict(data)

                return componentsschemas_policy_content_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            componentsschemas_policy_content_type_1 = PolicyContentType1.from_dict(data)

            return componentsschemas_policy_content_type_1

        policy = _parse_policy(d.pop("policy"))

        version = d.pop("version")

        policy_template_version_view = cls(
            created_at=created_at,
            display_name=display_name,
            policy=policy,
            version=version,
        )

        policy_template_version_view.additional_properties = d
        return policy_template_version_view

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
