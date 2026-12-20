from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="IssueSsoDomainChallenge")


@_attrs_define
class IssueSsoDomainChallenge:
    """Request body for `POST /v2/orgs/{org_id}/sso/enterprise-connection/domain-challenges`.

    Attributes:
        domain (str):
    """

    domain: str

    def to_dict(self) -> dict[str, Any]:
        domain = self.domain

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "domain": domain,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        domain = d.pop("domain")

        issue_sso_domain_challenge = cls(
            domain=domain,
        )

        return issue_sso_domain_challenge
