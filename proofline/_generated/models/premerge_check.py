from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.premerge_check_scope import PremergeCheckScope
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.coverage_check_parameters import CoverageCheckParameters
    from ..models.premerge_check_last_run import PremergeCheckLastRun


T = TypeVar("T", bound="PremergeCheck")


@_attrs_define
class PremergeCheck:
    """
    Attributes:
        check_name (str): The GitHub Check name that reports a `NATURAL_LANGUAGE` check on each
             head. A check of a retired rule never reports under it on a new head.
        mode (Literal['ADVISORY'] | Literal['BLOCKING']):
        revision (int): The latest revision. Reviews of new heads capture it while it is active
             and its rule is `NATURAL_LANGUAGE`.
        rule (Literal['COVERAGE'] | Literal['DESCRIPTION_PRESENT'] | Literal['LINKED_ISSUE'] |
            Literal['NATURAL_LANGUAGE'] | Literal['REQUIRED_LABELS'] | Literal['TITLE_PATTERN']):
        scope (PremergeCheckScope): Where a check applies.
        slug (str): The stable name of the check within its repository.
        source (Literal['FILE'] | Literal['SETTINGS']):
        state (Literal['ACTIVE'] | Literal['DISABLED']):
        updated_at (datetime.datetime): When the latest revision was written.
        coverage (CoverageCheckParameters | None | Unset): The coverage thresholds and report source, for a `COVERAGE`
            check.
        decidability (Literal['CODE_REQUIRED'] | Literal['EXTERNAL_CONTEXT_REQUIRED'] | Literal['METADATA_ONLY'] | None
            | Unset): What a `NATURAL_LANGUAGE` check needs to be decided.
        instructions (None | str | Unset): The condition in plain language, for a `NATURAL_LANGUAGE` check.
        last_run (None | PremergeCheckLastRun | Unset): The newest run of this check in the repository, in a
            repository's
             listing. `None` in the organization's listing and before any head.
        path_globs (list[str] | None | Unset): Repository-relative globs. When present, the check applies only to a
             change touching a matching path, and is `NOT_APPLICABLE` otherwise.
        pattern (None | str | Unset): The regular expression the pull request title must match, for a
             `TITLE_PATTERN` check.
        required_labels (list[str] | None | Unset): The labels the pull request must carry, for a `REQUIRED_LABELS`
            check.
        source_commit_sha (None | str | Unset): For a `FILE` check, the merge-base commit its latest revision was
             first read from.
    """

    check_name: str
    mode: Literal["ADVISORY"] | Literal["BLOCKING"]
    revision: int
    rule: (
        Literal["COVERAGE"]
        | Literal["DESCRIPTION_PRESENT"]
        | Literal["LINKED_ISSUE"]
        | Literal["NATURAL_LANGUAGE"]
        | Literal["REQUIRED_LABELS"]
        | Literal["TITLE_PATTERN"]
    )
    scope: PremergeCheckScope
    slug: str
    source: Literal["FILE"] | Literal["SETTINGS"]
    state: Literal["ACTIVE"] | Literal["DISABLED"]
    updated_at: datetime.datetime
    coverage: CoverageCheckParameters | None | Unset = UNSET
    decidability: (
        Literal["CODE_REQUIRED"]
        | Literal["EXTERNAL_CONTEXT_REQUIRED"]
        | Literal["METADATA_ONLY"]
        | None
        | Unset
    ) = UNSET
    instructions: None | str | Unset = UNSET
    last_run: None | PremergeCheckLastRun | Unset = UNSET
    path_globs: list[str] | None | Unset = UNSET
    pattern: None | str | Unset = UNSET
    required_labels: list[str] | None | Unset = UNSET
    source_commit_sha: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.coverage_check_parameters import CoverageCheckParameters  # noqa: PLC0415
        from ..models.premerge_check_last_run import PremergeCheckLastRun  # noqa: PLC0415

        check_name = self.check_name

        mode: Literal["ADVISORY"] | Literal["BLOCKING"]
        mode = self.mode

        revision = self.revision

        rule: (
            Literal["COVERAGE"]
            | Literal["DESCRIPTION_PRESENT"]
            | Literal["LINKED_ISSUE"]
            | Literal["NATURAL_LANGUAGE"]
            | Literal["REQUIRED_LABELS"]
            | Literal["TITLE_PATTERN"]
        )
        rule = self.rule

        scope = self.scope.value

        slug = self.slug

        source: Literal["FILE"] | Literal["SETTINGS"]
        source = self.source

        state: Literal["ACTIVE"] | Literal["DISABLED"]
        state = self.state

        updated_at = self.updated_at.isoformat()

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

        last_run: dict[str, Any] | None | Unset
        if isinstance(self.last_run, Unset):
            last_run = UNSET
        elif isinstance(self.last_run, PremergeCheckLastRun):
            last_run = self.last_run.to_dict()
        else:
            last_run = self.last_run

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

        source_commit_sha: None | str | Unset
        if isinstance(self.source_commit_sha, Unset):
            source_commit_sha = UNSET
        else:
            source_commit_sha = self.source_commit_sha

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "check_name": check_name,
                "mode": mode,
                "revision": revision,
                "rule": rule,
                "scope": scope,
                "slug": slug,
                "source": source,
                "state": state,
                "updated_at": updated_at,
            }
        )
        if coverage is not UNSET:
            field_dict["coverage"] = coverage
        if decidability is not UNSET:
            field_dict["decidability"] = decidability
        if instructions is not UNSET:
            field_dict["instructions"] = instructions
        if last_run is not UNSET:
            field_dict["last_run"] = last_run
        if path_globs is not UNSET:
            field_dict["path_globs"] = path_globs
        if pattern is not UNSET:
            field_dict["pattern"] = pattern
        if required_labels is not UNSET:
            field_dict["required_labels"] = required_labels
        if source_commit_sha is not UNSET:
            field_dict["source_commit_sha"] = source_commit_sha

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.coverage_check_parameters import CoverageCheckParameters  # noqa: PLC0415
        from ..models.premerge_check_last_run import PremergeCheckLastRun  # noqa: PLC0415

        d = dict(src_dict)
        check_name = d.pop("check_name")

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

        revision = d.pop("revision")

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

        scope = PremergeCheckScope(d.pop("scope"))

        slug = d.pop("slug")

        def _parse_source(data: object) -> Literal["FILE"] | Literal["SETTINGS"]:
            try:
                if not (type(data) is str and data == "SETTINGS"):
                    raise TypeError()
                componentsschemas_premerge_check_source_type_0 = cast(Literal["SETTINGS"], data)
                if componentsschemas_premerge_check_source_type_0 != "SETTINGS":
                    raise ValueError(
                        f"/components/schemas/PremergeCheckSource_type_0 must match const 'SETTINGS', got '{componentsschemas_premerge_check_source_type_0}'"
                    )
                return componentsschemas_premerge_check_source_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "FILE"):
                raise TypeError()
            componentsschemas_premerge_check_source_type_1 = cast(Literal["FILE"], data)
            if componentsschemas_premerge_check_source_type_1 != "FILE":
                raise ValueError(
                    f"/components/schemas/PremergeCheckSource_type_1 must match const 'FILE', got '{componentsschemas_premerge_check_source_type_1}'"
                )
            return componentsschemas_premerge_check_source_type_1

        source = _parse_source(d.pop("source"))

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

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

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

        def _parse_last_run(data: object) -> None | PremergeCheckLastRun | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                last_run_type_0 = PremergeCheckLastRun.from_dict(data)

                return last_run_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PremergeCheckLastRun | Unset, data)

        last_run = _parse_last_run(d.pop("last_run", UNSET))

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

        def _parse_source_commit_sha(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        source_commit_sha = _parse_source_commit_sha(d.pop("source_commit_sha", UNSET))

        premerge_check = cls(
            check_name=check_name,
            mode=mode,
            revision=revision,
            rule=rule,
            scope=scope,
            slug=slug,
            source=source,
            state=state,
            updated_at=updated_at,
            coverage=coverage,
            decidability=decidability,
            instructions=instructions,
            last_run=last_run,
            path_globs=path_globs,
            pattern=pattern,
            required_labels=required_labels,
            source_commit_sha=source_commit_sha,
        )

        premerge_check.additional_properties = d
        return premerge_check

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
