from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.audit_cadence_firing_view import AuditCadenceFiringView


T = TypeVar("T", bound="AuditCadenceMutationView")


@_attrs_define
class AuditCadenceMutationView:
    """Configuration receipt returned by cadence create and update. Always
    includes the saved configuration; includes repository-derived history only
    when the caller holds repository-read authority on the cadence's
    repository, omitting history fields with `history_access: WITHHELD`
    otherwise.

       Attributes:
           baseline_review_id (UUID): The whole-repository review the cadence's first refresh relates to.
           branch (str):
           cadence (Literal['PUSH']): When a cadence fires. There is one cadence today.
           config_digest (str): SHA-256 of the configuration, which the audit trail records.
           created_at (datetime.datetime):
           enabled (bool):
           history_access (Literal['INCLUDED'] | Literal['WITHHELD']): Whether repository-derived cadence history is
               included in a mutation
                readback or withheld because the caller lacks repository-read authority.
           id (UUID):
           interval_minutes (int): Effective refresh interval in minutes.
           monthly_budget_credits (int):
           refresh_budget_credits (int):
           repository_full_name (str): Current display metadata of the repository.
           repository_id (UUID):
           updated_at (datetime.datetime):
           authorized_by_login (None | str | Unset): The administrator whose change each firing names, by their current
                login, or absent when that account was deleted.
           created_by_login (None | str | Unset): The original creator's current login, distinct from the latest sponsor.
           created_by_platform_tier (None | str | Unset): Platform tier recorded when the cadence was created, if any.
           firings (list[AuditCadenceFiringView] | None | Unset): The newest firings, newest first; omitted when
               `history_access` is
                `WITHHELD`.
           head_pushed_at (datetime.datetime | None | Unset): When the push that recorded `head_sha` arrived; `null` before
               the first
                push or after deletion when `history_access` is `INCLUDED`, and omitted
                when `WITHHELD`.
           head_sha (None | str | Unset): The newest head a push to the branch recorded; `null` before the first
                push or after deletion when `history_access` is `INCLUDED`, and omitted
                when `WITHHELD`.
           month_budget_credits (int | None | Unset): What this UTC month's refreshes were given; omitted when
                `history_access` is `WITHHELD`.
    """

    baseline_review_id: UUID
    branch: str
    cadence: Literal["PUSH"]
    config_digest: str
    created_at: datetime.datetime
    enabled: bool
    history_access: Literal["INCLUDED"] | Literal["WITHHELD"]
    id: UUID
    interval_minutes: int
    monthly_budget_credits: int
    refresh_budget_credits: int
    repository_full_name: str
    repository_id: UUID
    updated_at: datetime.datetime
    authorized_by_login: None | str | Unset = UNSET
    created_by_login: None | str | Unset = UNSET
    created_by_platform_tier: None | str | Unset = UNSET
    firings: list[AuditCadenceFiringView] | None | Unset = UNSET
    head_pushed_at: datetime.datetime | None | Unset = UNSET
    head_sha: None | str | Unset = UNSET
    month_budget_credits: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        baseline_review_id = str(self.baseline_review_id)

        branch = self.branch

        cadence: Literal["PUSH"]
        cadence = self.cadence

        config_digest = self.config_digest

        created_at = self.created_at.isoformat()

        enabled = self.enabled

        history_access: Literal["INCLUDED"] | Literal["WITHHELD"]
        history_access = self.history_access

        id = str(self.id)

        interval_minutes = self.interval_minutes

        monthly_budget_credits = self.monthly_budget_credits

        refresh_budget_credits = self.refresh_budget_credits

        repository_full_name = self.repository_full_name

        repository_id = str(self.repository_id)

        updated_at = self.updated_at.isoformat()

        authorized_by_login: None | str | Unset
        if isinstance(self.authorized_by_login, Unset):
            authorized_by_login = UNSET
        else:
            authorized_by_login = self.authorized_by_login

        created_by_login: None | str | Unset
        if isinstance(self.created_by_login, Unset):
            created_by_login = UNSET
        else:
            created_by_login = self.created_by_login

        created_by_platform_tier: None | str | Unset
        if isinstance(self.created_by_platform_tier, Unset):
            created_by_platform_tier = UNSET
        else:
            created_by_platform_tier = self.created_by_platform_tier

        firings: list[dict[str, Any]] | None | Unset
        if isinstance(self.firings, Unset):
            firings = UNSET
        elif isinstance(self.firings, list):
            firings = []
            for firings_type_0_item_data in self.firings:
                firings_type_0_item = firings_type_0_item_data.to_dict()
                firings.append(firings_type_0_item)

        else:
            firings = self.firings

        head_pushed_at: None | str | Unset
        if isinstance(self.head_pushed_at, Unset):
            head_pushed_at = UNSET
        elif isinstance(self.head_pushed_at, datetime.datetime):
            head_pushed_at = self.head_pushed_at.isoformat()
        else:
            head_pushed_at = self.head_pushed_at

        head_sha: None | str | Unset
        if isinstance(self.head_sha, Unset):
            head_sha = UNSET
        else:
            head_sha = self.head_sha

        month_budget_credits: int | None | Unset
        if isinstance(self.month_budget_credits, Unset):
            month_budget_credits = UNSET
        else:
            month_budget_credits = self.month_budget_credits

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "baseline_review_id": baseline_review_id,
                "branch": branch,
                "cadence": cadence,
                "config_digest": config_digest,
                "created_at": created_at,
                "enabled": enabled,
                "history_access": history_access,
                "id": id,
                "interval_minutes": interval_minutes,
                "monthly_budget_credits": monthly_budget_credits,
                "refresh_budget_credits": refresh_budget_credits,
                "repository_full_name": repository_full_name,
                "repository_id": repository_id,
                "updated_at": updated_at,
            }
        )
        if authorized_by_login is not UNSET:
            field_dict["authorized_by_login"] = authorized_by_login
        if created_by_login is not UNSET:
            field_dict["created_by_login"] = created_by_login
        if created_by_platform_tier is not UNSET:
            field_dict["created_by_platform_tier"] = created_by_platform_tier
        if firings is not UNSET:
            field_dict["firings"] = firings
        if head_pushed_at is not UNSET:
            field_dict["head_pushed_at"] = head_pushed_at
        if head_sha is not UNSET:
            field_dict["head_sha"] = head_sha
        if month_budget_credits is not UNSET:
            field_dict["month_budget_credits"] = month_budget_credits

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.audit_cadence_firing_view import AuditCadenceFiringView  # noqa: PLC0415

        d = dict(src_dict)
        baseline_review_id = UUID(d.pop("baseline_review_id"))

        branch = d.pop("branch")

        def _parse_cadence(data: object) -> Literal["PUSH"]:
            if not (type(data) is str and data == "PUSH"):
                raise TypeError()
            componentsschemas_audit_cadence_kind_type_0 = cast(Literal["PUSH"], data)
            if componentsschemas_audit_cadence_kind_type_0 != "PUSH":
                raise ValueError(
                    f"/components/schemas/AuditCadenceKind_type_0 must match const 'PUSH', got '{componentsschemas_audit_cadence_kind_type_0}'"
                )
            return componentsschemas_audit_cadence_kind_type_0

        cadence = _parse_cadence(d.pop("cadence"))

        config_digest = d.pop("config_digest")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        enabled = d.pop("enabled")

        def _parse_history_access(data: object) -> Literal["INCLUDED"] | Literal["WITHHELD"]:
            try:
                if not (type(data) is str and data == "INCLUDED"):
                    raise TypeError()
                componentsschemas_audit_cadence_history_access_type_0 = cast(
                    Literal["INCLUDED"], data
                )
                if componentsschemas_audit_cadence_history_access_type_0 != "INCLUDED":
                    raise ValueError(
                        f"/components/schemas/AuditCadenceHistoryAccess_type_0 must match const 'INCLUDED', got '{componentsschemas_audit_cadence_history_access_type_0}'"
                    )
                return componentsschemas_audit_cadence_history_access_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "WITHHELD"):
                raise TypeError()
            componentsschemas_audit_cadence_history_access_type_1 = cast(Literal["WITHHELD"], data)
            if componentsschemas_audit_cadence_history_access_type_1 != "WITHHELD":
                raise ValueError(
                    f"/components/schemas/AuditCadenceHistoryAccess_type_1 must match const 'WITHHELD', got '{componentsschemas_audit_cadence_history_access_type_1}'"
                )
            return componentsschemas_audit_cadence_history_access_type_1

        history_access = _parse_history_access(d.pop("history_access"))

        id = UUID(d.pop("id"))

        interval_minutes = d.pop("interval_minutes")

        monthly_budget_credits = d.pop("monthly_budget_credits")

        refresh_budget_credits = d.pop("refresh_budget_credits")

        repository_full_name = d.pop("repository_full_name")

        repository_id = UUID(d.pop("repository_id"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        def _parse_authorized_by_login(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        authorized_by_login = _parse_authorized_by_login(d.pop("authorized_by_login", UNSET))

        def _parse_created_by_login(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        created_by_login = _parse_created_by_login(d.pop("created_by_login", UNSET))

        def _parse_created_by_platform_tier(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        created_by_platform_tier = _parse_created_by_platform_tier(
            d.pop("created_by_platform_tier", UNSET)
        )

        def _parse_firings(data: object) -> list[AuditCadenceFiringView] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                firings_type_0 = []
                _firings_type_0 = data
                for firings_type_0_item_data in _firings_type_0:
                    firings_type_0_item = AuditCadenceFiringView.from_dict(firings_type_0_item_data)

                    firings_type_0.append(firings_type_0_item)

                return firings_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[AuditCadenceFiringView] | None | Unset, data)

        firings = _parse_firings(d.pop("firings", UNSET))

        def _parse_head_pushed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                head_pushed_at_type_0 = datetime.datetime.fromisoformat(data)

                return head_pushed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        head_pushed_at = _parse_head_pushed_at(d.pop("head_pushed_at", UNSET))

        def _parse_head_sha(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        head_sha = _parse_head_sha(d.pop("head_sha", UNSET))

        def _parse_month_budget_credits(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        month_budget_credits = _parse_month_budget_credits(d.pop("month_budget_credits", UNSET))

        audit_cadence_mutation_view = cls(
            baseline_review_id=baseline_review_id,
            branch=branch,
            cadence=cadence,
            config_digest=config_digest,
            created_at=created_at,
            enabled=enabled,
            history_access=history_access,
            id=id,
            interval_minutes=interval_minutes,
            monthly_budget_credits=monthly_budget_credits,
            refresh_budget_credits=refresh_budget_credits,
            repository_full_name=repository_full_name,
            repository_id=repository_id,
            updated_at=updated_at,
            authorized_by_login=authorized_by_login,
            created_by_login=created_by_login,
            created_by_platform_tier=created_by_platform_tier,
            firings=firings,
            head_pushed_at=head_pushed_at,
            head_sha=head_sha,
            month_budget_credits=month_budget_credits,
        )

        audit_cadence_mutation_view.additional_properties = d
        return audit_cadence_mutation_view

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
