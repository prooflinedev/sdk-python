from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.eks_setup_gap import EksSetupGap
from ..types import UNSET, Unset

T = TypeVar("T", bound="EksSetupTask")


@_attrs_define
class EksSetupTask:
    """One error for a cluster or for all denied kinds in a namespace.

    Attributes:
        account (str):
        cluster (str):
        connection_id (UUID):
        gap (EksSetupGap):
        kinds (list[str]):
        region (str):
        namespace (None | str | Unset):
    """

    account: str
    cluster: str
    connection_id: UUID
    gap: EksSetupGap
    kinds: list[str]
    region: str
    namespace: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account = self.account

        cluster = self.cluster

        connection_id = str(self.connection_id)

        gap = self.gap.value

        kinds = self.kinds

        region = self.region

        namespace: None | str | Unset
        if isinstance(self.namespace, Unset):
            namespace = UNSET
        else:
            namespace = self.namespace

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "account": account,
                "cluster": cluster,
                "connection_id": connection_id,
                "gap": gap,
                "kinds": kinds,
                "region": region,
            }
        )
        if namespace is not UNSET:
            field_dict["namespace"] = namespace

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        account = d.pop("account")

        cluster = d.pop("cluster")

        connection_id = UUID(d.pop("connection_id"))

        gap = EksSetupGap(d.pop("gap"))

        kinds = cast(list[str], d.pop("kinds"))

        region = d.pop("region")

        def _parse_namespace(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        namespace = _parse_namespace(d.pop("namespace", UNSET))

        eks_setup_task = cls(
            account=account,
            cluster=cluster,
            connection_id=connection_id,
            gap=gap,
            kinds=kinds,
            region=region,
            namespace=namespace,
        )

        eks_setup_task.additional_properties = d
        return eks_setup_task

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
