from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.setup_plan_item_type_0 import SetupPlanItemType0
    from ..models.setup_plan_item_type_1 import SetupPlanItemType1


T = TypeVar("T", bound="SubmitSetupPlan")


@_attrs_define
class SubmitSetupPlan:
    """
    Attributes:
        items (list[SetupPlanItemType0 | SetupPlanItemType1]):
        request_id (UUID):
        schema_version (int):
    """

    items: list[SetupPlanItemType0 | SetupPlanItemType1]
    request_id: UUID
    schema_version: int

    def to_dict(self) -> dict[str, Any]:
        from ..models.setup_plan_item_type_0 import SetupPlanItemType0  # noqa: PLC0415

        items = []
        for items_item_data in self.items:
            items_item: dict[str, Any]
            if isinstance(items_item_data, SetupPlanItemType0):
                items_item = items_item_data.to_dict()
            else:
                items_item = items_item_data.to_dict()

            items.append(items_item)

        request_id = str(self.request_id)

        schema_version = self.schema_version

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "items": items,
                "request_id": request_id,
                "schema_version": schema_version,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.setup_plan_item_type_0 import SetupPlanItemType0  # noqa: PLC0415
        from ..models.setup_plan_item_type_1 import SetupPlanItemType1  # noqa: PLC0415

        d = dict(src_dict)
        items = []
        _items = d.pop("items")
        for items_item_data in _items:

            def _parse_items_item(data: object) -> SetupPlanItemType0 | SetupPlanItemType1:
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    componentsschemas_setup_plan_item_type_0 = SetupPlanItemType0.from_dict(data)

                    return componentsschemas_setup_plan_item_type_0
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_setup_plan_item_type_1 = SetupPlanItemType1.from_dict(data)

                return componentsschemas_setup_plan_item_type_1

            items_item = _parse_items_item(items_item_data)

            items.append(items_item)

        request_id = UUID(d.pop("request_id"))

        schema_version = d.pop("schema_version")

        submit_setup_plan = cls(
            items=items,
            request_id=request_id,
            schema_version=schema_version,
        )

        return submit_setup_plan
