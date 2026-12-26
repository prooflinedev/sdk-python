from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.janitor_kind_rule_type_0 import JanitorKindRuleType0

T = TypeVar("T", bound="JanitorSettingsKinds")


@_attrs_define
class JanitorSettingsKinds:
    additional_properties: dict[
        str, JanitorKindRuleType0 | Literal["ask"] | Literal["auto"] | Literal["list"]
    ] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            if isinstance(prop, JanitorKindRuleType0):
                field_dict[prop_name] = prop.value
            else:
                field_dict[prop_name] = prop

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        janitor_settings_kinds = cls()

        additional_properties = {}
        for prop_name, prop_dict in d.items():

            def _parse_additional_property(
                data: object,
            ) -> JanitorKindRuleType0 | Literal["ask"] | Literal["auto"] | Literal["list"]:
                try:
                    if not isinstance(data, str):
                        raise TypeError()
                    componentsschemas_janitor_kind_rule_type_0 = JanitorKindRuleType0(data)

                    return componentsschemas_janitor_kind_rule_type_0
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not (type(data) is str and data == "list"):
                        raise TypeError()
                    componentsschemas_janitor_kind_rule_type_1 = cast(Literal["list"], data)
                    if componentsschemas_janitor_kind_rule_type_1 != "list":
                        raise ValueError(
                            f"/components/schemas/JanitorKindRule_type_1 must match const 'list', got '{componentsschemas_janitor_kind_rule_type_1}'"
                        )
                    return componentsschemas_janitor_kind_rule_type_1
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not (type(data) is str and data == "ask"):
                        raise TypeError()
                    componentsschemas_janitor_kind_rule_type_2 = cast(Literal["ask"], data)
                    if componentsschemas_janitor_kind_rule_type_2 != "ask":
                        raise ValueError(
                            f"/components/schemas/JanitorKindRule_type_2 must match const 'ask', got '{componentsschemas_janitor_kind_rule_type_2}'"
                        )
                    return componentsschemas_janitor_kind_rule_type_2
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                if not (type(data) is str and data == "auto"):
                    raise TypeError()
                componentsschemas_janitor_kind_rule_type_3 = cast(Literal["auto"], data)
                if componentsschemas_janitor_kind_rule_type_3 != "auto":
                    raise ValueError(
                        f"/components/schemas/JanitorKindRule_type_3 must match const 'auto', got '{componentsschemas_janitor_kind_rule_type_3}'"
                    )
                return componentsschemas_janitor_kind_rule_type_3

            additional_property = _parse_additional_property(prop_dict)

            additional_properties[prop_name] = additional_property

        janitor_settings_kinds.additional_properties = additional_properties
        return janitor_settings_kinds

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(
        self, key: str
    ) -> JanitorKindRuleType0 | Literal["ask"] | Literal["auto"] | Literal["list"]:
        return self.additional_properties[key]

    def __setitem__(
        self,
        key: str,
        value: JanitorKindRuleType0 | Literal["ask"] | Literal["auto"] | Literal["list"],
    ) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
