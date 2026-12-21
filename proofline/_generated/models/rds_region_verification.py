from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="RdsRegionVerification")


@_attrs_define
class RdsRegionVerification:
    """One scope's region check, named with the connection and region it is
    about: the confirm step renders the region from here, never from its
    own reading of the draft, so the state can never be shown against a
    region other than the one that produced it.

       Attributes:
           aws_connection_id (UUID):
           region (str):
           state (Literal['DENIED'] | Literal['GRANTED'] | Literal['PENDING'] | Literal['UNVERIFIED']): Where one
               connection's `rds:DescribeDBInstances` proof for one region
                stands, for a surface that shows the check rather than failing on it.
    """

    aws_connection_id: UUID
    region: str
    state: Literal["DENIED"] | Literal["GRANTED"] | Literal["PENDING"] | Literal["UNVERIFIED"]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        aws_connection_id = str(self.aws_connection_id)

        region = self.region

        state: Literal["DENIED"] | Literal["GRANTED"] | Literal["PENDING"] | Literal["UNVERIFIED"]
        state = self.state

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "aws_connection_id": aws_connection_id,
                "region": region,
                "state": state,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        aws_connection_id = UUID(d.pop("aws_connection_id"))

        region = d.pop("region")

        def _parse_state(
            data: object,
        ) -> Literal["DENIED"] | Literal["GRANTED"] | Literal["PENDING"] | Literal["UNVERIFIED"]:
            try:
                if not (type(data) is str and data == "GRANTED"):
                    raise TypeError()
                componentsschemas_region_verification_state_type_0 = cast(Literal["GRANTED"], data)
                if componentsschemas_region_verification_state_type_0 != "GRANTED":
                    raise ValueError(
                        f"/components/schemas/RegionVerificationState_type_0 must match const 'GRANTED', got '{componentsschemas_region_verification_state_type_0}'"
                    )
                return componentsschemas_region_verification_state_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "DENIED"):
                    raise TypeError()
                componentsschemas_region_verification_state_type_1 = cast(Literal["DENIED"], data)
                if componentsschemas_region_verification_state_type_1 != "DENIED":
                    raise ValueError(
                        f"/components/schemas/RegionVerificationState_type_1 must match const 'DENIED', got '{componentsschemas_region_verification_state_type_1}'"
                    )
                return componentsschemas_region_verification_state_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "PENDING"):
                    raise TypeError()
                componentsschemas_region_verification_state_type_2 = cast(Literal["PENDING"], data)
                if componentsschemas_region_verification_state_type_2 != "PENDING":
                    raise ValueError(
                        f"/components/schemas/RegionVerificationState_type_2 must match const 'PENDING', got '{componentsschemas_region_verification_state_type_2}'"
                    )
                return componentsschemas_region_verification_state_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "UNVERIFIED"):
                raise TypeError()
            componentsschemas_region_verification_state_type_3 = cast(Literal["UNVERIFIED"], data)
            if componentsschemas_region_verification_state_type_3 != "UNVERIFIED":
                raise ValueError(
                    f"/components/schemas/RegionVerificationState_type_3 must match const 'UNVERIFIED', got '{componentsschemas_region_verification_state_type_3}'"
                )
            return componentsschemas_region_verification_state_type_3

        state = _parse_state(d.pop("state"))

        rds_region_verification = cls(
            aws_connection_id=aws_connection_id,
            region=region,
            state=state,
        )

        rds_region_verification.additional_properties = d
        return rds_region_verification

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
