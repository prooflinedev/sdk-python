from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.prevention_row_identity import PreventionRowIdentity


T = TypeVar("T", bound="PreventionRow")


@_attrs_define
class PreventionRow:
    """One Kian row the incident needed, and its state then.

    Attributes:
        cloud_connection_id (UUID):
        identity (PreventionRowIdentity):
        later_collection (UUID): The collection whose state of the row the incident needed.
        table (str):
        later_digest (None | str | Unset): The row's digest in that collection. Absent when the incident's change
             removed the row, and for proposals drafted before digests were kept.
        removed (bool | Unset): The incident's change removed the row, so the condition is its
             absence.
    """

    cloud_connection_id: UUID
    identity: PreventionRowIdentity
    later_collection: UUID
    table: str
    later_digest: None | str | Unset = UNSET
    removed: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        cloud_connection_id = str(self.cloud_connection_id)

        identity = self.identity.to_dict()

        later_collection = str(self.later_collection)

        table = self.table

        later_digest: None | str | Unset
        if isinstance(self.later_digest, Unset):
            later_digest = UNSET
        else:
            later_digest = self.later_digest

        removed = self.removed

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "cloud_connection_id": cloud_connection_id,
                "identity": identity,
                "later_collection": later_collection,
                "table": table,
            }
        )
        if later_digest is not UNSET:
            field_dict["later_digest"] = later_digest
        if removed is not UNSET:
            field_dict["removed"] = removed

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.prevention_row_identity import PreventionRowIdentity  # noqa: PLC0415

        d = dict(src_dict)
        cloud_connection_id = UUID(d.pop("cloud_connection_id"))

        identity = PreventionRowIdentity.from_dict(d.pop("identity"))

        later_collection = UUID(d.pop("later_collection"))

        table = d.pop("table")

        def _parse_later_digest(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        later_digest = _parse_later_digest(d.pop("later_digest", UNSET))

        removed = d.pop("removed", UNSET)

        prevention_row = cls(
            cloud_connection_id=cloud_connection_id,
            identity=identity,
            later_collection=later_collection,
            table=table,
            later_digest=later_digest,
            removed=removed,
        )

        return prevention_row
