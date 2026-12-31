from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.trigger_event import TriggerEvent

if TYPE_CHECKING:
    from ..models.discovered_text import DiscoveredText


T = TypeVar("T", bound="DiscoveredTrigger")


@_attrs_define
class DiscoveredTrigger:
    """
    Attributes:
        events (list[TriggerEvent]): Empty when only an event Proofline does not classify starts the workflow.
        workflow (DiscoveredText): Text a repository or its provider supplied.
    """

    events: list[TriggerEvent]
    workflow: DiscoveredText
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        events = []
        for events_item_data in self.events:
            events_item = events_item_data.value
            events.append(events_item)

        workflow = self.workflow.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "events": events,
                "workflow": workflow,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.discovered_text import DiscoveredText  # noqa: PLC0415

        d = dict(src_dict)
        events = []
        _events = d.pop("events")
        for events_item_data in _events:
            events_item = TriggerEvent(events_item_data)

            events.append(events_item)

        workflow = DiscoveredText.from_dict(d.pop("workflow"))

        discovered_trigger = cls(
            events=events,
            workflow=workflow,
        )

        discovered_trigger.additional_properties = d
        return discovered_trigger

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
