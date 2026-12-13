from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.rule_owner import RuleOwner
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.rule_checked_line import RuleCheckedLine
    from ..models.rule_pinned_file import RulePinnedFile


T = TypeVar("T", bound="RuleApplied")


@_attrs_define
class RuleApplied:
    """One rule or guideline file the review used, or skipped with a reason.

    Attributes:
        name (str): A rule's key, a guideline file's path or a learned rule's approved
             text.
        owner (RuleOwner): Where a rule is kept.
        applies_to (None | str | Unset): The paths a guideline file applies to.
        file (None | RulePinnedFile | Unset): The repository file and commit the review read the rule from, and the
             line of a configuration file rule's key.
        revision (int | None | Unset): The revision of a Proofline rule the review used.
        skipped (None | str | Unset): Why the review did not use it, when it did not.
        source_lines (list[RuleCheckedLine] | Unset): The requirement lines the review checked in a used guideline file,
             each a path and line at the file's commit. The path can be a resolved
             file rather than the scoped alias. Absent for every other entry. Named
             to sort after the earlier fields, so the SDKs' positional parameters
             keep their order.
    """

    name: str
    owner: RuleOwner
    applies_to: None | str | Unset = UNSET
    file: None | RulePinnedFile | Unset = UNSET
    revision: int | None | Unset = UNSET
    skipped: None | str | Unset = UNSET
    source_lines: list[RuleCheckedLine] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.rule_pinned_file import RulePinnedFile  # noqa: PLC0415

        name = self.name

        owner = self.owner.value

        applies_to: None | str | Unset
        if isinstance(self.applies_to, Unset):
            applies_to = UNSET
        else:
            applies_to = self.applies_to

        file: dict[str, Any] | None | Unset
        if isinstance(self.file, Unset):
            file = UNSET
        elif isinstance(self.file, RulePinnedFile):
            file = self.file.to_dict()
        else:
            file = self.file

        revision: int | None | Unset
        if isinstance(self.revision, Unset):
            revision = UNSET
        else:
            revision = self.revision

        skipped: None | str | Unset
        if isinstance(self.skipped, Unset):
            skipped = UNSET
        else:
            skipped = self.skipped

        source_lines: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.source_lines, Unset):
            source_lines = []
            for source_lines_item_data in self.source_lines:
                source_lines_item = source_lines_item_data.to_dict()
                source_lines.append(source_lines_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "owner": owner,
            }
        )
        if applies_to is not UNSET:
            field_dict["applies_to"] = applies_to
        if file is not UNSET:
            field_dict["file"] = file
        if revision is not UNSET:
            field_dict["revision"] = revision
        if skipped is not UNSET:
            field_dict["skipped"] = skipped
        if source_lines is not UNSET:
            field_dict["source_lines"] = source_lines

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.rule_checked_line import RuleCheckedLine  # noqa: PLC0415
        from ..models.rule_pinned_file import RulePinnedFile  # noqa: PLC0415

        d = dict(src_dict)
        name = d.pop("name")

        owner = RuleOwner(d.pop("owner"))

        def _parse_applies_to(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        applies_to = _parse_applies_to(d.pop("applies_to", UNSET))

        def _parse_file(data: object) -> None | RulePinnedFile | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                file_type_0 = RulePinnedFile.from_dict(data)

                return file_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | RulePinnedFile | Unset, data)

        file = _parse_file(d.pop("file", UNSET))

        def _parse_revision(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        revision = _parse_revision(d.pop("revision", UNSET))

        def _parse_skipped(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        skipped = _parse_skipped(d.pop("skipped", UNSET))

        _source_lines = d.pop("source_lines", UNSET)
        source_lines: list[RuleCheckedLine] | Unset = UNSET
        if _source_lines is not UNSET:
            source_lines = []
            for source_lines_item_data in _source_lines:
                source_lines_item = RuleCheckedLine.from_dict(source_lines_item_data)

                source_lines.append(source_lines_item)

        rule_applied = cls(
            name=name,
            owner=owner,
            applies_to=applies_to,
            file=file,
            revision=revision,
            skipped=skipped,
            source_lines=source_lines,
        )

        rule_applied.additional_properties = d
        return rule_applied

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
