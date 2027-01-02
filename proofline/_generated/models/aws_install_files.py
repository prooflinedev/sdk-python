from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="AwsInstallFiles")


@_attrs_define
class AwsInstallFiles:
    """
    Attributes:
        cloudformation (str):
        deploy_command (str): Deploy the saved role file only. Forwarding has its own stack.
        terraform (str):
    """

    cloudformation: str
    deploy_command: str
    terraform: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cloudformation = self.cloudformation

        deploy_command = self.deploy_command

        terraform = self.terraform

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "cloudformation": cloudformation,
                "deploy_command": deploy_command,
                "terraform": terraform,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        cloudformation = d.pop("cloudformation")

        deploy_command = d.pop("deploy_command")

        terraform = d.pop("terraform")

        aws_install_files = cls(
            cloudformation=cloudformation,
            deploy_command=deploy_command,
            terraform=terraform,
        )

        aws_install_files.additional_properties = d
        return aws_install_files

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
