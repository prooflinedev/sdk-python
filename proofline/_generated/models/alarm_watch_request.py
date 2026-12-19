from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

T = TypeVar("T", bound="AlarmWatchRequest")


@_attrs_define
class AlarmWatchRequest:
    """
    Attributes:
        alarm_arns (list[str]): 1 to 20 ARNs of alarms the connection's role can describe in `region`.
        aws_connection_id (UUID): A connection linked to the environment in `region`.
        region (str):
    """

    alarm_arns: list[str]
    aws_connection_id: UUID
    region: str

    def to_dict(self) -> dict[str, Any]:
        alarm_arns = self.alarm_arns

        aws_connection_id = str(self.aws_connection_id)

        region = self.region

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "alarm_arns": alarm_arns,
                "aws_connection_id": aws_connection_id,
                "region": region,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        alarm_arns = cast(list[str], d.pop("alarm_arns"))

        aws_connection_id = UUID(d.pop("aws_connection_id"))

        region = d.pop("region")

        alarm_watch_request = cls(
            alarm_arns=alarm_arns,
            aws_connection_id=aws_connection_id,
            region=region,
        )

        return alarm_watch_request
