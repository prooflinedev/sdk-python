from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.question_status_type_0 import QuestionStatusType0
from ..models.route import Route
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.codebase_question_answer import CodebaseQuestionAnswer


T = TypeVar("T", bound="CodebaseQuestionResult")


@_attrs_define
class CodebaseQuestionResult:
    """
    Attributes:
        commit_sha (str):
        created_at (datetime.datetime):
        question_id (UUID):
        repository_id (UUID):
        status (Literal['FAILED'] | Literal['INCOMPLETE'] | QuestionStatusType0):
        answer (CodebaseQuestionAnswer | None | Unset): Null until the question is answered.
        environment_id (None | Unset | UUID):
        incomplete_reason (None | str | Unset):
        route (None | Route | Unset):
        world_snapshot_id (None | str | Unset):
    """

    commit_sha: str
    created_at: datetime.datetime
    question_id: UUID
    repository_id: UUID
    status: Literal["FAILED"] | Literal["INCOMPLETE"] | QuestionStatusType0
    answer: CodebaseQuestionAnswer | None | Unset = UNSET
    environment_id: None | Unset | UUID = UNSET
    incomplete_reason: None | str | Unset = UNSET
    route: None | Route | Unset = UNSET
    world_snapshot_id: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.codebase_question_answer import CodebaseQuestionAnswer  # noqa: PLC0415

        commit_sha = self.commit_sha

        created_at = self.created_at.isoformat()

        question_id = str(self.question_id)

        repository_id = str(self.repository_id)

        status: Literal["FAILED"] | Literal["INCOMPLETE"] | str
        if isinstance(self.status, QuestionStatusType0):
            status = self.status.value
        else:
            status = self.status

        answer: dict[str, Any] | None | Unset
        if isinstance(self.answer, Unset):
            answer = UNSET
        elif isinstance(self.answer, CodebaseQuestionAnswer):
            answer = self.answer.to_dict()
        else:
            answer = self.answer

        environment_id: None | str | Unset
        if isinstance(self.environment_id, Unset):
            environment_id = UNSET
        elif isinstance(self.environment_id, UUID):
            environment_id = str(self.environment_id)
        else:
            environment_id = self.environment_id

        incomplete_reason: None | str | Unset
        if isinstance(self.incomplete_reason, Unset):
            incomplete_reason = UNSET
        else:
            incomplete_reason = self.incomplete_reason

        route: None | str | Unset
        if isinstance(self.route, Unset):
            route = UNSET
        elif isinstance(self.route, Route):
            route = self.route.value
        else:
            route = self.route

        world_snapshot_id: None | str | Unset
        if isinstance(self.world_snapshot_id, Unset):
            world_snapshot_id = UNSET
        else:
            world_snapshot_id = self.world_snapshot_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "commit_sha": commit_sha,
                "created_at": created_at,
                "question_id": question_id,
                "repository_id": repository_id,
                "status": status,
            }
        )
        if answer is not UNSET:
            field_dict["answer"] = answer
        if environment_id is not UNSET:
            field_dict["environment_id"] = environment_id
        if incomplete_reason is not UNSET:
            field_dict["incomplete_reason"] = incomplete_reason
        if route is not UNSET:
            field_dict["route"] = route
        if world_snapshot_id is not UNSET:
            field_dict["world_snapshot_id"] = world_snapshot_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.codebase_question_answer import CodebaseQuestionAnswer  # noqa: PLC0415

        d = dict(src_dict)
        commit_sha = d.pop("commit_sha")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        question_id = UUID(d.pop("question_id"))

        repository_id = UUID(d.pop("repository_id"))

        def _parse_status(
            data: object,
        ) -> Literal["FAILED"] | Literal["INCOMPLETE"] | QuestionStatusType0:
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_question_status_type_0 = QuestionStatusType0(data)

                return componentsschemas_question_status_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "INCOMPLETE"):
                    raise TypeError()
                componentsschemas_question_status_type_1 = cast(Literal["INCOMPLETE"], data)
                if componentsschemas_question_status_type_1 != "INCOMPLETE":
                    raise ValueError(
                        f"/components/schemas/QuestionStatus_type_1 must match const 'INCOMPLETE', got '{componentsschemas_question_status_type_1}'"
                    )
                return componentsschemas_question_status_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "FAILED"):
                raise TypeError()
            componentsschemas_question_status_type_2 = cast(Literal["FAILED"], data)
            if componentsschemas_question_status_type_2 != "FAILED":
                raise ValueError(
                    f"/components/schemas/QuestionStatus_type_2 must match const 'FAILED', got '{componentsschemas_question_status_type_2}'"
                )
            return componentsschemas_question_status_type_2

        status = _parse_status(d.pop("status"))

        def _parse_answer(data: object) -> CodebaseQuestionAnswer | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                answer_type_0 = CodebaseQuestionAnswer.from_dict(data)

                return answer_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CodebaseQuestionAnswer | None | Unset, data)

        answer = _parse_answer(d.pop("answer", UNSET))

        def _parse_environment_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                environment_id_type_0 = UUID(data)

                return environment_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        environment_id = _parse_environment_id(d.pop("environment_id", UNSET))

        def _parse_incomplete_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        incomplete_reason = _parse_incomplete_reason(d.pop("incomplete_reason", UNSET))

        def _parse_route(data: object) -> None | Route | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                route_type_0 = Route(data)

                return route_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Route | Unset, data)

        route = _parse_route(d.pop("route", UNSET))

        def _parse_world_snapshot_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        world_snapshot_id = _parse_world_snapshot_id(d.pop("world_snapshot_id", UNSET))

        codebase_question_result = cls(
            commit_sha=commit_sha,
            created_at=created_at,
            question_id=question_id,
            repository_id=repository_id,
            status=status,
            answer=answer,
            environment_id=environment_id,
            incomplete_reason=incomplete_reason,
            route=route,
            world_snapshot_id=world_snapshot_id,
        )

        codebase_question_result.additional_properties = d
        return codebase_question_result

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
