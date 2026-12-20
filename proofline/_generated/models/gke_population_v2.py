from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

T = TypeVar("T", bound="GkePopulationV2")


@_attrs_define
class GkePopulationV2:
    """
    Attributes:
        cluster_uid (UUID): Kubernetes kube-system namespace UID, not the GKE resource ID.
        endpoint (str):
        namespaces (list[str]):
    """

    cluster_uid: UUID
    endpoint: str
    namespaces: list[str]

    def to_dict(self) -> dict[str, Any]:
        cluster_uid = str(self.cluster_uid)

        endpoint = self.endpoint

        namespaces = self.namespaces

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "cluster_uid": cluster_uid,
                "endpoint": endpoint,
                "namespaces": namespaces,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        cluster_uid = UUID(d.pop("cluster_uid"))

        endpoint = d.pop("endpoint")

        namespaces = cast(list[str], d.pop("namespaces"))

        gke_population_v2 = cls(
            cluster_uid=cluster_uid,
            endpoint=endpoint,
            namespaces=namespaces,
        )

        return gke_population_v2
