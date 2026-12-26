from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="JanitorTeamRule")


@_attrs_define
class JanitorTeamRule:
    """A sentence the team wrote for Janitor, or took from its own repository.

    Attributes:
        id (str): Chosen by the caller and unique in the document.
        strength (Literal['ideal'] | Literal['rule']):
        text (str):
        enabled (bool | Unset):  Default: True.
        paths (list[str] | Unset): Globs it applies to. Empty means everywhere.
        source (None | str | Unset): Where it was found, such as `AGENTS.md:41`. Absent when a person wrote it here.
    """

    id: str
    strength: Literal["ideal"] | Literal["rule"]
    text: str
    enabled: bool | Unset = True
    paths: list[str] | Unset = UNSET
    source: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        strength: Literal["ideal"] | Literal["rule"]
        strength = self.strength

        text = self.text

        enabled = self.enabled

        paths: list[str] | Unset = UNSET
        if not isinstance(self.paths, Unset):
            paths = self.paths

        source: None | str | Unset
        if isinstance(self.source, Unset):
            source = UNSET
        else:
            source = self.source

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "strength": strength,
                "text": text,
            }
        )
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if paths is not UNSET:
            field_dict["paths"] = paths
        if source is not UNSET:
            field_dict["source"] = source

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        def _parse_strength(data: object) -> Literal["ideal"] | Literal["rule"]:
            try:
                if not (type(data) is str and data == "rule"):
                    raise TypeError()
                componentsschemas_janitor_rule_strength_type_0 = cast(Literal["rule"], data)
                if componentsschemas_janitor_rule_strength_type_0 != "rule":
                    raise ValueError(
                        f"/components/schemas/JanitorRuleStrength_type_0 must match const 'rule', got '{componentsschemas_janitor_rule_strength_type_0}'"
                    )
                return componentsschemas_janitor_rule_strength_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "ideal"):
                raise TypeError()
            componentsschemas_janitor_rule_strength_type_1 = cast(Literal["ideal"], data)
            if componentsschemas_janitor_rule_strength_type_1 != "ideal":
                raise ValueError(
                    f"/components/schemas/JanitorRuleStrength_type_1 must match const 'ideal', got '{componentsschemas_janitor_rule_strength_type_1}'"
                )
            return componentsschemas_janitor_rule_strength_type_1

        strength = _parse_strength(d.pop("strength"))

        text = d.pop("text")

        enabled = d.pop("enabled", UNSET)

        paths = cast(list[str], d.pop("paths", UNSET))

        def _parse_source(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        source = _parse_source(d.pop("source", UNSET))

        janitor_team_rule = cls(
            id=id,
            strength=strength,
            text=text,
            enabled=enabled,
            paths=paths,
            source=source,
        )

        janitor_team_rule.additional_properties = d
        return janitor_team_rule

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
