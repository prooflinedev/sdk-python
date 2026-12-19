from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.ticket_destination_settings import TicketDestinationSettings
    from ..models.ticket_destination_target_input_type_0 import TicketDestinationTargetInputType0
    from ..models.ticket_destination_target_input_type_1 import TicketDestinationTargetInputType1
    from ..models.ticket_destination_target_input_type_2 import TicketDestinationTargetInputType2
    from ..models.ticket_destination_target_input_type_3 import TicketDestinationTargetInputType3


T = TypeVar("T", bound="NewTicketDestination")


@_attrs_define
class NewTicketDestination:
    """
    Attributes:
        settings (TicketDestinationSettings): What an administrator may change after creation.
        target (TicketDestinationTargetInputType0 | TicketDestinationTargetInputType1 |
            TicketDestinationTargetInputType2 | TicketDestinationTargetInputType3): Where a destination's tickets go. Fixed
            at creation.
    """

    settings: TicketDestinationSettings
    target: (
        TicketDestinationTargetInputType0
        | TicketDestinationTargetInputType1
        | TicketDestinationTargetInputType2
        | TicketDestinationTargetInputType3
    )

    def to_dict(self) -> dict[str, Any]:
        from ..models.ticket_destination_target_input_type_0 import (
            TicketDestinationTargetInputType0,  # noqa: PLC0415
        )
        from ..models.ticket_destination_target_input_type_1 import (
            TicketDestinationTargetInputType1,  # noqa: PLC0415
        )
        from ..models.ticket_destination_target_input_type_2 import (
            TicketDestinationTargetInputType2,  # noqa: PLC0415
        )

        settings = self.settings.to_dict()

        target: dict[str, Any]
        if isinstance(self.target, TicketDestinationTargetInputType0):
            target = self.target.to_dict()
        elif isinstance(self.target, TicketDestinationTargetInputType1):
            target = self.target.to_dict()
        elif isinstance(self.target, TicketDestinationTargetInputType2):
            target = self.target.to_dict()
        else:
            target = self.target.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "settings": settings,
                "target": target,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ticket_destination_settings import TicketDestinationSettings  # noqa: PLC0415
        from ..models.ticket_destination_target_input_type_0 import (
            TicketDestinationTargetInputType0,  # noqa: PLC0415
        )
        from ..models.ticket_destination_target_input_type_1 import (
            TicketDestinationTargetInputType1,  # noqa: PLC0415
        )
        from ..models.ticket_destination_target_input_type_2 import (
            TicketDestinationTargetInputType2,  # noqa: PLC0415
        )
        from ..models.ticket_destination_target_input_type_3 import (
            TicketDestinationTargetInputType3,  # noqa: PLC0415
        )

        d = dict(src_dict)
        settings = TicketDestinationSettings.from_dict(d.pop("settings"))

        def _parse_target(
            data: object,
        ) -> (
            TicketDestinationTargetInputType0
            | TicketDestinationTargetInputType1
            | TicketDestinationTargetInputType2
            | TicketDestinationTargetInputType3
        ):
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_ticket_destination_target_input_type_0 = (
                    TicketDestinationTargetInputType0.from_dict(data)
                )

                return componentsschemas_ticket_destination_target_input_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_ticket_destination_target_input_type_1 = (
                    TicketDestinationTargetInputType1.from_dict(data)
                )

                return componentsschemas_ticket_destination_target_input_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_ticket_destination_target_input_type_2 = (
                    TicketDestinationTargetInputType2.from_dict(data)
                )

                return componentsschemas_ticket_destination_target_input_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            componentsschemas_ticket_destination_target_input_type_3 = (
                TicketDestinationTargetInputType3.from_dict(data)
            )

            return componentsschemas_ticket_destination_target_input_type_3

        target = _parse_target(d.pop("target"))

        new_ticket_destination = cls(
            settings=settings,
            target=target,
        )

        return new_ticket_destination
