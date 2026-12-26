from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.janitor_judge_settings import JanitorJudgeSettings


T = TypeVar("T", bound="JanitorTestSettings")


@_attrs_define
class JanitorTestSettings:
    """Which useless tests to look for and how carefully to remove them.

    Attributes:
        faults (list[Literal['against_policy'] | Literal['always_passes'] | Literal['asserts_nothing'] |
            Literal['could_be_table'] | Literal['covered_by_another'] | Literal['duplicate'] | Literal['restates_the_code']
            | Literal['skipped_for_long'] | Literal['subject_removed'] | Literal['tests_the_mock'] |
            Literal['unfinished_copy']] | Unset):
        keep_only_cover (bool | Unset): Keep a test when no other test calls the same code. Default: True.
        skipped_days (int | Unset): A skipped test is stale after this many days. Default: 180.
        judge (JanitorJudgeSettings | Unset): Judging tests by the team's policy ([`crate::judge`]). It is off until an
             administrator turns it on, because it spends credits on every pass. What it
             proposes always asks a person, whatever [`KindRule`] says.
    """

    faults: (
        list[
            Literal["against_policy"]
            | Literal["always_passes"]
            | Literal["asserts_nothing"]
            | Literal["could_be_table"]
            | Literal["covered_by_another"]
            | Literal["duplicate"]
            | Literal["restates_the_code"]
            | Literal["skipped_for_long"]
            | Literal["subject_removed"]
            | Literal["tests_the_mock"]
            | Literal["unfinished_copy"]
        ]
        | Unset
    ) = UNSET
    keep_only_cover: bool | Unset = True
    skipped_days: int | Unset = 180
    judge: JanitorJudgeSettings | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        faults: (
            list[
                Literal["against_policy"]
                | Literal["always_passes"]
                | Literal["asserts_nothing"]
                | Literal["could_be_table"]
                | Literal["covered_by_another"]
                | Literal["duplicate"]
                | Literal["restates_the_code"]
                | Literal["skipped_for_long"]
                | Literal["subject_removed"]
                | Literal["tests_the_mock"]
                | Literal["unfinished_copy"]
            ]
            | Unset
        ) = UNSET
        if not isinstance(self.faults, Unset):
            faults = []
            for faults_item_data in self.faults:
                faults_item: (
                    Literal["against_policy"]
                    | Literal["always_passes"]
                    | Literal["asserts_nothing"]
                    | Literal["could_be_table"]
                    | Literal["covered_by_another"]
                    | Literal["duplicate"]
                    | Literal["restates_the_code"]
                    | Literal["skipped_for_long"]
                    | Literal["subject_removed"]
                    | Literal["tests_the_mock"]
                    | Literal["unfinished_copy"]
                )
                faults_item = faults_item_data
                faults.append(faults_item)

        keep_only_cover = self.keep_only_cover

        skipped_days = self.skipped_days

        judge: dict[str, Any] | Unset = UNSET
        if not isinstance(self.judge, Unset):
            judge = self.judge.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if faults is not UNSET:
            field_dict["faults"] = faults
        if keep_only_cover is not UNSET:
            field_dict["keep_only_cover"] = keep_only_cover
        if skipped_days is not UNSET:
            field_dict["skipped_days"] = skipped_days
        if judge is not UNSET:
            field_dict["judge"] = judge

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.janitor_judge_settings import JanitorJudgeSettings  # noqa: PLC0415

        d = dict(src_dict)
        _faults = d.pop("faults", UNSET)
        faults: (
            list[
                Literal["against_policy"]
                | Literal["always_passes"]
                | Literal["asserts_nothing"]
                | Literal["could_be_table"]
                | Literal["covered_by_another"]
                | Literal["duplicate"]
                | Literal["restates_the_code"]
                | Literal["skipped_for_long"]
                | Literal["subject_removed"]
                | Literal["tests_the_mock"]
                | Literal["unfinished_copy"]
            ]
            | Unset
        ) = UNSET
        if _faults is not UNSET:
            faults = []
            for faults_item_data in _faults:

                def _parse_faults_item(
                    data: object,
                ) -> (
                    Literal["against_policy"]
                    | Literal["always_passes"]
                    | Literal["asserts_nothing"]
                    | Literal["could_be_table"]
                    | Literal["covered_by_another"]
                    | Literal["duplicate"]
                    | Literal["restates_the_code"]
                    | Literal["skipped_for_long"]
                    | Literal["subject_removed"]
                    | Literal["tests_the_mock"]
                    | Literal["unfinished_copy"]
                ):
                    try:
                        if not (type(data) is str and data == "asserts_nothing"):
                            raise TypeError()
                        componentsschemas_janitor_test_fault_type_0 = cast(
                            Literal["asserts_nothing"], data
                        )
                        if componentsschemas_janitor_test_fault_type_0 != "asserts_nothing":
                            raise ValueError(
                                f"/components/schemas/JanitorTestFault_type_0 must match const 'asserts_nothing', got '{componentsschemas_janitor_test_fault_type_0}'"
                            )
                        return componentsschemas_janitor_test_fault_type_0
                    except (TypeError, ValueError, AttributeError, KeyError):
                        pass
                    try:
                        if not (type(data) is str and data == "always_passes"):
                            raise TypeError()
                        componentsschemas_janitor_test_fault_type_1 = cast(
                            Literal["always_passes"], data
                        )
                        if componentsschemas_janitor_test_fault_type_1 != "always_passes":
                            raise ValueError(
                                f"/components/schemas/JanitorTestFault_type_1 must match const 'always_passes', got '{componentsschemas_janitor_test_fault_type_1}'"
                            )
                        return componentsschemas_janitor_test_fault_type_1
                    except (TypeError, ValueError, AttributeError, KeyError):
                        pass
                    try:
                        if not (type(data) is str and data == "duplicate"):
                            raise TypeError()
                        componentsschemas_janitor_test_fault_type_2 = cast(
                            Literal["duplicate"], data
                        )
                        if componentsschemas_janitor_test_fault_type_2 != "duplicate":
                            raise ValueError(
                                f"/components/schemas/JanitorTestFault_type_2 must match const 'duplicate', got '{componentsschemas_janitor_test_fault_type_2}'"
                            )
                        return componentsschemas_janitor_test_fault_type_2
                    except (TypeError, ValueError, AttributeError, KeyError):
                        pass
                    try:
                        if not (type(data) is str and data == "unfinished_copy"):
                            raise TypeError()
                        componentsschemas_janitor_test_fault_type_3 = cast(
                            Literal["unfinished_copy"], data
                        )
                        if componentsschemas_janitor_test_fault_type_3 != "unfinished_copy":
                            raise ValueError(
                                f"/components/schemas/JanitorTestFault_type_3 must match const 'unfinished_copy', got '{componentsschemas_janitor_test_fault_type_3}'"
                            )
                        return componentsschemas_janitor_test_fault_type_3
                    except (TypeError, ValueError, AttributeError, KeyError):
                        pass
                    try:
                        if not (type(data) is str and data == "tests_the_mock"):
                            raise TypeError()
                        componentsschemas_janitor_test_fault_type_4 = cast(
                            Literal["tests_the_mock"], data
                        )
                        if componentsschemas_janitor_test_fault_type_4 != "tests_the_mock":
                            raise ValueError(
                                f"/components/schemas/JanitorTestFault_type_4 must match const 'tests_the_mock', got '{componentsschemas_janitor_test_fault_type_4}'"
                            )
                        return componentsschemas_janitor_test_fault_type_4
                    except (TypeError, ValueError, AttributeError, KeyError):
                        pass
                    try:
                        if not (type(data) is str and data == "skipped_for_long"):
                            raise TypeError()
                        componentsschemas_janitor_test_fault_type_5 = cast(
                            Literal["skipped_for_long"], data
                        )
                        if componentsschemas_janitor_test_fault_type_5 != "skipped_for_long":
                            raise ValueError(
                                f"/components/schemas/JanitorTestFault_type_5 must match const 'skipped_for_long', got '{componentsschemas_janitor_test_fault_type_5}'"
                            )
                        return componentsschemas_janitor_test_fault_type_5
                    except (TypeError, ValueError, AttributeError, KeyError):
                        pass
                    try:
                        if not (type(data) is str and data == "subject_removed"):
                            raise TypeError()
                        componentsschemas_janitor_test_fault_type_6 = cast(
                            Literal["subject_removed"], data
                        )
                        if componentsschemas_janitor_test_fault_type_6 != "subject_removed":
                            raise ValueError(
                                f"/components/schemas/JanitorTestFault_type_6 must match const 'subject_removed', got '{componentsschemas_janitor_test_fault_type_6}'"
                            )
                        return componentsschemas_janitor_test_fault_type_6
                    except (TypeError, ValueError, AttributeError, KeyError):
                        pass
                    try:
                        if not (type(data) is str and data == "restates_the_code"):
                            raise TypeError()
                        componentsschemas_janitor_test_fault_type_7 = cast(
                            Literal["restates_the_code"], data
                        )
                        if componentsschemas_janitor_test_fault_type_7 != "restates_the_code":
                            raise ValueError(
                                f"/components/schemas/JanitorTestFault_type_7 must match const 'restates_the_code', got '{componentsschemas_janitor_test_fault_type_7}'"
                            )
                        return componentsschemas_janitor_test_fault_type_7
                    except (TypeError, ValueError, AttributeError, KeyError):
                        pass
                    try:
                        if not (type(data) is str and data == "covered_by_another"):
                            raise TypeError()
                        componentsschemas_janitor_test_fault_type_8 = cast(
                            Literal["covered_by_another"], data
                        )
                        if componentsschemas_janitor_test_fault_type_8 != "covered_by_another":
                            raise ValueError(
                                f"/components/schemas/JanitorTestFault_type_8 must match const 'covered_by_another', got '{componentsschemas_janitor_test_fault_type_8}'"
                            )
                        return componentsschemas_janitor_test_fault_type_8
                    except (TypeError, ValueError, AttributeError, KeyError):
                        pass
                    try:
                        if not (type(data) is str and data == "could_be_table"):
                            raise TypeError()
                        componentsschemas_janitor_test_fault_type_9 = cast(
                            Literal["could_be_table"], data
                        )
                        if componentsschemas_janitor_test_fault_type_9 != "could_be_table":
                            raise ValueError(
                                f"/components/schemas/JanitorTestFault_type_9 must match const 'could_be_table', got '{componentsschemas_janitor_test_fault_type_9}'"
                            )
                        return componentsschemas_janitor_test_fault_type_9
                    except (TypeError, ValueError, AttributeError, KeyError):
                        pass
                    if not (type(data) is str and data == "against_policy"):
                        raise TypeError()
                    componentsschemas_janitor_test_fault_type_10 = cast(
                        Literal["against_policy"], data
                    )
                    if componentsschemas_janitor_test_fault_type_10 != "against_policy":
                        raise ValueError(
                            f"/components/schemas/JanitorTestFault_type_10 must match const 'against_policy', got '{componentsschemas_janitor_test_fault_type_10}'"
                        )
                    return componentsschemas_janitor_test_fault_type_10

                faults_item = _parse_faults_item(faults_item_data)

                faults.append(faults_item)

        keep_only_cover = d.pop("keep_only_cover", UNSET)

        skipped_days = d.pop("skipped_days", UNSET)

        _judge = d.pop("judge", UNSET)
        judge: JanitorJudgeSettings | Unset
        if isinstance(_judge, Unset):
            judge = UNSET
        else:
            judge = JanitorJudgeSettings.from_dict(_judge)

        janitor_test_settings = cls(
            faults=faults,
            keep_only_cover=keep_only_cover,
            skipped_days=skipped_days,
            judge=judge,
        )

        janitor_test_settings.additional_properties = d
        return janitor_test_settings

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
