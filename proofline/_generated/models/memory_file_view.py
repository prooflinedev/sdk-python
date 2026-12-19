from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.memory_change import MemoryChange
    from ..models.memory_revision import MemoryRevision


T = TypeVar("T", bound="MemoryFileView")


@_attrs_define
class MemoryFileView:
    """
    Attributes:
        can_promote (bool):
        can_retire (bool):
        head_sha (str):
        history (list[MemoryRevision]):
        history_truncated (bool):
        retired (bool): The file is a policy an administrator retired. Reviews do not read it.
        change (MemoryChange | None | Unset):
        content (None | str | Unset):
        history_position (None | str | Unset): Names the snapshot and page that listed `history`. Send it as
            `history_cursor`
             with a `change_sha` from this page so a later write cannot move that revision
             out of the page.
        next_history_cursor (None | str | Unset):
        can_promote_to_organization (bool | Unset): Whether this browser session can promote the entry to organization
            policy.
             Older servers omit this field.
    """

    can_promote: bool
    can_retire: bool
    head_sha: str
    history: list[MemoryRevision]
    history_truncated: bool
    retired: bool
    change: MemoryChange | None | Unset = UNSET
    content: None | str | Unset = UNSET
    history_position: None | str | Unset = UNSET
    next_history_cursor: None | str | Unset = UNSET
    can_promote_to_organization: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.memory_change import MemoryChange  # noqa: PLC0415

        can_promote = self.can_promote

        can_retire = self.can_retire

        head_sha = self.head_sha

        history = []
        for history_item_data in self.history:
            history_item = history_item_data.to_dict()
            history.append(history_item)

        history_truncated = self.history_truncated

        retired = self.retired

        change: dict[str, Any] | None | Unset
        if isinstance(self.change, Unset):
            change = UNSET
        elif isinstance(self.change, MemoryChange):
            change = self.change.to_dict()
        else:
            change = self.change

        content: None | str | Unset
        if isinstance(self.content, Unset):
            content = UNSET
        else:
            content = self.content

        history_position: None | str | Unset
        if isinstance(self.history_position, Unset):
            history_position = UNSET
        else:
            history_position = self.history_position

        next_history_cursor: None | str | Unset
        if isinstance(self.next_history_cursor, Unset):
            next_history_cursor = UNSET
        else:
            next_history_cursor = self.next_history_cursor

        can_promote_to_organization = self.can_promote_to_organization

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "can_promote": can_promote,
                "can_retire": can_retire,
                "head_sha": head_sha,
                "history": history,
                "history_truncated": history_truncated,
                "retired": retired,
            }
        )
        if change is not UNSET:
            field_dict["change"] = change
        if content is not UNSET:
            field_dict["content"] = content
        if history_position is not UNSET:
            field_dict["history_position"] = history_position
        if next_history_cursor is not UNSET:
            field_dict["next_history_cursor"] = next_history_cursor
        if can_promote_to_organization is not UNSET:
            field_dict["can_promote_to_organization"] = can_promote_to_organization

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.memory_change import MemoryChange  # noqa: PLC0415
        from ..models.memory_revision import MemoryRevision  # noqa: PLC0415

        d = dict(src_dict)
        can_promote = d.pop("can_promote")

        can_retire = d.pop("can_retire")

        head_sha = d.pop("head_sha")

        history = []
        _history = d.pop("history")
        for history_item_data in _history:
            history_item = MemoryRevision.from_dict(history_item_data)

            history.append(history_item)

        history_truncated = d.pop("history_truncated")

        retired = d.pop("retired")

        def _parse_change(data: object) -> MemoryChange | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                change_type_0 = MemoryChange.from_dict(data)

                return change_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MemoryChange | None | Unset, data)

        change = _parse_change(d.pop("change", UNSET))

        def _parse_content(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        content = _parse_content(d.pop("content", UNSET))

        def _parse_history_position(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        history_position = _parse_history_position(d.pop("history_position", UNSET))

        def _parse_next_history_cursor(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        next_history_cursor = _parse_next_history_cursor(d.pop("next_history_cursor", UNSET))

        can_promote_to_organization = d.pop("can_promote_to_organization", UNSET)

        memory_file_view = cls(
            can_promote=can_promote,
            can_retire=can_retire,
            head_sha=head_sha,
            history=history,
            history_truncated=history_truncated,
            retired=retired,
            change=change,
            content=content,
            history_position=history_position,
            next_history_cursor=next_history_cursor,
            can_promote_to_organization=can_promote_to_organization,
        )

        memory_file_view.additional_properties = d
        return memory_file_view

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
