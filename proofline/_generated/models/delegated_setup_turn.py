from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.delegated_setup_turn_result_type_0 import DelegatedSetupTurnResultType0
    from ..models.delegated_setup_turn_source_links_item import DelegatedSetupTurnSourceLinksItem


T = TypeVar("T", bound="DelegatedSetupTurn")


@_attrs_define
class DelegatedSetupTurn:
    """
    Attributes:
        id (UUID): Supply this as turn_id for the next message.
        setup_revision (int):
        failure (None | str | Unset):
        progress (list[str] | Unset):
        result (DelegatedSetupTurnResultType0 | None | Unset): The projected reply, without the tool trace, usage or
            catalog.
        source_links (list[DelegatedSetupTurnSourceLinksItem] | Unset):
    """

    id: UUID
    setup_revision: int
    failure: None | str | Unset = UNSET
    progress: list[str] | Unset = UNSET
    result: DelegatedSetupTurnResultType0 | None | Unset = UNSET
    source_links: list[DelegatedSetupTurnSourceLinksItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.delegated_setup_turn_result_type_0 import DelegatedSetupTurnResultType0  # noqa: PLC0415

        id = str(self.id)

        setup_revision = self.setup_revision

        failure: None | str | Unset
        if isinstance(self.failure, Unset):
            failure = UNSET
        else:
            failure = self.failure

        progress: list[str] | Unset = UNSET
        if not isinstance(self.progress, Unset):
            progress = self.progress

        result: dict[str, Any] | None | Unset
        if isinstance(self.result, Unset):
            result = UNSET
        elif isinstance(self.result, DelegatedSetupTurnResultType0):
            result = self.result.to_dict()
        else:
            result = self.result

        source_links: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.source_links, Unset):
            source_links = []
            for source_links_item_data in self.source_links:
                source_links_item = source_links_item_data.to_dict()
                source_links.append(source_links_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "setup_revision": setup_revision,
            }
        )
        if failure is not UNSET:
            field_dict["failure"] = failure
        if progress is not UNSET:
            field_dict["progress"] = progress
        if result is not UNSET:
            field_dict["result"] = result
        if source_links is not UNSET:
            field_dict["source_links"] = source_links

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.delegated_setup_turn_result_type_0 import DelegatedSetupTurnResultType0  # noqa: PLC0415
        from ..models.delegated_setup_turn_source_links_item import (
            DelegatedSetupTurnSourceLinksItem,  # noqa: PLC0415
        )

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        setup_revision = d.pop("setup_revision")

        def _parse_failure(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        failure = _parse_failure(d.pop("failure", UNSET))

        progress = cast(list[str], d.pop("progress", UNSET))

        def _parse_result(data: object) -> DelegatedSetupTurnResultType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                result_type_0 = DelegatedSetupTurnResultType0.from_dict(data)

                return result_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DelegatedSetupTurnResultType0 | None | Unset, data)

        result = _parse_result(d.pop("result", UNSET))

        _source_links = d.pop("source_links", UNSET)
        source_links: list[DelegatedSetupTurnSourceLinksItem] | Unset = UNSET
        if _source_links is not UNSET:
            source_links = []
            for source_links_item_data in _source_links:
                source_links_item = DelegatedSetupTurnSourceLinksItem.from_dict(
                    source_links_item_data
                )

                source_links.append(source_links_item)

        delegated_setup_turn = cls(
            id=id,
            setup_revision=setup_revision,
            failure=failure,
            progress=progress,
            result=result,
            source_links=source_links,
        )

        delegated_setup_turn.additional_properties = d
        return delegated_setup_turn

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
