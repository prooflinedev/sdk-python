from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="SetAwsPublicAccessBucketsRequest")


@_attrs_define
class SetAwsPublicAccessBucketsRequest:
    """
    Attributes:
        buckets (list[str]): Every S3 bucket whose public access block Proofline may read, by name;
             an empty list withdraws the opt-in. A bucket is read only where an
             `AWS_S3_CONFIG` adapter on this connection also names it.
    """

    buckets: list[str]

    def to_dict(self) -> dict[str, Any]:
        buckets = self.buckets

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "buckets": buckets,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        buckets = cast(list[str], d.pop("buckets"))

        set_aws_public_access_buckets_request = cls(
            buckets=buckets,
        )

        return set_aws_public_access_buckets_request
