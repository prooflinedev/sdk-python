from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="TicketDestinationQaIssueSettings")


@_attrs_define
class TicketDestinationQaIssueSettings:
    """Extra content for confirmed findings filed to a GitHub Issues destination.

    Attributes:
        labels (list[str]):
        routing_text (str):
    """

    labels: list[str]
    routing_text: str

    def to_dict(self) -> dict[str, Any]:
        labels = self.labels

        routing_text = self.routing_text

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "labels": labels,
                "routing_text": routing_text,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        labels = cast(list[str], d.pop("labels"))

        routing_text = d.pop("routing_text")

        ticket_destination_qa_issue_settings = cls(
            labels=labels,
            routing_text=routing_text,
        )

        return ticket_destination_qa_issue_settings
