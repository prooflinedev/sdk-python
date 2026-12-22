from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.untrusted import Untrusted


T = TypeVar("T", bound="ReviewInvestigationSummary")


@_attrs_define
class ReviewInvestigationSummary:
    """An environment investigation's finding. `thread` and `decision` are
    always null: no GitHub thread or recorded decision settles it, so it
    stays open until a later review does not find it.

       Attributes:
           area (str):
           assessment_id (UUID):
           kind (str):
           lane (str):
           decision (None | Unset):
           detail (None | Unset | Untrusted):
           environment (None | str | Unset):
           source (None | str | Unset):
           thread (None | Unset):
           title (None | Unset | Untrusted):
    """

    area: str
    assessment_id: UUID
    kind: str
    lane: str
    decision: None | Unset = UNSET
    detail: None | Unset | Untrusted = UNSET
    environment: None | str | Unset = UNSET
    source: None | str | Unset = UNSET
    thread: None | Unset = UNSET
    title: None | Unset | Untrusted = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.untrusted import Untrusted  # noqa: PLC0415

        area = self.area

        assessment_id = str(self.assessment_id)

        kind = self.kind

        lane = self.lane

        decision = self.decision

        detail: dict[str, Any] | None | Unset
        if isinstance(self.detail, Unset):
            detail = UNSET
        elif isinstance(self.detail, Untrusted):
            detail = self.detail.to_dict()
        else:
            detail = self.detail

        environment: None | str | Unset
        if isinstance(self.environment, Unset):
            environment = UNSET
        else:
            environment = self.environment

        source: None | str | Unset
        if isinstance(self.source, Unset):
            source = UNSET
        else:
            source = self.source

        thread = self.thread

        title: dict[str, Any] | None | Unset
        if isinstance(self.title, Unset):
            title = UNSET
        elif isinstance(self.title, Untrusted):
            title = self.title.to_dict()
        else:
            title = self.title

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "area": area,
                "assessment_id": assessment_id,
                "kind": kind,
                "lane": lane,
            }
        )
        if decision is not UNSET:
            field_dict["decision"] = decision
        if detail is not UNSET:
            field_dict["detail"] = detail
        if environment is not UNSET:
            field_dict["environment"] = environment
        if source is not UNSET:
            field_dict["source"] = source
        if thread is not UNSET:
            field_dict["thread"] = thread
        if title is not UNSET:
            field_dict["title"] = title

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.untrusted import Untrusted  # noqa: PLC0415

        d = dict(src_dict)
        area = d.pop("area")

        assessment_id = UUID(d.pop("assessment_id"))

        kind = d.pop("kind")

        lane = d.pop("lane")

        decision = d.pop("decision", UNSET)

        def _parse_detail(data: object) -> None | Unset | Untrusted:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                detail_type_0 = Untrusted.from_dict(data)

                return detail_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | Untrusted, data)

        detail = _parse_detail(d.pop("detail", UNSET))

        def _parse_environment(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        environment = _parse_environment(d.pop("environment", UNSET))

        def _parse_source(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        source = _parse_source(d.pop("source", UNSET))

        thread = d.pop("thread", UNSET)

        def _parse_title(data: object) -> None | Unset | Untrusted:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                title_type_0 = Untrusted.from_dict(data)

                return title_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | Untrusted, data)

        title = _parse_title(d.pop("title", UNSET))

        review_investigation_summary = cls(
            area=area,
            assessment_id=assessment_id,
            kind=kind,
            lane=lane,
            decision=decision,
            detail=detail,
            environment=environment,
            source=source,
            thread=thread,
            title=title,
        )

        review_investigation_summary.additional_properties = d
        return review_investigation_summary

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
