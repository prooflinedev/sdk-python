from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.policy_content_type_0 import PolicyContentType0
    from ..models.policy_content_type_1 import PolicyContentType1


T = TypeVar("T", bound="CreatePolicyTemplateVersion")


@_attrs_define
class CreatePolicyTemplateVersion:
    """
    Attributes:
        display_name (str):
        expected_version (int): The template's current `version`; a stale value is refused.
        policy (PolicyContentType0 | PolicyContentType1): One version's policy, typed by its kind.
    """

    display_name: str
    expected_version: int
    policy: PolicyContentType0 | PolicyContentType1

    def to_dict(self) -> dict[str, Any]:
        from ..models.policy_content_type_0 import PolicyContentType0  # noqa: PLC0415

        display_name = self.display_name

        expected_version = self.expected_version

        policy: dict[str, Any]
        if isinstance(self.policy, PolicyContentType0):
            policy = self.policy.to_dict()
        else:
            policy = self.policy.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "display_name": display_name,
                "expected_version": expected_version,
                "policy": policy,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.policy_content_type_0 import PolicyContentType0  # noqa: PLC0415
        from ..models.policy_content_type_1 import PolicyContentType1  # noqa: PLC0415

        d = dict(src_dict)
        display_name = d.pop("display_name")

        expected_version = d.pop("expected_version")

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

        create_policy_template_version = cls(
            display_name=display_name,
            expected_version=expected_version,
            policy=policy,
        )

        return create_policy_template_version
