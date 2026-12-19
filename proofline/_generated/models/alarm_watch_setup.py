from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AlarmWatchSetup")


@_attrs_define
class AlarmWatchSetup:
    """A watch with a read refusal: the connection and region it reads, and why.

    Attributes:
        alarm_read_omitted (bool): Whether the connection's read choices are the repair, by the rule the
             Inbox task follows (`alarm_watches::read_choice_repairs`). False for
             an unavailable read whose connection the environment no longer reads,
             connected, in `region`: its link is repaired first.
        aws_connection_id (UUID):
        outcome (Literal['CONNECTION_UNAVAILABLE'] | Literal['PERMISSION_DENIED'] | Literal['PROVIDER_UNAVAILABLE'] |
            Literal['READ']): How the last read of a watch ended.
        region (str):
        since (datetime.datetime): When reads began to end with `outcome`: the first attempt of the
             unbroken run of attempts that ended with it. A run that began before
             Proofline recorded this shows the end of the last completed read.
             Later attempts with the same outcome leave it unchanged.
        refused_history_arns (list[str] | None | Unset): The alarm ARNs whose history AWS refused when a sibling history
             completed in the latest scan. Null for a stopped watch.
    """

    alarm_read_omitted: bool
    aws_connection_id: UUID
    outcome: (
        Literal["CONNECTION_UNAVAILABLE"]
        | Literal["PERMISSION_DENIED"]
        | Literal["PROVIDER_UNAVAILABLE"]
        | Literal["READ"]
    )
    region: str
    since: datetime.datetime
    refused_history_arns: list[str] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        alarm_read_omitted = self.alarm_read_omitted

        aws_connection_id = str(self.aws_connection_id)

        outcome: (
            Literal["CONNECTION_UNAVAILABLE"]
            | Literal["PERMISSION_DENIED"]
            | Literal["PROVIDER_UNAVAILABLE"]
            | Literal["READ"]
        )
        outcome = self.outcome

        region = self.region

        since = self.since.isoformat()

        refused_history_arns: list[str] | None | Unset
        if isinstance(self.refused_history_arns, Unset):
            refused_history_arns = UNSET
        elif isinstance(self.refused_history_arns, list):
            refused_history_arns = self.refused_history_arns

        else:
            refused_history_arns = self.refused_history_arns

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "alarm_read_omitted": alarm_read_omitted,
                "aws_connection_id": aws_connection_id,
                "outcome": outcome,
                "region": region,
                "since": since,
            }
        )
        if refused_history_arns is not UNSET:
            field_dict["refused_history_arns"] = refused_history_arns

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        alarm_read_omitted = d.pop("alarm_read_omitted")

        aws_connection_id = UUID(d.pop("aws_connection_id"))

        def _parse_outcome(
            data: object,
        ) -> (
            Literal["CONNECTION_UNAVAILABLE"]
            | Literal["PERMISSION_DENIED"]
            | Literal["PROVIDER_UNAVAILABLE"]
            | Literal["READ"]
        ):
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

        outcome = _parse_outcome(d.pop("outcome"))

        region = d.pop("region")

        since = datetime.datetime.fromisoformat(d.pop("since"))

        def _parse_refused_history_arns(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                refused_history_arns_type_0 = cast(list[str], data)

                return refused_history_arns_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        refused_history_arns = _parse_refused_history_arns(d.pop("refused_history_arns", UNSET))

        alarm_watch_setup = cls(
            alarm_read_omitted=alarm_read_omitted,
            aws_connection_id=aws_connection_id,
            outcome=outcome,
            region=region,
            since=since,
            refused_history_arns=refused_history_arns,
        )

        alarm_watch_setup.additional_properties = d
        return alarm_watch_setup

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
