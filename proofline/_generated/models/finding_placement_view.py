from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.repeated_decline import RepeatedDecline
from ..types import UNSET, Unset

T = TypeVar("T", bound="FindingPlacementView")


@_attrs_define
class FindingPlacementView:
    """
    Attributes:
        placement (Literal['CHECK_ONLY'] | Literal['INLINE'] | Literal['WITHHELD']): Where the comment gate placed a
            finding. The placement is what the gate
             decided, not proof that a comment was posted.
        reason (str): Why the finding has this placement, in Proofline's own words.
        repeated_decline (None | RepeatedDecline | Unset): State of a repeated decline that kept this finding on the
            Check.
    """

    placement: Literal["CHECK_ONLY"] | Literal["INLINE"] | Literal["WITHHELD"]
    reason: str
    repeated_decline: None | RepeatedDecline | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        placement: Literal["CHECK_ONLY"] | Literal["INLINE"] | Literal["WITHHELD"]
        placement = self.placement

        reason = self.reason

        repeated_decline: None | str | Unset
        if isinstance(self.repeated_decline, Unset):
            repeated_decline = UNSET
        elif isinstance(self.repeated_decline, RepeatedDecline):
            repeated_decline = self.repeated_decline.value
        else:
            repeated_decline = self.repeated_decline

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "placement": placement,
                "reason": reason,
            }
        )
        if repeated_decline is not UNSET:
            field_dict["repeated_decline"] = repeated_decline

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_placement(
            data: object,
        ) -> Literal["CHECK_ONLY"] | Literal["INLINE"] | Literal["WITHHELD"]:
            try:
                if not (type(data) is str and data == "INLINE"):
                    raise TypeError()
                componentsschemas_finding_placement_type_0 = cast(Literal["INLINE"], data)
                if componentsschemas_finding_placement_type_0 != "INLINE":
                    raise ValueError(
                        f"/components/schemas/FindingPlacement_type_0 must match const 'INLINE', got '{componentsschemas_finding_placement_type_0}'"
                    )
                return componentsschemas_finding_placement_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "CHECK_ONLY"):
                    raise TypeError()
                componentsschemas_finding_placement_type_1 = cast(Literal["CHECK_ONLY"], data)
                if componentsschemas_finding_placement_type_1 != "CHECK_ONLY":
                    raise ValueError(
                        f"/components/schemas/FindingPlacement_type_1 must match const 'CHECK_ONLY', got '{componentsschemas_finding_placement_type_1}'"
                    )
                return componentsschemas_finding_placement_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "WITHHELD"):
                raise TypeError()
            componentsschemas_finding_placement_type_2 = cast(Literal["WITHHELD"], data)
            if componentsschemas_finding_placement_type_2 != "WITHHELD":
                raise ValueError(
                    f"/components/schemas/FindingPlacement_type_2 must match const 'WITHHELD', got '{componentsschemas_finding_placement_type_2}'"
                )
            return componentsschemas_finding_placement_type_2

        placement = _parse_placement(d.pop("placement"))

        reason = d.pop("reason")

        def _parse_repeated_decline(data: object) -> None | RepeatedDecline | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                repeated_decline_type_0 = RepeatedDecline(data)

                return repeated_decline_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | RepeatedDecline | Unset, data)

        repeated_decline = _parse_repeated_decline(d.pop("repeated_decline", UNSET))

        finding_placement_view = cls(
            placement=placement,
            reason=reason,
            repeated_decline=repeated_decline,
        )

        finding_placement_view.additional_properties = d
        return finding_placement_view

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
