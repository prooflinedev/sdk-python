from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

from ..models.notification_kind_type_0 import NotificationKindType0

T = TypeVar("T", bound="NotificationChoiceChange")


@_attrs_define
class NotificationChoiceChange:
    """A change to one kind's choice on one channel.

    Attributes:
        channel (Literal['EMAIL'] | Literal['INBOX']): Where a notice reaches a person.
        enabled (bool | None): The person's explicit choice, or null to drop it, so the kind and
             channel use its default again. Email defaults off.
             Required: a body that leaves it out is refused rather than read as a
             drop, which could undo an unsubscribe.
        kind (Literal['ANSWER_READY'] | Literal['CREDITS_LOW'] | Literal['DEPLOY_REGRESSION'] |
            Literal['EVIDENCE_RECHECK'] | Literal['FIX_OFFERED'] | Literal['FIX_RECHECK_FAILED'] |
            Literal['INTEGRATION_BROKEN'] | Literal['INVESTIGATION_RESULT'] | Literal['LATENT_RISK_FOUND'] |
            Literal['SETUP_TASK_OPENED'] | Literal['SPEND_LIMIT_REACHED'] | Literal['TOPUP_FAILED'] |
            Literal['TRIAL_ENDING'] | Literal['TRIAL_EXHAUSTED'] | Literal['WEEKLY_SUMMARY'] | NotificationKindType0): The
            kind of a notice. `TERRAFORM_REQUEST`, `TERRAFORM_OUTCOME` and
             `TERRAFORM_RETRY` are kept only for recorded Terraform requests.
    """

    channel: Literal["EMAIL"] | Literal["INBOX"]
    enabled: bool | None
    kind: (
        Literal["ANSWER_READY"]
        | Literal["CREDITS_LOW"]
        | Literal["DEPLOY_REGRESSION"]
        | Literal["EVIDENCE_RECHECK"]
        | Literal["FIX_OFFERED"]
        | Literal["FIX_RECHECK_FAILED"]
        | Literal["INTEGRATION_BROKEN"]
        | Literal["INVESTIGATION_RESULT"]
        | Literal["LATENT_RISK_FOUND"]
        | Literal["SETUP_TASK_OPENED"]
        | Literal["SPEND_LIMIT_REACHED"]
        | Literal["TOPUP_FAILED"]
        | Literal["TRIAL_ENDING"]
        | Literal["TRIAL_EXHAUSTED"]
        | Literal["WEEKLY_SUMMARY"]
        | NotificationKindType0
    )

    def to_dict(self) -> dict[str, Any]:
        channel: Literal["EMAIL"] | Literal["INBOX"]
        channel = self.channel

        enabled: bool | None
        enabled = self.enabled

        kind: (
            Literal["ANSWER_READY"]
            | Literal["CREDITS_LOW"]
            | Literal["DEPLOY_REGRESSION"]
            | Literal["EVIDENCE_RECHECK"]
            | Literal["FIX_OFFERED"]
            | Literal["FIX_RECHECK_FAILED"]
            | Literal["INTEGRATION_BROKEN"]
            | Literal["INVESTIGATION_RESULT"]
            | Literal["LATENT_RISK_FOUND"]
            | Literal["SETUP_TASK_OPENED"]
            | Literal["SPEND_LIMIT_REACHED"]
            | Literal["TOPUP_FAILED"]
            | Literal["TRIAL_ENDING"]
            | Literal["TRIAL_EXHAUSTED"]
            | Literal["WEEKLY_SUMMARY"]
            | str
        )
        if isinstance(self.kind, NotificationKindType0):
            kind = self.kind.value
        else:
            kind = self.kind

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "channel": channel,
                "enabled": enabled,
                "kind": kind,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_channel(data: object) -> Literal["EMAIL"] | Literal["INBOX"]:
            try:
                if not (type(data) is str and data == "INBOX"):
                    raise TypeError()
                componentsschemas_notification_channel_type_0 = cast(Literal["INBOX"], data)
                if componentsschemas_notification_channel_type_0 != "INBOX":
                    raise ValueError(
                        f"/components/schemas/NotificationChannel_type_0 must match const 'INBOX', got '{componentsschemas_notification_channel_type_0}'"
                    )
                return componentsschemas_notification_channel_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "EMAIL"):
                raise TypeError()
            componentsschemas_notification_channel_type_1 = cast(Literal["EMAIL"], data)
            if componentsschemas_notification_channel_type_1 != "EMAIL":
                raise ValueError(
                    f"/components/schemas/NotificationChannel_type_1 must match const 'EMAIL', got '{componentsschemas_notification_channel_type_1}'"
                )
            return componentsschemas_notification_channel_type_1

        channel = _parse_channel(d.pop("channel"))

        def _parse_enabled(data: object) -> bool | None:
            if data is None:
                return data
            return cast(bool | None, data)

        enabled = _parse_enabled(d.pop("enabled"))

        def _parse_kind(
            data: object,
        ) -> (
            Literal["ANSWER_READY"]
            | Literal["CREDITS_LOW"]
            | Literal["DEPLOY_REGRESSION"]
            | Literal["EVIDENCE_RECHECK"]
            | Literal["FIX_OFFERED"]
            | Literal["FIX_RECHECK_FAILED"]
            | Literal["INTEGRATION_BROKEN"]
            | Literal["INVESTIGATION_RESULT"]
            | Literal["LATENT_RISK_FOUND"]
            | Literal["SETUP_TASK_OPENED"]
            | Literal["SPEND_LIMIT_REACHED"]
            | Literal["TOPUP_FAILED"]
            | Literal["TRIAL_ENDING"]
            | Literal["TRIAL_EXHAUSTED"]
            | Literal["WEEKLY_SUMMARY"]
            | NotificationKindType0
        ):
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_notification_kind_type_0 = NotificationKindType0(data)

                return componentsschemas_notification_kind_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "DEPLOY_REGRESSION"):
                    raise TypeError()
                componentsschemas_notification_kind_type_1 = cast(
                    Literal["DEPLOY_REGRESSION"], data
                )
                if componentsschemas_notification_kind_type_1 != "DEPLOY_REGRESSION":
                    raise ValueError(
                        f"/components/schemas/NotificationKind_type_1 must match const 'DEPLOY_REGRESSION', got '{componentsschemas_notification_kind_type_1}'"
                    )
                return componentsschemas_notification_kind_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "INVESTIGATION_RESULT"):
                    raise TypeError()
                componentsschemas_notification_kind_type_2 = cast(
                    Literal["INVESTIGATION_RESULT"], data
                )
                if componentsschemas_notification_kind_type_2 != "INVESTIGATION_RESULT":
                    raise ValueError(
                        f"/components/schemas/NotificationKind_type_2 must match const 'INVESTIGATION_RESULT', got '{componentsschemas_notification_kind_type_2}'"
                    )
                return componentsschemas_notification_kind_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "EVIDENCE_RECHECK"):
                    raise TypeError()
                componentsschemas_notification_kind_type_3 = cast(Literal["EVIDENCE_RECHECK"], data)
                if componentsschemas_notification_kind_type_3 != "EVIDENCE_RECHECK":
                    raise ValueError(
                        f"/components/schemas/NotificationKind_type_3 must match const 'EVIDENCE_RECHECK', got '{componentsschemas_notification_kind_type_3}'"
                    )
                return componentsschemas_notification_kind_type_3
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "SETUP_TASK_OPENED"):
                    raise TypeError()
                componentsschemas_notification_kind_type_4 = cast(
                    Literal["SETUP_TASK_OPENED"], data
                )
                if componentsschemas_notification_kind_type_4 != "SETUP_TASK_OPENED":
                    raise ValueError(
                        f"/components/schemas/NotificationKind_type_4 must match const 'SETUP_TASK_OPENED', got '{componentsschemas_notification_kind_type_4}'"
                    )
                return componentsschemas_notification_kind_type_4
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "INTEGRATION_BROKEN"):
                    raise TypeError()
                componentsschemas_notification_kind_type_5 = cast(
                    Literal["INTEGRATION_BROKEN"], data
                )
                if componentsschemas_notification_kind_type_5 != "INTEGRATION_BROKEN":
                    raise ValueError(
                        f"/components/schemas/NotificationKind_type_5 must match const 'INTEGRATION_BROKEN', got '{componentsschemas_notification_kind_type_5}'"
                    )
                return componentsschemas_notification_kind_type_5
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "CREDITS_LOW"):
                    raise TypeError()
                componentsschemas_notification_kind_type_6 = cast(Literal["CREDITS_LOW"], data)
                if componentsschemas_notification_kind_type_6 != "CREDITS_LOW":
                    raise ValueError(
                        f"/components/schemas/NotificationKind_type_6 must match const 'CREDITS_LOW', got '{componentsschemas_notification_kind_type_6}'"
                    )
                return componentsschemas_notification_kind_type_6
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "SPEND_LIMIT_REACHED"):
                    raise TypeError()
                componentsschemas_notification_kind_type_7 = cast(
                    Literal["SPEND_LIMIT_REACHED"], data
                )
                if componentsschemas_notification_kind_type_7 != "SPEND_LIMIT_REACHED":
                    raise ValueError(
                        f"/components/schemas/NotificationKind_type_7 must match const 'SPEND_LIMIT_REACHED', got '{componentsschemas_notification_kind_type_7}'"
                    )
                return componentsschemas_notification_kind_type_7
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "TOPUP_FAILED"):
                    raise TypeError()
                componentsschemas_notification_kind_type_8 = cast(Literal["TOPUP_FAILED"], data)
                if componentsschemas_notification_kind_type_8 != "TOPUP_FAILED":
                    raise ValueError(
                        f"/components/schemas/NotificationKind_type_8 must match const 'TOPUP_FAILED', got '{componentsschemas_notification_kind_type_8}'"
                    )
                return componentsschemas_notification_kind_type_8
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "TRIAL_ENDING"):
                    raise TypeError()
                componentsschemas_notification_kind_type_9 = cast(Literal["TRIAL_ENDING"], data)
                if componentsschemas_notification_kind_type_9 != "TRIAL_ENDING":
                    raise ValueError(
                        f"/components/schemas/NotificationKind_type_9 must match const 'TRIAL_ENDING', got '{componentsschemas_notification_kind_type_9}'"
                    )
                return componentsschemas_notification_kind_type_9
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "TRIAL_EXHAUSTED"):
                    raise TypeError()
                componentsschemas_notification_kind_type_10 = cast(Literal["TRIAL_EXHAUSTED"], data)
                if componentsschemas_notification_kind_type_10 != "TRIAL_EXHAUSTED":
                    raise ValueError(
                        f"/components/schemas/NotificationKind_type_10 must match const 'TRIAL_EXHAUSTED', got '{componentsschemas_notification_kind_type_10}'"
                    )
                return componentsschemas_notification_kind_type_10
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "ANSWER_READY"):
                    raise TypeError()
                componentsschemas_notification_kind_type_11 = cast(Literal["ANSWER_READY"], data)
                if componentsschemas_notification_kind_type_11 != "ANSWER_READY":
                    raise ValueError(
                        f"/components/schemas/NotificationKind_type_11 must match const 'ANSWER_READY', got '{componentsschemas_notification_kind_type_11}'"
                    )
                return componentsschemas_notification_kind_type_11
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "LATENT_RISK_FOUND"):
                    raise TypeError()
                componentsschemas_notification_kind_type_12 = cast(
                    Literal["LATENT_RISK_FOUND"], data
                )
                if componentsschemas_notification_kind_type_12 != "LATENT_RISK_FOUND":
                    raise ValueError(
                        f"/components/schemas/NotificationKind_type_12 must match const 'LATENT_RISK_FOUND', got '{componentsschemas_notification_kind_type_12}'"
                    )
                return componentsschemas_notification_kind_type_12
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "FIX_OFFERED"):
                    raise TypeError()
                componentsschemas_notification_kind_type_13 = cast(Literal["FIX_OFFERED"], data)
                if componentsschemas_notification_kind_type_13 != "FIX_OFFERED":
                    raise ValueError(
                        f"/components/schemas/NotificationKind_type_13 must match const 'FIX_OFFERED', got '{componentsschemas_notification_kind_type_13}'"
                    )
                return componentsschemas_notification_kind_type_13
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "FIX_RECHECK_FAILED"):
                    raise TypeError()
                componentsschemas_notification_kind_type_14 = cast(
                    Literal["FIX_RECHECK_FAILED"], data
                )
                if componentsschemas_notification_kind_type_14 != "FIX_RECHECK_FAILED":
                    raise ValueError(
                        f"/components/schemas/NotificationKind_type_14 must match const 'FIX_RECHECK_FAILED', got '{componentsschemas_notification_kind_type_14}'"
                    )
                return componentsschemas_notification_kind_type_14
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "WEEKLY_SUMMARY"):
                raise TypeError()
            componentsschemas_notification_kind_type_15 = cast(Literal["WEEKLY_SUMMARY"], data)
            if componentsschemas_notification_kind_type_15 != "WEEKLY_SUMMARY":
                raise ValueError(
                    f"/components/schemas/NotificationKind_type_15 must match const 'WEEKLY_SUMMARY', got '{componentsschemas_notification_kind_type_15}'"
                )
            return componentsschemas_notification_kind_type_15

        kind = _parse_kind(d.pop("kind"))

        notification_choice_change = cls(
            channel=channel,
            enabled=enabled,
            kind=kind,
        )

        return notification_choice_change
