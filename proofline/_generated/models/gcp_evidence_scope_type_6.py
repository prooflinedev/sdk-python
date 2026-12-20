from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="GcpEvidenceScopeType6")


@_attrs_define
class GcpEvidenceScopeType6:
    """One Terraform or `OpenTofu` state object in a Cloud Storage bucket of the
    connection's own project (`backend "gcs"`). Setup verification reads
    the bucket's owning project and the object.

       Attributes:
           bucket (str): The exact bucket name, without a `gs://` prefix.
           environment (str): The environment this state describes. Nothing in a state object
                states its own environment, so this is the operator's declaration.
           kind (Literal['GCP_TERRAFORM_STATE_GCS']):
           object_ (str): The exact object name, such as `runtime/default.tfstate`.
    """

    bucket: str
    environment: str
    kind: Literal["GCP_TERRAFORM_STATE_GCS"]
    object_: str

    def to_dict(self) -> dict[str, Any]:
        bucket = self.bucket

        environment = self.environment

        kind = self.kind

        object_ = self.object_

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "bucket": bucket,
                "environment": environment,
                "kind": kind,
                "object": object_,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        bucket = d.pop("bucket")

        environment = d.pop("environment")

        kind = cast(Literal["GCP_TERRAFORM_STATE_GCS"], d.pop("kind"))
        if kind != "GCP_TERRAFORM_STATE_GCS":
            raise ValueError(f"kind must match const 'GCP_TERRAFORM_STATE_GCS', got '{kind}'")

        object_ = d.pop("object")

        gcp_evidence_scope_type_6 = cls(
            bucket=bucket,
            environment=environment,
            kind=kind,
            object_=object_,
        )

        return gcp_evidence_scope_type_6
