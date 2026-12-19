from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.rule_edit import RuleEdit


T = TypeVar("T", bound="ReviewPreferenceDecisionRequest")


@_attrs_define
class ReviewPreferenceDecisionRequest:
    """
    Attributes:
        decision (str): `REVOKED` to remove a legacy preference, `APPROVED` to restore one
             that was revoked, or `REINSTATED` to restore one that was retired.
        expected_decision (None | str | Unset): The proposal's decision when it was shown, so a stale page is refused
             rather than applied over someone else's decision.
        revision (None | RuleEdit | Unset): Existing text and globs, accepted unchanged for older clients.
    """

    decision: str
    expected_decision: None | str | Unset = UNSET
    revision: None | RuleEdit | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.rule_edit import RuleEdit  # noqa: PLC0415

        decision = self.decision

        expected_decision: None | str | Unset
        if isinstance(self.expected_decision, Unset):
            expected_decision = UNSET
        else:
            expected_decision = self.expected_decision

        revision: dict[str, Any] | None | Unset
        if isinstance(self.revision, Unset):
            revision = UNSET
        elif isinstance(self.revision, RuleEdit):
            revision = self.revision.to_dict()
        else:
            revision = self.revision

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "decision": decision,
            }
        )
        if expected_decision is not UNSET:
            field_dict["expected_decision"] = expected_decision
        if revision is not UNSET:
            field_dict["revision"] = revision

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.rule_edit import RuleEdit  # noqa: PLC0415

        d = dict(src_dict)
        decision = d.pop("decision")

        def _parse_expected_decision(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        expected_decision = _parse_expected_decision(d.pop("expected_decision", UNSET))

        def _parse_revision(data: object) -> None | RuleEdit | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                revision_type_0 = RuleEdit.from_dict(data)

                return revision_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | RuleEdit | Unset, data)

        revision = _parse_revision(d.pop("revision", UNSET))

        review_preference_decision_request = cls(
            decision=decision,
            expected_decision=expected_decision,
            revision=revision,
        )

        return review_preference_decision_request
