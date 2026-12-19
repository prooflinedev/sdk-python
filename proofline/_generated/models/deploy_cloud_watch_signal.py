from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.deploy_cloud_watch_ecs_service import DeployCloudWatchEcsService
    from ..models.deploy_cloud_watch_signal_dimensions import DeployCloudWatchSignalDimensions


T = TypeVar("T", bound="DeployCloudWatchSignal")


@_attrs_define
class DeployCloudWatchSignal:
    """
    Attributes:
        account_id (str):
        aws_connection_id (UUID):
        dimensions (DeployCloudWatchSignalDimensions):
        metric_name (str):
        namespace (str):
        region (str):
        ecs_service (DeployCloudWatchEcsService | None | Unset): The ECS service this signal watches, recorded apart
            from `dimensions`
             when saved from an ECS service's proposal. Never sent to
             `CloudWatch`; absent on signals saved before this field existed or not
             scoped to one ECS service.
        unit (None | str | Unset): One of `CloudWatch`'s unit names, such as `Milliseconds` or
             `Count/Second`, or none to read the metric in every unit it was
             published with.
    """

    account_id: str
    aws_connection_id: UUID
    dimensions: DeployCloudWatchSignalDimensions
    metric_name: str
    namespace: str
    region: str
    ecs_service: DeployCloudWatchEcsService | None | Unset = UNSET
    unit: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.deploy_cloud_watch_ecs_service import DeployCloudWatchEcsService  # noqa: PLC0415

        account_id = self.account_id

        aws_connection_id = str(self.aws_connection_id)

        dimensions = self.dimensions.to_dict()

        metric_name = self.metric_name

        namespace = self.namespace

        region = self.region

        ecs_service: dict[str, Any] | None | Unset
        if isinstance(self.ecs_service, Unset):
            ecs_service = UNSET
        elif isinstance(self.ecs_service, DeployCloudWatchEcsService):
            ecs_service = self.ecs_service.to_dict()
        else:
            ecs_service = self.ecs_service

        unit: None | str | Unset
        if isinstance(self.unit, Unset):
            unit = UNSET
        else:
            unit = self.unit

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "account_id": account_id,
                "aws_connection_id": aws_connection_id,
                "dimensions": dimensions,
                "metric_name": metric_name,
                "namespace": namespace,
                "region": region,
            }
        )
        if ecs_service is not UNSET:
            field_dict["ecs_service"] = ecs_service
        if unit is not UNSET:
            field_dict["unit"] = unit

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.deploy_cloud_watch_ecs_service import DeployCloudWatchEcsService  # noqa: PLC0415
        from ..models.deploy_cloud_watch_signal_dimensions import DeployCloudWatchSignalDimensions  # noqa: PLC0415

        d = dict(src_dict)
        account_id = d.pop("account_id")

        aws_connection_id = UUID(d.pop("aws_connection_id"))

        dimensions = DeployCloudWatchSignalDimensions.from_dict(d.pop("dimensions"))

        metric_name = d.pop("metric_name")

        namespace = d.pop("namespace")

        region = d.pop("region")

        def _parse_ecs_service(data: object) -> DeployCloudWatchEcsService | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                ecs_service_type_0 = DeployCloudWatchEcsService.from_dict(data)

                return ecs_service_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DeployCloudWatchEcsService | None | Unset, data)

        ecs_service = _parse_ecs_service(d.pop("ecs_service", UNSET))

        def _parse_unit(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unit = _parse_unit(d.pop("unit", UNSET))

        deploy_cloud_watch_signal = cls(
            account_id=account_id,
            aws_connection_id=aws_connection_id,
            dimensions=dimensions,
            metric_name=metric_name,
            namespace=namespace,
            region=region,
            ecs_service=ecs_service,
            unit=unit,
        )

        return deploy_cloud_watch_signal
