from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

T = TypeVar("T", bound="ApprovedVerificationType0")


@_attrs_define
class ApprovedVerificationType0:
    """The connection's current asynchronous watch, which the approval started.
    Its verdict arrives later.

       Attributes:
           connection_id (UUID):
           provider (Literal['AWS']):
           verification_generation (int):
           verification_watch (Literal['FAST'] | Literal['SLOW']): Which watch proves one confirmation.

                Recorded on the connection, not derived from the installer, because the
                two come apart: an `OTHER_TOOLING` connection whose administrator says
                the apply ran is watched fast. A screen that derived the wait from intent
                would promise fourteen days of checking beside a detail reading "attempt
                12 of 40".
    """

    connection_id: UUID
    provider: Literal["AWS"]
    verification_generation: int
    verification_watch: Literal["FAST"] | Literal["SLOW"]

    def to_dict(self) -> dict[str, Any]:
        connection_id = str(self.connection_id)

        provider = self.provider

        verification_generation = self.verification_generation

        verification_watch: Literal["FAST"] | Literal["SLOW"]
        verification_watch = self.verification_watch

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "connection_id": connection_id,
                "provider": provider,
                "verification_generation": verification_generation,
                "verification_watch": verification_watch,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        connection_id = UUID(d.pop("connection_id"))

        provider = cast(Literal["AWS"], d.pop("provider"))
        if provider != "AWS":
            raise ValueError(f"provider must match const 'AWS', got '{provider}'")

        verification_generation = d.pop("verification_generation")

        def _parse_verification_watch(data: object) -> Literal["FAST"] | Literal["SLOW"]:
            try:
                if not (type(data) is str and data == "FAST"):
                    raise TypeError()
                componentsschemas_watch_type_0 = cast(Literal["FAST"], data)
                if componentsschemas_watch_type_0 != "FAST":
                    raise ValueError(
                        f"/components/schemas/Watch_type_0 must match const 'FAST', got '{componentsschemas_watch_type_0}'"
                    )
                return componentsschemas_watch_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "SLOW"):
                raise TypeError()
            componentsschemas_watch_type_1 = cast(Literal["SLOW"], data)
            if componentsschemas_watch_type_1 != "SLOW":
                raise ValueError(
                    f"/components/schemas/Watch_type_1 must match const 'SLOW', got '{componentsschemas_watch_type_1}'"
                )
            return componentsschemas_watch_type_1

        verification_watch = _parse_verification_watch(d.pop("verification_watch"))

        approved_verification_type_0 = cls(
            connection_id=connection_id,
            provider=provider,
            verification_generation=verification_generation,
            verification_watch=verification_watch,
        )

        return approved_verification_type_0
