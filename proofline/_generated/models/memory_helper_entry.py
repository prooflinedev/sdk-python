from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.memory_helper_decision import MemoryHelperDecision

T = TypeVar("T", bound="MemoryHelperEntry")


@_attrs_define
class MemoryHelperEntry:
    """
    Attributes:
        bytes_ (int):
        commit_sha (str): Source commit the administrator reviewed.
        decision (MemoryHelperDecision):
        name (str):
        path (str): The memory file to open with the file route.
        scope_name (str):
        source_path (str): Repository-relative path to the helper's source.
        symbol (str):
    """

    bytes_: int
    commit_sha: str
    decision: MemoryHelperDecision
    name: str
    path: str
    scope_name: str
    source_path: str
    symbol: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        bytes_ = self.bytes_

        commit_sha = self.commit_sha

        decision = self.decision.value

        name = self.name

        path = self.path

        scope_name = self.scope_name

        source_path = self.source_path

        symbol = self.symbol

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "bytes": bytes_,
                "commit_sha": commit_sha,
                "decision": decision,
                "name": name,
                "path": path,
                "scope_name": scope_name,
                "source_path": source_path,
                "symbol": symbol,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        bytes_ = d.pop("bytes")

        commit_sha = d.pop("commit_sha")

        decision = MemoryHelperDecision(d.pop("decision"))

        name = d.pop("name")

        path = d.pop("path")

        scope_name = d.pop("scope_name")

        source_path = d.pop("source_path")

        symbol = d.pop("symbol")

        memory_helper_entry = cls(
            bytes_=bytes_,
            commit_sha=commit_sha,
            decision=decision,
            name=name,
            path=path,
            scope_name=scope_name,
            source_path=source_path,
            symbol=symbol,
        )

        memory_helper_entry.additional_properties = d
        return memory_helper_entry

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
