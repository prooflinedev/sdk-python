from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.setup_plan_agent_result import SetupPlanAgentResult

T = TypeVar("T", bound="ReportSetupPlanResult")


@_attrs_define
class ReportSetupPlanResult:
    """
    Attributes:
        result (SetupPlanAgentResult):
    """

    result: SetupPlanAgentResult

    def to_dict(self) -> dict[str, Any]:
        result = self.result.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "result": result,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        result = SetupPlanAgentResult(d.pop("result"))

        report_setup_plan_result = cls(
            result=result,
        )

        return report_setup_plan_result
