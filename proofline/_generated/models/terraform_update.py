from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="TerraformUpdate")


@_attrs_define
class TerraformUpdate:
    """One account's resources in the Terraform file a set rendered.

    Attributes:
        policy_address (str): The address the set's file gave this account's read policy.
        policy_assignment (str): The HCL assignment to replace inside the existing inline-policy resource.
        role_address (str): The address the set's file gave this account's role.
        terraform (str): The same policy assignment with placement instructions for older consoles.
    """

    policy_address: str
    policy_assignment: str
    role_address: str
    terraform: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        policy_address = self.policy_address

        policy_assignment = self.policy_assignment

        role_address = self.role_address

        terraform = self.terraform

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "policy_address": policy_address,
                "policy_assignment": policy_assignment,
                "role_address": role_address,
                "terraform": terraform,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        policy_address = d.pop("policy_address")

        policy_assignment = d.pop("policy_assignment")

        role_address = d.pop("role_address")

        terraform = d.pop("terraform")

        terraform_update = cls(
            policy_address=policy_address,
            policy_assignment=policy_assignment,
            role_address=role_address,
            terraform=terraform,
        )

        terraform_update.additional_properties = d
        return terraform_update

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
