from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="CitationType1")


@_attrs_define
class CitationType1:
    """A codebase page of the wiki build of the deployed commit.

    Attributes:
        build_id (UUID):
        commit_sha (str):
        kind (Literal['CODEBASE_PAGE']):
        page_key (str):
    """

    build_id: UUID
    commit_sha: str
    kind: Literal["CODEBASE_PAGE"]
    page_key: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        build_id = str(self.build_id)

        commit_sha = self.commit_sha

        kind = self.kind

        page_key = self.page_key

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "build_id": build_id,
                "commit_sha": commit_sha,
                "kind": kind,
                "page_key": page_key,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        build_id = UUID(d.pop("build_id"))

        commit_sha = d.pop("commit_sha")

        kind = cast(Literal["CODEBASE_PAGE"], d.pop("kind"))
        if kind != "CODEBASE_PAGE":
            raise ValueError(f"kind must match const 'CODEBASE_PAGE', got '{kind}'")

        page_key = d.pop("page_key")

        citation_type_1 = cls(
            build_id=build_id,
            commit_sha=commit_sha,
            kind=kind,
            page_key=page_key,
        )

        citation_type_1.additional_properties = d
        return citation_type_1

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
