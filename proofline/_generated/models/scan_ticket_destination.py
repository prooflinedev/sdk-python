from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.ticket_destination_target_type_0 import TicketDestinationTargetType0
    from ..models.ticket_destination_target_type_1 import TicketDestinationTargetType1
    from ..models.ticket_destination_target_type_2 import TicketDestinationTargetType2


T = TypeVar("T", bound="ScanTicketDestination")


@_attrs_define
class ScanTicketDestination:
    """A configured tracker destination and the provider identifiers it targets.

    Attributes:
        enabled (bool):
        id (UUID):
        is_default (bool):
        name (str):
        target (TicketDestinationTargetType0 | TicketDestinationTargetType1 | TicketDestinationTargetType2):
    """

    enabled: bool
    id: UUID
    is_default: bool
    name: str
    target: (
        TicketDestinationTargetType0 | TicketDestinationTargetType1 | TicketDestinationTargetType2
    )
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.ticket_destination_target_type_0 import TicketDestinationTargetType0  # noqa: PLC0415
        from ..models.ticket_destination_target_type_1 import TicketDestinationTargetType1  # noqa: PLC0415

        enabled = self.enabled

        id = str(self.id)

        is_default = self.is_default

        name = self.name

        target: dict[str, Any]
        if isinstance(self.target, TicketDestinationTargetType0):
            target = self.target.to_dict()
        elif isinstance(self.target, TicketDestinationTargetType1):
            target = self.target.to_dict()
        else:
            target = self.target.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "enabled": enabled,
                "id": id,
                "is_default": is_default,
                "name": name,
                "target": target,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ticket_destination_target_type_0 import TicketDestinationTargetType0  # noqa: PLC0415
        from ..models.ticket_destination_target_type_1 import TicketDestinationTargetType1  # noqa: PLC0415
        from ..models.ticket_destination_target_type_2 import TicketDestinationTargetType2  # noqa: PLC0415

        d = dict(src_dict)
        enabled = d.pop("enabled")

        id = UUID(d.pop("id"))

        is_default = d.pop("is_default")

        name = d.pop("name")

        def _parse_target(
            data: object,
        ) -> (
            TicketDestinationTargetType0
            | TicketDestinationTargetType1
            | TicketDestinationTargetType2
        ):
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_ticket_destination_target_type_0 = (
                    TicketDestinationTargetType0.from_dict(data)
                )

                return componentsschemas_ticket_destination_target_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_ticket_destination_target_type_1 = (
                    TicketDestinationTargetType1.from_dict(data)
                )

                return componentsschemas_ticket_destination_target_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            componentsschemas_ticket_destination_target_type_2 = (
                TicketDestinationTargetType2.from_dict(data)
            )

            return componentsschemas_ticket_destination_target_type_2

        target = _parse_target(d.pop("target"))

        scan_ticket_destination = cls(
            enabled=enabled,
            id=id,
            is_default=is_default,
            name=name,
            target=target,
        )

        scan_ticket_destination.additional_properties = d
        return scan_ticket_destination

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
