from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="ValidateRepositoryConfiguration")


@_attrs_define
class ValidateRepositoryConfiguration:
    """
    Attributes:
        yaml (str):
    """

    yaml: str

    def to_dict(self) -> dict[str, Any]:
        yaml = self.yaml

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "yaml": yaml,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        yaml = d.pop("yaml")

        validate_repository_configuration = cls(
            yaml=yaml,
        )

        return validate_repository_configuration
