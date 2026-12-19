from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

T = TypeVar("T", bound="AlarmWatchScope")


@_attrs_define
class AlarmWatchScope:
    """The watch to clear.

    Attributes:
        aws_connection_id (UUID):
        region (str):
    """

    aws_connection_id: UUID
    region: str

    def to_dict(self) -> dict[str, Any]:
        aws_connection_id = str(self.aws_connection_id)

        region = self.region

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "aws_connection_id": aws_connection_id,
                "region": region,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        aws_connection_id = UUID(d.pop("aws_connection_id"))

        region = d.pop("region")

        alarm_watch_scope = cls(
            aws_connection_id=aws_connection_id,
            region=region,
        )

        return alarm_watch_scope
