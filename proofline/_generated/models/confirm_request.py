from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.confirm_environment import ConfirmEnvironment
    from ..models.confirm_repository import ConfirmRepository


T = TypeVar("T", bound="ConfirmRequest")


@_attrs_define
class ConfirmRequest:
    """
    Attributes:
        environments (list[ConfirmEnvironment] | Unset): The edited proposal: environments to create or extend.
        repositories (list[ConfirmRepository] | Unset): Deprecated: accepted and ignored. Proofline detects each
             repository's delivery method, so a confirmation records none.
        repository_id (None | Unset | UUID): Restrict setup to one repository. Existing environments may only be
             exact same-repository retries; this mode never extends their scope.
    """

    environments: list[ConfirmEnvironment] | Unset = UNSET
    repositories: list[ConfirmRepository] | Unset = UNSET
    repository_id: None | Unset | UUID = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        environments: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.environments, Unset):
            environments = []
            for environments_item_data in self.environments:
                environments_item = environments_item_data.to_dict()
                environments.append(environments_item)

        repositories: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.repositories, Unset):
            repositories = []
            for repositories_item_data in self.repositories:
                repositories_item = repositories_item_data.to_dict()
                repositories.append(repositories_item)

        repository_id: None | str | Unset
        if isinstance(self.repository_id, Unset):
            repository_id = UNSET
        elif isinstance(self.repository_id, UUID):
            repository_id = str(self.repository_id)
        else:
            repository_id = self.repository_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if environments is not UNSET:
            field_dict["environments"] = environments
        if repositories is not UNSET:
            field_dict["repositories"] = repositories
        if repository_id is not UNSET:
            field_dict["repository_id"] = repository_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.confirm_environment import ConfirmEnvironment  # noqa: PLC0415
        from ..models.confirm_repository import ConfirmRepository  # noqa: PLC0415

        d = dict(src_dict)
        _environments = d.pop("environments", UNSET)
        environments: list[ConfirmEnvironment] | Unset = UNSET
        if _environments is not UNSET:
            environments = []
            for environments_item_data in _environments:
                environments_item = ConfirmEnvironment.from_dict(environments_item_data)

                environments.append(environments_item)

        _repositories = d.pop("repositories", UNSET)
        repositories: list[ConfirmRepository] | Unset = UNSET
        if _repositories is not UNSET:
            repositories = []
            for repositories_item_data in _repositories:
                repositories_item = ConfirmRepository.from_dict(repositories_item_data)

                repositories.append(repositories_item)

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

        confirm_request = cls(
            environments=environments,
            repositories=repositories,
            repository_id=repository_id,
        )

        confirm_request.additional_properties = d
        return confirm_request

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
