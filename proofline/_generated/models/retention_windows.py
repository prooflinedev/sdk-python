from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="RetentionWindows")


@_attrs_define
class RetentionWindows:
    """How many days the organization keeps each class of content.

    Attributes:
        reviewer_turn_days (int): Days reviewer turns, sandbox activity and question answers keep their
             content. Zero clears it when the assessment or answer finishes.
        sandbox_transcript_days (int): Days sandbox transcripts keep their content. Zero clears it when the
             assessment finishes. The transcript digest stays.
        webhook_payload_days (int): Days raw webhook payloads that name the organization keep their body.
             The receipt stays. At least one day, so processing still reads it.
    """

    reviewer_turn_days: int
    sandbox_transcript_days: int
    webhook_payload_days: int

    def to_dict(self) -> dict[str, Any]:
        reviewer_turn_days = self.reviewer_turn_days

        sandbox_transcript_days = self.sandbox_transcript_days

        webhook_payload_days = self.webhook_payload_days

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "reviewer_turn_days": reviewer_turn_days,
                "sandbox_transcript_days": sandbox_transcript_days,
                "webhook_payload_days": webhook_payload_days,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        reviewer_turn_days = d.pop("reviewer_turn_days")

        sandbox_transcript_days = d.pop("sandbox_transcript_days")

        webhook_payload_days = d.pop("webhook_payload_days")

        retention_windows = cls(
            reviewer_turn_days=reviewer_turn_days,
            sandbox_transcript_days=sandbox_transcript_days,
            webhook_payload_days=webhook_payload_days,
        )

        return retention_windows
