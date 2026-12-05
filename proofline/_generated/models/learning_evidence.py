from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="LearningEvidence")


@_attrs_define
class LearningEvidence:
    """One cited identity.

    Attributes:
        kind (Literal['dismissal'] | Literal['finding'] | Literal['incident'] | Literal['reaction'] | Literal['reply'] |
            Literal['review_comment']): What a cited identity names.
        source_id (UUID):
    """

    kind: (
        Literal["dismissal"]
        | Literal["finding"]
        | Literal["incident"]
        | Literal["reaction"]
        | Literal["reply"]
        | Literal["review_comment"]
    )
    source_id: UUID
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind: (
            Literal["dismissal"]
            | Literal["finding"]
            | Literal["incident"]
            | Literal["reaction"]
            | Literal["reply"]
            | Literal["review_comment"]
        )
        kind = self.kind

        source_id = str(self.source_id)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "kind": kind,
                "source_id": source_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_kind(
            data: object,
        ) -> (
            Literal["dismissal"]
            | Literal["finding"]
            | Literal["incident"]
            | Literal["reaction"]
            | Literal["reply"]
            | Literal["review_comment"]
        ):
            try:
                if not (type(data) is str and data == "finding"):
                    raise TypeError()
                componentsschemas_learning_evidence_kind_type_0 = cast(Literal["finding"], data)
                if componentsschemas_learning_evidence_kind_type_0 != "finding":
                    raise ValueError(
                        f"/components/schemas/LearningEvidenceKind_type_0 must match const 'finding', got '{componentsschemas_learning_evidence_kind_type_0}'"
                    )
                return componentsschemas_learning_evidence_kind_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "reply"):
                    raise TypeError()
                componentsschemas_learning_evidence_kind_type_1 = cast(Literal["reply"], data)
                if componentsschemas_learning_evidence_kind_type_1 != "reply":
                    raise ValueError(
                        f"/components/schemas/LearningEvidenceKind_type_1 must match const 'reply', got '{componentsschemas_learning_evidence_kind_type_1}'"
                    )
                return componentsschemas_learning_evidence_kind_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "dismissal"):
                    raise TypeError()
                componentsschemas_learning_evidence_kind_type_2 = cast(Literal["dismissal"], data)
                if componentsschemas_learning_evidence_kind_type_2 != "dismissal":
                    raise ValueError(
                        f"/components/schemas/LearningEvidenceKind_type_2 must match const 'dismissal', got '{componentsschemas_learning_evidence_kind_type_2}'"
                    )
                return componentsschemas_learning_evidence_kind_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "reaction"):
                    raise TypeError()
                componentsschemas_learning_evidence_kind_type_3 = cast(Literal["reaction"], data)
                if componentsschemas_learning_evidence_kind_type_3 != "reaction":
                    raise ValueError(
                        f"/components/schemas/LearningEvidenceKind_type_3 must match const 'reaction', got '{componentsschemas_learning_evidence_kind_type_3}'"
                    )
                return componentsschemas_learning_evidence_kind_type_3
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "review_comment"):
                    raise TypeError()
                componentsschemas_learning_evidence_kind_type_4 = cast(
                    Literal["review_comment"], data
                )
                if componentsschemas_learning_evidence_kind_type_4 != "review_comment":
                    raise ValueError(
                        f"/components/schemas/LearningEvidenceKind_type_4 must match const 'review_comment', got '{componentsschemas_learning_evidence_kind_type_4}'"
                    )
                return componentsschemas_learning_evidence_kind_type_4
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "incident"):
                raise TypeError()
            componentsschemas_learning_evidence_kind_type_5 = cast(Literal["incident"], data)
            if componentsschemas_learning_evidence_kind_type_5 != "incident":
                raise ValueError(
                    f"/components/schemas/LearningEvidenceKind_type_5 must match const 'incident', got '{componentsschemas_learning_evidence_kind_type_5}'"
                )
            return componentsschemas_learning_evidence_kind_type_5

        kind = _parse_kind(d.pop("kind"))

        source_id = UUID(d.pop("source_id"))

        learning_evidence = cls(
            kind=kind,
            source_id=source_id,
        )

        learning_evidence.additional_properties = d
        return learning_evidence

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
