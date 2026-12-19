from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.gate_requirement_type_0 import GateRequirementType0
    from ..models.gate_requirement_type_1 import GateRequirementType1
    from ..models.gate_requirement_type_2 import GateRequirementType2
    from ..models.gate_requirement_type_3 import GateRequirementType3
    from ..models.gate_requirement_type_4 import GateRequirementType4
    from ..models.gate_requirement_type_5 import GateRequirementType5
    from ..models.gate_requirement_type_6 import GateRequirementType6
    from ..models.gate_requirement_type_7 import GateRequirementType7
    from ..models.gate_requirement_type_8 import GateRequirementType8
    from ..models.gate_requirement_type_9 import GateRequirementType9
    from ..models.gate_requirement_type_10 import GateRequirementType10


T = TypeVar("T", bound="AddGateRequirement")


@_attrs_define
class AddGateRequirement:
    """A requirement in a family's typed form, to add or to preview, and the
    one service it applies to.

       Attributes:
           requirement (GateRequirementType0 | GateRequirementType1 | GateRequirementType10 | GateRequirementType2 |
               GateRequirementType3 | GateRequirementType4 | GateRequirementType5 | GateRequirementType6 | GateRequirementType7
               | GateRequirementType8 | GateRequirementType9): One requirement in a change-check family's input form.
           service (None | str | Unset): The one service the target's gate binds that a gate asks the
                requirement of, by its ECS or Cloud Run service name. Absent or null
                asks it of every service the target binds.
    """

    requirement: (
        GateRequirementType0
        | GateRequirementType1
        | GateRequirementType10
        | GateRequirementType2
        | GateRequirementType3
        | GateRequirementType4
        | GateRequirementType5
        | GateRequirementType6
        | GateRequirementType7
        | GateRequirementType8
        | GateRequirementType9
    )
    service: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.gate_requirement_type_0 import GateRequirementType0  # noqa: PLC0415
        from ..models.gate_requirement_type_1 import GateRequirementType1  # noqa: PLC0415
        from ..models.gate_requirement_type_2 import GateRequirementType2  # noqa: PLC0415
        from ..models.gate_requirement_type_3 import GateRequirementType3  # noqa: PLC0415
        from ..models.gate_requirement_type_4 import GateRequirementType4  # noqa: PLC0415
        from ..models.gate_requirement_type_5 import GateRequirementType5  # noqa: PLC0415
        from ..models.gate_requirement_type_6 import GateRequirementType6  # noqa: PLC0415
        from ..models.gate_requirement_type_7 import GateRequirementType7  # noqa: PLC0415
        from ..models.gate_requirement_type_8 import GateRequirementType8  # noqa: PLC0415
        from ..models.gate_requirement_type_9 import GateRequirementType9  # noqa: PLC0415

        requirement: dict[str, Any]
        if isinstance(self.requirement, GateRequirementType0):
            requirement = self.requirement.to_dict()
        elif isinstance(self.requirement, GateRequirementType1):
            requirement = self.requirement.to_dict()
        elif isinstance(self.requirement, GateRequirementType2):
            requirement = self.requirement.to_dict()
        elif isinstance(self.requirement, GateRequirementType3):
            requirement = self.requirement.to_dict()
        elif isinstance(self.requirement, GateRequirementType4):
            requirement = self.requirement.to_dict()
        elif isinstance(self.requirement, GateRequirementType5):
            requirement = self.requirement.to_dict()
        elif isinstance(self.requirement, GateRequirementType6):
            requirement = self.requirement.to_dict()
        elif isinstance(self.requirement, GateRequirementType7):
            requirement = self.requirement.to_dict()
        elif isinstance(self.requirement, GateRequirementType8):
            requirement = self.requirement.to_dict()
        elif isinstance(self.requirement, GateRequirementType9):
            requirement = self.requirement.to_dict()
        else:
            requirement = self.requirement.to_dict()

        service: None | str | Unset
        if isinstance(self.service, Unset):
            service = UNSET
        else:
            service = self.service

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "requirement": requirement,
            }
        )
        if service is not UNSET:
            field_dict["service"] = service

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.gate_requirement_type_0 import GateRequirementType0  # noqa: PLC0415
        from ..models.gate_requirement_type_1 import GateRequirementType1  # noqa: PLC0415
        from ..models.gate_requirement_type_2 import GateRequirementType2  # noqa: PLC0415
        from ..models.gate_requirement_type_3 import GateRequirementType3  # noqa: PLC0415
        from ..models.gate_requirement_type_4 import GateRequirementType4  # noqa: PLC0415
        from ..models.gate_requirement_type_5 import GateRequirementType5  # noqa: PLC0415
        from ..models.gate_requirement_type_6 import GateRequirementType6  # noqa: PLC0415
        from ..models.gate_requirement_type_7 import GateRequirementType7  # noqa: PLC0415
        from ..models.gate_requirement_type_8 import GateRequirementType8  # noqa: PLC0415
        from ..models.gate_requirement_type_9 import GateRequirementType9  # noqa: PLC0415
        from ..models.gate_requirement_type_10 import GateRequirementType10  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_requirement(
            data: object,
        ) -> (
            GateRequirementType0
            | GateRequirementType1
            | GateRequirementType10
            | GateRequirementType2
            | GateRequirementType3
            | GateRequirementType4
            | GateRequirementType5
            | GateRequirementType6
            | GateRequirementType7
            | GateRequirementType8
            | GateRequirementType9
        ):
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_gate_requirement_type_0 = GateRequirementType0.from_dict(data)

                return componentsschemas_gate_requirement_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_gate_requirement_type_1 = GateRequirementType1.from_dict(data)

                return componentsschemas_gate_requirement_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_gate_requirement_type_2 = GateRequirementType2.from_dict(data)

                return componentsschemas_gate_requirement_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_gate_requirement_type_3 = GateRequirementType3.from_dict(data)

                return componentsschemas_gate_requirement_type_3
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_gate_requirement_type_4 = GateRequirementType4.from_dict(data)

                return componentsschemas_gate_requirement_type_4
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_gate_requirement_type_5 = GateRequirementType5.from_dict(data)

                return componentsschemas_gate_requirement_type_5
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_gate_requirement_type_6 = GateRequirementType6.from_dict(data)

                return componentsschemas_gate_requirement_type_6
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_gate_requirement_type_7 = GateRequirementType7.from_dict(data)

                return componentsschemas_gate_requirement_type_7
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_gate_requirement_type_8 = GateRequirementType8.from_dict(data)

                return componentsschemas_gate_requirement_type_8
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_gate_requirement_type_9 = GateRequirementType9.from_dict(data)

                return componentsschemas_gate_requirement_type_9
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            componentsschemas_gate_requirement_type_10 = GateRequirementType10.from_dict(data)

            return componentsschemas_gate_requirement_type_10

        requirement = _parse_requirement(d.pop("requirement"))

        def _parse_service(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        service = _parse_service(d.pop("service", UNSET))

        add_gate_requirement = cls(
            requirement=requirement,
            service=service,
        )

        return add_gate_requirement
