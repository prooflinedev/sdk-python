from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="GcpEvidenceScopeType4")


@_attrs_define
class GcpEvidenceScopeType4:
    """Exact Compute Engine instances in one zone. Nothing is listed: the
    installer grants reads on each named instance and on the project's
    disks, and setup verification reads each named instance.

       Attributes:
           instances (list[str]): Exact instance names, between 1 and 64, each unique.
           kind (Literal['GCP_COMPUTE_ENGINE']):
           zone (str): A Compute Engine zone. An instance is zonal, so this is a zone and
                never a region.
           image_digest_metadata_key (None | str | Unset): The one instance metadata key that holds the digest-pinned image
               a
                rollout declared for the instance. A declaration the rollout wrote,
                never an observation that the container runs. Stored operator
                input; no current read uses it.
    """

    instances: list[str]
    kind: Literal["GCP_COMPUTE_ENGINE"]
    zone: str
    image_digest_metadata_key: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        instances = self.instances

        kind = self.kind

        zone = self.zone

        image_digest_metadata_key: None | str | Unset
        if isinstance(self.image_digest_metadata_key, Unset):
            image_digest_metadata_key = UNSET
        else:
            image_digest_metadata_key = self.image_digest_metadata_key

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "instances": instances,
                "kind": kind,
                "zone": zone,
            }
        )
        if image_digest_metadata_key is not UNSET:
            field_dict["image_digest_metadata_key"] = image_digest_metadata_key

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        instances = cast(list[str], d.pop("instances"))

        kind = cast(Literal["GCP_COMPUTE_ENGINE"], d.pop("kind"))
        if kind != "GCP_COMPUTE_ENGINE":
            raise ValueError(f"kind must match const 'GCP_COMPUTE_ENGINE', got '{kind}'")

        zone = d.pop("zone")

        def _parse_image_digest_metadata_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        image_digest_metadata_key = _parse_image_digest_metadata_key(
            d.pop("image_digest_metadata_key", UNSET)
        )

        gcp_evidence_scope_type_4 = cls(
            instances=instances,
            kind=kind,
            zone=zone,
            image_digest_metadata_key=image_digest_metadata_key,
        )

        return gcp_evidence_scope_type_4
