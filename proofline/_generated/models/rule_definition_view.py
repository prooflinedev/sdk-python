from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.rule_applicability import RuleApplicability
from ..models.rule_mode import RuleMode
from ..models.rule_source import RuleSource
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.prevention import Prevention
    from ..models.rule_scope_type_0 import RuleScopeType0
    from ..models.rule_scope_type_1 import RuleScopeType1
    from ..models.rule_scope_type_2 import RuleScopeType2
    from ..models.rule_scope_type_3 import RuleScopeType3


T = TypeVar("T", bound="RuleDefinitionView")


@_attrs_define
class RuleDefinitionView:
    """
    Attributes:
        created_at (datetime.datetime):
        effective_applicability (RuleApplicability): Whether a rule renders wherever its scope matched (`ALWAYS`) or is
            a
             candidate for the per-file applicability decision (`AUTO`). A revision
             that names neither resolves from its conditions: a rule with path globs or
             languages is `ALWAYS`, and a rule with neither is `AUTO`. An
             `OWNED_PATHS` team rule is always `ALWAYS`.
        key (str):
        languages (list[str]):
        locked (bool):
        mode (RuleMode):
        path_globs (list[str]):
        scope (RuleScopeType0 | RuleScopeType1 | RuleScopeType2 | RuleScopeType3):
        source (RuleSource):
        text (str):
        updated_at (datetime.datetime):
        applicability (None | RuleApplicability | Unset): The authored value. A revision that names none, and every rule
             snapshot or binding retained before this field, omits it, so their
             encoding and digest are unchanged.
        id (None | Unset | UUID):
        prevention (None | Prevention | Unset): The incident a rule approved from a prevention proposal came from.
             Every other rule, and every rule retained before prevention
             rules existed, omits it, so their encoding and digest are unchanged.
        revision (int | None | Unset):
        team_match (Literal['AUTHOR_MEMBER'] | Literal['EITHER'] | Literal['OWNED_PATHS'] | None | Unset): Set on every
            team rule. A team rule retained without one, before
             team matches existed, matches by author membership.
    """

    created_at: datetime.datetime
    effective_applicability: RuleApplicability
    key: str
    languages: list[str]
    locked: bool
    mode: RuleMode
    path_globs: list[str]
    scope: RuleScopeType0 | RuleScopeType1 | RuleScopeType2 | RuleScopeType3
    source: RuleSource
    text: str
    updated_at: datetime.datetime
    applicability: None | RuleApplicability | Unset = UNSET
    id: None | Unset | UUID = UNSET
    prevention: None | Prevention | Unset = UNSET
    revision: int | None | Unset = UNSET
    team_match: (
        Literal["AUTHOR_MEMBER"] | Literal["EITHER"] | Literal["OWNED_PATHS"] | None | Unset
    ) = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.prevention import Prevention  # noqa: PLC0415
        from ..models.rule_scope_type_0 import RuleScopeType0  # noqa: PLC0415
        from ..models.rule_scope_type_1 import RuleScopeType1  # noqa: PLC0415
        from ..models.rule_scope_type_2 import RuleScopeType2  # noqa: PLC0415

        created_at = self.created_at.isoformat()

        effective_applicability = self.effective_applicability.value

        key = self.key

        languages = self.languages

        locked = self.locked

        mode = self.mode.value

        path_globs = self.path_globs

        scope: dict[str, Any]
        if isinstance(self.scope, RuleScopeType0):
            scope = self.scope.to_dict()
        elif isinstance(self.scope, RuleScopeType1):
            scope = self.scope.to_dict()
        elif isinstance(self.scope, RuleScopeType2):
            scope = self.scope.to_dict()
        else:
            scope = self.scope.to_dict()

        source = self.source.value

        text = self.text

        updated_at = self.updated_at.isoformat()

        applicability: None | str | Unset
        if isinstance(self.applicability, Unset):
            applicability = UNSET
        elif isinstance(self.applicability, RuleApplicability):
            applicability = self.applicability.value
        else:
            applicability = self.applicability

        id: None | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        elif isinstance(self.id, UUID):
            id = str(self.id)
        else:
            id = self.id

        prevention: dict[str, Any] | None | Unset
        if isinstance(self.prevention, Unset):
            prevention = UNSET
        elif isinstance(self.prevention, Prevention):
            prevention = self.prevention.to_dict()
        else:
            prevention = self.prevention

        revision: int | None | Unset
        if isinstance(self.revision, Unset):
            revision = UNSET
        else:
            revision = self.revision

        team_match: (
            Literal["AUTHOR_MEMBER"] | Literal["EITHER"] | Literal["OWNED_PATHS"] | None | Unset
        )
        if isinstance(self.team_match, Unset):
            team_match = UNSET
        else:
            team_match = self.team_match

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "created_at": created_at,
                "effective_applicability": effective_applicability,
                "key": key,
                "languages": languages,
                "locked": locked,
                "mode": mode,
                "path_globs": path_globs,
                "scope": scope,
                "source": source,
                "text": text,
                "updated_at": updated_at,
            }
        )
        if applicability is not UNSET:
            field_dict["applicability"] = applicability
        if id is not UNSET:
            field_dict["id"] = id
        if prevention is not UNSET:
            field_dict["prevention"] = prevention
        if revision is not UNSET:
            field_dict["revision"] = revision
        if team_match is not UNSET:
            field_dict["team_match"] = team_match

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.prevention import Prevention  # noqa: PLC0415
        from ..models.rule_scope_type_0 import RuleScopeType0  # noqa: PLC0415
        from ..models.rule_scope_type_1 import RuleScopeType1  # noqa: PLC0415
        from ..models.rule_scope_type_2 import RuleScopeType2  # noqa: PLC0415
        from ..models.rule_scope_type_3 import RuleScopeType3  # noqa: PLC0415

        d = dict(src_dict)
        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        effective_applicability = RuleApplicability(d.pop("effective_applicability"))

        key = d.pop("key")

        languages = cast(list[str], d.pop("languages"))

        locked = d.pop("locked")

        mode = RuleMode(d.pop("mode"))

        path_globs = cast(list[str], d.pop("path_globs"))

        def _parse_scope(
            data: object,
        ) -> RuleScopeType0 | RuleScopeType1 | RuleScopeType2 | RuleScopeType3:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_rule_scope_type_0 = RuleScopeType0.from_dict(data)

                return componentsschemas_rule_scope_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_rule_scope_type_1 = RuleScopeType1.from_dict(data)

                return componentsschemas_rule_scope_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_rule_scope_type_2 = RuleScopeType2.from_dict(data)

                return componentsschemas_rule_scope_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            componentsschemas_rule_scope_type_3 = RuleScopeType3.from_dict(data)

            return componentsschemas_rule_scope_type_3

        scope = _parse_scope(d.pop("scope"))

        source = RuleSource(d.pop("source"))

        text = d.pop("text")

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        def _parse_applicability(data: object) -> None | RuleApplicability | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                applicability_type_0 = RuleApplicability(data)

                return applicability_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | RuleApplicability | Unset, data)

        applicability = _parse_applicability(d.pop("applicability", UNSET))

        def _parse_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                id_type_0 = UUID(data)

                return id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        id = _parse_id(d.pop("id", UNSET))

        def _parse_prevention(data: object) -> None | Prevention | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                prevention_type_0 = Prevention.from_dict(data)

                return prevention_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Prevention | Unset, data)

        prevention = _parse_prevention(d.pop("prevention", UNSET))

        def _parse_revision(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        revision = _parse_revision(d.pop("revision", UNSET))

        def _parse_team_match(
            data: object,
        ) -> Literal["AUTHOR_MEMBER"] | Literal["EITHER"] | Literal["OWNED_PATHS"] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not (type(data) is str and data == "OWNED_PATHS"):
                    raise TypeError()
                componentsschemas_team_match_type_0 = cast(Literal["OWNED_PATHS"], data)
                if componentsschemas_team_match_type_0 != "OWNED_PATHS":
                    raise ValueError(
                        f"/components/schemas/TeamMatch_type_0 must match const 'OWNED_PATHS', got '{componentsschemas_team_match_type_0}'"
                    )
                return componentsschemas_team_match_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "AUTHOR_MEMBER"):
                    raise TypeError()
                componentsschemas_team_match_type_1 = cast(Literal["AUTHOR_MEMBER"], data)
                if componentsschemas_team_match_type_1 != "AUTHOR_MEMBER":
                    raise ValueError(
                        f"/components/schemas/TeamMatch_type_1 must match const 'AUTHOR_MEMBER', got '{componentsschemas_team_match_type_1}'"
                    )
                return componentsschemas_team_match_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "EITHER"):
                    raise TypeError()
                componentsschemas_team_match_type_2 = cast(Literal["EITHER"], data)
                if componentsschemas_team_match_type_2 != "EITHER":
                    raise ValueError(
                        f"/components/schemas/TeamMatch_type_2 must match const 'EITHER', got '{componentsschemas_team_match_type_2}'"
                    )
                return componentsschemas_team_match_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                Literal["AUTHOR_MEMBER"]
                | Literal["EITHER"]
                | Literal["OWNED_PATHS"]
                | None
                | Unset,
                data,
            )

        team_match = _parse_team_match(d.pop("team_match", UNSET))

        rule_definition_view = cls(
            created_at=created_at,
            effective_applicability=effective_applicability,
            key=key,
            languages=languages,
            locked=locked,
            mode=mode,
            path_globs=path_globs,
            scope=scope,
            source=source,
            text=text,
            updated_at=updated_at,
            applicability=applicability,
            id=id,
            prevention=prevention,
            revision=revision,
            team_match=team_match,
        )

        rule_definition_view.additional_properties = d
        return rule_definition_view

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
