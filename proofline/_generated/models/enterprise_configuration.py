from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.enterprise_configuration_effective import EnterpriseConfigurationEffective
    from ..models.enterprise_configuration_explain_type_0 import EnterpriseConfigurationExplainType0
    from ..models.enterprise_configuration_overrides import EnterpriseConfigurationOverrides


T = TypeVar("T", bound="EnterpriseConfiguration")


@_attrs_define
class EnterpriseConfiguration:
    """
    Attributes:
        effective (EnterpriseConfigurationEffective): Enterprise settings after applying the saved overrides to
            Proofline defaults.
        overrides (EnterpriseConfigurationOverrides): Settings saved in the enterprise document.
        revision (str): Opaque revision of the enterprise configuration. Quote it for use in `If-Match`.
        explain (EnterpriseConfigurationExplainType0 | None | Unset): Values and their sources, including lock owners
            where present. Returned with `explain=true`.
    """

    effective: EnterpriseConfigurationEffective
    overrides: EnterpriseConfigurationOverrides
    revision: str
    explain: EnterpriseConfigurationExplainType0 | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.enterprise_configuration_explain_type_0 import (
            EnterpriseConfigurationExplainType0,  # noqa: PLC0415
        )

        effective = self.effective.to_dict()

        overrides = self.overrides.to_dict()

        revision = self.revision

        explain: dict[str, Any] | None | Unset
        if isinstance(self.explain, Unset):
            explain = UNSET
        elif isinstance(self.explain, EnterpriseConfigurationExplainType0):
            explain = self.explain.to_dict()
        else:
            explain = self.explain

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "effective": effective,
                "overrides": overrides,
                "revision": revision,
            }
        )
        if explain is not UNSET:
            field_dict["explain"] = explain

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.enterprise_configuration_effective import EnterpriseConfigurationEffective  # noqa: PLC0415
        from ..models.enterprise_configuration_explain_type_0 import (
            EnterpriseConfigurationExplainType0,  # noqa: PLC0415
        )
        from ..models.enterprise_configuration_overrides import EnterpriseConfigurationOverrides  # noqa: PLC0415

        d = dict(src_dict)
        effective = EnterpriseConfigurationEffective.from_dict(d.pop("effective"))

        overrides = EnterpriseConfigurationOverrides.from_dict(d.pop("overrides"))

        revision = d.pop("revision")

        def _parse_explain(data: object) -> EnterpriseConfigurationExplainType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                explain_type_0 = EnterpriseConfigurationExplainType0.from_dict(data)

                return explain_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EnterpriseConfigurationExplainType0 | None | Unset, data)

        explain = _parse_explain(d.pop("explain", UNSET))

        enterprise_configuration = cls(
            effective=effective,
            overrides=overrides,
            revision=revision,
            explain=explain,
        )

        enterprise_configuration.additional_properties = d
        return enterprise_configuration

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
