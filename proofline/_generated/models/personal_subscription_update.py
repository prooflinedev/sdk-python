from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="PersonalSubscriptionUpdate")


@_attrs_define
class PersonalSubscriptionUpdate:
    """
    Attributes:
        level (Literal['ALL_ACTIVITY'] | Literal['IGNORE'] | Literal['PARTICIPATING']): The levels this API sets.
    """

    level: Literal["ALL_ACTIVITY"] | Literal["IGNORE"] | Literal["PARTICIPATING"]

    def to_dict(self) -> dict[str, Any]:
        level: Literal["ALL_ACTIVITY"] | Literal["IGNORE"] | Literal["PARTICIPATING"]
        level = self.level

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "level": level,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_level(
            data: object,
        ) -> Literal["ALL_ACTIVITY"] | Literal["IGNORE"] | Literal["PARTICIPATING"]:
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
            if not (type(data) is str and data == "IGNORE"):
                raise TypeError()
            componentsschemas_personal_subscription_level_type_2 = cast(Literal["IGNORE"], data)
            if componentsschemas_personal_subscription_level_type_2 != "IGNORE":
                raise ValueError(
                    f"/components/schemas/PersonalSubscriptionLevel_type_2 must match const 'IGNORE', got '{componentsschemas_personal_subscription_level_type_2}'"
                )
            return componentsschemas_personal_subscription_level_type_2

        level = _parse_level(d.pop("level"))

        personal_subscription_update = cls(
            level=level,
        )

        return personal_subscription_update
