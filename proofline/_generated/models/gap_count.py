from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.gap_type_0 import GapType0

T = TypeVar("T", bound="GapCount")


@_attrs_define
class GapCount:
    """How many recorded merged pull requests one gap affected.

    Attributes:
        gap (GapType0 | Literal['COMMENT_CAP_REACHED'] | Literal['CREDENTIAL_REFUSED'] | Literal['MERGE_PIN_MISMATCH'] |
            Literal['PROOFLINE_IDENTITY_UNAVAILABLE'] | Literal['PROVIDER_UNAVAILABLE'] |
            Literal['PULL_REQUEST_UNAVAILABLE'] | Literal['REVIEWS_TRUNCATED']): What kept one read of a merged pull request
            from being complete.
        pull_requests (int):
    """

    gap: (
        GapType0
        | Literal["COMMENT_CAP_REACHED"]
        | Literal["CREDENTIAL_REFUSED"]
        | Literal["MERGE_PIN_MISMATCH"]
        | Literal["PROOFLINE_IDENTITY_UNAVAILABLE"]
        | Literal["PROVIDER_UNAVAILABLE"]
        | Literal["PULL_REQUEST_UNAVAILABLE"]
        | Literal["REVIEWS_TRUNCATED"]
    )
    pull_requests: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        gap: (
            Literal["COMMENT_CAP_REACHED"]
            | Literal["CREDENTIAL_REFUSED"]
            | Literal["MERGE_PIN_MISMATCH"]
            | Literal["PROOFLINE_IDENTITY_UNAVAILABLE"]
            | Literal["PROVIDER_UNAVAILABLE"]
            | Literal["PULL_REQUEST_UNAVAILABLE"]
            | Literal["REVIEWS_TRUNCATED"]
            | str
        )
        if isinstance(self.gap, GapType0):
            gap = self.gap.value
        else:
            gap = self.gap

        pull_requests = self.pull_requests

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "gap": gap,
                "pull_requests": pull_requests,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_gap(
            data: object,
        ) -> (
            GapType0
            | Literal["COMMENT_CAP_REACHED"]
            | Literal["CREDENTIAL_REFUSED"]
            | Literal["MERGE_PIN_MISMATCH"]
            | Literal["PROOFLINE_IDENTITY_UNAVAILABLE"]
            | Literal["PROVIDER_UNAVAILABLE"]
            | Literal["PULL_REQUEST_UNAVAILABLE"]
            | Literal["REVIEWS_TRUNCATED"]
        ):
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_gap_type_0 = GapType0(data)

                return componentsschemas_gap_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "PULL_REQUEST_UNAVAILABLE"):
                    raise TypeError()
                componentsschemas_gap_type_1 = cast(Literal["PULL_REQUEST_UNAVAILABLE"], data)
                if componentsschemas_gap_type_1 != "PULL_REQUEST_UNAVAILABLE":
                    raise ValueError(
                        f"/components/schemas/Gap_type_1 must match const 'PULL_REQUEST_UNAVAILABLE', got '{componentsschemas_gap_type_1}'"
                    )
                return componentsschemas_gap_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "MERGE_PIN_MISMATCH"):
                    raise TypeError()
                componentsschemas_gap_type_2 = cast(Literal["MERGE_PIN_MISMATCH"], data)
                if componentsschemas_gap_type_2 != "MERGE_PIN_MISMATCH":
                    raise ValueError(
                        f"/components/schemas/Gap_type_2 must match const 'MERGE_PIN_MISMATCH', got '{componentsschemas_gap_type_2}'"
                    )
                return componentsschemas_gap_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "CREDENTIAL_REFUSED"):
                    raise TypeError()
                componentsschemas_gap_type_3 = cast(Literal["CREDENTIAL_REFUSED"], data)
                if componentsschemas_gap_type_3 != "CREDENTIAL_REFUSED":
                    raise ValueError(
                        f"/components/schemas/Gap_type_3 must match const 'CREDENTIAL_REFUSED', got '{componentsschemas_gap_type_3}'"
                    )
                return componentsschemas_gap_type_3
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "PROVIDER_UNAVAILABLE"):
                    raise TypeError()
                componentsschemas_gap_type_4 = cast(Literal["PROVIDER_UNAVAILABLE"], data)
                if componentsschemas_gap_type_4 != "PROVIDER_UNAVAILABLE":
                    raise ValueError(
                        f"/components/schemas/Gap_type_4 must match const 'PROVIDER_UNAVAILABLE', got '{componentsschemas_gap_type_4}'"
                    )
                return componentsschemas_gap_type_4
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "REVIEWS_TRUNCATED"):
                    raise TypeError()
                componentsschemas_gap_type_5 = cast(Literal["REVIEWS_TRUNCATED"], data)
                if componentsschemas_gap_type_5 != "REVIEWS_TRUNCATED":
                    raise ValueError(
                        f"/components/schemas/Gap_type_5 must match const 'REVIEWS_TRUNCATED', got '{componentsschemas_gap_type_5}'"
                    )
                return componentsschemas_gap_type_5
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "COMMENT_CAP_REACHED"):
                    raise TypeError()
                componentsschemas_gap_type_6 = cast(Literal["COMMENT_CAP_REACHED"], data)
                if componentsschemas_gap_type_6 != "COMMENT_CAP_REACHED":
                    raise ValueError(
                        f"/components/schemas/Gap_type_6 must match const 'COMMENT_CAP_REACHED', got '{componentsschemas_gap_type_6}'"
                    )
                return componentsschemas_gap_type_6
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "PROOFLINE_IDENTITY_UNAVAILABLE"):
                raise TypeError()
            componentsschemas_gap_type_7 = cast(Literal["PROOFLINE_IDENTITY_UNAVAILABLE"], data)
            if componentsschemas_gap_type_7 != "PROOFLINE_IDENTITY_UNAVAILABLE":
                raise ValueError(
                    f"/components/schemas/Gap_type_7 must match const 'PROOFLINE_IDENTITY_UNAVAILABLE', got '{componentsschemas_gap_type_7}'"
                )
            return componentsschemas_gap_type_7

        gap = _parse_gap(d.pop("gap"))

        pull_requests = d.pop("pull_requests")

        gap_count = cls(
            gap=gap,
            pull_requests=pull_requests,
        )

        gap_count.additional_properties = d
        return gap_count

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
