from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.organization_summary_billing import OrganizationSummaryBilling


T = TypeVar("T", bound="OrganizationSummary")


@_attrs_define
class OrganizationSummary:
    """
    Attributes:
        id (UUID):
        login (str): The organization's login on its source host. Display metadata only.
        name (str): The organization's display name, or its login when it has none.
        avatar_url (None | str | Unset): The organization's GitHub avatar, or null when its source host is not
             GitHub.com.
        billing (None | OrganizationSummaryBilling | Unset): Plan, balance and seats. Null when the caller's access is
            limited to
             some repositories.
    """

    id: UUID
    login: str
    name: str
    avatar_url: None | str | Unset = UNSET
    billing: None | OrganizationSummaryBilling | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.organization_summary_billing import OrganizationSummaryBilling  # noqa: PLC0415

        id = str(self.id)

        login = self.login

        name = self.name

        avatar_url: None | str | Unset
        if isinstance(self.avatar_url, Unset):
            avatar_url = UNSET
        else:
            avatar_url = self.avatar_url

        billing: dict[str, Any] | None | Unset
        if isinstance(self.billing, Unset):
            billing = UNSET
        elif isinstance(self.billing, OrganizationSummaryBilling):
            billing = self.billing.to_dict()
        else:
            billing = self.billing

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "login": login,
                "name": name,
            }
        )
        if avatar_url is not UNSET:
            field_dict["avatar_url"] = avatar_url
        if billing is not UNSET:
            field_dict["billing"] = billing

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.organization_summary_billing import OrganizationSummaryBilling  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        login = d.pop("login")

        name = d.pop("name")

        def _parse_avatar_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        avatar_url = _parse_avatar_url(d.pop("avatar_url", UNSET))

        def _parse_billing(data: object) -> None | OrganizationSummaryBilling | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                billing_type_0 = OrganizationSummaryBilling.from_dict(data)

                return billing_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | OrganizationSummaryBilling | Unset, data)

        billing = _parse_billing(d.pop("billing", UNSET))

        organization_summary = cls(
            id=id,
            login=login,
            name=name,
            avatar_url=avatar_url,
            billing=billing,
        )

        organization_summary.additional_properties = d
        return organization_summary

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
