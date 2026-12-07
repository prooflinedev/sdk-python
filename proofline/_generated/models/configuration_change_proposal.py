from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.configuration_change_proposal_diff import ConfigurationChangeProposalDiff


T = TypeVar("T", bound="ConfigurationChangeProposal")


@_attrs_define
class ConfigurationChangeProposal:
    """A recorded proposal: where it stands, the checked diff and how it goes
    on. Nothing was applied by proposing it.

       Attributes:
           applied (bool): Whether the change has been applied. A new proposal is not.
           change (Any): The proposal's record, with its state and expiry.
           diff (ConfigurationChangeProposalDiff):
           reason (str): What the proposal waits for, or what became of it.
           approval_url (None | str | Unset): Where an administrator approves a sensitive change in the browser.
           change_id (None | Unset | UUID): The ID that applies an ordinary proposal.
    """

    applied: bool
    change: Any
    diff: ConfigurationChangeProposalDiff
    reason: str
    approval_url: None | str | Unset = UNSET
    change_id: None | Unset | UUID = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        applied = self.applied

        change = self.change

        diff = self.diff.to_dict()

        reason = self.reason

        approval_url: None | str | Unset
        if isinstance(self.approval_url, Unset):
            approval_url = UNSET
        else:
            approval_url = self.approval_url

        change_id: None | str | Unset
        if isinstance(self.change_id, Unset):
            change_id = UNSET
        elif isinstance(self.change_id, UUID):
            change_id = str(self.change_id)
        else:
            change_id = self.change_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "applied": applied,
                "change": change,
                "diff": diff,
                "reason": reason,
            }
        )
        if approval_url is not UNSET:
            field_dict["approval_url"] = approval_url
        if change_id is not UNSET:
            field_dict["change_id"] = change_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.configuration_change_proposal_diff import ConfigurationChangeProposalDiff  # noqa: PLC0415

        d = dict(src_dict)
        applied = d.pop("applied")

        change = d.pop("change")

        diff = ConfigurationChangeProposalDiff.from_dict(d.pop("diff"))

        reason = d.pop("reason")

        def _parse_approval_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        approval_url = _parse_approval_url(d.pop("approval_url", UNSET))

        def _parse_change_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                change_id_type_0 = UUID(data)

                return change_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        change_id = _parse_change_id(d.pop("change_id", UNSET))

        configuration_change_proposal = cls(
            applied=applied,
            change=change,
            diff=diff,
            reason=reason,
            approval_url=approval_url,
            change_id=change_id,
        )

        configuration_change_proposal.additional_properties = d
        return configuration_change_proposal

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
