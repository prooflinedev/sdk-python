from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

from ..models.rule_applicability import RuleApplicability
from ..models.rule_mode import RuleMode
from ..types import UNSET, Unset

T = TypeVar("T", bound="RuleInput")


@_attrs_define
class RuleInput:
    """
    Attributes:
        applicability (None | RuleApplicability | Unset): Omitted, the rule resolves from its conditions.
        languages (list[str] | Unset):
        mode (RuleMode | Unset):  Default: RuleMode.APPLY.
        path_globs (list[str] | Unset):
        team_match (Literal['AUTHOR_MEMBER'] | Literal['EITHER'] | Literal['OWNED_PATHS'] | None | Unset): Team rules
            only. A new team rule without one matches by author
             membership, and an edit without one keeps the current match.
        text (str | Unset):  Default: ''.
    """

    applicability: None | RuleApplicability | Unset = UNSET
    languages: list[str] | Unset = UNSET
    mode: RuleMode | Unset = RuleMode.APPLY
    path_globs: list[str] | Unset = UNSET
    team_match: (
        Literal["AUTHOR_MEMBER"] | Literal["EITHER"] | Literal["OWNED_PATHS"] | None | Unset
    ) = UNSET
    text: str | Unset = ""

    def to_dict(self) -> dict[str, Any]:
        applicability: None | str | Unset
        if isinstance(self.applicability, Unset):
            applicability = UNSET
        elif isinstance(self.applicability, RuleApplicability):
            applicability = self.applicability.value
        else:
            applicability = self.applicability

        languages: list[str] | Unset = UNSET
        if not isinstance(self.languages, Unset):
            languages = self.languages

        mode: str | Unset = UNSET
        if not isinstance(self.mode, Unset):
            mode = self.mode.value

        path_globs: list[str] | Unset = UNSET
        if not isinstance(self.path_globs, Unset):
            path_globs = self.path_globs

        team_match: (
            Literal["AUTHOR_MEMBER"] | Literal["EITHER"] | Literal["OWNED_PATHS"] | None | Unset
        )
        if isinstance(self.team_match, Unset):
            team_match = UNSET
        else:
            team_match = self.team_match

        text = self.text

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if applicability is not UNSET:
            field_dict["applicability"] = applicability
        if languages is not UNSET:
            field_dict["languages"] = languages
        if mode is not UNSET:
            field_dict["mode"] = mode
        if path_globs is not UNSET:
            field_dict["path_globs"] = path_globs
        if team_match is not UNSET:
            field_dict["team_match"] = team_match
        if text is not UNSET:
            field_dict["text"] = text

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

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

        languages = cast(list[str], d.pop("languages", UNSET))

        _mode = d.pop("mode", UNSET)
        mode: RuleMode | Unset
        if isinstance(_mode, Unset):
            mode = UNSET
        else:
            mode = RuleMode(_mode)

        path_globs = cast(list[str], d.pop("path_globs", UNSET))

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

        text = d.pop("text", UNSET)

        rule_input = cls(
            applicability=applicability,
            languages=languages,
            mode=mode,
            path_globs=path_globs,
            team_match=team_match,
            text=text,
        )

        return rule_input
