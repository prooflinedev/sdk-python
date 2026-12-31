from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.setup_plan_state import SetupPlanState

if TYPE_CHECKING:
    from ..models.planned_item import PlannedItem


T = TypeVar("T", bound="SetupPlan")


@_attrs_define
class SetupPlan:
    """
    Attributes:
        client (str):
        created_at (datetime.datetime):
        credential_id (UUID):
        digest (str):
        id (UUID):
        items (list[PlannedItem]):
        organization_id (UUID):
        request_id (UUID):
        schema_version (int):
        state (SetupPlanState):
        text (str):
        user_id (UUID):
    """

    client: str
    created_at: datetime.datetime
    credential_id: UUID
    digest: str
    id: UUID
    items: list[PlannedItem]
    organization_id: UUID
    request_id: UUID
    schema_version: int
    state: SetupPlanState
    text: str
    user_id: UUID
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        client = self.client

        created_at = self.created_at.isoformat()

        credential_id = str(self.credential_id)

        digest = self.digest

        id = str(self.id)

        items = []
        for items_item_data in self.items:
            items_item = items_item_data.to_dict()
            items.append(items_item)

        organization_id = str(self.organization_id)

        request_id = str(self.request_id)

        schema_version = self.schema_version

        state = self.state.value

        text = self.text

        user_id = str(self.user_id)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "client": client,
                "created_at": created_at,
                "credential_id": credential_id,
                "digest": digest,
                "id": id,
                "items": items,
                "organization_id": organization_id,
                "request_id": request_id,
                "schema_version": schema_version,
                "state": state,
                "text": text,
                "user_id": user_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.planned_item import PlannedItem  # noqa: PLC0415

        d = dict(src_dict)
        client = d.pop("client")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        credential_id = UUID(d.pop("credential_id"))

        digest = d.pop("digest")

        id = UUID(d.pop("id"))

        items = []
        _items = d.pop("items")
        for items_item_data in _items:
            items_item = PlannedItem.from_dict(items_item_data)

            items.append(items_item)

        organization_id = UUID(d.pop("organization_id"))

        request_id = UUID(d.pop("request_id"))

        schema_version = d.pop("schema_version")

        state = SetupPlanState(d.pop("state"))

        text = d.pop("text")

        user_id = UUID(d.pop("user_id"))

        setup_plan = cls(
            client=client,
            created_at=created_at,
            credential_id=credential_id,
            digest=digest,
            id=id,
            items=items,
            organization_id=organization_id,
            request_id=request_id,
            schema_version=schema_version,
            state=state,
            text=text,
            user_id=user_id,
        )

        setup_plan.additional_properties = d
        return setup_plan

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
