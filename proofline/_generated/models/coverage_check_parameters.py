from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.coverage_report_source_type_0 import CoverageReportSourceType0
    from ..models.coverage_report_source_type_1 import CoverageReportSourceType1


T = TypeVar("T", bound="CoverageCheckParameters")


@_attrs_define
class CoverageCheckParameters:
    """A `COVERAGE` check's definition.

    Attributes:
        min_changed_line_percent (int): The share of changed executable lines that must be covered, a whole
             percent from 1 to 100.
        source (CoverageReportSourceType0 | CoverageReportSourceType1): Where a `COVERAGE` check reads its reports.
        exclusions (list[str] | Unset): Globs of changed paths the check ignores, at most 20 of at most 200
             characters.
        max_total_drop_points (int | None | Unset): The most total coverage may fall from the merge base's report, in
             whole points from 0 to 100. Absent, the total is not compared.
        wait_minutes (int | Unset): How long the check waits for the head's report, 1 to 360 minutes. Default: 60.
    """

    min_changed_line_percent: int
    source: CoverageReportSourceType0 | CoverageReportSourceType1
    exclusions: list[str] | Unset = UNSET
    max_total_drop_points: int | None | Unset = UNSET
    wait_minutes: int | Unset = 60

    def to_dict(self) -> dict[str, Any]:
        from ..models.coverage_report_source_type_0 import CoverageReportSourceType0  # noqa: PLC0415

        min_changed_line_percent = self.min_changed_line_percent

        source: dict[str, Any]
        if isinstance(self.source, CoverageReportSourceType0):
            source = self.source.to_dict()
        else:
            source = self.source.to_dict()

        exclusions: list[str] | Unset = UNSET
        if not isinstance(self.exclusions, Unset):
            exclusions = self.exclusions

        max_total_drop_points: int | None | Unset
        if isinstance(self.max_total_drop_points, Unset):
            max_total_drop_points = UNSET
        else:
            max_total_drop_points = self.max_total_drop_points

        wait_minutes = self.wait_minutes

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "min_changed_line_percent": min_changed_line_percent,
                "source": source,
            }
        )
        if exclusions is not UNSET:
            field_dict["exclusions"] = exclusions
        if max_total_drop_points is not UNSET:
            field_dict["max_total_drop_points"] = max_total_drop_points
        if wait_minutes is not UNSET:
            field_dict["wait_minutes"] = wait_minutes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.coverage_report_source_type_0 import CoverageReportSourceType0  # noqa: PLC0415
        from ..models.coverage_report_source_type_1 import CoverageReportSourceType1  # noqa: PLC0415

        d = dict(src_dict)
        min_changed_line_percent = d.pop("min_changed_line_percent")

        def _parse_source(data: object) -> CoverageReportSourceType0 | CoverageReportSourceType1:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_coverage_report_source_type_0 = (
                    CoverageReportSourceType0.from_dict(data)
                )

                return componentsschemas_coverage_report_source_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            componentsschemas_coverage_report_source_type_1 = CoverageReportSourceType1.from_dict(
                data
            )

            return componentsschemas_coverage_report_source_type_1

        source = _parse_source(d.pop("source"))

        exclusions = cast(list[str], d.pop("exclusions", UNSET))

        def _parse_max_total_drop_points(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_total_drop_points = _parse_max_total_drop_points(d.pop("max_total_drop_points", UNSET))

        wait_minutes = d.pop("wait_minutes", UNSET)

        coverage_check_parameters = cls(
            min_changed_line_percent=min_changed_line_percent,
            source=source,
            exclusions=exclusions,
            max_total_drop_points=max_total_drop_points,
            wait_minutes=wait_minutes,
        )

        return coverage_check_parameters
