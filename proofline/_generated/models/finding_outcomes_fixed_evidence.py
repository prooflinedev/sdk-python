from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="FindingOutcomesFixedEvidence")


@_attrs_define
class FindingOutcomesFixedEvidence:
    """A `FIXED` count split by the strongest evidence that the code changed.
    Each series is in exactly one field, so the fields sum to the
    count. Derived on each read from the latest re-check, the latest
    merge evaluation and the pull request's state; nothing is rewritten.

       Attributes:
           code_changed (int): The re-check evidence does not establish resolution. The merge evaluation
                recorded that the pull request's own commits changed the finding's anchored line.
           reply_only (int): Only a person's word: the pull request closed without merge, the latest conclusive
                re-check found the finding still present, or no record shows the code changed.
           verified (int): The latest conclusive re-check showed that the finding was resolved.
    """

    code_changed: int
    reply_only: int
    verified: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        code_changed = self.code_changed

        reply_only = self.reply_only

        verified = self.verified

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "code_changed": code_changed,
                "reply_only": reply_only,
                "verified": verified,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        code_changed = d.pop("code_changed")

        reply_only = d.pop("reply_only")

        verified = d.pop("verified")

        finding_outcomes_fixed_evidence = cls(
            code_changed=code_changed,
            reply_only=reply_only,
            verified=verified,
        )

        finding_outcomes_fixed_evidence.additional_properties = d
        return finding_outcomes_fixed_evidence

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
