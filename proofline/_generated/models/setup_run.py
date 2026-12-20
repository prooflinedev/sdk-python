from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SetupRun")


@_attrs_define
class SetupRun:
    """The durable setup run one configuration generation enqueued.

    Setup records its verdict on the environment itself, so this answers the
    question the verdict cannot: has setup for this configuration finished at
    all, or is it still queued, retrying, or abandoned. Without it an
    environment that is waiting and an environment whose worker gave up look
    identical.

       Attributes:
           attempt (int): Execution attempts started, including reclaims after a worker crash.
           created_at (datetime.datetime):
           setup_generation (int):
           status (str): Engine run status: PENDING, RUNNING, SLEEPING, COMPLETED, FAILED or
                CANCELLED.
           completed_at (datetime.datetime | None | Unset):
           last_error (None | str | Unset): The failure the engine last recorded, verbatim. Present only when the
                engine itself failed; a setup that ran and found the configuration
                unworkable reports that on the environment's `status_detail` instead.
    """

    attempt: int
    created_at: datetime.datetime
    setup_generation: int
    status: str
    completed_at: datetime.datetime | None | Unset = UNSET
    last_error: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        attempt = self.attempt

        created_at = self.created_at.isoformat()

        setup_generation = self.setup_generation

        status = self.status

        completed_at: None | str | Unset
        if isinstance(self.completed_at, Unset):
            completed_at = UNSET
        elif isinstance(self.completed_at, datetime.datetime):
            completed_at = self.completed_at.isoformat()
        else:
            completed_at = self.completed_at

        last_error: None | str | Unset
        if isinstance(self.last_error, Unset):
            last_error = UNSET
        else:
            last_error = self.last_error

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "attempt": attempt,
                "created_at": created_at,
                "setup_generation": setup_generation,
                "status": status,
            }
        )
        if completed_at is not UNSET:
            field_dict["completed_at"] = completed_at
        if last_error is not UNSET:
            field_dict["last_error"] = last_error

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        attempt = d.pop("attempt")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        setup_generation = d.pop("setup_generation")

        status = d.pop("status")

        def _parse_completed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                completed_at_type_0 = datetime.datetime.fromisoformat(data)

                return completed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        completed_at = _parse_completed_at(d.pop("completed_at", UNSET))

        def _parse_last_error(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        last_error = _parse_last_error(d.pop("last_error", UNSET))

        setup_run = cls(
            attempt=attempt,
            created_at=created_at,
            setup_generation=setup_generation,
            status=status,
            completed_at=completed_at,
            last_error=last_error,
        )

        setup_run.additional_properties = d
        return setup_run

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
