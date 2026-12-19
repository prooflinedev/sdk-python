from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.offered_models import OfferedModels


T = TypeVar("T", bound="OfferedModelCatalog")


@_attrs_define
class OfferedModelCatalog:
    """The models offered for each key provider: the newest priced model of each
    family that any key can use. Mythos is priced but not offered, because
    Anthropic serves it only to verified organizations. Older models stay
    priced for reviews pinned to them, and a stored model that is no longer
    offered stays configured. A custom provider offers only the model its
    connection names.

       Attributes:
           anthropic (OfferedModels): The reviewer models one key provider offers for selection, in the order a
                selector lists them, and the model a switch to that provider proposes.
           google (OfferedModels): The reviewer models one key provider offers for selection, in the order a
                selector lists them, and the model a switch to that provider proposes.
           openai (OfferedModels): The reviewer models one key provider offers for selection, in the order a
                selector lists them, and the model a switch to that provider proposes.
    """

    anthropic: OfferedModels
    google: OfferedModels
    openai: OfferedModels
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        anthropic = self.anthropic.to_dict()

        google = self.google.to_dict()

        openai = self.openai.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "ANTHROPIC": anthropic,
                "GOOGLE": google,
                "OPENAI": openai,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.offered_models import OfferedModels  # noqa: PLC0415

        d = dict(src_dict)
        anthropic = OfferedModels.from_dict(d.pop("ANTHROPIC"))

        google = OfferedModels.from_dict(d.pop("GOOGLE"))

        openai = OfferedModels.from_dict(d.pop("OPENAI"))

        offered_model_catalog = cls(
            anthropic=anthropic,
            google=google,
            openai=openai,
        )

        offered_model_catalog.additional_properties = d
        return offered_model_catalog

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
