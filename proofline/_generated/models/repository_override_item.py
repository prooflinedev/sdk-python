from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.repository_override_source import RepositoryOverrideSource
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.repository_override_file_source import RepositoryOverrideFileSource


T = TypeVar("T", bound="RepositoryOverrideItem")


@_attrs_define
class RepositoryOverrideItem:
    """
    Attributes:
        full_name (str):
        repository_id (UUID):
        source (RepositoryOverrideSource):
        file_source (None | RepositoryOverrideFileSource | Unset): Present only when source is file and one line
            declares the override.
             A file pre-merge check has none.
        value (int | None | Unset): The declared percent of a sample_percent override. 0 means the
             repository gets no automatic reviews. Absent for other keys and when
             the repository turns reviews off.
    """

    full_name: str
    repository_id: UUID
    source: RepositoryOverrideSource
    file_source: None | RepositoryOverrideFileSource | Unset = UNSET
    value: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.repository_override_file_source import RepositoryOverrideFileSource  # noqa: PLC0415

        full_name = self.full_name

        repository_id = str(self.repository_id)

        source = self.source.value

        file_source: dict[str, Any] | None | Unset
        if isinstance(self.file_source, Unset):
            file_source = UNSET
        elif isinstance(self.file_source, RepositoryOverrideFileSource):
            file_source = self.file_source.to_dict()
        else:
            file_source = self.file_source

        value: int | None | Unset
        if isinstance(self.value, Unset):
            value = UNSET
        else:
            value = self.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "full_name": full_name,
                "repository_id": repository_id,
                "source": source,
            }
        )
        if file_source is not UNSET:
            field_dict["file_source"] = file_source
        if value is not UNSET:
            field_dict["value"] = value

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.repository_override_file_source import RepositoryOverrideFileSource  # noqa: PLC0415

        d = dict(src_dict)
        full_name = d.pop("full_name")

        repository_id = UUID(d.pop("repository_id"))

        source = RepositoryOverrideSource(d.pop("source"))

        def _parse_file_source(data: object) -> None | RepositoryOverrideFileSource | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                file_source_type_0 = RepositoryOverrideFileSource.from_dict(data)

                return file_source_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | RepositoryOverrideFileSource | Unset, data)

        file_source = _parse_file_source(d.pop("file_source", UNSET))

        def _parse_value(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        value = _parse_value(d.pop("value", UNSET))

        repository_override_item = cls(
            full_name=full_name,
            repository_id=repository_id,
            source=source,
            file_source=file_source,
            value=value,
        )

        repository_override_item.additional_properties = d
        return repository_override_item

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
