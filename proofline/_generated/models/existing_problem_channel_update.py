from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="ExistingProblemChannelUpdate")


@_attrs_define
class ExistingProblemChannelUpdate:
    """The Slack channel new problems are posted to, in the
    organization's connected workspace.

       Attributes:
           channel_id (str): A Slack channel ID such as `C0123456789`. The Proofline app must be a
                member of the channel.
           channel_name (None | str | Unset): Slack's name for the channel, without `#`, shown in place of the ID.
                Omitted, the stored name is cleared.
    """

    channel_id: str
    channel_name: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        channel_id = self.channel_id

        channel_name: None | str | Unset
        if isinstance(self.channel_name, Unset):
            channel_name = UNSET
        else:
            channel_name = self.channel_name

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "channel_id": channel_id,
            }
        )
        if channel_name is not UNSET:
            field_dict["channel_name"] = channel_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        channel_id = d.pop("channel_id")

        def _parse_channel_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        channel_name = _parse_channel_name(d.pop("channel_name", UNSET))

        existing_problem_channel_update = cls(
            channel_id=channel_id,
            channel_name=channel_name,
        )

        return existing_problem_channel_update
