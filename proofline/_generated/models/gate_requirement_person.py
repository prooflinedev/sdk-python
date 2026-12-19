from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.gate_requirement_person_provider import GateRequirementPersonProvider
from ..models.gate_requirement_platform_tier import GateRequirementPlatformTier
from ..types import UNSET, Unset

T = TypeVar("T", bound="GateRequirementPerson")


@_attrs_define
class GateRequirementPerson:
    """A Proofline user, by stable id; the login and name are display metadata.

    Attributes:
        provider (GateRequirementPersonProvider):
        provider_object_id (str): The provider's own ID for the account, as a decimal string.
        user_id (UUID):
        github_login (None | str | Unset): The account's GitHub login. Null for an account on another provider.
        github_user_id (int | None | Unset): The account's GitHub user id. Null for an account on another provider.
        gitlab_username (None | str | Unset): The GitLab username recorded in this organization, when known.
        name (None | str | Unset): The display name of the user's Proofline profile, when it has one.
        platform_tier (GateRequirementPlatformTier | None | Unset): Platform authority used at the time of this action.
        provider_host (None | str | Unset): The provider host the account was recorded on, such as a self-managed
             host. Null only for a GitHub account whose host is not recorded.
    """

    provider: GateRequirementPersonProvider
    provider_object_id: str
    user_id: UUID
    github_login: None | str | Unset = UNSET
    github_user_id: int | None | Unset = UNSET
    gitlab_username: None | str | Unset = UNSET
    name: None | str | Unset = UNSET
    platform_tier: GateRequirementPlatformTier | None | Unset = UNSET
    provider_host: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        provider = self.provider.value

        provider_object_id = self.provider_object_id

        user_id = str(self.user_id)

        github_login: None | str | Unset
        if isinstance(self.github_login, Unset):
            github_login = UNSET
        else:
            github_login = self.github_login

        github_user_id: int | None | Unset
        if isinstance(self.github_user_id, Unset):
            github_user_id = UNSET
        else:
            github_user_id = self.github_user_id

        gitlab_username: None | str | Unset
        if isinstance(self.gitlab_username, Unset):
            gitlab_username = UNSET
        else:
            gitlab_username = self.gitlab_username

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        platform_tier: None | str | Unset
        if isinstance(self.platform_tier, Unset):
            platform_tier = UNSET
        elif isinstance(self.platform_tier, GateRequirementPlatformTier):
            platform_tier = self.platform_tier.value
        else:
            platform_tier = self.platform_tier

        provider_host: None | str | Unset
        if isinstance(self.provider_host, Unset):
            provider_host = UNSET
        else:
            provider_host = self.provider_host

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "provider": provider,
                "provider_object_id": provider_object_id,
                "user_id": user_id,
            }
        )
        if github_login is not UNSET:
            field_dict["github_login"] = github_login
        if github_user_id is not UNSET:
            field_dict["github_user_id"] = github_user_id
        if gitlab_username is not UNSET:
            field_dict["gitlab_username"] = gitlab_username
        if name is not UNSET:
            field_dict["name"] = name
        if platform_tier is not UNSET:
            field_dict["platform_tier"] = platform_tier
        if provider_host is not UNSET:
            field_dict["provider_host"] = provider_host

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        provider = GateRequirementPersonProvider(d.pop("provider"))

        provider_object_id = d.pop("provider_object_id")

        user_id = UUID(d.pop("user_id"))

        def _parse_github_login(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        github_login = _parse_github_login(d.pop("github_login", UNSET))

        def _parse_github_user_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        github_user_id = _parse_github_user_id(d.pop("github_user_id", UNSET))

        def _parse_gitlab_username(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        gitlab_username = _parse_gitlab_username(d.pop("gitlab_username", UNSET))

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_platform_tier(data: object) -> GateRequirementPlatformTier | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                platform_tier_type_0 = GateRequirementPlatformTier(data)

                return platform_tier_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GateRequirementPlatformTier | None | Unset, data)

        platform_tier = _parse_platform_tier(d.pop("platform_tier", UNSET))

        def _parse_provider_host(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        provider_host = _parse_provider_host(d.pop("provider_host", UNSET))

        gate_requirement_person = cls(
            provider=provider,
            provider_object_id=provider_object_id,
            user_id=user_id,
            github_login=github_login,
            github_user_id=github_user_id,
            gitlab_username=gitlab_username,
            name=name,
            platform_tier=platform_tier,
            provider_host=provider_host,
        )

        gate_requirement_person.additional_properties = d
        return gate_requirement_person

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
