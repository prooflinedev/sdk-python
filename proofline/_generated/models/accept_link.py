from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..models.delegated_policy import DelegatedPolicy
from ..types import UNSET, Unset

T = TypeVar("T", bound="AcceptLink")


@_attrs_define
class AcceptLink:
    """
    Attributes:
        delegated_policies (list[DelegatedPolicy]):
        link_id (UUID):
        settings_revision (int | None | Unset): The enterprise settings revision whose locks the owner reviewed. When
             given, the accept is refused if the enterprise saved another since.
    """

    delegated_policies: list[DelegatedPolicy]
    link_id: UUID
    settings_revision: int | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        delegated_policies = []
        for delegated_policies_item_data in self.delegated_policies:
            delegated_policies_item = delegated_policies_item_data.value
            delegated_policies.append(delegated_policies_item)

        link_id = str(self.link_id)

        settings_revision: int | None | Unset
        if isinstance(self.settings_revision, Unset):
            settings_revision = UNSET
        else:
            settings_revision = self.settings_revision

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "delegated_policies": delegated_policies,
                "link_id": link_id,
            }
        )
        if settings_revision is not UNSET:
            field_dict["settings_revision"] = settings_revision

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        delegated_policies = []
        _delegated_policies = d.pop("delegated_policies")
        for delegated_policies_item_data in _delegated_policies:
            delegated_policies_item = DelegatedPolicy(delegated_policies_item_data)

            delegated_policies.append(delegated_policies_item)

        link_id = UUID(d.pop("link_id"))

        def _parse_settings_revision(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        settings_revision = _parse_settings_revision(d.pop("settings_revision", UNSET))

        accept_link = cls(
            delegated_policies=delegated_policies,
            link_id=link_id,
            settings_revision=settings_revision,
        )

        return accept_link
