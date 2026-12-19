from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.alarm_watch_alarm import AlarmWatchAlarm


T = TypeVar("T", bound="AlarmWatch")


@_attrs_define
class AlarmWatch:
    """One of an environment's saved alarm watches: the alarms it reads through
    one AWS connection in one region.

       Attributes:
           alarms (list[AlarmWatchAlarm]): Ordered by name.
           aws_connection_id (UUID):
           read_through (datetime.datetime): Where the next read starts: the end of the last completed read, or
                the save or a stop of alarm intake when either is later. It is no
                evidence that a read completed; `completed_through` is.
           region (str):
           saved_at (datetime.datetime):
           aws_account_id (None | str | Unset): The connection's AWS account. Absent while the connection has none
                confirmed.
           completed_through (datetime.datetime | None | Unset): The end of the last completed read: alarm history is read
               through
                this time. Absent until a read completes, and for a watch whose last
                attempt before Proofline recorded this did not complete.
           last_outcome (Literal['CONNECTION_UNAVAILABLE'] | Literal['PERMISSION_DENIED'] | Literal['PROVIDER_UNAVAILABLE']
               | Literal['READ'] | None | Unset):
           last_outcome_since (datetime.datetime | None | Unset): When `last_outcome` began: the first attempt of the
               unbroken run of
                attempts that ended with it, or `read_through` for a run that began
                before this was recorded. Absent before the first attempt.
           last_read_at (datetime.datetime | None | Unset): The last read attempt. Absent before the first.
    """

    alarms: list[AlarmWatchAlarm]
    aws_connection_id: UUID
    read_through: datetime.datetime
    region: str
    saved_at: datetime.datetime
    aws_account_id: None | str | Unset = UNSET
    completed_through: datetime.datetime | None | Unset = UNSET
    last_outcome: (
        Literal["CONNECTION_UNAVAILABLE"]
        | Literal["PERMISSION_DENIED"]
        | Literal["PROVIDER_UNAVAILABLE"]
        | Literal["READ"]
        | None
        | Unset
    ) = UNSET
    last_outcome_since: datetime.datetime | None | Unset = UNSET
    last_read_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        alarms = []
        for alarms_item_data in self.alarms:
            alarms_item = alarms_item_data.to_dict()
            alarms.append(alarms_item)

        aws_connection_id = str(self.aws_connection_id)

        read_through = self.read_through.isoformat()

        region = self.region

        saved_at = self.saved_at.isoformat()

        aws_account_id: None | str | Unset
        if isinstance(self.aws_account_id, Unset):
            aws_account_id = UNSET
        else:
            aws_account_id = self.aws_account_id

        completed_through: None | str | Unset
        if isinstance(self.completed_through, Unset):
            completed_through = UNSET
        elif isinstance(self.completed_through, datetime.datetime):
            completed_through = self.completed_through.isoformat()
        else:
            completed_through = self.completed_through

        last_outcome: (
            Literal["CONNECTION_UNAVAILABLE"]
            | Literal["PERMISSION_DENIED"]
            | Literal["PROVIDER_UNAVAILABLE"]
            | Literal["READ"]
            | None
            | Unset
        )
        if isinstance(self.last_outcome, Unset):
            last_outcome = UNSET
        else:
            last_outcome = self.last_outcome

        last_outcome_since: None | str | Unset
        if isinstance(self.last_outcome_since, Unset):
            last_outcome_since = UNSET
        elif isinstance(self.last_outcome_since, datetime.datetime):
            last_outcome_since = self.last_outcome_since.isoformat()
        else:
            last_outcome_since = self.last_outcome_since

        last_read_at: None | str | Unset
        if isinstance(self.last_read_at, Unset):
            last_read_at = UNSET
        elif isinstance(self.last_read_at, datetime.datetime):
            last_read_at = self.last_read_at.isoformat()
        else:
            last_read_at = self.last_read_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "alarms": alarms,
                "aws_connection_id": aws_connection_id,
                "read_through": read_through,
                "region": region,
                "saved_at": saved_at,
            }
        )
        if aws_account_id is not UNSET:
            field_dict["aws_account_id"] = aws_account_id
        if completed_through is not UNSET:
            field_dict["completed_through"] = completed_through
        if last_outcome is not UNSET:
            field_dict["last_outcome"] = last_outcome
        if last_outcome_since is not UNSET:
            field_dict["last_outcome_since"] = last_outcome_since
        if last_read_at is not UNSET:
            field_dict["last_read_at"] = last_read_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.alarm_watch_alarm import AlarmWatchAlarm  # noqa: PLC0415

        d = dict(src_dict)
        alarms = []
        _alarms = d.pop("alarms")
        for alarms_item_data in _alarms:
            alarms_item = AlarmWatchAlarm.from_dict(alarms_item_data)

            alarms.append(alarms_item)

        aws_connection_id = UUID(d.pop("aws_connection_id"))

        read_through = datetime.datetime.fromisoformat(d.pop("read_through"))

        region = d.pop("region")

        saved_at = datetime.datetime.fromisoformat(d.pop("saved_at"))

        def _parse_aws_account_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        aws_account_id = _parse_aws_account_id(d.pop("aws_account_id", UNSET))

        def _parse_completed_through(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                completed_through_type_0 = datetime.datetime.fromisoformat(data)

                return completed_through_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        completed_through = _parse_completed_through(d.pop("completed_through", UNSET))

        def _parse_last_outcome(
            data: object,
        ) -> (
            Literal["CONNECTION_UNAVAILABLE"]
            | Literal["PERMISSION_DENIED"]
            | Literal["PROVIDER_UNAVAILABLE"]
            | Literal["READ"]
            | None
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not (type(data) is str and data == "READ"):
                    raise TypeError()
                componentsschemas_alarm_watch_outcome_type_0 = cast(Literal["READ"], data)
                if componentsschemas_alarm_watch_outcome_type_0 != "READ":
                    raise ValueError(
                        f"/components/schemas/AlarmWatchOutcome_type_0 must match const 'READ', got '{componentsschemas_alarm_watch_outcome_type_0}'"
                    )
                return componentsschemas_alarm_watch_outcome_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "CONNECTION_UNAVAILABLE"):
                    raise TypeError()
                componentsschemas_alarm_watch_outcome_type_1 = cast(
                    Literal["CONNECTION_UNAVAILABLE"], data
                )
                if componentsschemas_alarm_watch_outcome_type_1 != "CONNECTION_UNAVAILABLE":
                    raise ValueError(
                        f"/components/schemas/AlarmWatchOutcome_type_1 must match const 'CONNECTION_UNAVAILABLE', got '{componentsschemas_alarm_watch_outcome_type_1}'"
                    )
                return componentsschemas_alarm_watch_outcome_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "PERMISSION_DENIED"):
                    raise TypeError()
                componentsschemas_alarm_watch_outcome_type_2 = cast(
                    Literal["PERMISSION_DENIED"], data
                )
                if componentsschemas_alarm_watch_outcome_type_2 != "PERMISSION_DENIED":
                    raise ValueError(
                        f"/components/schemas/AlarmWatchOutcome_type_2 must match const 'PERMISSION_DENIED', got '{componentsschemas_alarm_watch_outcome_type_2}'"
                    )
                return componentsschemas_alarm_watch_outcome_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "PROVIDER_UNAVAILABLE"):
                    raise TypeError()
                componentsschemas_alarm_watch_outcome_type_3 = cast(
                    Literal["PROVIDER_UNAVAILABLE"], data
                )
                if componentsschemas_alarm_watch_outcome_type_3 != "PROVIDER_UNAVAILABLE":
                    raise ValueError(
                        f"/components/schemas/AlarmWatchOutcome_type_3 must match const 'PROVIDER_UNAVAILABLE', got '{componentsschemas_alarm_watch_outcome_type_3}'"
                    )
                return componentsschemas_alarm_watch_outcome_type_3
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                Literal["CONNECTION_UNAVAILABLE"]
                | Literal["PERMISSION_DENIED"]
                | Literal["PROVIDER_UNAVAILABLE"]
                | Literal["READ"]
                | None
                | Unset,
                data,
            )

        last_outcome = _parse_last_outcome(d.pop("last_outcome", UNSET))

        def _parse_last_outcome_since(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_outcome_since_type_0 = datetime.datetime.fromisoformat(data)

                return last_outcome_since_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_outcome_since = _parse_last_outcome_since(d.pop("last_outcome_since", UNSET))

        def _parse_last_read_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_read_at_type_0 = datetime.datetime.fromisoformat(data)

                return last_read_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_read_at = _parse_last_read_at(d.pop("last_read_at", UNSET))

        alarm_watch = cls(
            alarms=alarms,
            aws_connection_id=aws_connection_id,
            read_through=read_through,
            region=region,
            saved_at=saved_at,
            aws_account_id=aws_account_id,
            completed_through=completed_through,
            last_outcome=last_outcome,
            last_outcome_since=last_outcome_since,
            last_read_at=last_read_at,
        )

        alarm_watch.additional_properties = d
        return alarm_watch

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
