from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.janitor_settings import JanitorSettings


T = TypeVar("T", bound="JanitorCurrentSettings")


@_attrs_define
class JanitorCurrentSettings:
    """The settings a repository works under now.

    Attributes:
        drafts_allowed (bool): Whether Janitor may open drafts in this organization. Without it, `mode`
             is never `live` and `tests.judge` is never on, whatever was saved.
        revision (int): 0 before anyone saved. Send it back as `expected_revision`.
        settings (JanitorSettings): Everything a team can set for one repository.
        saved_at (datetime.datetime | None | Unset):
        saved_by (None | str | Unset): The person's display name.
    """

    drafts_allowed: bool
    revision: int
    settings: JanitorSettings
    saved_at: datetime.datetime | None | Unset = UNSET
    saved_by: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        drafts_allowed = self.drafts_allowed

        revision = self.revision

        settings = self.settings.to_dict()

        saved_at: None | str | Unset
        if isinstance(self.saved_at, Unset):
            saved_at = UNSET
        elif isinstance(self.saved_at, datetime.datetime):
            saved_at = self.saved_at.isoformat()
        else:
            saved_at = self.saved_at

        saved_by: None | str | Unset
        if isinstance(self.saved_by, Unset):
            saved_by = UNSET
        else:
            saved_by = self.saved_by

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "drafts_allowed": drafts_allowed,
                "revision": revision,
                "settings": settings,
            }
        )
        if saved_at is not UNSET:
            field_dict["saved_at"] = saved_at
        if saved_by is not UNSET:
            field_dict["saved_by"] = saved_by

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.janitor_settings import JanitorSettings  # noqa: PLC0415

        d = dict(src_dict)
        drafts_allowed = d.pop("drafts_allowed")

        revision = d.pop("revision")

        settings = JanitorSettings.from_dict(d.pop("settings"))

        def _parse_saved_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                saved_at_type_0 = datetime.datetime.fromisoformat(data)

                return saved_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        saved_at = _parse_saved_at(d.pop("saved_at", UNSET))

        def _parse_saved_by(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        saved_by = _parse_saved_by(d.pop("saved_by", UNSET))

        janitor_current_settings = cls(
            drafts_allowed=drafts_allowed,
            revision=revision,
            settings=settings,
            saved_at=saved_at,
            saved_by=saved_by,
        )

        janitor_current_settings.additional_properties = d
        return janitor_current_settings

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
