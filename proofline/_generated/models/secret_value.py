"""A secret value accepted by organization secret write operations."""

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from pydantic import SecretStr

from ..._secret_validation import validate_secret_value

T = TypeVar("T", bound="SecretValue")


def _secret(value: str | SecretStr) -> SecretStr:
    secret = value if isinstance(value, SecretStr) else SecretStr(value)
    validate_secret_value(secret.get_secret_value())
    return secret


@_attrs_define
class SecretValue:
    """The value to store under the secret's name.

    Attributes:
        value (SecretStr): The secret value, from 1 to 32,768 UTF-8 bytes.
            Proofline stores it write-only and never returns it.
    """

    value: SecretStr = _attrs_field(converter=_secret)

    def to_dict(self) -> dict[str, Any]:
        return {"value": self.value.get_secret_value()}

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        return cls(value=src_dict["value"])
