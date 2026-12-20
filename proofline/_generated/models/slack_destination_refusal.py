from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="SlackDestinationRefusal")


@_attrs_define
class SlackDestinationRefusal:
    """The organization's open refusal condition.

    Attributes:
        channel_id (str):
        first_seen_at (datetime.datetime):
        last_seen_at (datetime.datetime):
        refusal (Literal['APP_PERMISSION_MISSING'] | Literal['ARCHIVED'] | Literal['CHANNEL_MISSING'] |
            Literal['CREDENTIAL_REJECTED'] | Literal['EXTERNALLY_SHARED'] | Literal['NOT_MEMBER'] |
            Literal['POSTING_RESTRICTED']): Why Slack refused the destination, in the classes the customer repairs
             differently.
        team_id (str):
    """

    channel_id: str
    first_seen_at: datetime.datetime
    last_seen_at: datetime.datetime
    refusal: (
        Literal["APP_PERMISSION_MISSING"]
        | Literal["ARCHIVED"]
        | Literal["CHANNEL_MISSING"]
        | Literal["CREDENTIAL_REJECTED"]
        | Literal["EXTERNALLY_SHARED"]
        | Literal["NOT_MEMBER"]
        | Literal["POSTING_RESTRICTED"]
    )
    team_id: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        channel_id = self.channel_id

        first_seen_at = self.first_seen_at.isoformat()

        last_seen_at = self.last_seen_at.isoformat()

        refusal: (
            Literal["APP_PERMISSION_MISSING"]
            | Literal["ARCHIVED"]
            | Literal["CHANNEL_MISSING"]
            | Literal["CREDENTIAL_REJECTED"]
            | Literal["EXTERNALLY_SHARED"]
            | Literal["NOT_MEMBER"]
            | Literal["POSTING_RESTRICTED"]
        )
        refusal = self.refusal

        team_id = self.team_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "channel_id": channel_id,
                "first_seen_at": first_seen_at,
                "last_seen_at": last_seen_at,
                "refusal": refusal,
                "team_id": team_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        channel_id = d.pop("channel_id")

        first_seen_at = datetime.datetime.fromisoformat(d.pop("first_seen_at"))

        last_seen_at = datetime.datetime.fromisoformat(d.pop("last_seen_at"))

        def _parse_refusal(
            data: object,
        ) -> (
            Literal["APP_PERMISSION_MISSING"]
            | Literal["ARCHIVED"]
            | Literal["CHANNEL_MISSING"]
            | Literal["CREDENTIAL_REJECTED"]
            | Literal["EXTERNALLY_SHARED"]
            | Literal["NOT_MEMBER"]
            | Literal["POSTING_RESTRICTED"]
        ):
            try:
                if not (type(data) is str and data == "NOT_MEMBER"):
                    raise TypeError()
                componentsschemas_slack_destination_refusal_class_type_0 = cast(
                    Literal["NOT_MEMBER"], data
                )
                if componentsschemas_slack_destination_refusal_class_type_0 != "NOT_MEMBER":
                    raise ValueError(
                        f"/components/schemas/SlackDestinationRefusalClass_type_0 must match const 'NOT_MEMBER', got '{componentsschemas_slack_destination_refusal_class_type_0}'"
                    )
                return componentsschemas_slack_destination_refusal_class_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "ARCHIVED"):
                    raise TypeError()
                componentsschemas_slack_destination_refusal_class_type_1 = cast(
                    Literal["ARCHIVED"], data
                )
                if componentsschemas_slack_destination_refusal_class_type_1 != "ARCHIVED":
                    raise ValueError(
                        f"/components/schemas/SlackDestinationRefusalClass_type_1 must match const 'ARCHIVED', got '{componentsschemas_slack_destination_refusal_class_type_1}'"
                    )
                return componentsschemas_slack_destination_refusal_class_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "EXTERNALLY_SHARED"):
                    raise TypeError()
                componentsschemas_slack_destination_refusal_class_type_2 = cast(
                    Literal["EXTERNALLY_SHARED"], data
                )
                if componentsschemas_slack_destination_refusal_class_type_2 != "EXTERNALLY_SHARED":
                    raise ValueError(
                        f"/components/schemas/SlackDestinationRefusalClass_type_2 must match const 'EXTERNALLY_SHARED', got '{componentsschemas_slack_destination_refusal_class_type_2}'"
                    )
                return componentsschemas_slack_destination_refusal_class_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "CHANNEL_MISSING"):
                    raise TypeError()
                componentsschemas_slack_destination_refusal_class_type_3 = cast(
                    Literal["CHANNEL_MISSING"], data
                )
                if componentsschemas_slack_destination_refusal_class_type_3 != "CHANNEL_MISSING":
                    raise ValueError(
                        f"/components/schemas/SlackDestinationRefusalClass_type_3 must match const 'CHANNEL_MISSING', got '{componentsschemas_slack_destination_refusal_class_type_3}'"
                    )
                return componentsschemas_slack_destination_refusal_class_type_3
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "CREDENTIAL_REJECTED"):
                    raise TypeError()
                componentsschemas_slack_destination_refusal_class_type_4 = cast(
                    Literal["CREDENTIAL_REJECTED"], data
                )
                if (
                    componentsschemas_slack_destination_refusal_class_type_4
                    != "CREDENTIAL_REJECTED"
                ):
                    raise ValueError(
                        f"/components/schemas/SlackDestinationRefusalClass_type_4 must match const 'CREDENTIAL_REJECTED', got '{componentsschemas_slack_destination_refusal_class_type_4}'"
                    )
                return componentsschemas_slack_destination_refusal_class_type_4
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "APP_PERMISSION_MISSING"):
                    raise TypeError()
                componentsschemas_slack_destination_refusal_class_type_5 = cast(
                    Literal["APP_PERMISSION_MISSING"], data
                )
                if (
                    componentsschemas_slack_destination_refusal_class_type_5
                    != "APP_PERMISSION_MISSING"
                ):
                    raise ValueError(
                        f"/components/schemas/SlackDestinationRefusalClass_type_5 must match const 'APP_PERMISSION_MISSING', got '{componentsschemas_slack_destination_refusal_class_type_5}'"
                    )
                return componentsschemas_slack_destination_refusal_class_type_5
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "POSTING_RESTRICTED"):
                raise TypeError()
            componentsschemas_slack_destination_refusal_class_type_6 = cast(
                Literal["POSTING_RESTRICTED"], data
            )
            if componentsschemas_slack_destination_refusal_class_type_6 != "POSTING_RESTRICTED":
                raise ValueError(
                    f"/components/schemas/SlackDestinationRefusalClass_type_6 must match const 'POSTING_RESTRICTED', got '{componentsschemas_slack_destination_refusal_class_type_6}'"
                )
            return componentsschemas_slack_destination_refusal_class_type_6

        refusal = _parse_refusal(d.pop("refusal"))

        team_id = d.pop("team_id")

        slack_destination_refusal = cls(
            channel_id=channel_id,
            first_seen_at=first_seen_at,
            last_seen_at=last_seen_at,
            refusal=refusal,
            team_id=team_id,
        )

        slack_destination_refusal.additional_properties = d
        return slack_destination_refusal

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
