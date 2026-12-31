from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..models.plan_cloud import PlanCloud
from ..types import UNSET, Unset

T = TypeVar("T", bound="SetupPlanItemType1")


@_attrs_define
class SetupPlanItemType1:
    """
    Attributes:
        account (str):
        environment (str):
        kind (Literal['environment']):
        provider (PlanCloud):
        cluster (None | str | Unset):
        namespaces (list[str] | Unset):
        region (None | str | Unset):
        repository_ids (list[UUID] | Unset):
    """

    account: str
    environment: str
    kind: Literal["environment"]
    provider: PlanCloud
    cluster: None | str | Unset = UNSET
    namespaces: list[str] | Unset = UNSET
    region: None | str | Unset = UNSET
    repository_ids: list[UUID] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        account = self.account

        environment = self.environment

        kind = self.kind

        provider = self.provider.value

        cluster: None | str | Unset
        if isinstance(self.cluster, Unset):
            cluster = UNSET
        else:
            cluster = self.cluster

        namespaces: list[str] | Unset = UNSET
        if not isinstance(self.namespaces, Unset):
            namespaces = self.namespaces

        region: None | str | Unset
        if isinstance(self.region, Unset):
            region = UNSET
        else:
            region = self.region

        repository_ids: list[str] | Unset = UNSET
        if not isinstance(self.repository_ids, Unset):
            repository_ids = []
            for repository_ids_item_data in self.repository_ids:
                repository_ids_item = str(repository_ids_item_data)
                repository_ids.append(repository_ids_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "account": account,
                "environment": environment,
                "kind": kind,
                "provider": provider,
            }
        )
        if cluster is not UNSET:
            field_dict["cluster"] = cluster
        if namespaces is not UNSET:
            field_dict["namespaces"] = namespaces
        if region is not UNSET:
            field_dict["region"] = region
        if repository_ids is not UNSET:
            field_dict["repository_ids"] = repository_ids

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        account = d.pop("account")

        environment = d.pop("environment")

        kind = cast(Literal["environment"], d.pop("kind"))
        if kind != "environment":
            raise ValueError(f"kind must match const 'environment', got '{kind}'")

        provider = PlanCloud(d.pop("provider"))

        def _parse_cluster(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cluster = _parse_cluster(d.pop("cluster", UNSET))

        namespaces = cast(list[str], d.pop("namespaces", UNSET))

        def _parse_region(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        region = _parse_region(d.pop("region", UNSET))

        _repository_ids = d.pop("repository_ids", UNSET)
        repository_ids: list[UUID] | Unset = UNSET
        if _repository_ids is not UNSET:
            repository_ids = []
            for repository_ids_item_data in _repository_ids:
                repository_ids_item = UUID(repository_ids_item_data)

                repository_ids.append(repository_ids_item)

        setup_plan_item_type_1 = cls(
            account=account,
            environment=environment,
            kind=kind,
            provider=provider,
            cluster=cluster,
            namespaces=namespaces,
            region=region,
            repository_ids=repository_ids,
        )

        return setup_plan_item_type_1
