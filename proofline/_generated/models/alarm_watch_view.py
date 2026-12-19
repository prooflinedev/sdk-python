from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.alarm_watch import AlarmWatch
    from ..models.alarm_watch_setup import AlarmWatchSetup


T = TypeVar("T", bound="AlarmWatchView")


@_attrs_define
class AlarmWatchView:
    """The environment's alarm watches and what an administrator must do for
    them.

       Attributes:
           setups (list[AlarmWatchSetup]): One for each watch with a read refusal, so an
                administrator must act. Empty while the environment's alarm intake is
                stopped: no watch reads then, and `watches` keeps the last outcome.
           watches (list[AlarmWatch]): One per AWS connection and region, by account and region. Empty when
                the environment watches no alarm.
    """

    setups: list[AlarmWatchSetup]
    watches: list[AlarmWatch]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        setups = []
        for setups_item_data in self.setups:
            setups_item = setups_item_data.to_dict()
            setups.append(setups_item)

        watches = []
        for watches_item_data in self.watches:
            watches_item = watches_item_data.to_dict()
            watches.append(watches_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "setups": setups,
                "watches": watches,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.alarm_watch import AlarmWatch  # noqa: PLC0415
        from ..models.alarm_watch_setup import AlarmWatchSetup  # noqa: PLC0415

        d = dict(src_dict)
        setups = []
        _setups = d.pop("setups")
        for setups_item_data in _setups:
            setups_item = AlarmWatchSetup.from_dict(setups_item_data)

            setups.append(setups_item)

        watches = []
        _watches = d.pop("watches")
        for watches_item_data in _watches:
            watches_item = AlarmWatch.from_dict(watches_item_data)

            watches.append(watches_item)

        alarm_watch_view = cls(
            setups=setups,
            watches=watches,
        )

        alarm_watch_view.additional_properties = d
        return alarm_watch_view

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
