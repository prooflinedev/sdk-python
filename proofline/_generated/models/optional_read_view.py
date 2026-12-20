from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.optional_read_type_0 import OptionalReadType0

T = TypeVar("T", bound="OptionalReadView")


@_attrs_define
class OptionalReadView:
    """One optional read as the console, the chat and a coding agent show it.

    Attributes:
        actions (list[str]): The IAM actions leaving the read out removes: its read-role actions,
             as the reviewed template names them, then the account inventory
             grant's actions in the same service area.
        consequence (str): The features that stop and the inventory types that are not read,
             the latter derived from `actions`.
        inventory_types (list[str]): The inventory resource types, as Kian's collection health names them,
             that `actions` collect and so become gaps when this read is left out.
             A gap of these types is the person's choice, not access to repair.
        key (Literal['DYNAMODB_TABLES'] | Literal['ECS_TASK_DEFINITIONS'] | Literal['SSM_PARAMETERS'] |
            OptionalReadType0): One read a connection may omit: a whole statement of the read policy, or a
             single action within one.
        label (str):
    """

    actions: list[str]
    consequence: str
    inventory_types: list[str]
    key: (
        Literal["DYNAMODB_TABLES"]
        | Literal["ECS_TASK_DEFINITIONS"]
        | Literal["SSM_PARAMETERS"]
        | OptionalReadType0
    )
    label: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        actions = self.actions

        consequence = self.consequence

        inventory_types = self.inventory_types

        key: (
            Literal["DYNAMODB_TABLES"]
            | Literal["ECS_TASK_DEFINITIONS"]
            | Literal["SSM_PARAMETERS"]
            | str
        )
        if isinstance(self.key, OptionalReadType0):
            key = self.key.value
        else:
            key = self.key

        label = self.label

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "actions": actions,
                "consequence": consequence,
                "inventory_types": inventory_types,
                "key": key,
                "label": label,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        actions = cast(list[str], d.pop("actions"))

        consequence = d.pop("consequence")

        inventory_types = cast(list[str], d.pop("inventory_types"))

        def _parse_key(
            data: object,
        ) -> (
            Literal["DYNAMODB_TABLES"]
            | Literal["ECS_TASK_DEFINITIONS"]
            | Literal["SSM_PARAMETERS"]
            | OptionalReadType0
        ):
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_optional_read_type_0 = OptionalReadType0(data)

                return componentsschemas_optional_read_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "ECS_TASK_DEFINITIONS"):
                    raise TypeError()
                componentsschemas_optional_read_type_1 = cast(Literal["ECS_TASK_DEFINITIONS"], data)
                if componentsschemas_optional_read_type_1 != "ECS_TASK_DEFINITIONS":
                    raise ValueError(
                        f"/components/schemas/OptionalRead_type_1 must match const 'ECS_TASK_DEFINITIONS', got '{componentsschemas_optional_read_type_1}'"
                    )
                return componentsschemas_optional_read_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "DYNAMODB_TABLES"):
                    raise TypeError()
                componentsschemas_optional_read_type_2 = cast(Literal["DYNAMODB_TABLES"], data)
                if componentsschemas_optional_read_type_2 != "DYNAMODB_TABLES":
                    raise ValueError(
                        f"/components/schemas/OptionalRead_type_2 must match const 'DYNAMODB_TABLES', got '{componentsschemas_optional_read_type_2}'"
                    )
                return componentsschemas_optional_read_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "SSM_PARAMETERS"):
                raise TypeError()
            componentsschemas_optional_read_type_3 = cast(Literal["SSM_PARAMETERS"], data)
            if componentsschemas_optional_read_type_3 != "SSM_PARAMETERS":
                raise ValueError(
                    f"/components/schemas/OptionalRead_type_3 must match const 'SSM_PARAMETERS', got '{componentsschemas_optional_read_type_3}'"
                )
            return componentsschemas_optional_read_type_3

        key = _parse_key(d.pop("key"))

        label = d.pop("label")

        optional_read_view = cls(
            actions=actions,
            consequence=consequence,
            inventory_types=inventory_types,
            key=key,
            label=label,
        )

        optional_read_view.additional_properties = d
        return optional_read_view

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
