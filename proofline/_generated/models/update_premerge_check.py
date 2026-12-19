from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.coverage_check_parameters import CoverageCheckParameters


T = TypeVar("T", bound="UpdatePremergeCheck")


@_attrs_define
class UpdatePremergeCheck:
    """
    Attributes:
        expected_revision (int): The revision the change is based on; 0 creates the check.
        mode (Literal['ADVISORY'] | Literal['BLOCKING']):
        rule (Literal['COVERAGE'] | Literal['DESCRIPTION_PRESENT'] | Literal['LINKED_ISSUE'] |
            Literal['NATURAL_LANGUAGE'] | Literal['REQUIRED_LABELS'] | Literal['TITLE_PATTERN']):
        state (Literal['ACTIVE'] | Literal['DISABLED']):
        coverage (CoverageCheckParameters | None | Unset): For `COVERAGE` only: the thresholds and where the reports
            come from.
        decidability (Literal['CODE_REQUIRED'] | Literal['EXTERNAL_CONTEXT_REQUIRED'] | Literal['METADATA_ONLY'] | None
            | Unset): For `NATURAL_LANGUAGE` only. An `EXTERNAL_CONTEXT_REQUIRED` check is
             always undecided until Proofline can read that context for it.
        instructions (None | str | Unset): For `NATURAL_LANGUAGE` only: the condition, 1 to 2,000 characters.
             The verifier reads it beside the pinned change.
        path_globs (list[str] | None | Unset): For any rule but `COVERAGE`: 1 to 20 repository-relative globs. `*`
             stays within one directory and `**` crosses directories. The check
             applies only to a change touching a matching path.
        pattern (None | str | Unset): For `TITLE_PATTERN` only: a regular expression of at most 200
             characters, matched anywhere in the title unless anchored.
        required_labels (list[str] | None | Unset): For `REQUIRED_LABELS` only: 1 to 20 label names, compared without
            case.
    """

    expected_revision: int
    mode: Literal["ADVISORY"] | Literal["BLOCKING"]
    rule: (
        Literal["COVERAGE"]
        | Literal["DESCRIPTION_PRESENT"]
        | Literal["LINKED_ISSUE"]
        | Literal["NATURAL_LANGUAGE"]
        | Literal["REQUIRED_LABELS"]
        | Literal["TITLE_PATTERN"]
    )
    state: Literal["ACTIVE"] | Literal["DISABLED"]
    coverage: CoverageCheckParameters | None | Unset = UNSET
    decidability: (
        Literal["CODE_REQUIRED"]
        | Literal["EXTERNAL_CONTEXT_REQUIRED"]
        | Literal["METADATA_ONLY"]
        | None
        | Unset
    ) = UNSET
    instructions: None | str | Unset = UNSET
    path_globs: list[str] | None | Unset = UNSET
    pattern: None | str | Unset = UNSET
    required_labels: list[str] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.coverage_check_parameters import CoverageCheckParameters  # noqa: PLC0415

        expected_revision = self.expected_revision

        mode: Literal["ADVISORY"] | Literal["BLOCKING"]
        mode = self.mode

        rule: (
            Literal["COVERAGE"]
            | Literal["DESCRIPTION_PRESENT"]
            | Literal["LINKED_ISSUE"]
            | Literal["NATURAL_LANGUAGE"]
            | Literal["REQUIRED_LABELS"]
            | Literal["TITLE_PATTERN"]
        )
        rule = self.rule

        state: Literal["ACTIVE"] | Literal["DISABLED"]
        state = self.state

        coverage: dict[str, Any] | None | Unset
        if isinstance(self.coverage, Unset):
            coverage = UNSET
        elif isinstance(self.coverage, CoverageCheckParameters):
            coverage = self.coverage.to_dict()
        else:
            coverage = self.coverage

        decidability: (
            Literal["CODE_REQUIRED"]
            | Literal["EXTERNAL_CONTEXT_REQUIRED"]
            | Literal["METADATA_ONLY"]
            | None
            | Unset
        )
        if isinstance(self.decidability, Unset):
            decidability = UNSET
        else:
            decidability = self.decidability

        instructions: None | str | Unset
        if isinstance(self.instructions, Unset):
            instructions = UNSET
        else:
            instructions = self.instructions

        path_globs: list[str] | None | Unset
        if isinstance(self.path_globs, Unset):
            path_globs = UNSET
        elif isinstance(self.path_globs, list):
            path_globs = self.path_globs

        else:
            path_globs = self.path_globs

        pattern: None | str | Unset
        if isinstance(self.pattern, Unset):
            pattern = UNSET
        else:
            pattern = self.pattern

        required_labels: list[str] | None | Unset
        if isinstance(self.required_labels, Unset):
            required_labels = UNSET
        elif isinstance(self.required_labels, list):
            required_labels = self.required_labels

        else:
            required_labels = self.required_labels

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "expected_revision": expected_revision,
                "mode": mode,
                "rule": rule,
                "state": state,
            }
        )
        if coverage is not UNSET:
            field_dict["coverage"] = coverage
        if decidability is not UNSET:
            field_dict["decidability"] = decidability
        if instructions is not UNSET:
            field_dict["instructions"] = instructions
        if path_globs is not UNSET:
            field_dict["path_globs"] = path_globs
        if pattern is not UNSET:
            field_dict["pattern"] = pattern
        if required_labels is not UNSET:
            field_dict["required_labels"] = required_labels

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.coverage_check_parameters import CoverageCheckParameters  # noqa: PLC0415

        d = dict(src_dict)
        expected_revision = d.pop("expected_revision")

        def _parse_mode(data: object) -> Literal["ADVISORY"] | Literal["BLOCKING"]:
            try:
                if not (type(data) is str and data == "ADVISORY"):
                    raise TypeError()
                componentsschemas_premerge_check_mode_type_0 = cast(Literal["ADVISORY"], data)
                if componentsschemas_premerge_check_mode_type_0 != "ADVISORY":
                    raise ValueError(
                        f"/components/schemas/PremergeCheckMode_type_0 must match const 'ADVISORY', got '{componentsschemas_premerge_check_mode_type_0}'"
                    )
                return componentsschemas_premerge_check_mode_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "BLOCKING"):
                raise TypeError()
            componentsschemas_premerge_check_mode_type_1 = cast(Literal["BLOCKING"], data)
            if componentsschemas_premerge_check_mode_type_1 != "BLOCKING":
                raise ValueError(
                    f"/components/schemas/PremergeCheckMode_type_1 must match const 'BLOCKING', got '{componentsschemas_premerge_check_mode_type_1}'"
                )
            return componentsschemas_premerge_check_mode_type_1

        mode = _parse_mode(d.pop("mode"))

        def _parse_rule(
            data: object,
        ) -> (
            Literal["COVERAGE"]
            | Literal["DESCRIPTION_PRESENT"]
            | Literal["LINKED_ISSUE"]
            | Literal["NATURAL_LANGUAGE"]
            | Literal["REQUIRED_LABELS"]
            | Literal["TITLE_PATTERN"]
        ):
            try:
                if not (type(data) is str and data == "TITLE_PATTERN"):
                    raise TypeError()
                componentsschemas_premerge_check_rule_type_0 = cast(Literal["TITLE_PATTERN"], data)
                if componentsschemas_premerge_check_rule_type_0 != "TITLE_PATTERN":
                    raise ValueError(
                        f"/components/schemas/PremergeCheckRule_type_0 must match const 'TITLE_PATTERN', got '{componentsschemas_premerge_check_rule_type_0}'"
                    )
                return componentsschemas_premerge_check_rule_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "COVERAGE"):
                    raise TypeError()
                componentsschemas_premerge_check_rule_type_1 = cast(Literal["COVERAGE"], data)
                if componentsschemas_premerge_check_rule_type_1 != "COVERAGE":
                    raise ValueError(
                        f"/components/schemas/PremergeCheckRule_type_1 must match const 'COVERAGE', got '{componentsschemas_premerge_check_rule_type_1}'"
                    )
                return componentsschemas_premerge_check_rule_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "DESCRIPTION_PRESENT"):
                    raise TypeError()
                componentsschemas_premerge_check_rule_type_2 = cast(
                    Literal["DESCRIPTION_PRESENT"], data
                )
                if componentsschemas_premerge_check_rule_type_2 != "DESCRIPTION_PRESENT":
                    raise ValueError(
                        f"/components/schemas/PremergeCheckRule_type_2 must match const 'DESCRIPTION_PRESENT', got '{componentsschemas_premerge_check_rule_type_2}'"
                    )
                return componentsschemas_premerge_check_rule_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "LINKED_ISSUE"):
                    raise TypeError()
                componentsschemas_premerge_check_rule_type_3 = cast(Literal["LINKED_ISSUE"], data)
                if componentsschemas_premerge_check_rule_type_3 != "LINKED_ISSUE":
                    raise ValueError(
                        f"/components/schemas/PremergeCheckRule_type_3 must match const 'LINKED_ISSUE', got '{componentsschemas_premerge_check_rule_type_3}'"
                    )
                return componentsschemas_premerge_check_rule_type_3
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "REQUIRED_LABELS"):
                    raise TypeError()
                componentsschemas_premerge_check_rule_type_4 = cast(
                    Literal["REQUIRED_LABELS"], data
                )
                if componentsschemas_premerge_check_rule_type_4 != "REQUIRED_LABELS":
                    raise ValueError(
                        f"/components/schemas/PremergeCheckRule_type_4 must match const 'REQUIRED_LABELS', got '{componentsschemas_premerge_check_rule_type_4}'"
                    )
                return componentsschemas_premerge_check_rule_type_4
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "NATURAL_LANGUAGE"):
                raise TypeError()
            componentsschemas_premerge_check_rule_type_5 = cast(Literal["NATURAL_LANGUAGE"], data)
            if componentsschemas_premerge_check_rule_type_5 != "NATURAL_LANGUAGE":
                raise ValueError(
                    f"/components/schemas/PremergeCheckRule_type_5 must match const 'NATURAL_LANGUAGE', got '{componentsschemas_premerge_check_rule_type_5}'"
                )
            return componentsschemas_premerge_check_rule_type_5

        rule = _parse_rule(d.pop("rule"))

        def _parse_state(data: object) -> Literal["ACTIVE"] | Literal["DISABLED"]:
            try:
                if not (type(data) is str and data == "ACTIVE"):
                    raise TypeError()
                componentsschemas_premerge_check_state_type_0 = cast(Literal["ACTIVE"], data)
                if componentsschemas_premerge_check_state_type_0 != "ACTIVE":
                    raise ValueError(
                        f"/components/schemas/PremergeCheckState_type_0 must match const 'ACTIVE', got '{componentsschemas_premerge_check_state_type_0}'"
                    )
                return componentsschemas_premerge_check_state_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "DISABLED"):
                raise TypeError()
            componentsschemas_premerge_check_state_type_1 = cast(Literal["DISABLED"], data)
            if componentsschemas_premerge_check_state_type_1 != "DISABLED":
                raise ValueError(
                    f"/components/schemas/PremergeCheckState_type_1 must match const 'DISABLED', got '{componentsschemas_premerge_check_state_type_1}'"
                )
            return componentsschemas_premerge_check_state_type_1

        state = _parse_state(d.pop("state"))

        def _parse_coverage(data: object) -> CoverageCheckParameters | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                coverage_type_0 = CoverageCheckParameters.from_dict(data)

                return coverage_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CoverageCheckParameters | None | Unset, data)

        coverage = _parse_coverage(d.pop("coverage", UNSET))

        def _parse_decidability(
            data: object,
        ) -> (
            Literal["CODE_REQUIRED"]
            | Literal["EXTERNAL_CONTEXT_REQUIRED"]
            | Literal["METADATA_ONLY"]
            | None
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not (type(data) is str and data == "METADATA_ONLY"):
                    raise TypeError()
                componentsschemas_premerge_check_decidability_type_0 = cast(
                    Literal["METADATA_ONLY"], data
                )
                if componentsschemas_premerge_check_decidability_type_0 != "METADATA_ONLY":
                    raise ValueError(
                        f"/components/schemas/PremergeCheckDecidability_type_0 must match const 'METADATA_ONLY', got '{componentsschemas_premerge_check_decidability_type_0}'"
                    )
                return componentsschemas_premerge_check_decidability_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "CODE_REQUIRED"):
                    raise TypeError()
                componentsschemas_premerge_check_decidability_type_1 = cast(
                    Literal["CODE_REQUIRED"], data
                )
                if componentsschemas_premerge_check_decidability_type_1 != "CODE_REQUIRED":
                    raise ValueError(
                        f"/components/schemas/PremergeCheckDecidability_type_1 must match const 'CODE_REQUIRED', got '{componentsschemas_premerge_check_decidability_type_1}'"
                    )
                return componentsschemas_premerge_check_decidability_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "EXTERNAL_CONTEXT_REQUIRED"):
                    raise TypeError()
                componentsschemas_premerge_check_decidability_type_2 = cast(
                    Literal["EXTERNAL_CONTEXT_REQUIRED"], data
                )
                if (
                    componentsschemas_premerge_check_decidability_type_2
                    != "EXTERNAL_CONTEXT_REQUIRED"
                ):
                    raise ValueError(
                        f"/components/schemas/PremergeCheckDecidability_type_2 must match const 'EXTERNAL_CONTEXT_REQUIRED', got '{componentsschemas_premerge_check_decidability_type_2}'"
                    )
                return componentsschemas_premerge_check_decidability_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                Literal["CODE_REQUIRED"]
                | Literal["EXTERNAL_CONTEXT_REQUIRED"]
                | Literal["METADATA_ONLY"]
                | None
                | Unset,
                data,
            )

        decidability = _parse_decidability(d.pop("decidability", UNSET))

        def _parse_instructions(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        instructions = _parse_instructions(d.pop("instructions", UNSET))

        def _parse_path_globs(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                path_globs_type_0 = cast(list[str], data)

                return path_globs_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        path_globs = _parse_path_globs(d.pop("path_globs", UNSET))

        def _parse_pattern(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pattern = _parse_pattern(d.pop("pattern", UNSET))

        def _parse_required_labels(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                required_labels_type_0 = cast(list[str], data)

                return required_labels_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        required_labels = _parse_required_labels(d.pop("required_labels", UNSET))

        update_premerge_check = cls(
            expected_revision=expected_revision,
            mode=mode,
            rule=rule,
            state=state,
            coverage=coverage,
            decidability=decidability,
            instructions=instructions,
            path_globs=path_globs,
            pattern=pattern,
            required_labels=required_labels,
        )

        return update_premerge_check
