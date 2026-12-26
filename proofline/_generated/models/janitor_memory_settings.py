from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="JanitorMemorySettings")


@_attrs_define
class JanitorMemorySettings:
    """What Janitor remembers and how far back it reads.

    Attributes:
        declined_days (int | Unset): Do not propose a declined clean-up again for this many days. Default: 180.
        history_days (int | Unset): Days of Git history a survey reads. Default: 730.
        propose_rules (bool | Unset): After copies are joined, propose a review rule so they do not return. Default:
            True.
        read_organization (bool | Unset): Read the organization's memory repository: its policies and decisions
             can leave code alone or teach a convention, never start a change. Default: True.
        respect_keep_notes (bool | Unset): Leave alone code whose history or comments say why it must stay. Default:
            True.
        respect_reverts (bool | Unset): Leave a reverted clean-up alone until a person says otherwise. Default: True.
        settle_days (int | Unset): Ask before changing code that changed within this many days. Unused code
             added in the last seven of them is left alone. Default: 14.
    """

    declined_days: int | Unset = 180
    history_days: int | Unset = 730
    propose_rules: bool | Unset = True
    read_organization: bool | Unset = True
    respect_keep_notes: bool | Unset = True
    respect_reverts: bool | Unset = True
    settle_days: int | Unset = 14
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        declined_days = self.declined_days

        history_days = self.history_days

        propose_rules = self.propose_rules

        read_organization = self.read_organization

        respect_keep_notes = self.respect_keep_notes

        respect_reverts = self.respect_reverts

        settle_days = self.settle_days

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if declined_days is not UNSET:
            field_dict["declined_days"] = declined_days
        if history_days is not UNSET:
            field_dict["history_days"] = history_days
        if propose_rules is not UNSET:
            field_dict["propose_rules"] = propose_rules
        if read_organization is not UNSET:
            field_dict["read_organization"] = read_organization
        if respect_keep_notes is not UNSET:
            field_dict["respect_keep_notes"] = respect_keep_notes
        if respect_reverts is not UNSET:
            field_dict["respect_reverts"] = respect_reverts
        if settle_days is not UNSET:
            field_dict["settle_days"] = settle_days

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        declined_days = d.pop("declined_days", UNSET)

        history_days = d.pop("history_days", UNSET)

        propose_rules = d.pop("propose_rules", UNSET)

        read_organization = d.pop("read_organization", UNSET)

        respect_keep_notes = d.pop("respect_keep_notes", UNSET)

        respect_reverts = d.pop("respect_reverts", UNSET)

        settle_days = d.pop("settle_days", UNSET)

        janitor_memory_settings = cls(
            declined_days=declined_days,
            history_days=history_days,
            propose_rules=propose_rules,
            read_organization=read_organization,
            respect_keep_notes=respect_keep_notes,
            respect_reverts=respect_reverts,
            settle_days=settle_days,
        )

        janitor_memory_settings.additional_properties = d
        return janitor_memory_settings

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
