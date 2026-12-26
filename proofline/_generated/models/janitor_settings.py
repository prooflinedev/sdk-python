from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.janitor_cadence import JanitorCadence
from ..models.janitor_mode_type_0 import JanitorModeType0
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.janitor_asking import JanitorAsking
    from ..models.janitor_limits import JanitorLimits
    from ..models.janitor_memory_settings import JanitorMemorySettings
    from ..models.janitor_paths import JanitorPaths
    from ..models.janitor_pull_requests import JanitorPullRequests
    from ..models.janitor_settings_kinds import JanitorSettingsKinds
    from ..models.janitor_team_rule import JanitorTeamRule
    from ..models.janitor_test_settings import JanitorTestSettings


T = TypeVar("T", bound="JanitorSettings")


@_attrs_define
class JanitorSettings:
    """Everything a team can set for one repository.

    Attributes:
        ambition (Literal['refactor'] | Literal['restructure'] | Literal['tidy'] | Unset): How far a change may go.
            Default: 'tidy'.
        asking (JanitorAsking | Unset): Who is asked about a larger change, and for how long an answer counts.
             Anyone with write access to the repository may answer.
        cadence (JanitorCadence | Unset): How often a pass starts. Default: JanitorCadence.WEEKLY.
        depth (Literal['deep'] | Literal['normal'] | Literal['quick'] | Unset): How hard a pass looks: what it reads and
            how long it works. Default: 'normal'.
        kinds (JanitorSettingsKinds | Unset):
        limits (JanitorLimits | Unset):
        memory (JanitorMemorySettings | Unset): What Janitor remembers and how far back it reads.
        mode (JanitorModeType0 | Literal['dry_run'] | Unset):  Default: JanitorModeType0.OFF.
        paths (JanitorPaths | Unset):
        pull_requests (JanitorPullRequests | Unset):
        rules (list[JanitorTeamRule] | Unset):
        tests (JanitorTestSettings | Unset): Which useless tests to look for and how carefully to remove them.
        version (int | Unset):  Default: 1.
    """

    ambition: Literal["refactor"] | Literal["restructure"] | Literal["tidy"] | Unset = "tidy"
    asking: JanitorAsking | Unset = UNSET
    cadence: JanitorCadence | Unset = JanitorCadence.WEEKLY
    depth: Literal["deep"] | Literal["normal"] | Literal["quick"] | Unset = "normal"
    kinds: JanitorSettingsKinds | Unset = UNSET
    limits: JanitorLimits | Unset = UNSET
    memory: JanitorMemorySettings | Unset = UNSET
    mode: JanitorModeType0 | Literal["dry_run"] | Unset = JanitorModeType0.OFF
    paths: JanitorPaths | Unset = UNSET
    pull_requests: JanitorPullRequests | Unset = UNSET
    rules: list[JanitorTeamRule] | Unset = UNSET
    tests: JanitorTestSettings | Unset = UNSET
    version: int | Unset = 1
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        ambition: Literal["refactor"] | Literal["restructure"] | Literal["tidy"] | Unset
        if isinstance(self.ambition, Unset):
            ambition = UNSET
        else:
            ambition = self.ambition

        asking: dict[str, Any] | Unset = UNSET
        if not isinstance(self.asking, Unset):
            asking = self.asking.to_dict()

        cadence: str | Unset = UNSET
        if not isinstance(self.cadence, Unset):
            cadence = self.cadence.value

        depth: Literal["deep"] | Literal["normal"] | Literal["quick"] | Unset
        if isinstance(self.depth, Unset):
            depth = UNSET
        else:
            depth = self.depth

        kinds: dict[str, Any] | Unset = UNSET
        if not isinstance(self.kinds, Unset):
            kinds = self.kinds.to_dict()

        limits: dict[str, Any] | Unset = UNSET
        if not isinstance(self.limits, Unset):
            limits = self.limits.to_dict()

        memory: dict[str, Any] | Unset = UNSET
        if not isinstance(self.memory, Unset):
            memory = self.memory.to_dict()

        mode: Literal["dry_run"] | str | Unset
        if isinstance(self.mode, Unset):
            mode = UNSET
        elif isinstance(self.mode, JanitorModeType0):
            mode = self.mode.value
        else:
            mode = self.mode

        paths: dict[str, Any] | Unset = UNSET
        if not isinstance(self.paths, Unset):
            paths = self.paths.to_dict()

        pull_requests: dict[str, Any] | Unset = UNSET
        if not isinstance(self.pull_requests, Unset):
            pull_requests = self.pull_requests.to_dict()

        rules: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.rules, Unset):
            rules = []
            for rules_item_data in self.rules:
                rules_item = rules_item_data.to_dict()
                rules.append(rules_item)

        tests: dict[str, Any] | Unset = UNSET
        if not isinstance(self.tests, Unset):
            tests = self.tests.to_dict()

        version = self.version

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if ambition is not UNSET:
            field_dict["ambition"] = ambition
        if asking is not UNSET:
            field_dict["asking"] = asking
        if cadence is not UNSET:
            field_dict["cadence"] = cadence
        if depth is not UNSET:
            field_dict["depth"] = depth
        if kinds is not UNSET:
            field_dict["kinds"] = kinds
        if limits is not UNSET:
            field_dict["limits"] = limits
        if memory is not UNSET:
            field_dict["memory"] = memory
        if mode is not UNSET:
            field_dict["mode"] = mode
        if paths is not UNSET:
            field_dict["paths"] = paths
        if pull_requests is not UNSET:
            field_dict["pull_requests"] = pull_requests
        if rules is not UNSET:
            field_dict["rules"] = rules
        if tests is not UNSET:
            field_dict["tests"] = tests
        if version is not UNSET:
            field_dict["version"] = version

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.janitor_asking import JanitorAsking  # noqa: PLC0415
        from ..models.janitor_limits import JanitorLimits  # noqa: PLC0415
        from ..models.janitor_memory_settings import JanitorMemorySettings  # noqa: PLC0415
        from ..models.janitor_paths import JanitorPaths  # noqa: PLC0415
        from ..models.janitor_pull_requests import JanitorPullRequests  # noqa: PLC0415
        from ..models.janitor_settings_kinds import JanitorSettingsKinds  # noqa: PLC0415
        from ..models.janitor_team_rule import JanitorTeamRule  # noqa: PLC0415
        from ..models.janitor_test_settings import JanitorTestSettings  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_ambition(
            data: object,
        ) -> Literal["refactor"] | Literal["restructure"] | Literal["tidy"] | Unset:
            if isinstance(data, Unset):
                return data
            try:
                if not (type(data) is str and data == "tidy"):
                    raise TypeError()
                componentsschemas_janitor_ambition_type_0 = cast(Literal["tidy"], data)
                if componentsschemas_janitor_ambition_type_0 != "tidy":
                    raise ValueError(
                        f"/components/schemas/JanitorAmbition_type_0 must match const 'tidy', got '{componentsschemas_janitor_ambition_type_0}'"
                    )
                return componentsschemas_janitor_ambition_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "refactor"):
                    raise TypeError()
                componentsschemas_janitor_ambition_type_1 = cast(Literal["refactor"], data)
                if componentsschemas_janitor_ambition_type_1 != "refactor":
                    raise ValueError(
                        f"/components/schemas/JanitorAmbition_type_1 must match const 'refactor', got '{componentsschemas_janitor_ambition_type_1}'"
                    )
                return componentsschemas_janitor_ambition_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "restructure"):
                raise TypeError()
            componentsschemas_janitor_ambition_type_2 = cast(Literal["restructure"], data)
            if componentsschemas_janitor_ambition_type_2 != "restructure":
                raise ValueError(
                    f"/components/schemas/JanitorAmbition_type_2 must match const 'restructure', got '{componentsschemas_janitor_ambition_type_2}'"
                )
            return componentsschemas_janitor_ambition_type_2

        ambition = _parse_ambition(d.pop("ambition", UNSET))

        _asking = d.pop("asking", UNSET)
        asking: JanitorAsking | Unset
        if isinstance(_asking, Unset):
            asking = UNSET
        else:
            asking = JanitorAsking.from_dict(_asking)

        _cadence = d.pop("cadence", UNSET)
        cadence: JanitorCadence | Unset
        if isinstance(_cadence, Unset):
            cadence = UNSET
        else:
            cadence = JanitorCadence(_cadence)

        def _parse_depth(
            data: object,
        ) -> Literal["deep"] | Literal["normal"] | Literal["quick"] | Unset:
            if isinstance(data, Unset):
                return data
            try:
                if not (type(data) is str and data == "quick"):
                    raise TypeError()
                componentsschemas_janitor_depth_type_0 = cast(Literal["quick"], data)
                if componentsschemas_janitor_depth_type_0 != "quick":
                    raise ValueError(
                        f"/components/schemas/JanitorDepth_type_0 must match const 'quick', got '{componentsschemas_janitor_depth_type_0}'"
                    )
                return componentsschemas_janitor_depth_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "normal"):
                    raise TypeError()
                componentsschemas_janitor_depth_type_1 = cast(Literal["normal"], data)
                if componentsschemas_janitor_depth_type_1 != "normal":
                    raise ValueError(
                        f"/components/schemas/JanitorDepth_type_1 must match const 'normal', got '{componentsschemas_janitor_depth_type_1}'"
                    )
                return componentsschemas_janitor_depth_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "deep"):
                raise TypeError()
            componentsschemas_janitor_depth_type_2 = cast(Literal["deep"], data)
            if componentsschemas_janitor_depth_type_2 != "deep":
                raise ValueError(
                    f"/components/schemas/JanitorDepth_type_2 must match const 'deep', got '{componentsschemas_janitor_depth_type_2}'"
                )
            return componentsschemas_janitor_depth_type_2

        depth = _parse_depth(d.pop("depth", UNSET))

        _kinds = d.pop("kinds", UNSET)
        kinds: JanitorSettingsKinds | Unset
        if isinstance(_kinds, Unset):
            kinds = UNSET
        else:
            kinds = JanitorSettingsKinds.from_dict(_kinds)

        _limits = d.pop("limits", UNSET)
        limits: JanitorLimits | Unset
        if isinstance(_limits, Unset):
            limits = UNSET
        else:
            limits = JanitorLimits.from_dict(_limits)

        _memory = d.pop("memory", UNSET)
        memory: JanitorMemorySettings | Unset
        if isinstance(_memory, Unset):
            memory = UNSET
        else:
            memory = JanitorMemorySettings.from_dict(_memory)

        def _parse_mode(data: object) -> JanitorModeType0 | Literal["dry_run"] | Unset:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_janitor_mode_type_0 = JanitorModeType0(data)

                return componentsschemas_janitor_mode_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "dry_run"):
                raise TypeError()
            componentsschemas_janitor_mode_type_1 = cast(Literal["dry_run"], data)
            if componentsschemas_janitor_mode_type_1 != "dry_run":
                raise ValueError(
                    f"/components/schemas/JanitorMode_type_1 must match const 'dry_run', got '{componentsschemas_janitor_mode_type_1}'"
                )
            return componentsschemas_janitor_mode_type_1

        mode = _parse_mode(d.pop("mode", UNSET))

        _paths = d.pop("paths", UNSET)
        paths: JanitorPaths | Unset
        if isinstance(_paths, Unset):
            paths = UNSET
        else:
            paths = JanitorPaths.from_dict(_paths)

        _pull_requests = d.pop("pull_requests", UNSET)
        pull_requests: JanitorPullRequests | Unset
        if isinstance(_pull_requests, Unset):
            pull_requests = UNSET
        else:
            pull_requests = JanitorPullRequests.from_dict(_pull_requests)

        _rules = d.pop("rules", UNSET)
        rules: list[JanitorTeamRule] | Unset = UNSET
        if _rules is not UNSET:
            rules = []
            for rules_item_data in _rules:
                rules_item = JanitorTeamRule.from_dict(rules_item_data)

                rules.append(rules_item)

        _tests = d.pop("tests", UNSET)
        tests: JanitorTestSettings | Unset
        if isinstance(_tests, Unset):
            tests = UNSET
        else:
            tests = JanitorTestSettings.from_dict(_tests)

        version = d.pop("version", UNSET)

        janitor_settings = cls(
            ambition=ambition,
            asking=asking,
            cadence=cadence,
            depth=depth,
            kinds=kinds,
            limits=limits,
            memory=memory,
            mode=mode,
            paths=paths,
            pull_requests=pull_requests,
            rules=rules,
            tests=tests,
            version=version,
        )

        janitor_settings.additional_properties = d
        return janitor_settings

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
