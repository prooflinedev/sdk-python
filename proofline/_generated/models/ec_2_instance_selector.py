from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="Ec2InstanceSelector")


@_attrs_define
class Ec2InstanceSelector:
    """One EC2 instance in an `AWS_EC2` explicit allowlist: the instance id and
    the operator-assigned role name it is read under. Unlike ECR's or RDS's
    bare identifier lists, every instance carries this second field: AWS has
    no notion of an instance's role, so the operator names it once here.

       Attributes:
           instance_id (str):
           selector (str):
    """

    instance_id: str
    selector: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        instance_id = self.instance_id

        selector = self.selector

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "instance_id": instance_id,
                "selector": selector,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        instance_id = d.pop("instance_id")

        selector = d.pop("selector")

        ec_2_instance_selector = cls(
            instance_id=instance_id,
            selector=selector,
        )

        ec_2_instance_selector.additional_properties = d
        return ec_2_instance_selector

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
