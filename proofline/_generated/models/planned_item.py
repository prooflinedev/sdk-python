from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.setup_plan_item_type_0 import SetupPlanItemType0
    from ..models.setup_plan_item_type_1 import SetupPlanItemType1
    from ..models.setup_plan_pull_request import SetupPlanPullRequest
    from ..models.setup_plan_report import SetupPlanReport


T = TypeVar("T", bound="PlannedItem")


@_attrs_define
class PlannedItem:
    """
    Attributes:
        id (UUID):
        specification (SetupPlanItemType0 | SetupPlanItemType1): Each environment references the connection for its
            cloud and account.
        report (None | SetupPlanReport | Unset):
        resource_id (None | Unset | UUID):
        pull_request (None | SetupPlanPullRequest | Unset):
    """

    id: UUID
    specification: SetupPlanItemType0 | SetupPlanItemType1
    report: None | SetupPlanReport | Unset = UNSET
    resource_id: None | Unset | UUID = UNSET
    pull_request: None | SetupPlanPullRequest | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.setup_plan_item_type_0 import SetupPlanItemType0  # noqa: PLC0415
        from ..models.setup_plan_pull_request import SetupPlanPullRequest  # noqa: PLC0415
        from ..models.setup_plan_report import SetupPlanReport  # noqa: PLC0415

        id = str(self.id)

        specification: dict[str, Any]
        if isinstance(self.specification, SetupPlanItemType0):
            specification = self.specification.to_dict()
        else:
            specification = self.specification.to_dict()

        report: dict[str, Any] | None | Unset
        if isinstance(self.report, Unset):
            report = UNSET
        elif isinstance(self.report, SetupPlanReport):
            report = self.report.to_dict()
        else:
            report = self.report

        resource_id: None | str | Unset
        if isinstance(self.resource_id, Unset):
            resource_id = UNSET
        elif isinstance(self.resource_id, UUID):
            resource_id = str(self.resource_id)
        else:
            resource_id = self.resource_id

        pull_request: dict[str, Any] | None | Unset
        if isinstance(self.pull_request, Unset):
            pull_request = UNSET
        elif isinstance(self.pull_request, SetupPlanPullRequest):
            pull_request = self.pull_request.to_dict()
        else:
            pull_request = self.pull_request

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "specification": specification,
            }
        )
        if report is not UNSET:
            field_dict["report"] = report
        if resource_id is not UNSET:
            field_dict["resource_id"] = resource_id
        if pull_request is not UNSET:
            field_dict["pull_request"] = pull_request

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.setup_plan_item_type_0 import SetupPlanItemType0  # noqa: PLC0415
        from ..models.setup_plan_item_type_1 import SetupPlanItemType1  # noqa: PLC0415
        from ..models.setup_plan_pull_request import SetupPlanPullRequest  # noqa: PLC0415
        from ..models.setup_plan_report import SetupPlanReport  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        def _parse_specification(data: object) -> SetupPlanItemType0 | SetupPlanItemType1:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_setup_plan_item_type_0 = SetupPlanItemType0.from_dict(data)

                return componentsschemas_setup_plan_item_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            componentsschemas_setup_plan_item_type_1 = SetupPlanItemType1.from_dict(data)

            return componentsschemas_setup_plan_item_type_1

        specification = _parse_specification(d.pop("specification"))

        def _parse_report(data: object) -> None | SetupPlanReport | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                report_type_0 = SetupPlanReport.from_dict(data)

                return report_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SetupPlanReport | Unset, data)

        report = _parse_report(d.pop("report", UNSET))

        def _parse_resource_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                resource_id_type_0 = UUID(data)

                return resource_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        resource_id = _parse_resource_id(d.pop("resource_id", UNSET))

        def _parse_pull_request(data: object) -> None | SetupPlanPullRequest | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                pull_request_type_0 = SetupPlanPullRequest.from_dict(data)

                return pull_request_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SetupPlanPullRequest | Unset, data)

        pull_request = _parse_pull_request(d.pop("pull_request", UNSET))

        planned_item = cls(
            id=id,
            specification=specification,
            report=report,
            resource_id=resource_id,
            pull_request=pull_request,
        )

        planned_item.additional_properties = d
        return planned_item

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
