from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.walkthrough_summary_text import WalkthroughSummaryText


T = TypeVar("T", bound="WalkthroughSummaryFinding")


@_attrs_define
class WalkthroughSummaryFinding:
    """
    Attributes:
        claim (WalkthroughSummaryText):
        id (UUID):
    """

    claim: WalkthroughSummaryText
    id: UUID
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        claim = self.claim.to_dict()

        id = str(self.id)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "claim": claim,
                "id": id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.walkthrough_summary_text import WalkthroughSummaryText  # noqa: PLC0415

        d = dict(src_dict)
        claim = WalkthroughSummaryText.from_dict(d.pop("claim"))

        id = UUID(d.pop("id"))

        walkthrough_summary_finding = cls(
            claim=claim,
            id=id,
        )

        walkthrough_summary_finding.additional_properties = d
        return walkthrough_summary_finding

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
