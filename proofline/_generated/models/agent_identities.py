from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.agent_account_candidate import AgentAccountCandidate
    from ..models.agent_catalog_entry import AgentCatalogEntry
    from ..models.agent_identity import AgentIdentity


T = TypeVar("T", bound="AgentIdentities")


@_attrs_define
class AgentIdentities:
    """
    Attributes:
        candidates (list[AgentAccountCandidate]): Bot accounts that authored this organization's pull requests and that
             no active declaration names, by their stable GitHub user id.
        catalog (list[AgentCatalogEntry]):
        catalog_digest (str):
        catalog_version (str):
        declared (list[AgentIdentity]): The latest revision of each identity the organization declared.
        revision (int): 0 before the first declaration.
    """

    candidates: list[AgentAccountCandidate]
    catalog: list[AgentCatalogEntry]
    catalog_digest: str
    catalog_version: str
    declared: list[AgentIdentity]
    revision: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        candidates = []
        for candidates_item_data in self.candidates:
            candidates_item = candidates_item_data.to_dict()
            candidates.append(candidates_item)

        catalog = []
        for catalog_item_data in self.catalog:
            catalog_item = catalog_item_data.to_dict()
            catalog.append(catalog_item)

        catalog_digest = self.catalog_digest

        catalog_version = self.catalog_version

        declared = []
        for declared_item_data in self.declared:
            declared_item = declared_item_data.to_dict()
            declared.append(declared_item)

        revision = self.revision

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "candidates": candidates,
                "catalog": catalog,
                "catalog_digest": catalog_digest,
                "catalog_version": catalog_version,
                "declared": declared,
                "revision": revision,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_account_candidate import AgentAccountCandidate  # noqa: PLC0415
        from ..models.agent_catalog_entry import AgentCatalogEntry  # noqa: PLC0415
        from ..models.agent_identity import AgentIdentity  # noqa: PLC0415

        d = dict(src_dict)
        candidates = []
        _candidates = d.pop("candidates")
        for candidates_item_data in _candidates:
            candidates_item = AgentAccountCandidate.from_dict(candidates_item_data)

            candidates.append(candidates_item)

        catalog = []
        _catalog = d.pop("catalog")
        for catalog_item_data in _catalog:
            catalog_item = AgentCatalogEntry.from_dict(catalog_item_data)

            catalog.append(catalog_item)

        catalog_digest = d.pop("catalog_digest")

        catalog_version = d.pop("catalog_version")

        declared = []
        _declared = d.pop("declared")
        for declared_item_data in _declared:
            declared_item = AgentIdentity.from_dict(declared_item_data)

            declared.append(declared_item)

        revision = d.pop("revision")

        agent_identities = cls(
            candidates=candidates,
            catalog=catalog,
            catalog_digest=catalog_digest,
            catalog_version=catalog_version,
            declared=declared,
            revision=revision,
        )

        agent_identities.additional_properties = d
        return agent_identities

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
