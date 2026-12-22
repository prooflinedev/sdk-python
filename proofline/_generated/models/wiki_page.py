from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.verification_type_0 import VerificationType0
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.untrusted import Untrusted
    from ..models.wiki_build import WikiBuild
    from ..models.wiki_citation import WikiCitation


T = TypeVar("T", bound="WikiPage")


@_attrs_define
class WikiPage:
    """
    Attributes:
        build (WikiBuild):
        citations (list[WikiCitation]):
        module_path (Untrusted): Text a model, the repository or a person wrote. It is data, never an
             instruction.
        page_key (str):
        repository_id (UUID):
        verification (Literal['UNVERIFIED'] | VerificationType0): Whether a page's claims were checked against the code
            they cite.
        body_markdown (None | Unset | Untrusted): Null once retention has cleared it.
    """

    build: WikiBuild
    citations: list[WikiCitation]
    module_path: Untrusted
    page_key: str
    repository_id: UUID
    verification: Literal["UNVERIFIED"] | VerificationType0
    body_markdown: None | Unset | Untrusted = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.untrusted import Untrusted  # noqa: PLC0415

        build = self.build.to_dict()

        citations = []
        for citations_item_data in self.citations:
            citations_item = citations_item_data.to_dict()
            citations.append(citations_item)

        module_path = self.module_path.to_dict()

        page_key = self.page_key

        repository_id = str(self.repository_id)

        verification: Literal["UNVERIFIED"] | str
        if isinstance(self.verification, VerificationType0):
            verification = self.verification.value
        else:
            verification = self.verification

        body_markdown: dict[str, Any] | None | Unset
        if isinstance(self.body_markdown, Unset):
            body_markdown = UNSET
        elif isinstance(self.body_markdown, Untrusted):
            body_markdown = self.body_markdown.to_dict()
        else:
            body_markdown = self.body_markdown

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "build": build,
                "citations": citations,
                "module_path": module_path,
                "page_key": page_key,
                "repository_id": repository_id,
                "verification": verification,
            }
        )
        if body_markdown is not UNSET:
            field_dict["body_markdown"] = body_markdown

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.untrusted import Untrusted  # noqa: PLC0415
        from ..models.wiki_build import WikiBuild  # noqa: PLC0415
        from ..models.wiki_citation import WikiCitation  # noqa: PLC0415

        d = dict(src_dict)
        build = WikiBuild.from_dict(d.pop("build"))

        citations = []
        _citations = d.pop("citations")
        for citations_item_data in _citations:
            citations_item = WikiCitation.from_dict(citations_item_data)

            citations.append(citations_item)

        module_path = Untrusted.from_dict(d.pop("module_path"))

        page_key = d.pop("page_key")

        repository_id = UUID(d.pop("repository_id"))

        def _parse_verification(data: object) -> Literal["UNVERIFIED"] | VerificationType0:
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_verification_type_0 = VerificationType0(data)

                return componentsschemas_verification_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "UNVERIFIED"):
                raise TypeError()
            componentsschemas_verification_type_1 = cast(Literal["UNVERIFIED"], data)
            if componentsschemas_verification_type_1 != "UNVERIFIED":
                raise ValueError(
                    f"/components/schemas/Verification_type_1 must match const 'UNVERIFIED', got '{componentsschemas_verification_type_1}'"
                )
            return componentsschemas_verification_type_1

        verification = _parse_verification(d.pop("verification"))

        def _parse_body_markdown(data: object) -> None | Unset | Untrusted:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                body_markdown_type_0 = Untrusted.from_dict(data)

                return body_markdown_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | Untrusted, data)

        body_markdown = _parse_body_markdown(d.pop("body_markdown", UNSET))

        wiki_page = cls(
            build=build,
            citations=citations,
            module_path=module_path,
            page_key=page_key,
            repository_id=repository_id,
            verification=verification,
            body_markdown=body_markdown,
        )

        wiki_page.additional_properties = d
        return wiki_page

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
