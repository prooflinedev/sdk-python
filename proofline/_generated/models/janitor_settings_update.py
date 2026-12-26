from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.janitor_settings import JanitorSettings


T = TypeVar("T", bound="JanitorSettingsUpdate")


@_attrs_define
class JanitorSettingsUpdate:
    """One save of a repository's Code Janitor settings.

    Attributes:
        expected_revision (int): The revision the editor read; a save over a newer one is refused.
        settings (JanitorSettings): Everything a team can set for one repository.
    """

    expected_revision: int
    settings: JanitorSettings

    def to_dict(self) -> dict[str, Any]:
        expected_revision = self.expected_revision

        settings = self.settings.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "expected_revision": expected_revision,
                "settings": settings,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.janitor_settings import JanitorSettings  # noqa: PLC0415

        d = dict(src_dict)
        expected_revision = d.pop("expected_revision")

        settings = JanitorSettings.from_dict(d.pop("settings"))

        janitor_settings_update = cls(
            expected_revision=expected_revision,
            settings=settings,
        )

        return janitor_settings_update
