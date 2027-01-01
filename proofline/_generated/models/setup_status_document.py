from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.setup_step_state import SetupStepState
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.setup_environment import SetupEnvironment
    from ..models.setup_next import SetupNext
    from ..models.setup_status_agent import SetupStatusAgent
    from ..models.setup_status_plan import SetupStatusPlan


T = TypeVar("T", bound="SetupStatusDocument")


@_attrs_define
class SetupStatusDocument:
    """The versioned setup status. Within version 1, fields are only added.

    Attributes:
        agents (list[SetupStatusAgent]):
        change_check_enabled (bool): Reviews may rely on the environments only when this is true.
        environments (list[SetupEnvironment]):
        min_cli (str): The oldest CLI that understands this document.
        read_at (datetime.datetime):
        state (SetupStepState):
        version (int):
        environments_omitted (int | Unset): Environments beyond the ones listed.
        finished_as (Literal['aws_inventory_declined'] | Literal['cloud_later'] | Literal['deployments_only'] |
            Literal['mixed_hosting'] | Literal['supported_cloud'] | Literal['unsupported_host_or_none'] | None | Unset):
        next_ (None | SetupNext | Unset):
        plan (None | SetupStatusPlan | Unset):
    """

    agents: list[SetupStatusAgent]
    change_check_enabled: bool
    environments: list[SetupEnvironment]
    min_cli: str
    read_at: datetime.datetime
    state: SetupStepState
    version: int
    environments_omitted: int | Unset = UNSET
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
    next_: None | SetupNext | Unset = UNSET
    plan: None | SetupStatusPlan | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.setup_next import SetupNext  # noqa: PLC0415
        from ..models.setup_status_plan import SetupStatusPlan  # noqa: PLC0415

        agents = []
        for agents_item_data in self.agents:
            agents_item = agents_item_data.to_dict()
            agents.append(agents_item)

        change_check_enabled = self.change_check_enabled

        environments = []
        for environments_item_data in self.environments:
            environments_item = environments_item_data.to_dict()
            environments.append(environments_item)

        min_cli = self.min_cli

        read_at = self.read_at.isoformat()

        state = self.state.value

        version = self.version

        environments_omitted = self.environments_omitted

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

        next_: dict[str, Any] | None | Unset
        if isinstance(self.next_, Unset):
            next_ = UNSET
        elif isinstance(self.next_, SetupNext):
            next_ = self.next_.to_dict()
        else:
            next_ = self.next_

        plan: dict[str, Any] | None | Unset
        if isinstance(self.plan, Unset):
            plan = UNSET
        elif isinstance(self.plan, SetupStatusPlan):
            plan = self.plan.to_dict()
        else:
            plan = self.plan

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "agents": agents,
                "change_check_enabled": change_check_enabled,
                "environments": environments,
                "min_cli": min_cli,
                "read_at": read_at,
                "state": state,
                "version": version,
            }
        )
        if environments_omitted is not UNSET:
            field_dict["environments_omitted"] = environments_omitted
        if finished_as is not UNSET:
            field_dict["finished_as"] = finished_as
        if next_ is not UNSET:
            field_dict["next"] = next_
        if plan is not UNSET:
            field_dict["plan"] = plan

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.setup_environment import SetupEnvironment  # noqa: PLC0415
        from ..models.setup_next import SetupNext  # noqa: PLC0415
        from ..models.setup_status_agent import SetupStatusAgent  # noqa: PLC0415
        from ..models.setup_status_plan import SetupStatusPlan  # noqa: PLC0415

        d = dict(src_dict)
        agents = []
        _agents = d.pop("agents")
        for agents_item_data in _agents:
            agents_item = SetupStatusAgent.from_dict(agents_item_data)

            agents.append(agents_item)

        change_check_enabled = d.pop("change_check_enabled")

        environments = []
        _environments = d.pop("environments")
        for environments_item_data in _environments:
            environments_item = SetupEnvironment.from_dict(environments_item_data)

            environments.append(environments_item)

        min_cli = d.pop("min_cli")

        read_at = datetime.datetime.fromisoformat(d.pop("read_at"))

        state = SetupStepState(d.pop("state"))

        version = d.pop("version")

        environments_omitted = d.pop("environments_omitted", UNSET)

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

        def _parse_next_(data: object) -> None | SetupNext | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                next_type_0 = SetupNext.from_dict(data)

                return next_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SetupNext | Unset, data)

        next_ = _parse_next_(d.pop("next", UNSET))

        def _parse_plan(data: object) -> None | SetupStatusPlan | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                plan_type_0 = SetupStatusPlan.from_dict(data)

                return plan_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SetupStatusPlan | Unset, data)

        plan = _parse_plan(d.pop("plan", UNSET))

        setup_status_document = cls(
            agents=agents,
            change_check_enabled=change_check_enabled,
            environments=environments,
            min_cli=min_cli,
            read_at=read_at,
            state=state,
            version=version,
            environments_omitted=environments_omitted,
            finished_as=finished_as,
            next_=next_,
            plan=plan,
        )

        setup_status_document.additional_properties = d
        return setup_status_document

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
