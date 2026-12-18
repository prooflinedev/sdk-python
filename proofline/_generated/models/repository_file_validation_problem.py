from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.repository_file_diagnostic import RepositoryFileDiagnostic
    from ..models.repository_file_validation_problem_settings import (
        RepositoryFileValidationProblemSettings,
    )


T = TypeVar("T", bound="RepositoryFileValidationProblem")


@_attrs_define
class RepositoryFileValidationProblem:
    """
    Attributes:
        detail (str):
        errors (list[RepositoryFileDiagnostic]):
        notices (list[RepositoryFileDiagnostic]): Nonblocking notices include the key, line and locking layer for each
             submitted setting that an organization or enterprise lock overrides.
        status (int):
        title (str):
        type_ (Literal['urn:proofline:api:v2:invalid_configuration']):
        settings (RepositoryFileValidationProblemSettings | Unset): Effective file-ownable settings after dropping
            invalid keys, as on
             success. Absent when the whole file was rejected or on older servers.
    """

    detail: str
    errors: list[RepositoryFileDiagnostic]
    notices: list[RepositoryFileDiagnostic]
    status: int
    title: str
    type_: Literal["urn:proofline:api:v2:invalid_configuration"]
    settings: RepositoryFileValidationProblemSettings | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        detail = self.detail

        errors = []
        for errors_item_data in self.errors:
            errors_item = errors_item_data.to_dict()
            errors.append(errors_item)

        notices = []
        for notices_item_data in self.notices:
            notices_item = notices_item_data.to_dict()
            notices.append(notices_item)

        status = self.status

        title = self.title

        type_ = self.type_

        settings: dict[str, Any] | Unset = UNSET
        if not isinstance(self.settings, Unset):
            settings = self.settings.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "detail": detail,
                "errors": errors,
                "notices": notices,
                "status": status,
                "title": title,
                "type": type_,
            }
        )
        if settings is not UNSET:
            field_dict["settings"] = settings

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.repository_file_diagnostic import RepositoryFileDiagnostic  # noqa: PLC0415
        from ..models.repository_file_validation_problem_settings import (
            RepositoryFileValidationProblemSettings,  # noqa: PLC0415
        )

        d = dict(src_dict)
        detail = d.pop("detail")

        errors = []
        _errors = d.pop("errors")
        for errors_item_data in _errors:
            errors_item = RepositoryFileDiagnostic.from_dict(errors_item_data)

            errors.append(errors_item)

        notices = []
        _notices = d.pop("notices")
        for notices_item_data in _notices:
            notices_item = RepositoryFileDiagnostic.from_dict(notices_item_data)

            notices.append(notices_item)

        status = d.pop("status")

        title = d.pop("title")

        type_ = cast(Literal["urn:proofline:api:v2:invalid_configuration"], d.pop("type"))
        if type_ != "urn:proofline:api:v2:invalid_configuration":
            raise ValueError(
                f"type must match const 'urn:proofline:api:v2:invalid_configuration', got '{type_}'"
            )

        _settings = d.pop("settings", UNSET)
        settings: RepositoryFileValidationProblemSettings | Unset
        if isinstance(_settings, Unset):
            settings = UNSET
        else:
            settings = RepositoryFileValidationProblemSettings.from_dict(_settings)

        repository_file_validation_problem = cls(
            detail=detail,
            errors=errors,
            notices=notices,
            status=status,
            title=title,
            type_=type_,
            settings=settings,
        )

        repository_file_validation_problem.additional_properties = d
        return repository_file_validation_problem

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
