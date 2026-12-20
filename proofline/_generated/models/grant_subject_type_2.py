from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

from ..models.member_provider import MemberProvider

T = TypeVar("T", bound="GrantSubjectType2")


@_attrs_define
class GrantSubjectType2:
    """A member of an organization on another provider than GitHub, named by
    the member's stable identity there. The same `provider_object_id` on
    another host is another person.

       Attributes:
           kind (Literal['MEMBER']):
           provider (MemberProvider): The providers whose members a role can be granted to by provider identity.
           provider_host (str):
           provider_object_id (str):
    """

    kind: Literal["MEMBER"]
    provider: MemberProvider
    provider_host: str
    provider_object_id: str

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind

        provider = self.provider.value

        provider_host = self.provider_host

        provider_object_id = self.provider_object_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
                "provider": provider,
                "provider_host": provider_host,
                "provider_object_id": provider_object_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = cast(Literal["MEMBER"], d.pop("kind"))
        if kind != "MEMBER":
            raise ValueError(f"kind must match const 'MEMBER', got '{kind}'")

        provider = MemberProvider(d.pop("provider"))

        provider_host = d.pop("provider_host")

        provider_object_id = d.pop("provider_object_id")

        grant_subject_type_2 = cls(
            kind=kind,
            provider=provider,
            provider_host=provider_host,
            provider_object_id=provider_object_id,
        )

        return grant_subject_type_2
