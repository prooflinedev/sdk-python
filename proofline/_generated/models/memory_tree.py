from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.memory_groups import MemoryGroups


T = TypeVar("T", bound="MemoryTree")


@_attrs_define
class MemoryTree:
    """
    Attributes:
        can_add_policy (bool):
        groups (MemoryGroups):
        head_sha (None | str | Unset):
        next_cursor (None | str | Unset): Present while the snapshot holds entries no page has considered yet. A page
            can
             return no entry and still continue.
    """

    can_add_policy: bool
    groups: MemoryGroups
    head_sha: None | str | Unset = UNSET
    next_cursor: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        can_add_policy = self.can_add_policy

        groups = self.groups.to_dict()

        head_sha: None | str | Unset
        if isinstance(self.head_sha, Unset):
            head_sha = UNSET
        else:
            head_sha = self.head_sha

        next_cursor: None | str | Unset
        if isinstance(self.next_cursor, Unset):
            next_cursor = UNSET
        else:
            next_cursor = self.next_cursor

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "can_add_policy": can_add_policy,
                "groups": groups,
            }
        )
        if head_sha is not UNSET:
            field_dict["head_sha"] = head_sha
        if next_cursor is not UNSET:
            field_dict["next_cursor"] = next_cursor

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.memory_groups import MemoryGroups  # noqa: PLC0415

        d = dict(src_dict)
        can_add_policy = d.pop("can_add_policy")

        groups = MemoryGroups.from_dict(d.pop("groups"))

        def _parse_head_sha(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        head_sha = _parse_head_sha(d.pop("head_sha", UNSET))

        def _parse_next_cursor(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        next_cursor = _parse_next_cursor(d.pop("next_cursor", UNSET))

        memory_tree = cls(
            can_add_policy=can_add_policy,
            groups=groups,
            head_sha=head_sha,
            next_cursor=next_cursor,
        )

        memory_tree.additional_properties = d
        return memory_tree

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
