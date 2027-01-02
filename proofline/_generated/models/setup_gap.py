from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.setup_gap_code import SetupGapCode
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.setup_diagnosis import SetupDiagnosis
    from ..models.setup_gap_scope_type_0 import SetupGapScopeType0
    from ..models.setup_gap_scope_type_1 import SetupGapScopeType1


T = TypeVar("T", bound="SetupGap")


@_attrs_define
class SetupGap:
    """One missing condition and the command that closes it.

    Attributes:
        code (SetupGapCode): Every condition a setup gap can name.
        command (str):
        scope (SetupGapScopeType0 | SetupGapScopeType1): What a gap affects.
        sentence (str):
        diagnosis (None | SetupDiagnosis | Unset): Structured reason, sentence, fix, actor and retry timing shared by
             setup statuses, sync statuses, API errors and MCP errors.
    """

    code: SetupGapCode
    command: str
    scope: SetupGapScopeType0 | SetupGapScopeType1
    sentence: str
    diagnosis: None | SetupDiagnosis | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.setup_diagnosis import SetupDiagnosis  # noqa: PLC0415
        from ..models.setup_gap_scope_type_0 import SetupGapScopeType0  # noqa: PLC0415

        code = self.code.value

        command = self.command

        scope: dict[str, Any]
        if isinstance(self.scope, SetupGapScopeType0):
            scope = self.scope.to_dict()
        else:
            scope = self.scope.to_dict()

        sentence = self.sentence

        diagnosis: dict[str, Any] | None | Unset
        if isinstance(self.diagnosis, Unset):
            diagnosis = UNSET
        elif isinstance(self.diagnosis, SetupDiagnosis):
            diagnosis = self.diagnosis.to_dict()
        else:
            diagnosis = self.diagnosis

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "code": code,
                "command": command,
                "scope": scope,
                "sentence": sentence,
            }
        )
        if diagnosis is not UNSET:
            field_dict["diagnosis"] = diagnosis

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.setup_diagnosis import SetupDiagnosis  # noqa: PLC0415
        from ..models.setup_gap_scope_type_0 import SetupGapScopeType0  # noqa: PLC0415
        from ..models.setup_gap_scope_type_1 import SetupGapScopeType1  # noqa: PLC0415

        d = dict(src_dict)
        code = SetupGapCode(d.pop("code"))

        command = d.pop("command")

        def _parse_scope(data: object) -> SetupGapScopeType0 | SetupGapScopeType1:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_setup_gap_scope_type_0 = SetupGapScopeType0.from_dict(data)

                return componentsschemas_setup_gap_scope_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            componentsschemas_setup_gap_scope_type_1 = SetupGapScopeType1.from_dict(data)

            return componentsschemas_setup_gap_scope_type_1

        scope = _parse_scope(d.pop("scope"))

        sentence = d.pop("sentence")

        def _parse_diagnosis(data: object) -> None | SetupDiagnosis | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                diagnosis_type_0 = SetupDiagnosis.from_dict(data)

                return diagnosis_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SetupDiagnosis | Unset, data)

        diagnosis = _parse_diagnosis(d.pop("diagnosis", UNSET))

        setup_gap = cls(
            code=code,
            command=command,
            scope=scope,
            sentence=sentence,
            diagnosis=diagnosis,
        )

        setup_gap.additional_properties = d
        return setup_gap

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
