from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="CapabilityReport")


@_attrs_define
class CapabilityReport:
    """One credited capability and how the probe found it, for the operator.

    Attributes:
        outcome (Literal['DENIED'] | Literal['GRANTED'] | Literal['INCONCLUSIVE']): One credited capability's probe
            result.

             The three-way shape of AWS's `RdsInstancesCapability`, and
             for the same reason: a permission proven held, a permission the project
             reports it does not hold, and a probe that never reached a settled answer.
             Only an explicit `Denied` blocks a connection; an `Inconclusive` proves
             nothing and never downgrades one.
        permission (str): The IAM permission, e.g. `run.services.get`.
        purpose (str): What reading it lets the connector observe.
    """

    outcome: Literal["DENIED"] | Literal["GRANTED"] | Literal["INCONCLUSIVE"]
    permission: str
    purpose: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        outcome: Literal["DENIED"] | Literal["GRANTED"] | Literal["INCONCLUSIVE"]
        outcome = self.outcome

        permission = self.permission

        purpose = self.purpose

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "outcome": outcome,
                "permission": permission,
                "purpose": purpose,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_outcome(
            data: object,
        ) -> Literal["DENIED"] | Literal["GRANTED"] | Literal["INCONCLUSIVE"]:
            try:
                if not (type(data) is str and data == "GRANTED"):
                    raise TypeError()
                componentsschemas_capability_type_0 = cast(Literal["GRANTED"], data)
                if componentsschemas_capability_type_0 != "GRANTED":
                    raise ValueError(
                        f"/components/schemas/Capability_type_0 must match const 'GRANTED', got '{componentsschemas_capability_type_0}'"
                    )
                return componentsschemas_capability_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "DENIED"):
                    raise TypeError()
                componentsschemas_capability_type_1 = cast(Literal["DENIED"], data)
                if componentsschemas_capability_type_1 != "DENIED":
                    raise ValueError(
                        f"/components/schemas/Capability_type_1 must match const 'DENIED', got '{componentsschemas_capability_type_1}'"
                    )
                return componentsschemas_capability_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "INCONCLUSIVE"):
                raise TypeError()
            componentsschemas_capability_type_2 = cast(Literal["INCONCLUSIVE"], data)
            if componentsschemas_capability_type_2 != "INCONCLUSIVE":
                raise ValueError(
                    f"/components/schemas/Capability_type_2 must match const 'INCONCLUSIVE', got '{componentsschemas_capability_type_2}'"
                )
            return componentsschemas_capability_type_2

        outcome = _parse_outcome(d.pop("outcome"))

        permission = d.pop("permission")

        purpose = d.pop("purpose")

        capability_report = cls(
            outcome=outcome,
            permission=permission,
            purpose=purpose,
        )

        capability_report.additional_properties = d
        return capability_report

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
