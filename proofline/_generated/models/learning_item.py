from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.learning_status import LearningStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.learning_evidence import LearningEvidence
    from ..models.learning_move_reference import LearningMoveReference
    from ..models.learning_return import LearningReturn
    from ..models.learning_scope_type_0 import LearningScopeType0
    from ..models.learning_scope_type_1 import LearningScopeType1


T = TypeVar("T", bound="LearningItem")


@_attrs_define
class LearningItem:
    """
    Attributes:
        evidence (list[LearningEvidence]): Up to 50 primary and corroborating source identities, with primary citations
            first.
        id (UUID):
        last_confirmed_at (datetime.datetime):
        scope (LearningScopeType0 | LearningScopeType1):
        sentence (str):
        status (LearningStatus):
        returned (LearningReturn | None | Unset): Why a proposed repository learning is offered again: its latest
            REVIEW.md pull request closed without merging or could not be opened. Absent otherwise.
        review_md_move (LearningMoveReference | None | Unset): Latest recorded REVIEW.md move for an approved repository
            learning, when the caller can read it.
    """

    evidence: list[LearningEvidence]
    id: UUID
    last_confirmed_at: datetime.datetime
    scope: LearningScopeType0 | LearningScopeType1
    sentence: str
    status: LearningStatus
    returned: LearningReturn | None | Unset = UNSET
    review_md_move: LearningMoveReference | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.learning_move_reference import LearningMoveReference  # noqa: PLC0415
        from ..models.learning_return import LearningReturn  # noqa: PLC0415
        from ..models.learning_scope_type_0 import LearningScopeType0  # noqa: PLC0415

        evidence = []
        for evidence_item_data in self.evidence:
            evidence_item = evidence_item_data.to_dict()
            evidence.append(evidence_item)

        id = str(self.id)

        last_confirmed_at = self.last_confirmed_at.isoformat()

        scope: dict[str, Any]
        if isinstance(self.scope, LearningScopeType0):
            scope = self.scope.to_dict()
        else:
            scope = self.scope.to_dict()

        sentence = self.sentence

        status = self.status.value

        returned: dict[str, Any] | None | Unset
        if isinstance(self.returned, Unset):
            returned = UNSET
        elif isinstance(self.returned, LearningReturn):
            returned = self.returned.to_dict()
        else:
            returned = self.returned

        review_md_move: dict[str, Any] | None | Unset
        if isinstance(self.review_md_move, Unset):
            review_md_move = UNSET
        elif isinstance(self.review_md_move, LearningMoveReference):
            review_md_move = self.review_md_move.to_dict()
        else:
            review_md_move = self.review_md_move

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "evidence": evidence,
                "id": id,
                "last_confirmed_at": last_confirmed_at,
                "scope": scope,
                "sentence": sentence,
                "status": status,
            }
        )
        if returned is not UNSET:
            field_dict["returned"] = returned
        if review_md_move is not UNSET:
            field_dict["review_md_move"] = review_md_move

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.learning_evidence import LearningEvidence  # noqa: PLC0415
        from ..models.learning_move_reference import LearningMoveReference  # noqa: PLC0415
        from ..models.learning_return import LearningReturn  # noqa: PLC0415
        from ..models.learning_scope_type_0 import LearningScopeType0  # noqa: PLC0415
        from ..models.learning_scope_type_1 import LearningScopeType1  # noqa: PLC0415

        d = dict(src_dict)
        evidence = []
        _evidence = d.pop("evidence")
        for evidence_item_data in _evidence:
            evidence_item = LearningEvidence.from_dict(evidence_item_data)

            evidence.append(evidence_item)

        id = UUID(d.pop("id"))

        last_confirmed_at = datetime.datetime.fromisoformat(d.pop("last_confirmed_at"))

        def _parse_scope(data: object) -> LearningScopeType0 | LearningScopeType1:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_learning_scope_type_0 = LearningScopeType0.from_dict(data)

                return componentsschemas_learning_scope_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            componentsschemas_learning_scope_type_1 = LearningScopeType1.from_dict(data)

            return componentsschemas_learning_scope_type_1

        scope = _parse_scope(d.pop("scope"))

        sentence = d.pop("sentence")

        status = LearningStatus(d.pop("status"))

        def _parse_returned(data: object) -> LearningReturn | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                returned_type_0 = LearningReturn.from_dict(data)

                return returned_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(LearningReturn | None | Unset, data)

        returned = _parse_returned(d.pop("returned", UNSET))

        def _parse_review_md_move(data: object) -> LearningMoveReference | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                review_md_move_type_0 = LearningMoveReference.from_dict(data)

                return review_md_move_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(LearningMoveReference | None | Unset, data)

        review_md_move = _parse_review_md_move(d.pop("review_md_move", UNSET))

        learning_item = cls(
            evidence=evidence,
            id=id,
            last_confirmed_at=last_confirmed_at,
            scope=scope,
            sentence=sentence,
            status=status,
            returned=returned,
            review_md_move=review_md_move,
        )

        learning_item.additional_properties = d
        return learning_item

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
