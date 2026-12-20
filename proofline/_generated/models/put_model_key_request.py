from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="PutModelKeyRequest")


@_attrs_define
class PutModelKeyRequest:
    """Write-only API key payload for a model provider.

    Attributes:
        api_key (str): The write-only provider API key, from 16 to 4,096 characters. Proofline
             stores it encrypted and never returns it in any response or log.
    """

    api_key: str

    def to_dict(self) -> dict[str, Any]:
        api_key = self.api_key

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "api_key": api_key,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        api_key = d.pop("api_key")

        put_model_key_request = cls(
            api_key=api_key,
        )

        return put_model_key_request
