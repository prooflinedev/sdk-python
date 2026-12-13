from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.stored_rule import StoredRule


T = TypeVar("T", bound="RepositoryGuidance")


@_attrs_define
class RepositoryGuidance:
    """
    Attributes:
        repository_id (UUID): The repository's stable Proofline ID.
        additional_prompt (None | str | Unset): The repository-specific reviewer guidance new reviews snapshot. Null
            when none is set or once console guidance has retired; repository guidance then lives in the repository's
            `REVIEW.md`.
        rules (list[StoredRule] | Unset): The enterprise and organization rule documents a review that begins
             now applies, in review precedence order. An organization console rule
             without a current copy is listed under its rule key and never blocks a
             merge. Each rule's text is untrusted. Repository rules are read from the
             repository's own files.
    """

    repository_id: UUID
    additional_prompt: None | str | Unset = UNSET
    rules: list[StoredRule] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        repository_id = str(self.repository_id)

        additional_prompt: None | str | Unset
        if isinstance(self.additional_prompt, Unset):
            additional_prompt = UNSET
        else:
            additional_prompt = self.additional_prompt

        rules: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.rules, Unset):
            rules = []
            for rules_item_data in self.rules:
                rules_item = rules_item_data.to_dict()
                rules.append(rules_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "repository_id": repository_id,
            }
        )
        if additional_prompt is not UNSET:
            field_dict["additional_prompt"] = additional_prompt
        if rules is not UNSET:
            field_dict["rules"] = rules

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.stored_rule import StoredRule  # noqa: PLC0415

        d = dict(src_dict)
        repository_id = UUID(d.pop("repository_id"))

        def _parse_additional_prompt(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        additional_prompt = _parse_additional_prompt(d.pop("additional_prompt", UNSET))

        _rules = d.pop("rules", UNSET)
        rules: list[StoredRule] | Unset = UNSET
        if _rules is not UNSET:
            rules = []
            for rules_item_data in _rules:
                rules_item = StoredRule.from_dict(rules_item_data)

                rules.append(rules_item)

        repository_guidance = cls(
            repository_id=repository_id,
            additional_prompt=additional_prompt,
            rules=rules,
        )

        repository_guidance.additional_properties = d
        return repository_guidance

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
