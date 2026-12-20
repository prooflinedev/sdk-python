from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.delegated_policy import DelegatedPolicy

if TYPE_CHECKING:
    from ..models.policy_template_version_view import PolicyTemplateVersionView


T = TypeVar("T", bound="PolicyTemplateView")


@_attrs_define
class PolicyTemplateView:
    """One template with every version it has had, oldest first. `version` and
    `display_name` are the current ones; a new version names `version` as
    its `expected_version`.

       Attributes:
           created_at (datetime.datetime):
           display_name (str):
           id (UUID):
           kind (DelegatedPolicy): A policy kind an organization can delegate to its enterprise when its
                owner accepts the link, spelled as `enterprise_organization_links.delegated_policies`
                stores it. Financial and deletion actions have no kind: the enterprise can
                never hold them.
           updated_at (datetime.datetime):
           version (int):
           versions (list[PolicyTemplateVersionView]):
    """

    created_at: datetime.datetime
    display_name: str
    id: UUID
    kind: DelegatedPolicy
    updated_at: datetime.datetime
    version: int
    versions: list[PolicyTemplateVersionView]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        created_at = self.created_at.isoformat()

        display_name = self.display_name

        id = str(self.id)

        kind = self.kind.value

        updated_at = self.updated_at.isoformat()

        version = self.version

        versions = []
        for versions_item_data in self.versions:
            versions_item = versions_item_data.to_dict()
            versions.append(versions_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "created_at": created_at,
                "display_name": display_name,
                "id": id,
                "kind": kind,
                "updated_at": updated_at,
                "version": version,
                "versions": versions,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.policy_template_version_view import PolicyTemplateVersionView  # noqa: PLC0415

        d = dict(src_dict)
        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        display_name = d.pop("display_name")

        id = UUID(d.pop("id"))

        kind = DelegatedPolicy(d.pop("kind"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        version = d.pop("version")

        versions = []
        _versions = d.pop("versions")
        for versions_item_data in _versions:
            versions_item = PolicyTemplateVersionView.from_dict(versions_item_data)

            versions.append(versions_item)

        policy_template_view = cls(
            created_at=created_at,
            display_name=display_name,
            id=id,
            kind=kind,
            updated_at=updated_at,
            version=version,
            versions=versions,
        )

        policy_template_view.additional_properties = d
        return policy_template_view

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
