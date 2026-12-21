from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="Enrollment")


@_attrs_define
class Enrollment:
    """
    Attributes:
        checking (bool):
        created_at (datetime.datetime):
        id (UUID):
        previous_draft_id (UUID):
        required_verifications (Any):
        verified (bool):
        environment_id (None | Unset | UUID):
        required_setup_generation (int | None | Unset):
    """

    checking: bool
    created_at: datetime.datetime
    id: UUID
    previous_draft_id: UUID
    required_verifications: Any
    verified: bool
    environment_id: None | Unset | UUID = UNSET
    required_setup_generation: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        checking = self.checking

        created_at = self.created_at.isoformat()

        id = str(self.id)

        previous_draft_id = str(self.previous_draft_id)

        required_verifications = self.required_verifications

        verified = self.verified

        environment_id: None | str | Unset
        if isinstance(self.environment_id, Unset):
            environment_id = UNSET
        elif isinstance(self.environment_id, UUID):
            environment_id = str(self.environment_id)
        else:
            environment_id = self.environment_id

        required_setup_generation: int | None | Unset
        if isinstance(self.required_setup_generation, Unset):
            required_setup_generation = UNSET
        else:
            required_setup_generation = self.required_setup_generation

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "checking": checking,
                "created_at": created_at,
                "id": id,
                "previous_draft_id": previous_draft_id,
                "required_verifications": required_verifications,
                "verified": verified,
            }
        )
        if environment_id is not UNSET:
            field_dict["environment_id"] = environment_id
        if required_setup_generation is not UNSET:
            field_dict["required_setup_generation"] = required_setup_generation

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        checking = d.pop("checking")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        id = UUID(d.pop("id"))

        previous_draft_id = UUID(d.pop("previous_draft_id"))

        required_verifications = d.pop("required_verifications")

        verified = d.pop("verified")

        def _parse_environment_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                environment_id_type_0 = UUID(data)

                return environment_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        environment_id = _parse_environment_id(d.pop("environment_id", UNSET))

        def _parse_required_setup_generation(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        required_setup_generation = _parse_required_setup_generation(
            d.pop("required_setup_generation", UNSET)
        )

        enrollment = cls(
            checking=checking,
            created_at=created_at,
            id=id,
            previous_draft_id=previous_draft_id,
            required_verifications=required_verifications,
            verified=verified,
            environment_id=environment_id,
            required_setup_generation=required_setup_generation,
        )

        enrollment.additional_properties = d
        return enrollment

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
