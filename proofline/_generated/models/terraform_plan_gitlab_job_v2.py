from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="TerraformPlanGitlabJobV2")


@_attrs_define
class TerraformPlanGitlabJobV2:
    """A GitLab CI job, by its exact name in the merge request head's pipeline, and
    the literal path of the `terraform show -json` plan inside its artifacts.

       Attributes:
           artifact_path (str):
           job_name (str):
    """

    artifact_path: str
    job_name: str

    def to_dict(self) -> dict[str, Any]:
        artifact_path = self.artifact_path

        job_name = self.job_name

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "artifact_path": artifact_path,
                "job_name": job_name,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        artifact_path = d.pop("artifact_path")

        job_name = d.pop("job_name")

        terraform_plan_gitlab_job_v2 = cls(
            artifact_path=artifact_path,
            job_name=job_name,
        )

        return terraform_plan_gitlab_job_v2
