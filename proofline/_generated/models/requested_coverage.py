from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.requested_coverage_state import RequestedCoverageState

T = TypeVar("T", bound="RequestedCoverage")


@_attrs_define
class RequestedCoverage:
    """
    Attributes:
        delivery (Literal['AWS_AMPLIFY'] | Literal['AWS_CODEDEPLOY'] | Literal['AWS_CODEPIPELINE'] |
            Literal['CLOUD_BUILD'] | Literal['CLOUDFLARE'] | Literal['GITHUB_ACTIONS'] | Literal['UNREAD'] |
            Literal['VERCEL']): The delivery mechanism an environment declares.
        draft_id (UUID):
        state (RequestedCoverageState):
    """

    delivery: (
        Literal["AWS_AMPLIFY"]
        | Literal["AWS_CODEDEPLOY"]
        | Literal["AWS_CODEPIPELINE"]
        | Literal["CLOUD_BUILD"]
        | Literal["CLOUDFLARE"]
        | Literal["GITHUB_ACTIONS"]
        | Literal["UNREAD"]
        | Literal["VERCEL"]
    )
    draft_id: UUID
    state: RequestedCoverageState
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        delivery: (
            Literal["AWS_AMPLIFY"]
            | Literal["AWS_CODEDEPLOY"]
            | Literal["AWS_CODEPIPELINE"]
            | Literal["CLOUD_BUILD"]
            | Literal["CLOUDFLARE"]
            | Literal["GITHUB_ACTIONS"]
            | Literal["UNREAD"]
            | Literal["VERCEL"]
        )
        delivery = self.delivery

        draft_id = str(self.draft_id)

        state = self.state.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "delivery": delivery,
                "draft_id": draft_id,
                "state": state,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_delivery(
            data: object,
        ) -> (
            Literal["AWS_AMPLIFY"]
            | Literal["AWS_CODEDEPLOY"]
            | Literal["AWS_CODEPIPELINE"]
            | Literal["CLOUD_BUILD"]
            | Literal["CLOUDFLARE"]
            | Literal["GITHUB_ACTIONS"]
            | Literal["UNREAD"]
            | Literal["VERCEL"]
        ):
            try:
                if not (type(data) is str and data == "GITHUB_ACTIONS"):
                    raise TypeError()
                componentsschemas_delivery_mechanism_type_0 = cast(Literal["GITHUB_ACTIONS"], data)
                if componentsschemas_delivery_mechanism_type_0 != "GITHUB_ACTIONS":
                    raise ValueError(
                        f"/components/schemas/DeliveryMechanism_type_0 must match const 'GITHUB_ACTIONS', got '{componentsschemas_delivery_mechanism_type_0}'"
                    )
                return componentsschemas_delivery_mechanism_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "CLOUD_BUILD"):
                    raise TypeError()
                componentsschemas_delivery_mechanism_type_1 = cast(Literal["CLOUD_BUILD"], data)
                if componentsschemas_delivery_mechanism_type_1 != "CLOUD_BUILD":
                    raise ValueError(
                        f"/components/schemas/DeliveryMechanism_type_1 must match const 'CLOUD_BUILD', got '{componentsschemas_delivery_mechanism_type_1}'"
                    )
                return componentsschemas_delivery_mechanism_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "AWS_CODEPIPELINE"):
                    raise TypeError()
                componentsschemas_delivery_mechanism_type_2 = cast(
                    Literal["AWS_CODEPIPELINE"], data
                )
                if componentsschemas_delivery_mechanism_type_2 != "AWS_CODEPIPELINE":
                    raise ValueError(
                        f"/components/schemas/DeliveryMechanism_type_2 must match const 'AWS_CODEPIPELINE', got '{componentsschemas_delivery_mechanism_type_2}'"
                    )
                return componentsschemas_delivery_mechanism_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "AWS_CODEDEPLOY"):
                    raise TypeError()
                componentsschemas_delivery_mechanism_type_3 = cast(Literal["AWS_CODEDEPLOY"], data)
                if componentsschemas_delivery_mechanism_type_3 != "AWS_CODEDEPLOY":
                    raise ValueError(
                        f"/components/schemas/DeliveryMechanism_type_3 must match const 'AWS_CODEDEPLOY', got '{componentsschemas_delivery_mechanism_type_3}'"
                    )
                return componentsschemas_delivery_mechanism_type_3
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "AWS_AMPLIFY"):
                    raise TypeError()
                componentsschemas_delivery_mechanism_type_4 = cast(Literal["AWS_AMPLIFY"], data)
                if componentsschemas_delivery_mechanism_type_4 != "AWS_AMPLIFY":
                    raise ValueError(
                        f"/components/schemas/DeliveryMechanism_type_4 must match const 'AWS_AMPLIFY', got '{componentsschemas_delivery_mechanism_type_4}'"
                    )
                return componentsschemas_delivery_mechanism_type_4
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "VERCEL"):
                    raise TypeError()
                componentsschemas_delivery_mechanism_type_5 = cast(Literal["VERCEL"], data)
                if componentsschemas_delivery_mechanism_type_5 != "VERCEL":
                    raise ValueError(
                        f"/components/schemas/DeliveryMechanism_type_5 must match const 'VERCEL', got '{componentsschemas_delivery_mechanism_type_5}'"
                    )
                return componentsschemas_delivery_mechanism_type_5
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "CLOUDFLARE"):
                    raise TypeError()
                componentsschemas_delivery_mechanism_type_6 = cast(Literal["CLOUDFLARE"], data)
                if componentsschemas_delivery_mechanism_type_6 != "CLOUDFLARE":
                    raise ValueError(
                        f"/components/schemas/DeliveryMechanism_type_6 must match const 'CLOUDFLARE', got '{componentsschemas_delivery_mechanism_type_6}'"
                    )
                return componentsschemas_delivery_mechanism_type_6
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "UNREAD"):
                raise TypeError()
            componentsschemas_delivery_mechanism_type_7 = cast(Literal["UNREAD"], data)
            if componentsschemas_delivery_mechanism_type_7 != "UNREAD":
                raise ValueError(
                    f"/components/schemas/DeliveryMechanism_type_7 must match const 'UNREAD', got '{componentsschemas_delivery_mechanism_type_7}'"
                )
            return componentsschemas_delivery_mechanism_type_7

        delivery = _parse_delivery(d.pop("delivery"))

        draft_id = UUID(d.pop("draft_id"))

        state = RequestedCoverageState(d.pop("state"))

        requested_coverage = cls(
            delivery=delivery,
            draft_id=draft_id,
            state=state,
        )

        requested_coverage.additional_properties = d
        return requested_coverage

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
