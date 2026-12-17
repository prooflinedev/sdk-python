from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.kian_sync_state import KianSyncState
from ..types import UNSET, Unset

T = TypeVar("T", bound="KianInventorySyncStatus")


@_attrs_define
class KianInventorySyncStatus:
    """
    Attributes:
        qualified_for_authority (bool): Whether the latest complete receipt satisfies Kian authority
             (`outcome = 'COMPLETE'` and `created_at >= kian_authority_environments.recorded_at`).
        status (KianSyncState): Sync state of an environment's Kian inventory.

             `COMPLETE` is reported only when a `kian_inventory_sync_results` row with
             `outcome = 'COMPLETE'` was recorded at or after
             `kian_authority_environments.recorded_at` (Invariants #1 and #8).
        kian_authority_recorded_at (datetime.datetime | None | Unset):
        outcome (None | str | Unset):
        resource_count (int | None | Unset):
        synced_at (datetime.datetime | None | Unset):
        workflow_id (None | str | Unset):
    """

    qualified_for_authority: bool
    status: KianSyncState
    kian_authority_recorded_at: datetime.datetime | None | Unset = UNSET
    outcome: None | str | Unset = UNSET
    resource_count: int | None | Unset = UNSET
    synced_at: datetime.datetime | None | Unset = UNSET
    workflow_id: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        qualified_for_authority = self.qualified_for_authority

        status = self.status.value

        kian_authority_recorded_at: None | str | Unset
        if isinstance(self.kian_authority_recorded_at, Unset):
            kian_authority_recorded_at = UNSET
        elif isinstance(self.kian_authority_recorded_at, datetime.datetime):
            kian_authority_recorded_at = self.kian_authority_recorded_at.isoformat()
        else:
            kian_authority_recorded_at = self.kian_authority_recorded_at

        outcome: None | str | Unset
        if isinstance(self.outcome, Unset):
            outcome = UNSET
        else:
            outcome = self.outcome

        resource_count: int | None | Unset
        if isinstance(self.resource_count, Unset):
            resource_count = UNSET
        else:
            resource_count = self.resource_count

        synced_at: None | str | Unset
        if isinstance(self.synced_at, Unset):
            synced_at = UNSET
        elif isinstance(self.synced_at, datetime.datetime):
            synced_at = self.synced_at.isoformat()
        else:
            synced_at = self.synced_at

        workflow_id: None | str | Unset
        if isinstance(self.workflow_id, Unset):
            workflow_id = UNSET
        else:
            workflow_id = self.workflow_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "qualified_for_authority": qualified_for_authority,
                "status": status,
            }
        )
        if kian_authority_recorded_at is not UNSET:
            field_dict["kian_authority_recorded_at"] = kian_authority_recorded_at
        if outcome is not UNSET:
            field_dict["outcome"] = outcome
        if resource_count is not UNSET:
            field_dict["resource_count"] = resource_count
        if synced_at is not UNSET:
            field_dict["synced_at"] = synced_at
        if workflow_id is not UNSET:
            field_dict["workflow_id"] = workflow_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        qualified_for_authority = d.pop("qualified_for_authority")

        status = KianSyncState(d.pop("status"))

        def _parse_kian_authority_recorded_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                kian_authority_recorded_at_type_0 = datetime.datetime.fromisoformat(data)

                return kian_authority_recorded_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        kian_authority_recorded_at = _parse_kian_authority_recorded_at(
            d.pop("kian_authority_recorded_at", UNSET)
        )

        def _parse_outcome(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        outcome = _parse_outcome(d.pop("outcome", UNSET))

        def _parse_resource_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        resource_count = _parse_resource_count(d.pop("resource_count", UNSET))

        def _parse_synced_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                synced_at_type_0 = datetime.datetime.fromisoformat(data)

                return synced_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        synced_at = _parse_synced_at(d.pop("synced_at", UNSET))

        def _parse_workflow_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        workflow_id = _parse_workflow_id(d.pop("workflow_id", UNSET))

        kian_inventory_sync_status = cls(
            qualified_for_authority=qualified_for_authority,
            status=status,
            kian_authority_recorded_at=kian_authority_recorded_at,
            outcome=outcome,
            resource_count=resource_count,
            synced_at=synced_at,
            workflow_id=workflow_id,
        )

        kian_inventory_sync_status.additional_properties = d
        return kian_inventory_sync_status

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
