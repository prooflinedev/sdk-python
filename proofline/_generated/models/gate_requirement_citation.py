from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GateRequirementCitation")


@_attrs_define
class GateRequirementCitation:
    """Lines the derivation cited, by path, line range and the file's git blob
    SHA at the derived commit.

       Attributes:
           end_line (int):
           path (str):
           start_line (int):
           blob_sha (None | str | Unset):
    """

    end_line: int
    path: str
    start_line: int
    blob_sha: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        end_line = self.end_line

        path = self.path

        start_line = self.start_line

        blob_sha: None | str | Unset
        if isinstance(self.blob_sha, Unset):
            blob_sha = UNSET
        else:
            blob_sha = self.blob_sha

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "end_line": end_line,
                "path": path,
                "start_line": start_line,
            }
        )
        if blob_sha is not UNSET:
            field_dict["blob_sha"] = blob_sha

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        end_line = d.pop("end_line")

        path = d.pop("path")

        start_line = d.pop("start_line")

        def _parse_blob_sha(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        blob_sha = _parse_blob_sha(d.pop("blob_sha", UNSET))

        gate_requirement_citation = cls(
            end_line=end_line,
            path=path,
            start_line=start_line,
            blob_sha=blob_sha,
        )

        gate_requirement_citation.additional_properties = d
        return gate_requirement_citation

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
