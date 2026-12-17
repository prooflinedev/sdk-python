from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.developer_identity import DeveloperIdentity


T = TypeVar("T", bound="AuthorChoice")


@_attrs_define
class AuthorChoice:
    """
    Attributes:
        id (int): The provider's user ID. Pass this number as `author` for GitHub.
        login (None | str | Unset): Most recently recorded login or username.
        developer (DeveloperIdentity | None | Unset): The author's developer identity, present when `author` takes it
            instead of
             the numeric `id`. Pass `gitlab:<provider_host>:<provider_object_id>` as `author`.
    """

    id: int
    login: None | str | Unset = UNSET
    developer: DeveloperIdentity | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.developer_identity import DeveloperIdentity  # noqa: PLC0415

        id = self.id

        login: None | str | Unset
        if isinstance(self.login, Unset):
            login = UNSET
        else:
            login = self.login

        developer: dict[str, Any] | None | Unset
        if isinstance(self.developer, Unset):
            developer = UNSET
        elif isinstance(self.developer, DeveloperIdentity):
            developer = self.developer.to_dict()
        else:
            developer = self.developer

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
            }
        )
        if login is not UNSET:
            field_dict["login"] = login
        if developer is not UNSET:
            field_dict["developer"] = developer

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.developer_identity import DeveloperIdentity  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        def _parse_login(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        login = _parse_login(d.pop("login", UNSET))

        def _parse_developer(data: object) -> DeveloperIdentity | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                developer_type_0 = DeveloperIdentity.from_dict(data)

                return developer_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DeveloperIdentity | None | Unset, data)

        developer = _parse_developer(d.pop("developer", UNSET))

        author_choice = cls(
            id=id,
            login=login,
            developer=developer,
        )

        author_choice.additional_properties = d
        return author_choice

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
