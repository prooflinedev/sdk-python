from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.repository_scope import RepositoryScope
    from ..models.review_focus import ReviewFocus


T = TypeVar("T", bound="ConfirmEnvironment")


@_attrs_define
class ConfirmEnvironment:
    """
    Attributes:
        repositories (list[RepositoryScope]): Per-repository candidate selections and participation.
        additions_only (bool | Unset): This extension only adds repositories; it never changes an already-linked
             repository's scope. Set by the account grouping, whose
             participation is a discovery suggestion, not the admin's explicit choice
             for a repository already in the environment. On an extension an existing
             member's stored scope is then preserved verbatim, so adding one
             repository can never silently upgrade another the admin did not touch.
             Scope changes to existing members happen on the
             environment editor. Ignored on a new environment, where every member is
             new. Defaulted for a client that does not send it. Default: False.
        display_name (None | str | Unset): Required for a new environment. Ignored for extensions: renames
             happen on the environment editor.
        extends_environment_id (None | Unset | UUID): Present on an extension proposal: the environment it extends.
        external_key (None | str | Unset): Required for a new environment: the key, server-derived by default
             and editable. Ignored for extensions.
        review_focus (None | ReviewFocus | Unset): Applied atomically to new environments only; extensions retain their
            owner settings.
    """

    repositories: list[RepositoryScope]
    additions_only: bool | Unset = False
    display_name: None | str | Unset = UNSET
    extends_environment_id: None | Unset | UUID = UNSET
    external_key: None | str | Unset = UNSET
    review_focus: None | ReviewFocus | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.review_focus import ReviewFocus  # noqa: PLC0415

        repositories = []
        for repositories_item_data in self.repositories:
            repositories_item = repositories_item_data.to_dict()
            repositories.append(repositories_item)

        additions_only = self.additions_only

        display_name: None | str | Unset
        if isinstance(self.display_name, Unset):
            display_name = UNSET
        else:
            display_name = self.display_name

        extends_environment_id: None | str | Unset
        if isinstance(self.extends_environment_id, Unset):
            extends_environment_id = UNSET
        elif isinstance(self.extends_environment_id, UUID):
            extends_environment_id = str(self.extends_environment_id)
        else:
            extends_environment_id = self.extends_environment_id

        external_key: None | str | Unset
        if isinstance(self.external_key, Unset):
            external_key = UNSET
        else:
            external_key = self.external_key

        review_focus: dict[str, Any] | None | Unset
        if isinstance(self.review_focus, Unset):
            review_focus = UNSET
        elif isinstance(self.review_focus, ReviewFocus):
            review_focus = self.review_focus.to_dict()
        else:
            review_focus = self.review_focus

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "repositories": repositories,
            }
        )
        if additions_only is not UNSET:
            field_dict["additions_only"] = additions_only
        if display_name is not UNSET:
            field_dict["display_name"] = display_name
        if extends_environment_id is not UNSET:
            field_dict["extends_environment_id"] = extends_environment_id
        if external_key is not UNSET:
            field_dict["external_key"] = external_key
        if review_focus is not UNSET:
            field_dict["review_focus"] = review_focus

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.repository_scope import RepositoryScope  # noqa: PLC0415
        from ..models.review_focus import ReviewFocus  # noqa: PLC0415

        d = dict(src_dict)
        repositories = []
        _repositories = d.pop("repositories")
        for repositories_item_data in _repositories:
            repositories_item = RepositoryScope.from_dict(repositories_item_data)

            repositories.append(repositories_item)

        additions_only = d.pop("additions_only", UNSET)

        def _parse_display_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        display_name = _parse_display_name(d.pop("display_name", UNSET))

        def _parse_extends_environment_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                extends_environment_id_type_0 = UUID(data)

                return extends_environment_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        extends_environment_id = _parse_extends_environment_id(
            d.pop("extends_environment_id", UNSET)
        )

        def _parse_external_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        external_key = _parse_external_key(d.pop("external_key", UNSET))

        def _parse_review_focus(data: object) -> None | ReviewFocus | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                review_focus_type_0 = ReviewFocus.from_dict(data)

                return review_focus_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ReviewFocus | Unset, data)

        review_focus = _parse_review_focus(d.pop("review_focus", UNSET))

        confirm_environment = cls(
            repositories=repositories,
            additions_only=additions_only,
            display_name=display_name,
            extends_environment_id=extends_environment_id,
            external_key=external_key,
            review_focus=review_focus,
        )

        confirm_environment.additional_properties = d
        return confirm_environment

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
