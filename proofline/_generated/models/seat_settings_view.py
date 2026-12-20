from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.developer_seat_view import DeveloperSeatView
    from ..models.plan import Plan


T = TypeVar("T", bound="SeatSettingsView")


@_attrs_define
class SeatSettingsView:
    """
    Attributes:
        assigned_count (int):
        auto_assign_developer_seats (bool):
        default_organization_credits (bool): Whether a newly assigned seat may use organization credits.
        default_plan (str): The plan a newly assigned seat starts on.
        default_seat_microcredits (int):
        developers (list[DeveloperSeatView]):
        monthly_total_microcredits (int):
        payment_state (Literal['paid'] | Literal['required']): Whether the subscription can accept new seat charges.
        period_end (datetime.datetime):
        period_start (datetime.datetime):
        plans (list[Plan]): The plans a seat can be on.
        public_repository_seats (Literal['AUTOMATIC'] | Literal['MANUAL']): The organization's default for automatic
            seat assignment in public repositories.
        subscribed (bool): Whether seats have plans: the organization has a subscription that
             can still bill.
    """

    assigned_count: int
    auto_assign_developer_seats: bool
    default_organization_credits: bool
    default_plan: str
    default_seat_microcredits: int
    developers: list[DeveloperSeatView]
    monthly_total_microcredits: int
    payment_state: Literal["paid"] | Literal["required"]
    period_end: datetime.datetime
    period_start: datetime.datetime
    plans: list[Plan]
    public_repository_seats: Literal["AUTOMATIC"] | Literal["MANUAL"]
    subscribed: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        assigned_count = self.assigned_count

        auto_assign_developer_seats = self.auto_assign_developer_seats

        default_organization_credits = self.default_organization_credits

        default_plan = self.default_plan

        default_seat_microcredits = self.default_seat_microcredits

        developers = []
        for developers_item_data in self.developers:
            developers_item = developers_item_data.to_dict()
            developers.append(developers_item)

        monthly_total_microcredits = self.monthly_total_microcredits

        payment_state: Literal["paid"] | Literal["required"]
        payment_state = self.payment_state

        period_end = self.period_end.isoformat()

        period_start = self.period_start.isoformat()

        plans = []
        for plans_item_data in self.plans:
            plans_item = plans_item_data.to_dict()
            plans.append(plans_item)

        public_repository_seats: Literal["AUTOMATIC"] | Literal["MANUAL"]
        public_repository_seats = self.public_repository_seats

        subscribed = self.subscribed

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "assigned_count": assigned_count,
                "auto_assign_developer_seats": auto_assign_developer_seats,
                "default_organization_credits": default_organization_credits,
                "default_plan": default_plan,
                "default_seat_microcredits": default_seat_microcredits,
                "developers": developers,
                "monthly_total_microcredits": monthly_total_microcredits,
                "payment_state": payment_state,
                "period_end": period_end,
                "period_start": period_start,
                "plans": plans,
                "public_repository_seats": public_repository_seats,
                "subscribed": subscribed,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.developer_seat_view import DeveloperSeatView  # noqa: PLC0415
        from ..models.plan import Plan  # noqa: PLC0415

        d = dict(src_dict)
        assigned_count = d.pop("assigned_count")

        auto_assign_developer_seats = d.pop("auto_assign_developer_seats")

        default_organization_credits = d.pop("default_organization_credits")

        default_plan = d.pop("default_plan")

        default_seat_microcredits = d.pop("default_seat_microcredits")

        developers = []
        _developers = d.pop("developers")
        for developers_item_data in _developers:
            developers_item = DeveloperSeatView.from_dict(developers_item_data)

            developers.append(developers_item)

        monthly_total_microcredits = d.pop("monthly_total_microcredits")

        def _parse_payment_state(data: object) -> Literal["paid"] | Literal["required"]:
            try:
                if not (type(data) is str and data == "paid"):
                    raise TypeError()
                componentsschemas_seat_payment_state_type_0 = cast(Literal["paid"], data)
                if componentsschemas_seat_payment_state_type_0 != "paid":
                    raise ValueError(
                        f"/components/schemas/SeatPaymentState_type_0 must match const 'paid', got '{componentsschemas_seat_payment_state_type_0}'"
                    )
                return componentsschemas_seat_payment_state_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "required"):
                raise TypeError()
            componentsschemas_seat_payment_state_type_1 = cast(Literal["required"], data)
            if componentsschemas_seat_payment_state_type_1 != "required":
                raise ValueError(
                    f"/components/schemas/SeatPaymentState_type_1 must match const 'required', got '{componentsschemas_seat_payment_state_type_1}'"
                )
            return componentsschemas_seat_payment_state_type_1

        payment_state = _parse_payment_state(d.pop("payment_state"))

        period_end = datetime.datetime.fromisoformat(d.pop("period_end"))

        period_start = datetime.datetime.fromisoformat(d.pop("period_start"))

        plans = []
        _plans = d.pop("plans")
        for plans_item_data in _plans:
            plans_item = Plan.from_dict(plans_item_data)

            plans.append(plans_item)

        def _parse_public_repository_seats(
            data: object,
        ) -> Literal["AUTOMATIC"] | Literal["MANUAL"]:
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
            if not (type(data) is str and data == "MANUAL"):
                raise TypeError()
            componentsschemas_public_repository_seats_type_1 = cast(Literal["MANUAL"], data)
            if componentsschemas_public_repository_seats_type_1 != "MANUAL":
                raise ValueError(
                    f"/components/schemas/PublicRepositorySeats_type_1 must match const 'MANUAL', got '{componentsschemas_public_repository_seats_type_1}'"
                )
            return componentsschemas_public_repository_seats_type_1

        public_repository_seats = _parse_public_repository_seats(d.pop("public_repository_seats"))

        subscribed = d.pop("subscribed")

        seat_settings_view = cls(
            assigned_count=assigned_count,
            auto_assign_developer_seats=auto_assign_developer_seats,
            default_organization_credits=default_organization_credits,
            default_plan=default_plan,
            default_seat_microcredits=default_seat_microcredits,
            developers=developers,
            monthly_total_microcredits=monthly_total_microcredits,
            payment_state=payment_state,
            period_end=period_end,
            period_start=period_start,
            plans=plans,
            public_repository_seats=public_repository_seats,
            subscribed=subscribed,
        )

        seat_settings_view.additional_properties = d
        return seat_settings_view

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
