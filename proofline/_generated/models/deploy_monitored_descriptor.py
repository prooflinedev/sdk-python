from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.deploy_monitored_descriptor_labels import DeployMonitoredDescriptorLabels


T = TypeVar("T", bound="DeployMonitoredDescriptor")


@_attrs_define
class DeployMonitoredDescriptor:
    """An exact Cloud Monitoring descriptor: a type and exact label values.

    Attributes:
        labels (DeployMonitoredDescriptorLabels | Unset):
        type_ (str | Unset):  Default: ''.
    """

    labels: DeployMonitoredDescriptorLabels | Unset = UNSET
    type_: str | Unset = ""

    def to_dict(self) -> dict[str, Any]:
        labels: dict[str, Any] | Unset = UNSET
        if not isinstance(self.labels, Unset):
            labels = self.labels.to_dict()

        type_ = self.type_

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if labels is not UNSET:
            field_dict["labels"] = labels
        if type_ is not UNSET:
            field_dict["type"] = type_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.deploy_monitored_descriptor_labels import DeployMonitoredDescriptorLabels  # noqa: PLC0415

        d = dict(src_dict)
        _labels = d.pop("labels", UNSET)
        labels: DeployMonitoredDescriptorLabels | Unset
        if isinstance(_labels, Unset):
            labels = UNSET
        else:
            labels = DeployMonitoredDescriptorLabels.from_dict(_labels)

        type_ = d.pop("type", UNSET)

        deploy_monitored_descriptor = cls(
            labels=labels,
            type_=type_,
        )

        return deploy_monitored_descriptor
