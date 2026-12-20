from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.slack_refused_environment import SlackRefusedEnvironment


T = TypeVar("T", bound="SlackRefusedEnvironmentChannel")


@_attrs_define
class SlackRefusedEnvironmentChannel:
    """The environment investigations channel the open condition names, with
    every current environment that saved it.

       Attributes:
           channel_id (str):
           environments (list[SlackRefusedEnvironment]):
           channel_name (None | str | Unset): Slack's name for the channel when an administrator chose it, without `#`.
    """

    channel_id: str
    environments: list[SlackRefusedEnvironment]
    channel_name: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        channel_id = self.channel_id

        environments = []
        for environments_item_data in self.environments:
            environments_item = environments_item_data.to_dict()
            environments.append(environments_item)

        channel_name: None | str | Unset
        if isinstance(self.channel_name, Unset):
            channel_name = UNSET
        else:
            channel_name = self.channel_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "channel_id": channel_id,
                "environments": environments,
            }
        )
        if channel_name is not UNSET:
            field_dict["channel_name"] = channel_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.slack_refused_environment import SlackRefusedEnvironment  # noqa: PLC0415

        d = dict(src_dict)
        channel_id = d.pop("channel_id")

        environments = []
        _environments = d.pop("environments")
        for environments_item_data in _environments:
            environments_item = SlackRefusedEnvironment.from_dict(environments_item_data)

            environments.append(environments_item)

        def _parse_channel_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        channel_name = _parse_channel_name(d.pop("channel_name", UNSET))

        slack_refused_environment_channel = cls(
            channel_id=channel_id,
            environments=environments,
            channel_name=channel_name,
        )

        slack_refused_environment_channel.additional_properties = d
        return slack_refused_environment_channel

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
