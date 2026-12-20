from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="MetricReadDenial")


@_attrs_define
class MetricReadDenial:
    """A linked region where a `CloudWatch` signal is refused, and the region whose
    probe recorded the denial: the same region, or the connection-wide probe's
    region when that pass is the only answer (`aws::RecordedCapability`).

       Attributes:
           checking (bool): A region pass that asks the metric read again is queued or running
                for `region`, so this denial is the answer before it. A verification
                queues one for every region the connection has been asked about when
                it settles `CONNECTED`; the daily check's pass leaves a refused read
                unasked, so it never sets this.
           probe_region (str):
           region (str):
    """

    checking: bool
    probe_region: str
    region: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        checking = self.checking

        probe_region = self.probe_region

        region = self.region

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "checking": checking,
                "probe_region": probe_region,
                "region": region,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        checking = d.pop("checking")

        probe_region = d.pop("probe_region")

        region = d.pop("region")

        metric_read_denial = cls(
            checking=checking,
            probe_region=probe_region,
            region=region,
        )

        metric_read_denial.additional_properties = d
        return metric_read_denial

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
