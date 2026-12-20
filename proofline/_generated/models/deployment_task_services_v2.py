from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="DeploymentTaskServicesV2")


@_attrs_define
class DeploymentTaskServicesV2:
    """One GitHub deployment task, such as `deploy:saas`, and the services its
    deployments change. Each service is one its delivery target's ECS runtime
    adapter lists, or, for a target without one, one of the snapshot's
    approved Cloud Run services. No service declares a task, such as a site or
    package publication, that changes no service of the environment.

       Attributes:
           services (list[str]):
           task (str):
    """

    services: list[str]
    task: str

    def to_dict(self) -> dict[str, Any]:
        services = self.services

        task = self.task

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "services": services,
                "task": task,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        services = cast(list[str], d.pop("services"))

        task = d.pop("task")

        deployment_task_services_v2 = cls(
            services=services,
            task=task,
        )

        return deployment_task_services_v2
