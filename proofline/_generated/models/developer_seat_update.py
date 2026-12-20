from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.developer_identity import DeveloperIdentity


T = TypeVar("T", bound="DeveloperSeatUpdate")


@_attrs_define
class DeveloperSeatUpdate:
    """
    Attributes:
        assigned (bool):
        developer (DeveloperIdentity | None | Unset): The developer's provider identity, as the seats view returns it.
        github_user_id (int | None | Unset): A GitHub developer's user ID. Send this or `developer`, never both.
        monthly_microcredits (int | None | Unset): Omit to use the organization default on assignment, or retain an
             existing allocation when the seat assignment does not change. A seat
             with a plan takes its plan's credits instead.
        organization_credits (bool | None | Unset): Omit to give a newly assigned seat the organization's default, or to
             keep the seat's setting.
        plan (None | str | Unset): One of the plan ids in the seats view. Omit to start a newly assigned
             seat on the organization's default plan, or to keep the seat's plan.
             Refused for an organization with no subscription.
        publish_in_shadow_mode (bool | None | Unset): Omit to keep the exception. Removing the seat clears it.
    """

    assigned: bool
    developer: DeveloperIdentity | None | Unset = UNSET
    github_user_id: int | None | Unset = UNSET
    monthly_microcredits: int | None | Unset = UNSET
    organization_credits: bool | None | Unset = UNSET
    plan: None | str | Unset = UNSET
    publish_in_shadow_mode: bool | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.developer_identity import DeveloperIdentity  # noqa: PLC0415

        assigned = self.assigned

        developer: dict[str, Any] | None | Unset
        if isinstance(self.developer, Unset):
            developer = UNSET
        elif isinstance(self.developer, DeveloperIdentity):
            developer = self.developer.to_dict()
        else:
            developer = self.developer

        github_user_id: int | None | Unset
        if isinstance(self.github_user_id, Unset):
            github_user_id = UNSET
        else:
            github_user_id = self.github_user_id

        monthly_microcredits: int | None | Unset
        if isinstance(self.monthly_microcredits, Unset):
            monthly_microcredits = UNSET
        else:
            monthly_microcredits = self.monthly_microcredits

        organization_credits: bool | None | Unset
        if isinstance(self.organization_credits, Unset):
            organization_credits = UNSET
        else:
            organization_credits = self.organization_credits

        plan: None | str | Unset
        if isinstance(self.plan, Unset):
            plan = UNSET
        else:
            plan = self.plan

        publish_in_shadow_mode: bool | None | Unset
        if isinstance(self.publish_in_shadow_mode, Unset):
            publish_in_shadow_mode = UNSET
        else:
            publish_in_shadow_mode = self.publish_in_shadow_mode

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "assigned": assigned,
            }
        )
        if developer is not UNSET:
            field_dict["developer"] = developer
        if github_user_id is not UNSET:
            field_dict["github_user_id"] = github_user_id
        if monthly_microcredits is not UNSET:
            field_dict["monthly_microcredits"] = monthly_microcredits
        if organization_credits is not UNSET:
            field_dict["organization_credits"] = organization_credits
        if plan is not UNSET:
            field_dict["plan"] = plan
        if publish_in_shadow_mode is not UNSET:
            field_dict["publish_in_shadow_mode"] = publish_in_shadow_mode

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.developer_identity import DeveloperIdentity  # noqa: PLC0415

        d = dict(src_dict)
        assigned = d.pop("assigned")

        def _parse_developer(data: object) -> DeveloperIdentity | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                developer_type_0 = DeveloperIdentity.from_dict(data)

                return developer_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DeveloperIdentity | None | Unset, data)

        developer = _parse_developer(d.pop("developer", UNSET))

        def _parse_github_user_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        github_user_id = _parse_github_user_id(d.pop("github_user_id", UNSET))

        def _parse_monthly_microcredits(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        monthly_microcredits = _parse_monthly_microcredits(d.pop("monthly_microcredits", UNSET))

        def _parse_organization_credits(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        organization_credits = _parse_organization_credits(d.pop("organization_credits", UNSET))

        def _parse_plan(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        plan = _parse_plan(d.pop("plan", UNSET))

        def _parse_publish_in_shadow_mode(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        publish_in_shadow_mode = _parse_publish_in_shadow_mode(
            d.pop("publish_in_shadow_mode", UNSET)
        )

        developer_seat_update = cls(
            assigned=assigned,
            developer=developer,
            github_user_id=github_user_id,
            monthly_microcredits=monthly_microcredits,
            organization_credits=organization_credits,
            plan=plan,
            publish_in_shadow_mode=publish_in_shadow_mode,
        )

        return developer_seat_update
