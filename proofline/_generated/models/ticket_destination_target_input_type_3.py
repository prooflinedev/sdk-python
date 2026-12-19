from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

T = TypeVar("T", bound="TicketDestinationTargetInputType3")


@_attrs_define
class TicketDestinationTargetInputType3:
    """Issues in a selected GitLab project, by its Proofline repository ID.

    Attributes:
        kind (Literal['GITLAB_ISSUES']):
        repository_id (UUID):
    """

    kind: Literal["GITLAB_ISSUES"]
    repository_id: UUID

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind

        repository_id = str(self.repository_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
                "repository_id": repository_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = cast(Literal["GITLAB_ISSUES"], d.pop("kind"))
        if kind != "GITLAB_ISSUES":
            raise ValueError(f"kind must match const 'GITLAB_ISSUES', got '{kind}'")

        repository_id = UUID(d.pop("repository_id"))

        ticket_destination_target_input_type_3 = cls(
            kind=kind,
            repository_id=repository_id,
        )

        return ticket_destination_target_input_type_3
