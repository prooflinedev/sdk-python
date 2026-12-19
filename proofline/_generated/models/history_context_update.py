from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

from ..models.repository_history_mode_type_0 import RepositoryHistoryModeType0
from ..types import UNSET, Unset

T = TypeVar("T", bound="HistoryContextUpdate")


@_attrs_define
class HistoryContextUpdate:
    """A change to one repository's history setting. `purge` expires every
    stored text of the repository and is accepted only with `DISABLED`.

       Attributes:
           mode (Literal['ORGANIZATION'] | RepositoryHistoryModeType0): One repository's position on recording history.
           purge (bool | Unset):  Default: False.
    """

    mode: Literal["ORGANIZATION"] | RepositoryHistoryModeType0
    purge: bool | Unset = False

    def to_dict(self) -> dict[str, Any]:
        mode: Literal["ORGANIZATION"] | str
        if isinstance(self.mode, RepositoryHistoryModeType0):
            mode = self.mode.value
        else:
            mode = self.mode

        purge = self.purge

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "mode": mode,
            }
        )
        if purge is not UNSET:
            field_dict["purge"] = purge

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_mode(data: object) -> Literal["ORGANIZATION"] | RepositoryHistoryModeType0:
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_repository_history_mode_type_0 = RepositoryHistoryModeType0(data)

                return componentsschemas_repository_history_mode_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "ORGANIZATION"):
                raise TypeError()
            componentsschemas_repository_history_mode_type_1 = cast(Literal["ORGANIZATION"], data)
            if componentsschemas_repository_history_mode_type_1 != "ORGANIZATION":
                raise ValueError(
                    f"/components/schemas/RepositoryHistoryMode_type_1 must match const 'ORGANIZATION', got '{componentsschemas_repository_history_mode_type_1}'"
                )
            return componentsschemas_repository_history_mode_type_1

        mode = _parse_mode(d.pop("mode"))

        purge = d.pop("purge", UNSET)

        history_context_update = cls(
            mode=mode,
            purge=purge,
        )

        return history_context_update
