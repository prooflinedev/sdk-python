from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.wiki_build import WikiBuild
    from ..models.wiki_page_summary import WikiPageSummary


T = TypeVar("T", bound="WikiPages")


@_attrs_define
class WikiPages:
    """
    Attributes:
        build (WikiBuild):
        pages (list[WikiPageSummary]):
        repository_id (UUID):
    """

    build: WikiBuild
    pages: list[WikiPageSummary]
    repository_id: UUID
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        build = self.build.to_dict()

        pages = []
        for pages_item_data in self.pages:
            pages_item = pages_item_data.to_dict()
            pages.append(pages_item)

        repository_id = str(self.repository_id)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "build": build,
                "pages": pages,
                "repository_id": repository_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.wiki_build import WikiBuild  # noqa: PLC0415
        from ..models.wiki_page_summary import WikiPageSummary  # noqa: PLC0415

        d = dict(src_dict)
        build = WikiBuild.from_dict(d.pop("build"))

        pages = []
        _pages = d.pop("pages")
        for pages_item_data in _pages:
            pages_item = WikiPageSummary.from_dict(pages_item_data)

            pages.append(pages_item)

        repository_id = UUID(d.pop("repository_id"))

        wiki_pages = cls(
            build=build,
            pages=pages,
            repository_id=repository_id,
        )

        wiki_pages.additional_properties = d
        return wiki_pages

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
