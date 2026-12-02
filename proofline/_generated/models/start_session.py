from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="StartSession")


@_attrs_define
class StartSession:
    """
    Attributes:
        connection_id (UUID): The vendor connection to start the session with.
        prompt_digest (str): The `prompt_digest` of the prompt the person confirmed.
        credential_generation (None | Unset | UUID): Echo the selected preview connection’s generation. Required for a
            prepared
             Kian target or a connection with a billing account label.
    """

    connection_id: UUID
    prompt_digest: str
    credential_generation: None | Unset | UUID = UNSET

    def to_dict(self) -> dict[str, Any]:
        connection_id = str(self.connection_id)

        prompt_digest = self.prompt_digest

        credential_generation: None | str | Unset
        if isinstance(self.credential_generation, Unset):
            credential_generation = UNSET
        elif isinstance(self.credential_generation, UUID):
            credential_generation = str(self.credential_generation)
        else:
            credential_generation = self.credential_generation

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "connection_id": connection_id,
                "prompt_digest": prompt_digest,
            }
        )
        if credential_generation is not UNSET:
            field_dict["credential_generation"] = credential_generation

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        connection_id = UUID(d.pop("connection_id"))

        prompt_digest = d.pop("prompt_digest")

        def _parse_credential_generation(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                credential_generation_type_0 = UUID(data)

                return credential_generation_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        credential_generation = _parse_credential_generation(d.pop("credential_generation", UNSET))

        start_session = cls(
            connection_id=connection_id,
            prompt_digest=prompt_digest,
            credential_generation=credential_generation,
        )

        return start_session
