from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="CoverageReportSourceType1")


@_attrs_define
class CoverageReportSourceType1:
    """Reports uploaded with a `coverage:write` token.

    Attributes:
        kind (Literal['API_UPLOAD']):
    """

    kind: Literal["API_UPLOAD"]

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = cast(Literal["API_UPLOAD"], d.pop("kind"))
        if kind != "API_UPLOAD":
            raise ValueError(f"kind must match const 'API_UPLOAD', got '{kind}'")

        coverage_report_source_type_1 = cls(
            kind=kind,
        )

        return coverage_report_source_type_1
