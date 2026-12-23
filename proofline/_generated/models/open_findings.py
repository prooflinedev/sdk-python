from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.open_finding import OpenFinding
    from ..models.review_run_status import ReviewRunStatus
    from ..models.reviewed_change import ReviewedChange


T = TypeVar("T", bound="OpenFindings")


@_attrs_define
class OpenFindings:
    """What `list_open_findings` and its API v2 route answer about the live head
    of a pull request or merge request.

       Attributes:
           head_commit_sha (str): The live head the provider reported.
           status (Literal['AVAILABLE'] | Literal['PENDING'] | Literal['UNAVAILABLE']):
           change (None | ReviewedChange | Unset):
           items (list[OpenFinding] | None | Unset): The open findings, most severe first. Null unless `status` is
                `AVAILABLE`: null never means the head has none.
           reason (None | str | Unset): `NO_ENV_REVIEW_AT_HEAD` when no review with an environment or code
                assessment ran on the live head. Absent otherwise.
           review (None | ReviewRunStatus | Unset): The review of the live head. Absent when none ran.
           truncated (bool | None | Unset): Whether more than 50 findings are open. Present with `items`.
    """

    head_commit_sha: str
    status: Literal["AVAILABLE"] | Literal["PENDING"] | Literal["UNAVAILABLE"]
    change: None | ReviewedChange | Unset = UNSET
    items: list[OpenFinding] | None | Unset = UNSET
    reason: None | str | Unset = UNSET
    review: None | ReviewRunStatus | Unset = UNSET
    truncated: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.review_run_status import ReviewRunStatus  # noqa: PLC0415
        from ..models.reviewed_change import ReviewedChange  # noqa: PLC0415

        head_commit_sha = self.head_commit_sha

        status: Literal["AVAILABLE"] | Literal["PENDING"] | Literal["UNAVAILABLE"]
        status = self.status

        change: dict[str, Any] | None | Unset
        if isinstance(self.change, Unset):
            change = UNSET
        elif isinstance(self.change, ReviewedChange):
            change = self.change.to_dict()
        else:
            change = self.change

        items: list[dict[str, Any]] | None | Unset
        if isinstance(self.items, Unset):
            items = UNSET
        elif isinstance(self.items, list):
            items = []
            for items_type_0_item_data in self.items:
                items_type_0_item = items_type_0_item_data.to_dict()
                items.append(items_type_0_item)

        else:
            items = self.items

        reason: None | str | Unset
        if isinstance(self.reason, Unset):
            reason = UNSET
        else:
            reason = self.reason

        review: dict[str, Any] | None | Unset
        if isinstance(self.review, Unset):
            review = UNSET
        elif isinstance(self.review, ReviewRunStatus):
            review = self.review.to_dict()
        else:
            review = self.review

        truncated: bool | None | Unset
        if isinstance(self.truncated, Unset):
            truncated = UNSET
        else:
            truncated = self.truncated

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "head_commit_sha": head_commit_sha,
                "status": status,
            }
        )
        if change is not UNSET:
            field_dict["change"] = change
        if items is not UNSET:
            field_dict["items"] = items
        if reason is not UNSET:
            field_dict["reason"] = reason
        if review is not UNSET:
            field_dict["review"] = review
        if truncated is not UNSET:
            field_dict["truncated"] = truncated

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.open_finding import OpenFinding  # noqa: PLC0415
        from ..models.review_run_status import ReviewRunStatus  # noqa: PLC0415
        from ..models.reviewed_change import ReviewedChange  # noqa: PLC0415

        d = dict(src_dict)
        head_commit_sha = d.pop("head_commit_sha")

        def _parse_status(
            data: object,
        ) -> Literal["AVAILABLE"] | Literal["PENDING"] | Literal["UNAVAILABLE"]:
            try:
                if not (type(data) is str and data == "AVAILABLE"):
                    raise TypeError()
                componentsschemas_open_findings_status_type_0 = cast(Literal["AVAILABLE"], data)
                if componentsschemas_open_findings_status_type_0 != "AVAILABLE":
                    raise ValueError(
                        f"/components/schemas/OpenFindingsStatus_type_0 must match const 'AVAILABLE', got '{componentsschemas_open_findings_status_type_0}'"
                    )
                return componentsschemas_open_findings_status_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "PENDING"):
                    raise TypeError()
                componentsschemas_open_findings_status_type_1 = cast(Literal["PENDING"], data)
                if componentsschemas_open_findings_status_type_1 != "PENDING":
                    raise ValueError(
                        f"/components/schemas/OpenFindingsStatus_type_1 must match const 'PENDING', got '{componentsschemas_open_findings_status_type_1}'"
                    )
                return componentsschemas_open_findings_status_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "UNAVAILABLE"):
                raise TypeError()
            componentsschemas_open_findings_status_type_2 = cast(Literal["UNAVAILABLE"], data)
            if componentsschemas_open_findings_status_type_2 != "UNAVAILABLE":
                raise ValueError(
                    f"/components/schemas/OpenFindingsStatus_type_2 must match const 'UNAVAILABLE', got '{componentsschemas_open_findings_status_type_2}'"
                )
            return componentsschemas_open_findings_status_type_2

        status = _parse_status(d.pop("status"))

        def _parse_change(data: object) -> None | ReviewedChange | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                change_type_0 = ReviewedChange.from_dict(data)

                return change_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ReviewedChange | Unset, data)

        change = _parse_change(d.pop("change", UNSET))

        def _parse_items(data: object) -> list[OpenFinding] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                items_type_0 = []
                _items_type_0 = data
                for items_type_0_item_data in _items_type_0:
                    items_type_0_item = OpenFinding.from_dict(items_type_0_item_data)

                    items_type_0.append(items_type_0_item)

                return items_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[OpenFinding] | None | Unset, data)

        items = _parse_items(d.pop("items", UNSET))

        def _parse_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reason = _parse_reason(d.pop("reason", UNSET))

        def _parse_review(data: object) -> None | ReviewRunStatus | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                review_type_0 = ReviewRunStatus.from_dict(data)

                return review_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ReviewRunStatus | Unset, data)

        review = _parse_review(d.pop("review", UNSET))

        def _parse_truncated(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        truncated = _parse_truncated(d.pop("truncated", UNSET))

        open_findings = cls(
            head_commit_sha=head_commit_sha,
            status=status,
            change=change,
            items=items,
            reason=reason,
            review=review,
            truncated=truncated,
        )

        open_findings.additional_properties = d
        return open_findings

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
