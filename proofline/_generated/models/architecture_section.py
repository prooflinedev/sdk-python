from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.verification_type_0 import VerificationType0
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.citation_type_0 import CitationType0
    from ..models.citation_type_1 import CitationType1
    from ..models.untrusted import Untrusted


T = TypeVar("T", bound="ArchitectureSection")


@_attrs_define
class ArchitectureSection:
    """
    Attributes:
        readable (bool):
        section_key (str):
        verification (Literal['UNVERIFIED'] | VerificationType0): Whether a page's claims were checked against the code
            they cite.
        body_markdown (None | Unset | Untrusted): Null for a section the holder may not read.
        citations (list[CitationType0 | CitationType1] | None | Unset):
        repository_full_name (None | Unset | Untrusted):
        repository_id (None | Unset | UUID):
    """

    readable: bool
    section_key: str
    verification: Literal["UNVERIFIED"] | VerificationType0
    body_markdown: None | Unset | Untrusted = UNSET
    citations: list[CitationType0 | CitationType1] | None | Unset = UNSET
    repository_full_name: None | Unset | Untrusted = UNSET
    repository_id: None | Unset | UUID = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.citation_type_0 import CitationType0  # noqa: PLC0415
        from ..models.untrusted import Untrusted  # noqa: PLC0415

        readable = self.readable

        section_key = self.section_key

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

        citations: list[dict[str, Any]] | None | Unset
        if isinstance(self.citations, Unset):
            citations = UNSET
        elif isinstance(self.citations, list):
            citations = []
            for citations_type_0_item_data in self.citations:
                citations_type_0_item: dict[str, Any]
                if isinstance(citations_type_0_item_data, CitationType0):
                    citations_type_0_item = citations_type_0_item_data.to_dict()
                else:
                    citations_type_0_item = citations_type_0_item_data.to_dict()

                citations.append(citations_type_0_item)

        else:
            citations = self.citations

        repository_full_name: dict[str, Any] | None | Unset
        if isinstance(self.repository_full_name, Unset):
            repository_full_name = UNSET
        elif isinstance(self.repository_full_name, Untrusted):
            repository_full_name = self.repository_full_name.to_dict()
        else:
            repository_full_name = self.repository_full_name

        repository_id: None | str | Unset
        if isinstance(self.repository_id, Unset):
            repository_id = UNSET
        elif isinstance(self.repository_id, UUID):
            repository_id = str(self.repository_id)
        else:
            repository_id = self.repository_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "readable": readable,
                "section_key": section_key,
                "verification": verification,
            }
        )
        if body_markdown is not UNSET:
            field_dict["body_markdown"] = body_markdown
        if citations is not UNSET:
            field_dict["citations"] = citations
        if repository_full_name is not UNSET:
            field_dict["repository_full_name"] = repository_full_name
        if repository_id is not UNSET:
            field_dict["repository_id"] = repository_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.citation_type_0 import CitationType0  # noqa: PLC0415
        from ..models.citation_type_1 import CitationType1  # noqa: PLC0415
        from ..models.untrusted import Untrusted  # noqa: PLC0415

        d = dict(src_dict)
        readable = d.pop("readable")

        section_key = d.pop("section_key")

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

        def _parse_citations(data: object) -> list[CitationType0 | CitationType1] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                citations_type_0 = []
                _citations_type_0 = data
                for citations_type_0_item_data in _citations_type_0:

                    def _parse_citations_type_0_item(data: object) -> CitationType0 | CitationType1:
                        try:
                            if not isinstance(data, dict):
                                raise TypeError()
                            componentsschemas_citation_type_0 = CitationType0.from_dict(data)

                            return componentsschemas_citation_type_0
                        except (TypeError, ValueError, AttributeError, KeyError):
                            pass
                        if not isinstance(data, dict):
                            raise TypeError()
                        componentsschemas_citation_type_1 = CitationType1.from_dict(data)

                        return componentsschemas_citation_type_1

                    citations_type_0_item = _parse_citations_type_0_item(citations_type_0_item_data)

                    citations_type_0.append(citations_type_0_item)

                return citations_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[CitationType0 | CitationType1] | None | Unset, data)

        citations = _parse_citations(d.pop("citations", UNSET))

        def _parse_repository_full_name(data: object) -> None | Unset | Untrusted:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                repository_full_name_type_0 = Untrusted.from_dict(data)

                return repository_full_name_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | Untrusted, data)

        repository_full_name = _parse_repository_full_name(d.pop("repository_full_name", UNSET))

        def _parse_repository_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                repository_id_type_0 = UUID(data)

                return repository_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        repository_id = _parse_repository_id(d.pop("repository_id", UNSET))

        architecture_section = cls(
            readable=readable,
            section_key=section_key,
            verification=verification,
            body_markdown=body_markdown,
            citations=citations,
            repository_full_name=repository_full_name,
            repository_id=repository_id,
        )

        architecture_section.additional_properties = d
        return architecture_section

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
