from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ReviewRunCheck")


@_attrs_define
class ReviewRunCheck:
    """
    Attributes:
        lifecycle (str): Whether a deployment gate may count the outcome. Only a `GATING`
             evaluator's result counts, so a `READY` from any other is no proof.
        name (str): Proofline's readable form of the check's registry key.
        outcome (str):
        unresolved_reason (None | str | Unset):
    """

    lifecycle: str
    name: str
    outcome: str
    unresolved_reason: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        lifecycle = self.lifecycle

        name = self.name

        outcome = self.outcome

        unresolved_reason: None | str | Unset
        if isinstance(self.unresolved_reason, Unset):
            unresolved_reason = UNSET
        else:
            unresolved_reason = self.unresolved_reason

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "lifecycle": lifecycle,
                "name": name,
                "outcome": outcome,
            }
        )
        if unresolved_reason is not UNSET:
            field_dict["unresolved_reason"] = unresolved_reason

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        lifecycle = d.pop("lifecycle")

        name = d.pop("name")

        outcome = d.pop("outcome")

        def _parse_unresolved_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unresolved_reason = _parse_unresolved_reason(d.pop("unresolved_reason", UNSET))

        review_run_check = cls(
            lifecycle=lifecycle,
            name=name,
            outcome=outcome,
            unresolved_reason=unresolved_reason,
        )

        review_run_check.additional_properties = d
        return review_run_check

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
