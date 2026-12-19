from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..models.automatic_fix_finding_class import AutomaticFixFindingClass
from ..types import UNSET, Unset

T = TypeVar("T", bound="FixRuleUpdate")


@_attrs_define
class FixRuleUpdate:
    """A save of a pair's rule (`PUT /v2/orgs/{org_id}/fix-rules`): the scope to
    grant and the pair's grant that the saving administrator reviewed.

       Attributes:
           environment_id (UUID):
           finding_classes (list[AutomaticFixFindingClass]): Only confirmed findings in these classes may consume this
               rule.
           max_open_pull_requests (int): Includes draft pull requests. The product ceiling is five.
           repository_id (UUID):
           request_scan_confirmations (bool | Unset): As [`RuleScope::request_scan_confirmations`]. Default: False.
           reviewed_rule_id (None | Unset | UUID): The live grant of the pair that the administrator reviewed, or null
                when the pair had none. When the pair holds another grant, or none
                where one was reviewed, the save changes nothing and answers 409.
                Left out, the save replaces whichever grant the pair holds.
    """

    environment_id: UUID
    finding_classes: list[AutomaticFixFindingClass]
    max_open_pull_requests: int
    repository_id: UUID
    request_scan_confirmations: bool | Unset = False
    reviewed_rule_id: None | Unset | UUID = UNSET

    def to_dict(self) -> dict[str, Any]:
        environment_id = str(self.environment_id)

        finding_classes = []
        for finding_classes_item_data in self.finding_classes:
            finding_classes_item = finding_classes_item_data.value
            finding_classes.append(finding_classes_item)

        max_open_pull_requests = self.max_open_pull_requests

        repository_id = str(self.repository_id)

        request_scan_confirmations = self.request_scan_confirmations

        reviewed_rule_id: None | str | Unset
        if isinstance(self.reviewed_rule_id, Unset):
            reviewed_rule_id = UNSET
        elif isinstance(self.reviewed_rule_id, UUID):
            reviewed_rule_id = str(self.reviewed_rule_id)
        else:
            reviewed_rule_id = self.reviewed_rule_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "environment_id": environment_id,
                "finding_classes": finding_classes,
                "max_open_pull_requests": max_open_pull_requests,
                "repository_id": repository_id,
            }
        )
        if request_scan_confirmations is not UNSET:
            field_dict["request_scan_confirmations"] = request_scan_confirmations
        if reviewed_rule_id is not UNSET:
            field_dict["reviewed_rule_id"] = reviewed_rule_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        environment_id = UUID(d.pop("environment_id"))

        finding_classes = []
        _finding_classes = d.pop("finding_classes")
        for finding_classes_item_data in _finding_classes:
            finding_classes_item = AutomaticFixFindingClass(finding_classes_item_data)

            finding_classes.append(finding_classes_item)

        max_open_pull_requests = d.pop("max_open_pull_requests")

        repository_id = UUID(d.pop("repository_id"))

        request_scan_confirmations = d.pop("request_scan_confirmations", UNSET)

        def _parse_reviewed_rule_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                reviewed_rule_id_type_0 = UUID(data)

                return reviewed_rule_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        reviewed_rule_id = _parse_reviewed_rule_id(d.pop("reviewed_rule_id", UNSET))

        fix_rule_update = cls(
            environment_id=environment_id,
            finding_classes=finding_classes,
            max_open_pull_requests=max_open_pull_requests,
            repository_id=repository_id,
            request_scan_confirmations=request_scan_confirmations,
            reviewed_rule_id=reviewed_rule_id,
        )

        return fix_rule_update
