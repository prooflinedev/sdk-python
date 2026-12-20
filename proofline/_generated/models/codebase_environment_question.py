from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="CodebaseEnvironmentQuestion")


@_attrs_define
class CodebaseEnvironmentQuestion:
    """The answer to a question about one of the repository's environments,
    which this code-only operation does not investigate.

       Attributes:
           detail (str):
           environment_question (bool):
    """

    detail: str
    environment_question: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        detail = self.detail

        environment_question = self.environment_question

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "detail": detail,
                "environment_question": environment_question,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        detail = d.pop("detail")

        environment_question = d.pop("environment_question")

        codebase_environment_question = cls(
            detail=detail,
            environment_question=environment_question,
        )

        codebase_environment_question.additional_properties = d
        return codebase_environment_question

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
