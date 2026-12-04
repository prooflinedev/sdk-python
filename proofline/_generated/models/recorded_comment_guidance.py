from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.comment_guidance_source import CommentGuidanceSource


T = TypeVar("T", bound="RecordedCommentGuidance")


@_attrs_define
class RecordedCommentGuidance:
    """One comment the code assessment's orientation recorded as candidate
    guidance. It records an input the review was shown, not that the comment
    informed a finding.

       Attributes:
           source (CommentGuidanceSource | None | Unset): Where the comment is on GitHub. Null when the source is no longer
                available: its stored text expired or was purged, GitHub reported it
                deleted, or the repository's history no longer holds the recorded
                comment.
    """

    source: CommentGuidanceSource | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.comment_guidance_source import CommentGuidanceSource  # noqa: PLC0415

        source: dict[str, Any] | None | Unset
        if isinstance(self.source, Unset):
            source = UNSET
        elif isinstance(self.source, CommentGuidanceSource):
            source = self.source.to_dict()
        else:
            source = self.source

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if source is not UNSET:
            field_dict["source"] = source

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.comment_guidance_source import CommentGuidanceSource  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_source(data: object) -> CommentGuidanceSource | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                source_type_0 = CommentGuidanceSource.from_dict(data)

                return source_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CommentGuidanceSource | None | Unset, data)

        source = _parse_source(d.pop("source", UNSET))

        recorded_comment_guidance = cls(
            source=source,
        )

        recorded_comment_guidance.additional_properties = d
        return recorded_comment_guidance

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
