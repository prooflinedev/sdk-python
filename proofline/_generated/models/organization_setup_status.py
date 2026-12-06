from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.setup_gap import SetupGap


T = TypeVar("T", bound="OrganizationSetupStatus")


@_attrs_define
class OrganizationSetupStatus:
    """
    Attributes:
        gaps (list[SetupGap]): The missing setup conditions, in a stable order. An empty list means
             nothing is missing that a person can close; Proofline's own waits,
             such as a running repository import, raise no gap.
        github_repository_access_url (None | str | Unset): Where a GitHub organization owner closes the gaps only they
            can: the
             installation settings page on GitHub, or the App's install page while
             the organization has no live installation. Present only while
             `GITHUB_APP_SUSPENDED`, `GITHUB_PERMISSIONS_PENDING`,
             `NO_REPOSITORY_ACCESS` or `REPOSITORY_ACCESS_LOST` is open.
    """

    gaps: list[SetupGap]
    github_repository_access_url: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        gaps = []
        for gaps_item_data in self.gaps:
            gaps_item = gaps_item_data.to_dict()
            gaps.append(gaps_item)

        github_repository_access_url: None | str | Unset
        if isinstance(self.github_repository_access_url, Unset):
            github_repository_access_url = UNSET
        else:
            github_repository_access_url = self.github_repository_access_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "gaps": gaps,
            }
        )
        if github_repository_access_url is not UNSET:
            field_dict["github_repository_access_url"] = github_repository_access_url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.setup_gap import SetupGap  # noqa: PLC0415

        d = dict(src_dict)
        gaps = []
        _gaps = d.pop("gaps")
        for gaps_item_data in _gaps:
            gaps_item = SetupGap.from_dict(gaps_item_data)

            gaps.append(gaps_item)

        def _parse_github_repository_access_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        github_repository_access_url = _parse_github_repository_access_url(
            d.pop("github_repository_access_url", UNSET)
        )

        organization_setup_status = cls(
            gaps=gaps,
            github_repository_access_url=github_repository_access_url,
        )

        organization_setup_status.additional_properties = d
        return organization_setup_status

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
