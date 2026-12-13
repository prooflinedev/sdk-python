from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="RecheckRecord")


@_attrs_define
class RecheckRecord:
    """
    Attributes:
        id (UUID):
        kind (Literal['evidence_recheck'] | Literal['fix_recheck'] | Literal['review']): The engine record that decides
            a re-check.
    """

    id: UUID
    kind: Literal["evidence_recheck"] | Literal["fix_recheck"] | Literal["review"]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        kind: Literal["evidence_recheck"] | Literal["fix_recheck"] | Literal["review"]
        kind = self.kind

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "kind": kind,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        def _parse_kind(
            data: object,
        ) -> Literal["evidence_recheck"] | Literal["fix_recheck"] | Literal["review"]:
            try:
                if not (type(data) is str and data == "review"):
                    raise TypeError()
                componentsschemas_recheck_record_kind_type_0 = cast(Literal["review"], data)
                if componentsschemas_recheck_record_kind_type_0 != "review":
                    raise ValueError(
                        f"/components/schemas/RecheckRecordKind_type_0 must match const 'review', got '{componentsschemas_recheck_record_kind_type_0}'"
                    )
                return componentsschemas_recheck_record_kind_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "fix_recheck"):
                    raise TypeError()
                componentsschemas_recheck_record_kind_type_1 = cast(Literal["fix_recheck"], data)
                if componentsschemas_recheck_record_kind_type_1 != "fix_recheck":
                    raise ValueError(
                        f"/components/schemas/RecheckRecordKind_type_1 must match const 'fix_recheck', got '{componentsschemas_recheck_record_kind_type_1}'"
                    )
                return componentsschemas_recheck_record_kind_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "evidence_recheck"):
                raise TypeError()
            componentsschemas_recheck_record_kind_type_2 = cast(Literal["evidence_recheck"], data)
            if componentsschemas_recheck_record_kind_type_2 != "evidence_recheck":
                raise ValueError(
                    f"/components/schemas/RecheckRecordKind_type_2 must match const 'evidence_recheck', got '{componentsschemas_recheck_record_kind_type_2}'"
                )
            return componentsschemas_recheck_record_kind_type_2

        kind = _parse_kind(d.pop("kind"))

        recheck_record = cls(
            id=id,
            kind=kind,
        )

        recheck_record.additional_properties = d
        return recheck_record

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
