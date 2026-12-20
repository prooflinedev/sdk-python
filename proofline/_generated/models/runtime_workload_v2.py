from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.kubernetes_workload_kind_v2 import KubernetesWorkloadKindV2

T = TypeVar("T", bound="RuntimeWorkloadV2")


@_attrs_define
class RuntimeWorkloadV2:
    """One Kubernetes workload a delivery target runs on its EKS runtime adapter:
    its kind, a namespace that adapter selects, and its name.

       Attributes:
           kind (KubernetesWorkloadKindV2): The workload kinds the reader will bind a revision for.
           name (str):
           namespace (str):
    """

    kind: KubernetesWorkloadKindV2
    name: str
    namespace: str

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind.value

        name = self.name

        namespace = self.namespace

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
                "name": name,
                "namespace": namespace,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = KubernetesWorkloadKindV2(d.pop("kind"))

        name = d.pop("name")

        namespace = d.pop("namespace")

        runtime_workload_v2 = cls(
            kind=kind,
            name=name,
            namespace=namespace,
        )

        return runtime_workload_v2
