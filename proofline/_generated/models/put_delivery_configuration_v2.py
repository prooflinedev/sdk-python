from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.delivery_provider_binding_v2_type_0 import DeliveryProviderBindingV2Type0
    from ..models.delivery_provider_binding_v2_type_1 import DeliveryProviderBindingV2Type1
    from ..models.delivery_provider_binding_v2_type_2 import DeliveryProviderBindingV2Type2
    from ..models.delivery_target_v2 import DeliveryTargetV2
    from ..models.evidence_adapter_v2_type_0 import EvidenceAdapterV2Type0
    from ..models.evidence_adapter_v2_type_1 import EvidenceAdapterV2Type1
    from ..models.evidence_adapter_v2_type_2 import EvidenceAdapterV2Type2
    from ..models.evidence_adapter_v2_type_3 import EvidenceAdapterV2Type3
    from ..models.evidence_adapter_v2_type_4 import EvidenceAdapterV2Type4
    from ..models.evidence_adapter_v2_type_5 import EvidenceAdapterV2Type5
    from ..models.evidence_adapter_v2_type_6 import EvidenceAdapterV2Type6
    from ..models.evidence_adapter_v2_type_7 import EvidenceAdapterV2Type7
    from ..models.evidence_adapter_v2_type_8 import EvidenceAdapterV2Type8
    from ..models.evidence_adapter_v2_type_9 import EvidenceAdapterV2Type9
    from ..models.evidence_adapter_v2_type_10 import EvidenceAdapterV2Type10
    from ..models.evidence_adapter_v2_type_11 import EvidenceAdapterV2Type11
    from ..models.evidence_adapter_v2_type_12 import EvidenceAdapterV2Type12
    from ..models.evidence_adapter_v2_type_13 import EvidenceAdapterV2Type13
    from ..models.evidence_adapter_v2_type_14 import EvidenceAdapterV2Type14
    from ..models.evidence_adapter_v2_type_15 import EvidenceAdapterV2Type15
    from ..models.evidence_adapter_v2_type_16 import EvidenceAdapterV2Type16
    from ..models.evidence_adapter_v2_type_17 import EvidenceAdapterV2Type17
    from ..models.put_delivery_configuration_v2_gcp_inventory_regions import (
        PutDeliveryConfigurationV2GcpInventoryRegions,
    )


T = TypeVar("T", bound="PutDeliveryConfigurationV2")


