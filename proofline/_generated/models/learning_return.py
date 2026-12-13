from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="LearningReturn")


@_attrs_define
class LearningReturn:
    """
    Attributes:
        reason (Literal['not_opened'] | Literal['pull_request_closed']):
        failure (None | str | Unset): What the writer can fix before approving again, when Proofline recorded such a
            reason for the failed move.
    """

    reason: Literal["not_opened"] | Literal["pull_request_closed"]
    failure: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        reason: Literal["not_opened"] | Literal["pull_request_closed"]
        reason = self.reason

        failure: None | str | Unset
        if isinstance(self.failure, Unset):
            failure = UNSET
        else:
            failure = self.failure

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "reason": reason,
            }
        )
        if failure is not UNSET:
            field_dict["failure"] = failure

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_reason(data: object) -> Literal["not_opened"] | Literal["pull_request_closed"]:
            try:
                if not (type(data) is str and data == "pull_request_closed"):
                    raise TypeError()
                componentsschemas_learning_return_reason_type_0 = cast(
                    Literal["pull_request_closed"], data
                )
                if componentsschemas_learning_return_reason_type_0 != "pull_request_closed":
                    raise ValueError(
                        f"/components/schemas/LearningReturnReason_type_0 must match const 'pull_request_closed', got '{componentsschemas_learning_return_reason_type_0}'"
                    )
                return componentsschemas_learning_return_reason_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "not_opened"):
                raise TypeError()
            componentsschemas_learning_return_reason_type_1 = cast(Literal["not_opened"], data)
            if componentsschemas_learning_return_reason_type_1 != "not_opened":
                raise ValueError(
                    f"/components/schemas/LearningReturnReason_type_1 must match const 'not_opened', got '{componentsschemas_learning_return_reason_type_1}'"
                )
            return componentsschemas_learning_return_reason_type_1

        reason = _parse_reason(d.pop("reason"))

        def _parse_failure(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        failure = _parse_failure(d.pop("failure", UNSET))

        learning_return = cls(
            reason=reason,
            failure=failure,
        )

        learning_return.additional_properties = d
        return learning_return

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
