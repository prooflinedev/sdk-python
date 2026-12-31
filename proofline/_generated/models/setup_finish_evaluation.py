from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.setup_cloud_state import SetupCloudState
from ..models.setup_customer_kind import SetupCustomerKind
from ..models.setup_finish_state import SetupFinishState
from ..types import UNSET, Unset

T = TypeVar("T", bound="SetupFinishEvaluation")


@_attrs_define
class SetupFinishEvaluation:
    """Authoritative server-side setup completion verdict.

    Attributes:
        cloud_plan_in_progress (bool): True when an agreed cloud plan is still running or incomplete after
             setup finished on the base.
        cloud_state (SetupCloudState): How the cloud portion of setup reads to the person and agent.
        customer_kind (SetupCustomerKind): Customer hosting and review classification for setup completion, including
             `UnsupportedSourceHost`, which never finishes setup.
        environments_unchecked (bool): True when environments must still be reported as "not checked" (never
             implies checked when false; review gates check evidence independently).
        finished (bool): True once setup counts as finished. Never true for an unsupported source host.
        state (SetupFinishState): Closed high-level setup completion state.
        finished_as (Literal['aws_inventory_declined'] | Literal['cloud_later'] | Literal['deployments_only'] |
            Literal['mixed_hosting'] | Literal['supported_cloud'] | Literal['unsupported_host_or_none'] | None | Unset): How
            setup finished, or null while unfinished or unsupported.
        unsupported_hosts (list[str] | Unset): Distinct customer-supplied unsupported host names recorded on chosen
             repositories (for example, `["Vercel"]`). Untrusted display text.
    """

    cloud_plan_in_progress: bool
    cloud_state: SetupCloudState
    customer_kind: SetupCustomerKind
    environments_unchecked: bool
    finished: bool
    state: SetupFinishState
    finished_as: (
        Literal["aws_inventory_declined"]
        | Literal["cloud_later"]
        | Literal["deployments_only"]
        | Literal["mixed_hosting"]
        | Literal["supported_cloud"]
        | Literal["unsupported_host_or_none"]
        | None
        | Unset
    ) = UNSET
    unsupported_hosts: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cloud_plan_in_progress = self.cloud_plan_in_progress

        cloud_state = self.cloud_state.value

        customer_kind = self.customer_kind.value

        environments_unchecked = self.environments_unchecked

        finished = self.finished

        state = self.state.value

        finished_as: (
            Literal["aws_inventory_declined"]
            | Literal["cloud_later"]
            | Literal["deployments_only"]
            | Literal["mixed_hosting"]
            | Literal["supported_cloud"]
            | Literal["unsupported_host_or_none"]
            | None
            | Unset
        )
        if isinstance(self.finished_as, Unset):
            finished_as = UNSET
        else:
            finished_as = self.finished_as

        unsupported_hosts: list[str] | Unset = UNSET
        if not isinstance(self.unsupported_hosts, Unset):
            unsupported_hosts = self.unsupported_hosts

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "cloud_plan_in_progress": cloud_plan_in_progress,
                "cloud_state": cloud_state,
                "customer_kind": customer_kind,
                "environments_unchecked": environments_unchecked,
                "finished": finished,
                "state": state,
            }
        )
        if finished_as is not UNSET:
            field_dict["finished_as"] = finished_as
        if unsupported_hosts is not UNSET:
            field_dict["unsupported_hosts"] = unsupported_hosts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        cloud_plan_in_progress = d.pop("cloud_plan_in_progress")

        cloud_state = SetupCloudState(d.pop("cloud_state"))

        customer_kind = SetupCustomerKind(d.pop("customer_kind"))

        environments_unchecked = d.pop("environments_unchecked")

        finished = d.pop("finished")

        state = SetupFinishState(d.pop("state"))

        def _parse_finished_as(
            data: object,
        ) -> (
            Literal["aws_inventory_declined"]
            | Literal["cloud_later"]
            | Literal["deployments_only"]
            | Literal["mixed_hosting"]
            | Literal["supported_cloud"]
            | Literal["unsupported_host_or_none"]
            | None
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not (type(data) is str and data == "supported_cloud"):
                    raise TypeError()
                componentsschemas_setup_finished_as_type_0 = cast(Literal["supported_cloud"], data)
                if componentsschemas_setup_finished_as_type_0 != "supported_cloud":
                    raise ValueError(
                        f"/components/schemas/SetupFinishedAs_type_0 must match const 'supported_cloud', got '{componentsschemas_setup_finished_as_type_0}'"
                    )
                return componentsschemas_setup_finished_as_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "aws_inventory_declined"):
                    raise TypeError()
                componentsschemas_setup_finished_as_type_1 = cast(
                    Literal["aws_inventory_declined"], data
                )
                if componentsschemas_setup_finished_as_type_1 != "aws_inventory_declined":
                    raise ValueError(
                        f"/components/schemas/SetupFinishedAs_type_1 must match const 'aws_inventory_declined', got '{componentsschemas_setup_finished_as_type_1}'"
                    )
                return componentsschemas_setup_finished_as_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "mixed_hosting"):
                    raise TypeError()
                componentsschemas_setup_finished_as_type_2 = cast(Literal["mixed_hosting"], data)
                if componentsschemas_setup_finished_as_type_2 != "mixed_hosting":
                    raise ValueError(
                        f"/components/schemas/SetupFinishedAs_type_2 must match const 'mixed_hosting', got '{componentsschemas_setup_finished_as_type_2}'"
                    )
                return componentsschemas_setup_finished_as_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "unsupported_host_or_none"):
                    raise TypeError()
                componentsschemas_setup_finished_as_type_3 = cast(
                    Literal["unsupported_host_or_none"], data
                )
                if componentsschemas_setup_finished_as_type_3 != "unsupported_host_or_none":
                    raise ValueError(
                        f"/components/schemas/SetupFinishedAs_type_3 must match const 'unsupported_host_or_none', got '{componentsschemas_setup_finished_as_type_3}'"
                    )
                return componentsschemas_setup_finished_as_type_3
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "cloud_later"):
                    raise TypeError()
                componentsschemas_setup_finished_as_type_4 = cast(Literal["cloud_later"], data)
                if componentsschemas_setup_finished_as_type_4 != "cloud_later":
                    raise ValueError(
                        f"/components/schemas/SetupFinishedAs_type_4 must match const 'cloud_later', got '{componentsschemas_setup_finished_as_type_4}'"
                    )
                return componentsschemas_setup_finished_as_type_4
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "deployments_only"):
                    raise TypeError()
                componentsschemas_setup_finished_as_type_5 = cast(Literal["deployments_only"], data)
                if componentsschemas_setup_finished_as_type_5 != "deployments_only":
                    raise ValueError(
                        f"/components/schemas/SetupFinishedAs_type_5 must match const 'deployments_only', got '{componentsschemas_setup_finished_as_type_5}'"
                    )
                return componentsschemas_setup_finished_as_type_5
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                Literal["aws_inventory_declined"]
                | Literal["cloud_later"]
                | Literal["deployments_only"]
                | Literal["mixed_hosting"]
                | Literal["supported_cloud"]
                | Literal["unsupported_host_or_none"]
                | None
                | Unset,
                data,
            )

        finished_as = _parse_finished_as(d.pop("finished_as", UNSET))

        unsupported_hosts = cast(list[str], d.pop("unsupported_hosts", UNSET))

        setup_finish_evaluation = cls(
            cloud_plan_in_progress=cloud_plan_in_progress,
            cloud_state=cloud_state,
            customer_kind=customer_kind,
            environments_unchecked=environments_unchecked,
            finished=finished,
            state=state,
            finished_as=finished_as,
            unsupported_hosts=unsupported_hosts,
        )

        setup_finish_evaluation.additional_properties = d
        return setup_finish_evaluation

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
