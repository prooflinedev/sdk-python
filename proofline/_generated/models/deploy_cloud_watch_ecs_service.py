from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="DeployCloudWatchEcsService")


@_attrs_define
class DeployCloudWatchEcsService:
    """The ECS service a `CloudWatch` signal watches apart from its metric
    dimensions, such as an Application Load Balancer metric keyed only by
    `LoadBalancer`. Never sent to `CloudWatch`; scopes proposal
    coverage and deploy checks to this service alone.

       Attributes:
           account_id (str):
           cluster (str):
           region (str):
           service (str):
    """

    account_id: str
    cluster: str
    region: str
    service: str

    def to_dict(self) -> dict[str, Any]:
        account_id = self.account_id

        cluster = self.cluster

        region = self.region

        service = self.service

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "account_id": account_id,
                "cluster": cluster,
                "region": region,
                "service": service,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        account_id = d.pop("account_id")

        cluster = d.pop("cluster")

        region = d.pop("region")

        service = d.pop("service")

        deploy_cloud_watch_ecs_service = cls(
            account_id=account_id,
            cluster=cluster,
            region=region,
            service=service,
        )

        return deploy_cloud_watch_ecs_service
