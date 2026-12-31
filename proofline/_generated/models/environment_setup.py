from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.inventory_access_need import InventoryAccessNeed
    from ..models.setup_diagnosis import SetupDiagnosis
    from ..models.setup_wait import SetupWait


T = TypeVar("T", bound="EnvironmentSetup")


@_attrs_define
class EnvironmentSetup:
    """One environment's setup, as every page shows it.

    The environment list, the environment's Setup page, Installation and a
    repository's readiness all show this value, so they cannot disagree about
    one environment. `READY` alone is not the answer: setup makes
    an environment `READY` before the cloud it declares is connected.

       Attributes:
           reasons (list[str]): What keeps setup from complete, one server-authored sentence each, in
                lane order. Empty when setup is complete.
           state (Literal['COMPLETE'] | Literal['NEEDS_REPAIR'] | Literal['WAITING']): Where one environment's setup
               stands.
           inventory_access (list[InventoryAccessNeed] | Unset): Each cloud connection whose newest inventory collection
               was refused
                reads that the environment uses, with the types it uses. A refused
                read of a connection not listed here needs no repair: the environment's
                inventory shows it as not granted and asks nothing.
                Absent when there is none.
           inventory_access_reason (None | str | Unset): The reason of `reasons` that names refused inventory reads no
               blocker
                carries. The Inbox states each connection's refusal once, with its
                repair, so it does not repeat this reason under every environment
                that reads the connection. Absent when `reasons` holds none.
           wait (None | SetupWait | Unset): How long a `WAITING` setup has waited and how long Proofline expects
                it to take, from the one blocker it waits on, such as the first
                cloud inventory collection. Absent in any other state, when several
                blockers wait, and when that blocker carries no estimate or has
                overrun it, so a page never shows a duration the server did not
                measure.
           diagnoses (list[SetupDiagnosis] | Unset): Structured reason, fix, actor and retry timing for every open blocker
                and cloud/inventory gap on this environment.
    """

    reasons: list[str]
    state: Literal["COMPLETE"] | Literal["NEEDS_REPAIR"] | Literal["WAITING"]
    inventory_access: list[InventoryAccessNeed] | Unset = UNSET
    inventory_access_reason: None | str | Unset = UNSET
    wait: None | SetupWait | Unset = UNSET
    diagnoses: list[SetupDiagnosis] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.setup_wait import SetupWait  # noqa: PLC0415

        reasons = self.reasons

        state: Literal["COMPLETE"] | Literal["NEEDS_REPAIR"] | Literal["WAITING"]
        state = self.state

        inventory_access: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.inventory_access, Unset):
            inventory_access = []
            for inventory_access_item_data in self.inventory_access:
                inventory_access_item = inventory_access_item_data.to_dict()
                inventory_access.append(inventory_access_item)

        inventory_access_reason: None | str | Unset
        if isinstance(self.inventory_access_reason, Unset):
            inventory_access_reason = UNSET
        else:
            inventory_access_reason = self.inventory_access_reason

        wait: dict[str, Any] | None | Unset
        if isinstance(self.wait, Unset):
            wait = UNSET
        elif isinstance(self.wait, SetupWait):
            wait = self.wait.to_dict()
        else:
            wait = self.wait

        diagnoses: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.diagnoses, Unset):
            diagnoses = []
            for diagnoses_item_data in self.diagnoses:
                diagnoses_item = diagnoses_item_data.to_dict()
                diagnoses.append(diagnoses_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "reasons": reasons,
                "state": state,
            }
        )
        if inventory_access is not UNSET:
            field_dict["inventory_access"] = inventory_access
        if inventory_access_reason is not UNSET:
            field_dict["inventory_access_reason"] = inventory_access_reason
        if wait is not UNSET:
            field_dict["wait"] = wait
        if diagnoses is not UNSET:
            field_dict["diagnoses"] = diagnoses

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.inventory_access_need import InventoryAccessNeed  # noqa: PLC0415
        from ..models.setup_diagnosis import SetupDiagnosis  # noqa: PLC0415
        from ..models.setup_wait import SetupWait  # noqa: PLC0415

        d = dict(src_dict)
        reasons = cast(list[str], d.pop("reasons"))

        def _parse_state(
            data: object,
        ) -> Literal["COMPLETE"] | Literal["NEEDS_REPAIR"] | Literal["WAITING"]:
            try:
                if not (type(data) is str and data == "COMPLETE"):
                    raise TypeError()
                componentsschemas_environment_setup_state_type_0 = cast(Literal["COMPLETE"], data)
                if componentsschemas_environment_setup_state_type_0 != "COMPLETE":
                    raise ValueError(
                        f"/components/schemas/EnvironmentSetupState_type_0 must match const 'COMPLETE', got '{componentsschemas_environment_setup_state_type_0}'"
                    )
                return componentsschemas_environment_setup_state_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "WAITING"):
                    raise TypeError()
                componentsschemas_environment_setup_state_type_1 = cast(Literal["WAITING"], data)
                if componentsschemas_environment_setup_state_type_1 != "WAITING":
                    raise ValueError(
                        f"/components/schemas/EnvironmentSetupState_type_1 must match const 'WAITING', got '{componentsschemas_environment_setup_state_type_1}'"
                    )
                return componentsschemas_environment_setup_state_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "NEEDS_REPAIR"):
                raise TypeError()
            componentsschemas_environment_setup_state_type_2 = cast(Literal["NEEDS_REPAIR"], data)
            if componentsschemas_environment_setup_state_type_2 != "NEEDS_REPAIR":
                raise ValueError(
                    f"/components/schemas/EnvironmentSetupState_type_2 must match const 'NEEDS_REPAIR', got '{componentsschemas_environment_setup_state_type_2}'"
                )
            return componentsschemas_environment_setup_state_type_2

        state = _parse_state(d.pop("state"))

        _inventory_access = d.pop("inventory_access", UNSET)
        inventory_access: list[InventoryAccessNeed] | Unset = UNSET
        if _inventory_access is not UNSET:
            inventory_access = []
            for inventory_access_item_data in _inventory_access:
                inventory_access_item = InventoryAccessNeed.from_dict(inventory_access_item_data)

                inventory_access.append(inventory_access_item)

        def _parse_inventory_access_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        inventory_access_reason = _parse_inventory_access_reason(
            d.pop("inventory_access_reason", UNSET)
        )

        def _parse_wait(data: object) -> None | SetupWait | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                wait_type_0 = SetupWait.from_dict(data)

                return wait_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SetupWait | Unset, data)

        wait = _parse_wait(d.pop("wait", UNSET))

        _diagnoses = d.pop("diagnoses", UNSET)
        diagnoses: list[SetupDiagnosis] | Unset = UNSET
        if _diagnoses is not UNSET:
            diagnoses = []
            for diagnoses_item_data in _diagnoses:
                diagnoses_item = SetupDiagnosis.from_dict(diagnoses_item_data)

                diagnoses.append(diagnoses_item)

        environment_setup = cls(
            reasons=reasons,
            state=state,
            inventory_access=inventory_access,
            inventory_access_reason=inventory_access_reason,
            wait=wait,
            diagnoses=diagnoses,
        )

        environment_setup.additional_properties = d
        return environment_setup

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
