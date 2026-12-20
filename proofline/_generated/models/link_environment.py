from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

T = TypeVar("T", bound="LinkEnvironment")


@_attrs_define
class LinkEnvironment:
    """
    Attributes:
        environment_id (UUID): An environment of this organization.
    """

    environment_id: UUID

    def to_dict(self) -> dict[str, Any]:
        environment_id = str(self.environment_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "environment_id": environment_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        environment_id = UUID(d.pop("environment_id"))

        link_environment = cls(
            environment_id=environment_id,
        )

        return link_environment
