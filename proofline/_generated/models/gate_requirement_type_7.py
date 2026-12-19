from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="GateRequirementType7")


@_attrs_define
class GateRequirementType7:
    """`secrets`: a Container App secret backed by a Key Vault secret
    reference; `secret_name` is the vault's name for it when that differs.

       Attributes:
           key_vault (str):
           kind (Literal['CONTAINER_APP_SECRET']):
           name (str):
           secret_name (None | str | Unset):
    """

    key_vault: str
    kind: Literal["CONTAINER_APP_SECRET"]
    name: str
    secret_name: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        key_vault = self.key_vault

        kind = self.kind

        name = self.name

        secret_name: None | str | Unset
        if isinstance(self.secret_name, Unset):
            secret_name = UNSET
        else:
            secret_name = self.secret_name

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "key_vault": key_vault,
                "kind": kind,
                "name": name,
            }
        )
        if secret_name is not UNSET:
            field_dict["secret_name"] = secret_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        key_vault = d.pop("key_vault")

        kind = cast(Literal["CONTAINER_APP_SECRET"], d.pop("kind"))
        if kind != "CONTAINER_APP_SECRET":
            raise ValueError(f"kind must match const 'CONTAINER_APP_SECRET', got '{kind}'")

        name = d.pop("name")

        def _parse_secret_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        secret_name = _parse_secret_name(d.pop("secret_name", UNSET))

        gate_requirement_type_7 = cls(
            key_vault=key_vault,
            kind=kind,
            name=name,
            secret_name=secret_name,
        )

        return gate_requirement_type_7
