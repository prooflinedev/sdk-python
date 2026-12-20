from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.developer_seat_update import DeveloperSeatUpdate


T = TypeVar("T", bound="SeatSettingsUpdate")


@_attrs_define
class SeatSettingsUpdate:
    """
    Attributes:
        developers (list[DeveloperSeatUpdate]):
        default_organization_credits (bool | None | Unset):
        default_plan (None | str | Unset):
        default_seat_microcredits (int | None | Unset):
        public_repository_seats (Literal['AUTOMATIC'] | Literal['MANUAL'] | None | Unset): Omit to keep the
            organization's choice.
    """

    developers: list[DeveloperSeatUpdate]
    default_organization_credits: bool | None | Unset = UNSET
    default_plan: None | str | Unset = UNSET
    default_seat_microcredits: int | None | Unset = UNSET
    public_repository_seats: Literal["AUTOMATIC"] | Literal["MANUAL"] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        developers = []
        for developers_item_data in self.developers:
            developers_item = developers_item_data.to_dict()
            developers.append(developers_item)

        default_organization_credits: bool | None | Unset
        if isinstance(self.default_organization_credits, Unset):
            default_organization_credits = UNSET
        else:
            default_organization_credits = self.default_organization_credits

        default_plan: None | str | Unset
        if isinstance(self.default_plan, Unset):
            default_plan = UNSET
        else:
            default_plan = self.default_plan

        default_seat_microcredits: int | None | Unset
        if isinstance(self.default_seat_microcredits, Unset):
            default_seat_microcredits = UNSET
        else:
            default_seat_microcredits = self.default_seat_microcredits

        public_repository_seats: Literal["AUTOMATIC"] | Literal["MANUAL"] | None | Unset
        if isinstance(self.public_repository_seats, Unset):
            public_repository_seats = UNSET
        else:
            public_repository_seats = self.public_repository_seats

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "developers": developers,
            }
        )
        if default_organization_credits is not UNSET:
            field_dict["default_organization_credits"] = default_organization_credits
        if default_plan is not UNSET:
            field_dict["default_plan"] = default_plan
        if default_seat_microcredits is not UNSET:
            field_dict["default_seat_microcredits"] = default_seat_microcredits
        if public_repository_seats is not UNSET:
            field_dict["public_repository_seats"] = public_repository_seats

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.developer_seat_update import DeveloperSeatUpdate  # noqa: PLC0415

        d = dict(src_dict)
        developers = []
        _developers = d.pop("developers")
        for developers_item_data in _developers:
            developers_item = DeveloperSeatUpdate.from_dict(developers_item_data)

            developers.append(developers_item)

        def _parse_default_organization_credits(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        default_organization_credits = _parse_default_organization_credits(
            d.pop("default_organization_credits", UNSET)
        )

        def _parse_default_plan(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        default_plan = _parse_default_plan(d.pop("default_plan", UNSET))

        def _parse_default_seat_microcredits(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        default_seat_microcredits = _parse_default_seat_microcredits(
            d.pop("default_seat_microcredits", UNSET)
        )

        def _parse_public_repository_seats(
            data: object,
        ) -> Literal["AUTOMATIC"] | Literal["MANUAL"] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not (type(data) is str and data == "AUTOMATIC"):
                    raise TypeError()
                componentsschemas_public_repository_seats_type_0 = cast(Literal["AUTOMATIC"], data)
                if componentsschemas_public_repository_seats_type_0 != "AUTOMATIC":
                    raise ValueError(
                        f"/components/schemas/PublicRepositorySeats_type_0 must match const 'AUTOMATIC', got '{componentsschemas_public_repository_seats_type_0}'"
                    )
                return componentsschemas_public_repository_seats_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "MANUAL"):
                    raise TypeError()
                componentsschemas_public_repository_seats_type_1 = cast(Literal["MANUAL"], data)
                if componentsschemas_public_repository_seats_type_1 != "MANUAL":
                    raise ValueError(
                        f"/components/schemas/PublicRepositorySeats_type_1 must match const 'MANUAL', got '{componentsschemas_public_repository_seats_type_1}'"
                    )
                return componentsschemas_public_repository_seats_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Literal["AUTOMATIC"] | Literal["MANUAL"] | None | Unset, data)

        public_repository_seats = _parse_public_repository_seats(
            d.pop("public_repository_seats", UNSET)
        )

        seat_settings_update = cls(
            developers=developers,
            default_organization_credits=default_organization_credits,
            default_plan=default_plan,
            default_seat_microcredits=default_seat_microcredits,
            public_repository_seats=public_repository_seats,
        )

        return seat_settings_update