@_attrs_define
class PutDeliveryConfigurationV2:
    """
    Attributes:
        delivery_targets (list[DeliveryTargetV2]):
        evidence_adapters (list[EvidenceAdapterV2Type0 | EvidenceAdapterV2Type1 | EvidenceAdapterV2Type10 |
            EvidenceAdapterV2Type11 | EvidenceAdapterV2Type12 | EvidenceAdapterV2Type13 | EvidenceAdapterV2Type14 |
            EvidenceAdapterV2Type15 | EvidenceAdapterV2Type16 | EvidenceAdapterV2Type17 | EvidenceAdapterV2Type2 |
            EvidenceAdapterV2Type3 | EvidenceAdapterV2Type4 | EvidenceAdapterV2Type5 | EvidenceAdapterV2Type6 |
            EvidenceAdapterV2Type7 | EvidenceAdapterV2Type8 | EvidenceAdapterV2Type9]):
        expected_revision (int): `0` creates the first typed snapshot.  Otherwise this must equal the
             latest revision (optimistic concurrency).
        provider_bindings (list[DeliveryProviderBindingV2Type0 | DeliveryProviderBindingV2Type1 |
            DeliveryProviderBindingV2Type2] | Unset):
        gcp_inventory_regions (PutDeliveryConfigurationV2GcpInventoryRegions | Unset): One to eight regions per Google
            Cloud inventory adapter, keyed by adapter ID.
    """

    delivery_targets: list[DeliveryTargetV2]
    evidence_adapters: list[
        EvidenceAdapterV2Type0
        | EvidenceAdapterV2Type1
        | EvidenceAdapterV2Type10
        | EvidenceAdapterV2Type11
        | EvidenceAdapterV2Type12
        | EvidenceAdapterV2Type13
        | EvidenceAdapterV2Type14
        | EvidenceAdapterV2Type15
        | EvidenceAdapterV2Type16
        | EvidenceAdapterV2Type17
        | EvidenceAdapterV2Type2
        | EvidenceAdapterV2Type3
        | EvidenceAdapterV2Type4
        | EvidenceAdapterV2Type5
        | EvidenceAdapterV2Type6
        | EvidenceAdapterV2Type7
        | EvidenceAdapterV2Type8
        | EvidenceAdapterV2Type9
    ]
    expected_revision: int
    provider_bindings: (
        list[
            DeliveryProviderBindingV2Type0
            | DeliveryProviderBindingV2Type1
            | DeliveryProviderBindingV2Type2
        ]
        | Unset
    ) = UNSET
    gcp_inventory_regions: PutDeliveryConfigurationV2GcpInventoryRegions | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.delivery_provider_binding_v2_type_0 import DeliveryProviderBindingV2Type0  # noqa: PLC0415
        from ..models.delivery_provider_binding_v2_type_1 import DeliveryProviderBindingV2Type1  # noqa: PLC0415
        from ..models.evidence_adapter_v2_type_0 import EvidenceAdapterV2Type0  # noqa: PLC0415
        from ..models.evidence_adapter_v2_type_1 import EvidenceAdapterV2Type1  # noqa: PLC0415
        from ..models.evidence_adapter_v2_type_2 import EvidenceAdapterV2Type2  # noqa: PLC0415
        from ..models.evidence_adapter_v2_type_3 import EvidenceAdapterV2Type3  # noqa: PLC0415
        from ..models.evidence_adapter_v2_type_4 import EvidenceAdapterV2Type4  # noqa: PLC0415
        from ..models.evidence_adapter_v2_type_5 import EvidenceAdapterV2Type5  # noqa: PLC0415
        from ..models.evidence_adapter_v2_type_6 import EvidenceAdapterV2Type6  # noqa: PLC0415
        from ..models.evidence_adapter_v2_type_7 import EvidenceAdapterV2Type7  # noqa: PLC0415
        from ..models.evidence_adapter_v2_type_8 import EvidenceAdapterV2Type8  # noqa: PLC0415
        from ..models.evidence_adapter_v2_type_9 import EvidenceAdapterV2Type9  # noqa: PLC0415
        from ..models.evidence_adapter_v2_type_10 import EvidenceAdapterV2Type10  # noqa: PLC0415
        from ..models.evidence_adapter_v2_type_11 import EvidenceAdapterV2Type11  # noqa: PLC0415
        from ..models.evidence_adapter_v2_type_12 import EvidenceAdapterV2Type12  # noqa: PLC0415
        from ..models.evidence_adapter_v2_type_13 import EvidenceAdapterV2Type13  # noqa: PLC0415
        from ..models.evidence_adapter_v2_type_14 import EvidenceAdapterV2Type14  # noqa: PLC0415
        from ..models.evidence_adapter_v2_type_15 import EvidenceAdapterV2Type15  # noqa: PLC0415
        from ..models.evidence_adapter_v2_type_16 import EvidenceAdapterV2Type16  # noqa: PLC0415

        delivery_targets = []
        for delivery_targets_item_data in self.delivery_targets:
            delivery_targets_item = delivery_targets_item_data.to_dict()
            delivery_targets.append(delivery_targets_item)

        evidence_adapters = []
        for evidence_adapters_item_data in self.evidence_adapters:
            evidence_adapters_item: dict[str, Any]
            if isinstance(evidence_adapters_item_data, EvidenceAdapterV2Type0):
                evidence_adapters_item = evidence_adapters_item_data.to_dict()
            elif isinstance(evidence_adapters_item_data, EvidenceAdapterV2Type1):
                evidence_adapters_item = evidence_adapters_item_data.to_dict()
            elif isinstance(evidence_adapters_item_data, EvidenceAdapterV2Type2):
                evidence_adapters_item = evidence_adapters_item_data.to_dict()
            elif isinstance(evidence_adapters_item_data, EvidenceAdapterV2Type3):
                evidence_adapters_item = evidence_adapters_item_data.to_dict()
            elif isinstance(evidence_adapters_item_data, EvidenceAdapterV2Type4):
                evidence_adapters_item = evidence_adapters_item_data.to_dict()
            elif isinstance(evidence_adapters_item_data, EvidenceAdapterV2Type5):
                evidence_adapters_item = evidence_adapters_item_data.to_dict()
            elif isinstance(evidence_adapters_item_data, EvidenceAdapterV2Type6):
                evidence_adapters_item = evidence_adapters_item_data.to_dict()
            elif isinstance(evidence_adapters_item_data, EvidenceAdapterV2Type7):
                evidence_adapters_item = evidence_adapters_item_data.to_dict()
            elif isinstance(evidence_adapters_item_data, EvidenceAdapterV2Type8):
                evidence_adapters_item = evidence_adapters_item_data.to_dict()
            elif isinstance(evidence_adapters_item_data, EvidenceAdapterV2Type9):
                evidence_adapters_item = evidence_adapters_item_data.to_dict()
            elif isinstance(evidence_adapters_item_data, EvidenceAdapterV2Type10):
                evidence_adapters_item = evidence_adapters_item_data.to_dict()
            elif isinstance(evidence_adapters_item_data, EvidenceAdapterV2Type11):
                evidence_adapters_item = evidence_adapters_item_data.to_dict()
            elif isinstance(evidence_adapters_item_data, EvidenceAdapterV2Type12):
                evidence_adapters_item = evidence_adapters_item_data.to_dict()
            elif isinstance(evidence_adapters_item_data, EvidenceAdapterV2Type13):
                evidence_adapters_item = evidence_adapters_item_data.to_dict()
            elif isinstance(evidence_adapters_item_data, EvidenceAdapterV2Type14):
                evidence_adapters_item = evidence_adapters_item_data.to_dict()
            elif isinstance(evidence_adapters_item_data, EvidenceAdapterV2Type15):
                evidence_adapters_item = evidence_adapters_item_data.to_dict()
            elif isinstance(evidence_adapters_item_data, EvidenceAdapterV2Type16):
                evidence_adapters_item = evidence_adapters_item_data.to_dict()
            else:
                evidence_adapters_item = evidence_adapters_item_data.to_dict()

            evidence_adapters.append(evidence_adapters_item)

        expected_revision = self.expected_revision

        provider_bindings: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.provider_bindings, Unset):
            provider_bindings = []
            for provider_bindings_item_data in self.provider_bindings:
                provider_bindings_item: dict[str, Any]
                if isinstance(provider_bindings_item_data, DeliveryProviderBindingV2Type0):
                    provider_bindings_item = provider_bindings_item_data.to_dict()
                elif isinstance(provider_bindings_item_data, DeliveryProviderBindingV2Type1):
                    provider_bindings_item = provider_bindings_item_data.to_dict()
                else:
                    provider_bindings_item = provider_bindings_item_data.to_dict()

                provider_bindings.append(provider_bindings_item)

        gcp_inventory_regions: dict[str, Any] | Unset = UNSET
        if not isinstance(self.gcp_inventory_regions, Unset):
            gcp_inventory_regions = self.gcp_inventory_regions.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "delivery_targets": delivery_targets,
                "evidence_adapters": evidence_adapters,
                "expected_revision": expected_revision,
            }
        )
        if provider_bindings is not UNSET:
            field_dict["provider_bindings"] = provider_bindings
        if gcp_inventory_regions is not UNSET:
            field_dict["gcp_inventory_regions"] = gcp_inventory_regions

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.delivery_provider_binding_v2_type_0 import DeliveryProviderBindingV2Type0  # noqa: PLC0415
        from ..models.delivery_provider_binding_v2_type_1 import DeliveryProviderBindingV2Type1  # noqa: PLC0415
        from ..models.delivery_provider_binding_v2_type_2 import DeliveryProviderBindingV2Type2  # noqa: PLC0415
        from ..models.delivery_target_v2 import DeliveryTargetV2  # noqa: PLC0415
        from ..models.evidence_adapter_v2_type_0 import EvidenceAdapterV2Type0  # noqa: PLC0415
        from ..models.evidence_adapter_v2_type_1 import EvidenceAdapterV2Type1  # noqa: PLC0415
        from ..models.evidence_adapter_v2_type_2 import EvidenceAdapterV2Type2  # noqa: PLC0415
        from ..models.evidence_adapter_v2_type_3 import EvidenceAdapterV2Type3  # noqa: PLC0415
        from ..models.evidence_adapter_v2_type_4 import EvidenceAdapterV2Type4  # noqa: PLC0415
        from ..models.evidence_adapter_v2_type_5 import EvidenceAdapterV2Type5  # noqa: PLC0415
        from ..models.evidence_adapter_v2_type_6 import EvidenceAdapterV2Type6  # noqa: PLC0415
        from ..models.evidence_adapter_v2_type_7 import EvidenceAdapterV2Type7  # noqa: PLC0415
        from ..models.evidence_adapter_v2_type_8 import EvidenceAdapterV2Type8  # noqa: PLC0415
        from ..models.evidence_adapter_v2_type_9 import EvidenceAdapterV2Type9  # noqa: PLC0415
        from ..models.evidence_adapter_v2_type_10 import EvidenceAdapterV2Type10  # noqa: PLC0415
        from ..models.evidence_adapter_v2_type_11 import EvidenceAdapterV2Type11  # noqa: PLC0415
        from ..models.evidence_adapter_v2_type_12 import EvidenceAdapterV2Type12  # noqa: PLC0415
        from ..models.evidence_adapter_v2_type_13 import EvidenceAdapterV2Type13  # noqa: PLC0415
        from ..models.evidence_adapter_v2_type_14 import EvidenceAdapterV2Type14  # noqa: PLC0415
        from ..models.evidence_adapter_v2_type_15 import EvidenceAdapterV2Type15  # noqa: PLC0415
        from ..models.evidence_adapter_v2_type_16 import EvidenceAdapterV2Type16  # noqa: PLC0415
        from ..models.evidence_adapter_v2_type_17 import EvidenceAdapterV2Type17  # noqa: PLC0415
        from ..models.put_delivery_configuration_v2_gcp_inventory_regions import (
            PutDeliveryConfigurationV2GcpInventoryRegions,  # noqa: PLC0415
        )

        d = dict(src_dict)
        delivery_targets = []
        _delivery_targets = d.pop("delivery_targets")
        for delivery_targets_item_data in _delivery_targets:
            delivery_targets_item = DeliveryTargetV2.from_dict(delivery_targets_item_data)

            delivery_targets.append(delivery_targets_item)

        evidence_adapters = []
        _evidence_adapters = d.pop("evidence_adapters")
        for evidence_adapters_item_data in _evidence_adapters:

            def _parse_evidence_adapters_item(
                data: object,
            ) -> (
                EvidenceAdapterV2Type0
                | EvidenceAdapterV2Type1
                | EvidenceAdapterV2Type10
                | EvidenceAdapterV2Type11
                | EvidenceAdapterV2Type12
                | EvidenceAdapterV2Type13
                | EvidenceAdapterV2Type14
                | EvidenceAdapterV2Type15
                | EvidenceAdapterV2Type16
                | EvidenceAdapterV2Type17
                | EvidenceAdapterV2Type2
                | EvidenceAdapterV2Type3
                | EvidenceAdapterV2Type4
                | EvidenceAdapterV2Type5
                | EvidenceAdapterV2Type6
                | EvidenceAdapterV2Type7
                | EvidenceAdapterV2Type8
                | EvidenceAdapterV2Type9
            ):
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    componentsschemas_evidence_adapter_v2_type_0 = EvidenceAdapterV2Type0.from_dict(
                        data
                    )

                    return componentsschemas_evidence_adapter_v2_type_0
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    componentsschemas_evidence_adapter_v2_type_1 = EvidenceAdapterV2Type1.from_dict(
                        data
                    )

                    return componentsschemas_evidence_adapter_v2_type_1
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    componentsschemas_evidence_adapter_v2_type_2 = EvidenceAdapterV2Type2.from_dict(
                        data
                    )

                    return componentsschemas_evidence_adapter_v2_type_2
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    componentsschemas_evidence_adapter_v2_type_3 = EvidenceAdapterV2Type3.from_dict(
                        data
                    )

                    return componentsschemas_evidence_adapter_v2_type_3
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    componentsschemas_evidence_adapter_v2_type_4 = EvidenceAdapterV2Type4.from_dict(
                        data
                    )

                    return componentsschemas_evidence_adapter_v2_type_4
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    componentsschemas_evidence_adapter_v2_type_5 = EvidenceAdapterV2Type5.from_dict(
                        data
                    )

                    return componentsschemas_evidence_adapter_v2_type_5
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    componentsschemas_evidence_adapter_v2_type_6 = EvidenceAdapterV2Type6.from_dict(
                        data
                    )

                    return componentsschemas_evidence_adapter_v2_type_6
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    componentsschemas_evidence_adapter_v2_type_7 = EvidenceAdapterV2Type7.from_dict(
                        data
                    )

                    return componentsschemas_evidence_adapter_v2_type_7
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    componentsschemas_evidence_adapter_v2_type_8 = EvidenceAdapterV2Type8.from_dict(
                        data
                    )

                    return componentsschemas_evidence_adapter_v2_type_8
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    componentsschemas_evidence_adapter_v2_type_9 = EvidenceAdapterV2Type9.from_dict(
                        data
                    )

                    return componentsschemas_evidence_adapter_v2_type_9
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    componentsschemas_evidence_adapter_v2_type_10 = (
                        EvidenceAdapterV2Type10.from_dict(data)
                    )

                    return componentsschemas_evidence_adapter_v2_type_10
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    componentsschemas_evidence_adapter_v2_type_11 = (
                        EvidenceAdapterV2Type11.from_dict(data)
                    )

                    return componentsschemas_evidence_adapter_v2_type_11
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    componentsschemas_evidence_adapter_v2_type_12 = (
                        EvidenceAdapterV2Type12.from_dict(data)
                    )

                    return componentsschemas_evidence_adapter_v2_type_12
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    componentsschemas_evidence_adapter_v2_type_13 = (
                        EvidenceAdapterV2Type13.from_dict(data)
                    )

                    return componentsschemas_evidence_adapter_v2_type_13
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    componentsschemas_evidence_adapter_v2_type_14 = (
                        EvidenceAdapterV2Type14.from_dict(data)
                    )

                    return componentsschemas_evidence_adapter_v2_type_14
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    componentsschemas_evidence_adapter_v2_type_15 = (
                        EvidenceAdapterV2Type15.from_dict(data)
                    )

                    return componentsschemas_evidence_adapter_v2_type_15
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    componentsschemas_evidence_adapter_v2_type_16 = (
                        EvidenceAdapterV2Type16.from_dict(data)
                    )

                    return componentsschemas_evidence_adapter_v2_type_16
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_evidence_adapter_v2_type_17 = EvidenceAdapterV2Type17.from_dict(
                    data
                )

                return componentsschemas_evidence_adapter_v2_type_17

            evidence_adapters_item = _parse_evidence_adapters_item(evidence_adapters_item_data)

            evidence_adapters.append(evidence_adapters_item)

        expected_revision = d.pop("expected_revision")

        _provider_bindings = d.pop("provider_bindings", UNSET)
        provider_bindings: (
            list[
                DeliveryProviderBindingV2Type0
                | DeliveryProviderBindingV2Type1
                | DeliveryProviderBindingV2Type2
            ]
            | Unset
        ) = UNSET
        if _provider_bindings is not UNSET:
            provider_bindings = []
            for provider_bindings_item_data in _provider_bindings:

                def _parse_provider_bindings_item(
                    data: object,
                ) -> (
                    DeliveryProviderBindingV2Type0
                    | DeliveryProviderBindingV2Type1
                    | DeliveryProviderBindingV2Type2
                ):
                    try:
                        if not isinstance(data, dict):
                            raise TypeError()
                        componentsschemas_delivery_provider_binding_v2_type_0 = (
                            DeliveryProviderBindingV2Type0.from_dict(data)
                        )

                        return componentsschemas_delivery_provider_binding_v2_type_0
                    except (TypeError, ValueError, AttributeError, KeyError):
                        pass
                    try:
                        if not isinstance(data, dict):
                            raise TypeError()
                        componentsschemas_delivery_provider_binding_v2_type_1 = (
                            DeliveryProviderBindingV2Type1.from_dict(data)
                        )

                        return componentsschemas_delivery_provider_binding_v2_type_1
                    except (TypeError, ValueError, AttributeError, KeyError):
                        pass
                    if not isinstance(data, dict):
                        raise TypeError()
                    componentsschemas_delivery_provider_binding_v2_type_2 = (
                        DeliveryProviderBindingV2Type2.from_dict(data)
                    )

                    return componentsschemas_delivery_provider_binding_v2_type_2

                provider_bindings_item = _parse_provider_bindings_item(provider_bindings_item_data)

                provider_bindings.append(provider_bindings_item)

        _gcp_inventory_regions = d.pop("gcp_inventory_regions", UNSET)
        gcp_inventory_regions: PutDeliveryConfigurationV2GcpInventoryRegions | Unset
        if isinstance(_gcp_inventory_regions, Unset):
            gcp_inventory_regions = UNSET
        else:
            gcp_inventory_regions = PutDeliveryConfigurationV2GcpInventoryRegions.from_dict(
                _gcp_inventory_regions
            )

        put_delivery_configuration_v2 = cls(
            delivery_targets=delivery_targets,
            evidence_adapters=evidence_adapters,
            expected_revision=expected_revision,
            provider_bindings=provider_bindings,
            gcp_inventory_regions=gcp_inventory_regions,
        )

        put_delivery_configuration_v2.additional_properties = d
        return put_delivery_configuration_v2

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
