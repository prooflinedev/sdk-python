from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.premerge_check_verdict_type_0 import PremergeCheckVerdictType0
from ..types import UNSET, Unset

T = TypeVar("T", bound="PremergeCheckLastRun")


@_attrs_define
class PremergeCheckLastRun:
    """One check's newest run in a repository: the head it read and what it
    concluded.

       Attributes:
           created_at (datetime.datetime):
           head_sha (str):
           pull_request_number (int):
           status (Literal['PENDING'] | Literal['PUBLISHED'] | Literal['SUPERSEDED']):
           finding (None | str | Unset): What the run found, as its Check says it, when the run recorded an
                evaluation. A coverage run keeps its own output.
           verdict (Literal['NOT_APPLICABLE'] | None | PremergeCheckVerdictType0 | Unset): Absent until the run is
               evaluated.
    """

    created_at: datetime.datetime
    head_sha: str
    pull_request_number: int
    status: Literal["PENDING"] | Literal["PUBLISHED"] | Literal["SUPERSEDED"]
    finding: None | str | Unset = UNSET
    verdict: Literal["NOT_APPLICABLE"] | None | PremergeCheckVerdictType0 | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        created_at = self.created_at.isoformat()

        head_sha = self.head_sha

        pull_request_number = self.pull_request_number

        status: Literal["PENDING"] | Literal["PUBLISHED"] | Literal["SUPERSEDED"]
        status = self.status

        finding: None | str | Unset
        if isinstance(self.finding, Unset):
            finding = UNSET
        else:
            finding = self.finding

        verdict: Literal["NOT_APPLICABLE"] | None | str | Unset
        if isinstance(self.verdict, Unset):
            verdict = UNSET
        elif isinstance(self.verdict, PremergeCheckVerdictType0):
            verdict = self.verdict.value
        else:
            verdict = self.verdict

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "created_at": created_at,
                "head_sha": head_sha,
                "pull_request_number": pull_request_number,
                "status": status,
            }
        )
        if finding is not UNSET:
            field_dict["finding"] = finding
        if verdict is not UNSET:
            field_dict["verdict"] = verdict

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        head_sha = d.pop("head_sha")

        pull_request_number = d.pop("pull_request_number")

        def _parse_status(
            data: object,
        ) -> Literal["PENDING"] | Literal["PUBLISHED"] | Literal["SUPERSEDED"]:
            try:
                if not (type(data) is str and data == "PENDING"):
                    raise TypeError()
                componentsschemas_premerge_check_run_status_type_0 = cast(Literal["PENDING"], data)
                if componentsschemas_premerge_check_run_status_type_0 != "PENDING":
                    raise ValueError(
                        f"/components/schemas/PremergeCheckRunStatus_type_0 must match const 'PENDING', got '{componentsschemas_premerge_check_run_status_type_0}'"
                    )
                return componentsschemas_premerge_check_run_status_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "PUBLISHED"):
                    raise TypeError()
                componentsschemas_premerge_check_run_status_type_1 = cast(
                    Literal["PUBLISHED"], data
                )
                if componentsschemas_premerge_check_run_status_type_1 != "PUBLISHED":
                    raise ValueError(
                        f"/components/schemas/PremergeCheckRunStatus_type_1 must match const 'PUBLISHED', got '{componentsschemas_premerge_check_run_status_type_1}'"
                    )
                return componentsschemas_premerge_check_run_status_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "SUPERSEDED"):
                raise TypeError()
            componentsschemas_premerge_check_run_status_type_2 = cast(Literal["SUPERSEDED"], data)
            if componentsschemas_premerge_check_run_status_type_2 != "SUPERSEDED":
                raise ValueError(
                    f"/components/schemas/PremergeCheckRunStatus_type_2 must match const 'SUPERSEDED', got '{componentsschemas_premerge_check_run_status_type_2}'"
                )
            return componentsschemas_premerge_check_run_status_type_2

        status = _parse_status(d.pop("status"))

        def _parse_finding(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        finding = _parse_finding(d.pop("finding", UNSET))

        def _parse_verdict(
            data: object,
        ) -> Literal["NOT_APPLICABLE"] | None | PremergeCheckVerdictType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_premerge_check_verdict_type_0 = PremergeCheckVerdictType0(data)

                return componentsschemas_premerge_check_verdict_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "NOT_APPLICABLE"):
                    raise TypeError()
                componentsschemas_premerge_check_verdict_type_1 = cast(
                    Literal["NOT_APPLICABLE"], data
                )
                if componentsschemas_premerge_check_verdict_type_1 != "NOT_APPLICABLE":
                    raise ValueError(
                        f"/components/schemas/PremergeCheckVerdict_type_1 must match const 'NOT_APPLICABLE', got '{componentsschemas_premerge_check_verdict_type_1}'"
                    )
                return componentsschemas_premerge_check_verdict_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Literal["NOT_APPLICABLE"] | None | PremergeCheckVerdictType0 | Unset, data)

        verdict = _parse_verdict(d.pop("verdict", UNSET))

        premerge_check_last_run = cls(
            created_at=created_at,
            head_sha=head_sha,
            pull_request_number=pull_request_number,
            status=status,
            finding=finding,
            verdict=verdict,
        )

        premerge_check_last_run.additional_properties = d
        return premerge_check_last_run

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
