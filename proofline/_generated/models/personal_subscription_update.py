from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

from ..models.notification_kind_type_0 import NotificationKindType0
from ..types import UNSET, Unset

T = TypeVar("T", bound="PersonalSubscriptionUpdate")


@_attrs_define
class PersonalSubscriptionUpdate:
    """
    Attributes:
        level (Literal['ALL_ACTIVITY'] | Literal['CUSTOM'] | Literal['IGNORE'] | Literal['PARTICIPATING']): The levels
            this API sets.
        kinds (list[Literal['ANSWER_READY'] | Literal['CREDITS_LOW'] | Literal['DEPLOY_REGRESSION'] |
            Literal['EVIDENCE_RECHECK'] | Literal['FIX_OFFERED'] | Literal['FIX_RECHECK_FAILED'] |
            Literal['INTEGRATION_BROKEN'] | Literal['INVESTIGATION_RESULT'] | Literal['LATENT_RISK_FOUND'] |
            Literal['SETUP_TASK_OPENED'] | Literal['SPEND_LIMIT_REACHED'] | Literal['TOPUP_FAILED'] |
            Literal['TRIAL_ENDING'] | Literal['TRIAL_EXHAUSTED'] | Literal['WEEKLY_SUMMARY'] | NotificationKindType0] | None
            | Unset): The kinds a `CUSTOM` subscription keeps for a person who does not
             take part in the notice. Required at `CUSTOM` and refused at every
             other level. Each must be one the catalog lists as watched through
             the subject's kind.
    """

    level: (
        Literal["ALL_ACTIVITY"] | Literal["CUSTOM"] | Literal["IGNORE"] | Literal["PARTICIPATING"]
    )
    kinds: (
        list[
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
        ]
        | None
        | Unset
    ) = UNSET

    def to_dict(self) -> dict[str, Any]:
        level: (
            Literal["ALL_ACTIVITY"]
            | Literal["CUSTOM"]
            | Literal["IGNORE"]
            | Literal["PARTICIPATING"]
        )
        level = self.level

        kinds: (
            list[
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
            ]
            | None
            | Unset
        )
        if isinstance(self.kinds, Unset):
            kinds = UNSET
        elif isinstance(self.kinds, list):
            kinds = []
            for kinds_type_0_item_data in self.kinds:
                kinds_type_0_item: (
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
                if isinstance(kinds_type_0_item_data, NotificationKindType0):
                    kinds_type_0_item = kinds_type_0_item_data.value
                else:
                    kinds_type_0_item = kinds_type_0_item_data
                kinds.append(kinds_type_0_item)

        else:
            kinds = self.kinds

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "level": level,
            }
        )
        if kinds is not UNSET:
            field_dict["kinds"] = kinds

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_level(
            data: object,
        ) -> (
            Literal["ALL_ACTIVITY"]
            | Literal["CUSTOM"]
            | Literal["IGNORE"]
            | Literal["PARTICIPATING"]
        ):
            try:
                if not (type(data) is str and data == "PARTICIPATING"):
                    raise TypeError()
                componentsschemas_personal_subscription_level_type_0 = cast(
                    Literal["PARTICIPATING"], data
                )
                if componentsschemas_personal_subscription_level_type_0 != "PARTICIPATING":
                    raise ValueError(
                        f"/components/schemas/PersonalSubscriptionLevel_type_0 must match const 'PARTICIPATING', got '{componentsschemas_personal_subscription_level_type_0}'"
                    )
                return componentsschemas_personal_subscription_level_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "ALL_ACTIVITY"):
                    raise TypeError()
                componentsschemas_personal_subscription_level_type_1 = cast(
                    Literal["ALL_ACTIVITY"], data
                )
                if componentsschemas_personal_subscription_level_type_1 != "ALL_ACTIVITY":
                    raise ValueError(
                        f"/components/schemas/PersonalSubscriptionLevel_type_1 must match const 'ALL_ACTIVITY', got '{componentsschemas_personal_subscription_level_type_1}'"
                    )
                return componentsschemas_personal_subscription_level_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "CUSTOM"):
                    raise TypeError()
                componentsschemas_personal_subscription_level_type_2 = cast(Literal["CUSTOM"], data)
                if componentsschemas_personal_subscription_level_type_2 != "CUSTOM":
                    raise ValueError(
                        f"/components/schemas/PersonalSubscriptionLevel_type_2 must match const 'CUSTOM', got '{componentsschemas_personal_subscription_level_type_2}'"
                    )
                return componentsschemas_personal_subscription_level_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "IGNORE"):
                raise TypeError()
            componentsschemas_personal_subscription_level_type_3 = cast(Literal["IGNORE"], data)
            if componentsschemas_personal_subscription_level_type_3 != "IGNORE":
                raise ValueError(
                    f"/components/schemas/PersonalSubscriptionLevel_type_3 must match const 'IGNORE', got '{componentsschemas_personal_subscription_level_type_3}'"
                )
            return componentsschemas_personal_subscription_level_type_3

        level = _parse_level(d.pop("level"))

        def _parse_kinds(
            data: object,
        ) -> (
            list[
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
            ]
            | None
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                kinds_type_0 = []
                _kinds_type_0 = data
                for kinds_type_0_item_data in _kinds_type_0:

                    def _parse_kinds_type_0_item(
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
                            componentsschemas_notification_kind_type_3 = cast(
                                Literal["EVIDENCE_RECHECK"], data
                            )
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
                            componentsschemas_notification_kind_type_6 = cast(
                                Literal["CREDITS_LOW"], data
                            )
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
                            componentsschemas_notification_kind_type_8 = cast(
                                Literal["TOPUP_FAILED"], data
                            )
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
                            componentsschemas_notification_kind_type_9 = cast(
                                Literal["TRIAL_ENDING"], data
                            )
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
                            componentsschemas_notification_kind_type_10 = cast(
                                Literal["TRIAL_EXHAUSTED"], data
                            )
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
                            componentsschemas_notification_kind_type_11 = cast(
                                Literal["ANSWER_READY"], data
                            )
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
                            componentsschemas_notification_kind_type_13 = cast(
                                Literal["FIX_OFFERED"], data
                            )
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
                        componentsschemas_notification_kind_type_15 = cast(
                            Literal["WEEKLY_SUMMARY"], data
                        )
                        if componentsschemas_notification_kind_type_15 != "WEEKLY_SUMMARY":
                            raise ValueError(
                                f"/components/schemas/NotificationKind_type_15 must match const 'WEEKLY_SUMMARY', got '{componentsschemas_notification_kind_type_15}'"
                            )
                        return componentsschemas_notification_kind_type_15

                    kinds_type_0_item = _parse_kinds_type_0_item(kinds_type_0_item_data)

                    kinds_type_0.append(kinds_type_0_item)

                return kinds_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                list[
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
                ]
                | None
                | Unset,
                data,
            )

        kinds = _parse_kinds(d.pop("kinds", UNSET))

        personal_subscription_update = cls(
            level=level,
            kinds=kinds,
        )

        return personal_subscription_update
