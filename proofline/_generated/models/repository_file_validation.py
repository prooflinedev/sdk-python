from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.configuration_status import ConfigurationStatus

if TYPE_CHECKING:
    from ..models.repository_file_diagnostic import RepositoryFileDiagnostic


T = TypeVar("T", bound="RepositoryFileValidation")


@_attrs_define
class RepositoryFileValidation:
    """
    Attributes:
        notices (list[RepositoryFileDiagnostic]): Nonblocking notices include the key, line and locking layer for each
             submitted setting that an organization or enterprise lock overrides.
        status (ConfigurationStatus):
    """

    notices: list[RepositoryFileDiagnostic]
    status: ConfigurationStatus
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        notices = []
        for notices_item_data in self.notices:
            notices_item = notices_item_data.to_dict()
            notices.append(notices_item)

        status = self.status.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "notices": notices,
                "status": status,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.repository_file_diagnostic import RepositoryFileDiagnostic  # noqa: PLC0415

        d = dict(src_dict)
        notices = []
        _notices = d.pop("notices")
        for notices_item_data in _notices:
            notices_item = RepositoryFileDiagnostic.from_dict(notices_item_data)

            notices.append(notices_item)

        status = ConfigurationStatus(d.pop("status"))

        repository_file_validation = cls(
            notices=notices,
            status=status,
        )

        repository_file_validation.additional_properties = d
        return repository_file_validation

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
