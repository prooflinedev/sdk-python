from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.cloud_watch_alarm_type import CloudWatchAlarmType
from ..types import UNSET, Unset

T = TypeVar("T", bound="AlarmWatchAlarm")


@_attrs_define
class AlarmWatchAlarm:
    """One alarm of a saved watch.

    Attributes:
        alarm_type (CloudWatchAlarmType): A `CloudWatch` alarm's type, as `DescribeAlarms` and
             `DescribeAlarmHistory` name it.
        arn (str):
        name (str):
        read_from (datetime.datetime): Transitions before this time are not read: when the alarm joined the
             watch, when the environment's alarm intake was last found stopped, or
             where a read resumed after more than an hour unread.
        missing_since (datetime.datetime | None | Unset): When a completed read first found that `CloudWatch` no longer
            holds
             the alarm under this ARN and type, as after it is deleted or renamed.
             Absent while the alarm is found, or before a read looked for it.
    """

    alarm_type: CloudWatchAlarmType
    arn: str
    name: str
    read_from: datetime.datetime
    missing_since: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        alarm_type = self.alarm_type.value

        arn = self.arn

        name = self.name

        read_from = self.read_from.isoformat()

        missing_since: None | str | Unset
        if isinstance(self.missing_since, Unset):
            missing_since = UNSET
        elif isinstance(self.missing_since, datetime.datetime):
            missing_since = self.missing_since.isoformat()
        else:
            missing_since = self.missing_since

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "alarm_type": alarm_type,
                "arn": arn,
                "name": name,
                "read_from": read_from,
            }
        )
        if missing_since is not UNSET:
            field_dict["missing_since"] = missing_since

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        alarm_type = CloudWatchAlarmType(d.pop("alarm_type"))

        arn = d.pop("arn")

        name = d.pop("name")

        read_from = datetime.datetime.fromisoformat(d.pop("read_from"))

        def _parse_missing_since(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                missing_since_type_0 = datetime.datetime.fromisoformat(data)

                return missing_since_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        missing_since = _parse_missing_since(d.pop("missing_since", UNSET))

        alarm_watch_alarm = cls(
            alarm_type=alarm_type,
            arn=arn,
            name=name,
            read_from=read_from,
            missing_since=missing_since,
        )

        alarm_watch_alarm.additional_properties = d
        return alarm_watch_alarm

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
