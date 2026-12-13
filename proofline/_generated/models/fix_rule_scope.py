from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.automatic_fix_finding_class import AutomaticFixFindingClass
from ..types import UNSET, Unset

T = TypeVar("T", bound="FixRuleScope")


@_attrs_define
class FixRuleScope:
    """
    Attributes:
        environment_id (UUID):
        finding_classes (list[AutomaticFixFindingClass]): Only confirmed findings in these classes may consume this
            rule.
        max_open_pull_requests (int): Includes draft pull requests. The product ceiling is five.
        repository_id (UUID):
        request_scan_confirmations (bool | Unset): Lets the rule request confirmation of each new problem the
            environment
             check reports, just as a person can. Off by default. An administrator
             can enable it if the deployment allows it for the organization and
             the rule includes new problems (`SCAN` in `finding_classes`). Default: False.
    """

    environment_id: UUID
    finding_classes: list[AutomaticFixFindingClass]
    max_open_pull_requests: int
    repository_id: UUID
    request_scan_confirmations: bool | Unset = False

    def to_dict(self) -> dict[str, Any]:
        environment_id = str(self.environment_id)

        finding_classes = []
        for finding_classes_item_data in self.finding_classes:
            finding_classes_item = finding_classes_item_data.value
            finding_classes.append(finding_classes_item)

        max_open_pull_requests = self.max_open_pull_requests

        repository_id = str(self.repository_id)

        request_scan_confirmations = self.request_scan_confirmations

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

        fix_rule_scope = cls(
            environment_id=environment_id,
            finding_classes=finding_classes,
            max_open_pull_requests=max_open_pull_requests,
            repository_id=repository_id,
            request_scan_confirmations=request_scan_confirmations,
        )

        return fix_rule_scope
