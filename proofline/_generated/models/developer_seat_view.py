from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.developer_identity import DeveloperIdentity


T = TypeVar("T", bound="DeveloperSeatView")


@_attrs_define
class DeveloperSeatView:
    """
    Attributes:
        assigned (bool):
        bot (bool): A GitHub bot account, such as a coding agent's or an App's. Bots are
             listed after people. Outside the registered Demo Controller seat, an
             administrator seats a bot only to review its pull requests. Absent
             for a person.
        consumed_microcredits (int): Everything this person's reviews cost this month, whoever paid.
        developer (DeveloperIdentity): A developer's provider identity on the API.
        github_user_id (int): GitHub's user ID for a GitHub developer. For a developer of another
             provider it is Proofline's own seat number, which no provider knows.
        last_seen_at (datetime.datetime):
        monthly_microcredits (int):
        organization_credits (bool): Whether this person's reviews continue on the organization's balance
             once their plan's credits are used up.
        organization_used_microcredits (int): The part of `consumed_microcredits` the organization's shared balance
             paid.
        own_key_used_microcredits (int): Tariff-equivalent usage on the organization's own provider keys.
        plan_used_microcredits (int): What this person's reviews have cost against their plan this month.
        publish_in_shadow_mode (bool): Publish this seat's pull or merge request reviews while organization shadow mode
            is on.
        trial_used_microcredits (int): The part the hosted trial paid: the free-review grants keyed to this
             person's debits. It is in neither the plan's nor the shared balance's
             share.
        avatar_url (None | str | Unset):
        display_name (None | str | Unset):
        effective_plan (None | str | Unset): The plan in force this month. It differs from `plan` only while a
             downgrade waits for renewal.
        github_login (None | str | Unset): Set for a GitHub developer only.
        login (None | str | Unset): The login on the developer's provider, for display.
        paid_plan (None | str | Unset): The dearest plan this month is already paid at for this person, with
             or without a seat now. A seat or plan change owes only what exceeds
             it. Absent when nothing is paid for this person this month.
        plan (None | str | Unset): The seat's plan id. Absent for a seat without a plan: one that is not
             assigned, or any seat of an organization with no subscription.
        plan_allowance_microcredits (int | None | Unset): The plan credits this person has this month. A seat that
            started, or
             moved to a dearer plan, during the month has credits for the days
             left. Absent for a seat without a plan.
        plan_effective_at (datetime.datetime | None | Unset): When `plan` takes over from `effective_plan`. Absent when
            they agree.
    """

    assigned: bool
    bot: bool
    consumed_microcredits: int
    developer: DeveloperIdentity
    github_user_id: int
    last_seen_at: datetime.datetime
    monthly_microcredits: int
    organization_credits: bool
    organization_used_microcredits: int
    own_key_used_microcredits: int
    plan_used_microcredits: int
    publish_in_shadow_mode: bool
    trial_used_microcredits: int
    avatar_url: None | str | Unset = UNSET
    display_name: None | str | Unset = UNSET
    effective_plan: None | str | Unset = UNSET
    github_login: None | str | Unset = UNSET
    login: None | str | Unset = UNSET
    paid_plan: None | str | Unset = UNSET
    plan: None | str | Unset = UNSET
    plan_allowance_microcredits: int | None | Unset = UNSET
    plan_effective_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        assigned = self.assigned

        bot = self.bot

        consumed_microcredits = self.consumed_microcredits

        developer = self.developer.to_dict()

        github_user_id = self.github_user_id

        last_seen_at = self.last_seen_at.isoformat()

        monthly_microcredits = self.monthly_microcredits

        organization_credits = self.organization_credits

        organization_used_microcredits = self.organization_used_microcredits

        own_key_used_microcredits = self.own_key_used_microcredits

        plan_used_microcredits = self.plan_used_microcredits

        publish_in_shadow_mode = self.publish_in_shadow_mode

        trial_used_microcredits = self.trial_used_microcredits

        avatar_url: None | str | Unset
        if isinstance(self.avatar_url, Unset):
            avatar_url = UNSET
        else:
            avatar_url = self.avatar_url

        display_name: None | str | Unset
        if isinstance(self.display_name, Unset):
            display_name = UNSET
        else:
            display_name = self.display_name

        effective_plan: None | str | Unset
        if isinstance(self.effective_plan, Unset):
            effective_plan = UNSET
        else:
            effective_plan = self.effective_plan

        github_login: None | str | Unset
        if isinstance(self.github_login, Unset):
            github_login = UNSET
        else:
            github_login = self.github_login

        login: None | str | Unset
        if isinstance(self.login, Unset):
            login = UNSET
        else:
            login = self.login

        paid_plan: None | str | Unset
        if isinstance(self.paid_plan, Unset):
            paid_plan = UNSET
        else:
            paid_plan = self.paid_plan

        plan: None | str | Unset
        if isinstance(self.plan, Unset):
            plan = UNSET
        else:
            plan = self.plan

        plan_allowance_microcredits: int | None | Unset
        if isinstance(self.plan_allowance_microcredits, Unset):
            plan_allowance_microcredits = UNSET
        else:
            plan_allowance_microcredits = self.plan_allowance_microcredits

        plan_effective_at: None | str | Unset
        if isinstance(self.plan_effective_at, Unset):
            plan_effective_at = UNSET
        elif isinstance(self.plan_effective_at, datetime.datetime):
            plan_effective_at = self.plan_effective_at.isoformat()
        else:
            plan_effective_at = self.plan_effective_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "assigned": assigned,
                "bot": bot,
                "consumed_microcredits": consumed_microcredits,
                "developer": developer,
                "github_user_id": github_user_id,
                "last_seen_at": last_seen_at,
                "monthly_microcredits": monthly_microcredits,
                "organization_credits": organization_credits,
                "organization_used_microcredits": organization_used_microcredits,
                "own_key_used_microcredits": own_key_used_microcredits,
                "plan_used_microcredits": plan_used_microcredits,
                "publish_in_shadow_mode": publish_in_shadow_mode,
                "trial_used_microcredits": trial_used_microcredits,
            }
        )
        if avatar_url is not UNSET:
            field_dict["avatar_url"] = avatar_url
        if display_name is not UNSET:
            field_dict["display_name"] = display_name
        if effective_plan is not UNSET:
            field_dict["effective_plan"] = effective_plan
        if github_login is not UNSET:
            field_dict["github_login"] = github_login
        if login is not UNSET:
            field_dict["login"] = login
        if paid_plan is not UNSET:
            field_dict["paid_plan"] = paid_plan
        if plan is not UNSET:
            field_dict["plan"] = plan
        if plan_allowance_microcredits is not UNSET:
            field_dict["plan_allowance_microcredits"] = plan_allowance_microcredits
        if plan_effective_at is not UNSET:
            field_dict["plan_effective_at"] = plan_effective_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.developer_identity import DeveloperIdentity  # noqa: PLC0415

        d = dict(src_dict)
        assigned = d.pop("assigned")

        bot = d.pop("bot")

        consumed_microcredits = d.pop("consumed_microcredits")

        developer = DeveloperIdentity.from_dict(d.pop("developer"))

        github_user_id = d.pop("github_user_id")

        last_seen_at = datetime.datetime.fromisoformat(d.pop("last_seen_at"))

        monthly_microcredits = d.pop("monthly_microcredits")

        organization_credits = d.pop("organization_credits")

        organization_used_microcredits = d.pop("organization_used_microcredits")

        own_key_used_microcredits = d.pop("own_key_used_microcredits")

        plan_used_microcredits = d.pop("plan_used_microcredits")

        publish_in_shadow_mode = d.pop("publish_in_shadow_mode")

        trial_used_microcredits = d.pop("trial_used_microcredits")

        def _parse_avatar_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        avatar_url = _parse_avatar_url(d.pop("avatar_url", UNSET))

        def _parse_display_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        display_name = _parse_display_name(d.pop("display_name", UNSET))

        def _parse_effective_plan(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        effective_plan = _parse_effective_plan(d.pop("effective_plan", UNSET))

        def _parse_github_login(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        github_login = _parse_github_login(d.pop("github_login", UNSET))

        def _parse_login(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        login = _parse_login(d.pop("login", UNSET))

        def _parse_paid_plan(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        paid_plan = _parse_paid_plan(d.pop("paid_plan", UNSET))

        def _parse_plan(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        plan = _parse_plan(d.pop("plan", UNSET))

        def _parse_plan_allowance_microcredits(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        plan_allowance_microcredits = _parse_plan_allowance_microcredits(
            d.pop("plan_allowance_microcredits", UNSET)
        )

        def _parse_plan_effective_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                plan_effective_at_type_0 = datetime.datetime.fromisoformat(data)

                return plan_effective_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        plan_effective_at = _parse_plan_effective_at(d.pop("plan_effective_at", UNSET))

        developer_seat_view = cls(
            assigned=assigned,
            bot=bot,
            consumed_microcredits=consumed_microcredits,
            developer=developer,
            github_user_id=github_user_id,
            last_seen_at=last_seen_at,
            monthly_microcredits=monthly_microcredits,
            organization_credits=organization_credits,
            organization_used_microcredits=organization_used_microcredits,
            own_key_used_microcredits=own_key_used_microcredits,
            plan_used_microcredits=plan_used_microcredits,
            publish_in_shadow_mode=publish_in_shadow_mode,
            trial_used_microcredits=trial_used_microcredits,
            avatar_url=avatar_url,
            display_name=display_name,
            effective_plan=effective_plan,
            github_login=github_login,
            login=login,
            paid_plan=paid_plan,
            plan=plan,
            plan_allowance_microcredits=plan_allowance_microcredits,
            plan_effective_at=plan_effective_at,
        )

        developer_seat_view.additional_properties = d
        return developer_seat_view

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
