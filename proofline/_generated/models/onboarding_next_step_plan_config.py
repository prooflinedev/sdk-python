from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="OnboardingNextStepPlanConfig")


@_attrs_define
class OnboardingNextStepPlanConfig:
    """
    Attributes:
        keys (list[str]):
        method (str):
        scope (str):
        tool (str):
        repository_id (UUID | Unset):
    """

    keys: list[str]
    method: str
    scope: str
    tool: str
    repository_id: UUID | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        keys = self.keys

        method = self.method

        scope = self.scope

        tool = self.tool

        repository_id: str | Unset = UNSET
        if not isinstance(self.repository_id, Unset):
            repository_id = str(self.repository_id)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "keys": keys,
                "method": method,
                "scope": scope,
                "tool": tool,
            }
        )
        if repository_id is not UNSET:
            field_dict["repository_id"] = repository_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        keys = cast(list[str], d.pop("keys"))

        method = d.pop("method")

        scope = d.pop("scope")

        tool = d.pop("tool")

        _repository_id = d.pop("repository_id", UNSET)
        repository_id: UUID | Unset
        if isinstance(_repository_id, Unset):
            repository_id = UNSET
        else:
            repository_id = UUID(_repository_id)

        onboarding_next_step_plan_config = cls(
            keys=keys,
            method=method,
            scope=scope,
            tool=tool,
            repository_id=repository_id,
        )

        onboarding_next_step_plan_config.additional_properties = d
        return onboarding_next_step_plan_config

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
