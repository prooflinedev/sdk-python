from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.repository_history_mode_type_0 import RepositoryHistoryModeType0

if TYPE_CHECKING:
    from ..models.gap_count import GapCount


T = TypeVar("T", bound="HistoryContextView")


@_attrs_define
class HistoryContextView:
    """One repository's history setting and what its corpus holds.

    Attributes:
        documents (int):
        enabled (bool): Whether merged pull requests of this repository are recorded now.
        expired_documents (int): Documents whose text has expired.
        gaps (list[GapCount]):
        guidance_available (bool): Whether reviews of this organization read guidance yet. While false,
             the consent is kept but no review reads a comment.
        guidance_enabled (bool): Whether an administrator let later reviews of this repository read
             its stored human comments as candidate guidance. Only ever on while
             history is on: turning history off turns it off.
        incomplete_pull_requests (int): Merged pull requests with no complete read yet.
        mode (Literal['ORGANIZATION'] | RepositoryHistoryModeType0): One repository's position on recording history.
        pull_requests (int): Merged pull requests recorded for this repository.
    """

    documents: int
    enabled: bool
    expired_documents: int
    gaps: list[GapCount]
    guidance_available: bool
    guidance_enabled: bool
    incomplete_pull_requests: int
    mode: Literal["ORGANIZATION"] | RepositoryHistoryModeType0
    pull_requests: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        documents = self.documents

        enabled = self.enabled

        expired_documents = self.expired_documents

        gaps = []
        for gaps_item_data in self.gaps:
            gaps_item = gaps_item_data.to_dict()
            gaps.append(gaps_item)

        guidance_available = self.guidance_available

        guidance_enabled = self.guidance_enabled

        incomplete_pull_requests = self.incomplete_pull_requests

        mode: Literal["ORGANIZATION"] | str
        if isinstance(self.mode, RepositoryHistoryModeType0):
            mode = self.mode.value
        else:
            mode = self.mode

        pull_requests = self.pull_requests

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "documents": documents,
                "enabled": enabled,
                "expired_documents": expired_documents,
                "gaps": gaps,
                "guidance_available": guidance_available,
                "guidance_enabled": guidance_enabled,
                "incomplete_pull_requests": incomplete_pull_requests,
                "mode": mode,
                "pull_requests": pull_requests,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.gap_count import GapCount  # noqa: PLC0415

        d = dict(src_dict)
        documents = d.pop("documents")

        enabled = d.pop("enabled")

        expired_documents = d.pop("expired_documents")

        gaps = []
        _gaps = d.pop("gaps")
        for gaps_item_data in _gaps:
            gaps_item = GapCount.from_dict(gaps_item_data)

            gaps.append(gaps_item)

        guidance_available = d.pop("guidance_available")

        guidance_enabled = d.pop("guidance_enabled")

        incomplete_pull_requests = d.pop("incomplete_pull_requests")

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

        pull_requests = d.pop("pull_requests")

        history_context_view = cls(
            documents=documents,
            enabled=enabled,
            expired_documents=expired_documents,
            gaps=gaps,
            guidance_available=guidance_available,
            guidance_enabled=guidance_enabled,
            incomplete_pull_requests=incomplete_pull_requests,
            mode=mode,
            pull_requests=pull_requests,
        )

        history_context_view.additional_properties = d
        return history_context_view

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
