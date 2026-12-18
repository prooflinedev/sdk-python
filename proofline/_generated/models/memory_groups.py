from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.memory_entry import MemoryEntry
    from ..models.memory_helper_entry import MemoryHelperEntry


T = TypeVar("T", bound="MemoryGroups")


@_attrs_define
class MemoryGroups:
    """
    Attributes:
        decisions (list[MemoryEntry]):
        kian_runtime (list[MemoryEntry]):
        observations (list[MemoryEntry]):
        policy (list[MemoryEntry]):
        helpers (list[MemoryHelperEntry] | Unset): Older servers omit this group. A current server returns an empty list
            when no helper is visible.
    """

    decisions: list[MemoryEntry]
    kian_runtime: list[MemoryEntry]
    observations: list[MemoryEntry]
    policy: list[MemoryEntry]
    helpers: list[MemoryHelperEntry] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        decisions = []
        for decisions_item_data in self.decisions:
            decisions_item = decisions_item_data.to_dict()
            decisions.append(decisions_item)

        kian_runtime = []
        for kian_runtime_item_data in self.kian_runtime:
            kian_runtime_item = kian_runtime_item_data.to_dict()
            kian_runtime.append(kian_runtime_item)

        observations = []
        for observations_item_data in self.observations:
            observations_item = observations_item_data.to_dict()
            observations.append(observations_item)

        policy = []
        for policy_item_data in self.policy:
            policy_item = policy_item_data.to_dict()
            policy.append(policy_item)

        helpers: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.helpers, Unset):
            helpers = []
            for helpers_item_data in self.helpers:
                helpers_item = helpers_item_data.to_dict()
                helpers.append(helpers_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "decisions": decisions,
                "kian_runtime": kian_runtime,
                "observations": observations,
                "policy": policy,
            }
        )
        if helpers is not UNSET:
            field_dict["helpers"] = helpers

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.memory_entry import MemoryEntry  # noqa: PLC0415
        from ..models.memory_helper_entry import MemoryHelperEntry  # noqa: PLC0415

        d = dict(src_dict)
        decisions = []
        _decisions = d.pop("decisions")
        for decisions_item_data in _decisions:
            decisions_item = MemoryEntry.from_dict(decisions_item_data)

            decisions.append(decisions_item)

        kian_runtime = []
        _kian_runtime = d.pop("kian_runtime")
        for kian_runtime_item_data in _kian_runtime:
            kian_runtime_item = MemoryEntry.from_dict(kian_runtime_item_data)

            kian_runtime.append(kian_runtime_item)

        observations = []
        _observations = d.pop("observations")
        for observations_item_data in _observations:
            observations_item = MemoryEntry.from_dict(observations_item_data)

            observations.append(observations_item)

        policy = []
        _policy = d.pop("policy")
        for policy_item_data in _policy:
            policy_item = MemoryEntry.from_dict(policy_item_data)

            policy.append(policy_item)

        _helpers = d.pop("helpers", UNSET)
        helpers: list[MemoryHelperEntry] | Unset = UNSET
        if _helpers is not UNSET:
            helpers = []
            for helpers_item_data in _helpers:
                helpers_item = MemoryHelperEntry.from_dict(helpers_item_data)

                helpers.append(helpers_item)

        memory_groups = cls(
            decisions=decisions,
            kian_runtime=kian_runtime,
            observations=observations,
            policy=policy,
            helpers=helpers,
        )

        memory_groups.additional_properties = d
        return memory_groups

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
