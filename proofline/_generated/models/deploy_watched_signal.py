from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.deploy_signal_compare_as_type_0 import DeploySignalCompareAsType0
from ..models.deploy_signal_direction import DeploySignalDirection
from ..models.deploy_signal_missing_data import DeploySignalMissingData
from ..models.deploy_signal_statistic import DeploySignalStatistic
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.deploy_cloud_watch_signal import DeployCloudWatchSignal
    from ..models.deploy_monitored_descriptor import DeployMonitoredDescriptor


T = TypeVar("T", bound="DeployWatchedSignal")


@_attrs_define
class DeployWatchedSignal:
    """One signal as an administrator states it.

    Attributes:
        created_at (datetime.datetime):
        display_name (str):
        id (UUID):
        minimum_change (float): The move in the worse direction that a regression must exceed, in the
             compared unit: per second for a sum or a count.
        missing_data (DeploySignalMissingData):
        other_connection_covers (bool): For a `CloudWatch` signal its own connection cannot serve, whether
             another connected AWS connection linked to the environment covers its
             account and region. A check still reads only through the connection
             the signal names, so the signal reads again once it is saved with
             that one. False for Cloud Monitoring and for a signal that reads.
        project_connected (bool): Whether a connection of the environment can serve the signal's read:
             for Cloud Monitoring, a Cloud Build connection to its project that
             verification found usable, by the rule the read applies; for
             `CloudWatch`, a connected account linked in its region. Retains its
             existing name for console compatibility.
        statistic (DeploySignalStatistic): The provider statistic of one window, aligned as one bucket.
        tolerance_ratio (float): How far past the check's baseline, as a fraction of it, the signal may
             move in its worse direction. From 0 to 100.
        worse_when (DeploySignalDirection):
        cloudwatch (DeployCloudWatchSignal | None | Unset): Exact `CloudWatch` metric and AWS connection. Omitted for
            Cloud Monitoring.
        compare_as (DeploySignalCompareAsType0 | Literal['SERVING_CAPACITY'] | None | Unset): `SHARE_OF_REQUESTS`
            compares this sum or count as a share of its
             service's requests: its count divided by what the service's traffic
             signal counted in the same window. The signal must name a service
             that another signal of the set measures the traffic of, and the
             tolerance ratio and minimum change then apply to the share, a
             fraction from 0 to 1. `SERVING_CAPACITY` compares the active capacity
             of an ECS or Cloud Run service with a floor of one. Omitted to use
             the signal's relative and absolute thresholds.
        metric (DeployMonitoredDescriptor | Unset): An exact Cloud Monitoring descriptor: a type and exact label values.
        project_id (str | Unset): The Google Cloud project the series belongs to. A signal that a save
             adds or changes must name a project that the environment's
             connections serve. In the operator environment, whose checks read
             Cloud Monitoring with the worker identity, any active connection
             naming the project serves it; elsewhere only an active Cloud Build
             connection that grants the metric read and passed verification does.
             The signal projects read answers this for each project. An unchanged
             signal whose project lost that connection is kept and reads
             `project_connected: false`. Default: ''.
        project_number (str | Unset):  Default: ''.
        resource (DeployMonitoredDescriptor | Unset): An exact Cloud Monitoring descriptor: a type and exact label
            values.
        traffic_floor (int | None | Unset): Makes this sum or count the request count of the service it names,
             and the fewest requests each compared window and its baseline must
             count before a check compares that service's signals as `HEALTHY`.
             A window under it leaves the check `INCOMPLETE` with
             `BELOW_TRAFFIC_FLOOR`. A service has at most one such signal; a
             signal that names no service sets the floor of the other signals
             that name none. Omitted for every other signal.
    """

    created_at: datetime.datetime
    display_name: str
    id: UUID
    minimum_change: float
    missing_data: DeploySignalMissingData
    other_connection_covers: bool
    project_connected: bool
    statistic: DeploySignalStatistic
    tolerance_ratio: float
    worse_when: DeploySignalDirection
    cloudwatch: DeployCloudWatchSignal | None | Unset = UNSET
    compare_as: DeploySignalCompareAsType0 | Literal["SERVING_CAPACITY"] | None | Unset = UNSET
    metric: DeployMonitoredDescriptor | Unset = UNSET
    project_id: str | Unset = ""
    project_number: str | Unset = ""
    resource: DeployMonitoredDescriptor | Unset = UNSET
    traffic_floor: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.deploy_cloud_watch_signal import DeployCloudWatchSignal  # noqa: PLC0415

        created_at = self.created_at.isoformat()

        display_name = self.display_name

        id = str(self.id)

        minimum_change = self.minimum_change

        missing_data = self.missing_data.value

        other_connection_covers = self.other_connection_covers

        project_connected = self.project_connected

        statistic = self.statistic.value

        tolerance_ratio = self.tolerance_ratio

        worse_when = self.worse_when.value

        cloudwatch: dict[str, Any] | None | Unset
        if isinstance(self.cloudwatch, Unset):
            cloudwatch = UNSET
        elif isinstance(self.cloudwatch, DeployCloudWatchSignal):
            cloudwatch = self.cloudwatch.to_dict()
        else:
            cloudwatch = self.cloudwatch

        compare_as: Literal["SERVING_CAPACITY"] | None | str | Unset
        if isinstance(self.compare_as, Unset):
            compare_as = UNSET
        elif isinstance(self.compare_as, DeploySignalCompareAsType0):
            compare_as = self.compare_as.value
        else:
            compare_as = self.compare_as

        metric: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metric, Unset):
            metric = self.metric.to_dict()

        project_id = self.project_id

        project_number = self.project_number

        resource: dict[str, Any] | Unset = UNSET
        if not isinstance(self.resource, Unset):
            resource = self.resource.to_dict()

        traffic_floor: int | None | Unset
        if isinstance(self.traffic_floor, Unset):
            traffic_floor = UNSET
        else:
            traffic_floor = self.traffic_floor

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "created_at": created_at,
                "display_name": display_name,
                "id": id,
                "minimum_change": minimum_change,
                "missing_data": missing_data,
                "other_connection_covers": other_connection_covers,
                "project_connected": project_connected,
                "statistic": statistic,
                "tolerance_ratio": tolerance_ratio,
                "worse_when": worse_when,
            }
        )
        if cloudwatch is not UNSET:
            field_dict["cloudwatch"] = cloudwatch
        if compare_as is not UNSET:
            field_dict["compare_as"] = compare_as
        if metric is not UNSET:
            field_dict["metric"] = metric
        if project_id is not UNSET:
            field_dict["project_id"] = project_id
        if project_number is not UNSET:
            field_dict["project_number"] = project_number
        if resource is not UNSET:
            field_dict["resource"] = resource
        if traffic_floor is not UNSET:
            field_dict["traffic_floor"] = traffic_floor

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.deploy_cloud_watch_signal import DeployCloudWatchSignal  # noqa: PLC0415
        from ..models.deploy_monitored_descriptor import DeployMonitoredDescriptor  # noqa: PLC0415

        d = dict(src_dict)
        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        display_name = d.pop("display_name")

        id = UUID(d.pop("id"))

        minimum_change = d.pop("minimum_change")

        missing_data = DeploySignalMissingData(d.pop("missing_data"))

        other_connection_covers = d.pop("other_connection_covers")

        project_connected = d.pop("project_connected")

        statistic = DeploySignalStatistic(d.pop("statistic"))

        tolerance_ratio = d.pop("tolerance_ratio")

        worse_when = DeploySignalDirection(d.pop("worse_when"))

        def _parse_cloudwatch(data: object) -> DeployCloudWatchSignal | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                cloudwatch_type_0 = DeployCloudWatchSignal.from_dict(data)

                return cloudwatch_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DeployCloudWatchSignal | None | Unset, data)

        cloudwatch = _parse_cloudwatch(d.pop("cloudwatch", UNSET))

        def _parse_compare_as(
            data: object,
        ) -> DeploySignalCompareAsType0 | Literal["SERVING_CAPACITY"] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_deploy_signal_compare_as_type_0 = DeploySignalCompareAsType0(data)

                return componentsschemas_deploy_signal_compare_as_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "SERVING_CAPACITY"):
                    raise TypeError()
                componentsschemas_deploy_signal_compare_as_type_1 = cast(
                    Literal["SERVING_CAPACITY"], data
                )
                if componentsschemas_deploy_signal_compare_as_type_1 != "SERVING_CAPACITY":
                    raise ValueError(
                        f"/components/schemas/DeploySignalCompareAs_type_1 must match const 'SERVING_CAPACITY', got '{componentsschemas_deploy_signal_compare_as_type_1}'"
                    )
                return componentsschemas_deploy_signal_compare_as_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                DeploySignalCompareAsType0 | Literal["SERVING_CAPACITY"] | None | Unset, data
            )

        compare_as = _parse_compare_as(d.pop("compare_as", UNSET))

        _metric = d.pop("metric", UNSET)
        metric: DeployMonitoredDescriptor | Unset
        if isinstance(_metric, Unset):
            metric = UNSET
        else:
            metric = DeployMonitoredDescriptor.from_dict(_metric)

        project_id = d.pop("project_id", UNSET)

        project_number = d.pop("project_number", UNSET)

        _resource = d.pop("resource", UNSET)
        resource: DeployMonitoredDescriptor | Unset
        if isinstance(_resource, Unset):
            resource = UNSET
        else:
            resource = DeployMonitoredDescriptor.from_dict(_resource)

        def _parse_traffic_floor(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        traffic_floor = _parse_traffic_floor(d.pop("traffic_floor", UNSET))

        deploy_watched_signal = cls(
            created_at=created_at,
            display_name=display_name,
            id=id,
            minimum_change=minimum_change,
            missing_data=missing_data,
            other_connection_covers=other_connection_covers,
            project_connected=project_connected,
            statistic=statistic,
            tolerance_ratio=tolerance_ratio,
            worse_when=worse_when,
            cloudwatch=cloudwatch,
            compare_as=compare_as,
            metric=metric,
            project_id=project_id,
            project_number=project_number,
            resource=resource,
            traffic_floor=traffic_floor,
        )

        deploy_watched_signal.additional_properties = d
        return deploy_watched_signal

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
