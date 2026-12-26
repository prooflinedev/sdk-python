from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="JanitorAsking")


@_attrs_define
class JanitorAsking:
    """Who is asked about a larger change, and for how long an answer counts.
    Anyone with write access to the repository may answer.

       Attributes:
           always (bool | Unset): Ask before every change, however small and well checked. Default: False.
           automatic_proof (Literal['same_program'] | Literal['tests_may_miss'] | Literal['tests_would_notice'] |
               Literal['unproven'] | Unset): How well a change was checked. Ordered from weakest to strongest. Default:
               'tests_would_notice'.
           expires_days (int | Unset):  Default: 7.
           mention_people (bool | Unset): Mention the people who changed the code most. Default: True.
           slack (bool | Unset): Post to the organization's Slack channel as well as the console. Default: True.
    """

    always: bool | Unset = False
    automatic_proof: (
        Literal["same_program"]
        | Literal["tests_may_miss"]
        | Literal["tests_would_notice"]
        | Literal["unproven"]
        | Unset
    ) = "tests_would_notice"
    expires_days: int | Unset = 7
    mention_people: bool | Unset = True
    slack: bool | Unset = True
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        always = self.always

        automatic_proof: (
            Literal["same_program"]
            | Literal["tests_may_miss"]
            | Literal["tests_would_notice"]
            | Literal["unproven"]
            | Unset
        )
        if isinstance(self.automatic_proof, Unset):
            automatic_proof = UNSET
        else:
            automatic_proof = self.automatic_proof

        expires_days = self.expires_days

        mention_people = self.mention_people

        slack = self.slack

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if always is not UNSET:
            field_dict["always"] = always
        if automatic_proof is not UNSET:
            field_dict["automatic_proof"] = automatic_proof
        if expires_days is not UNSET:
            field_dict["expires_days"] = expires_days
        if mention_people is not UNSET:
            field_dict["mention_people"] = mention_people
        if slack is not UNSET:
            field_dict["slack"] = slack

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        always = d.pop("always", UNSET)

        def _parse_automatic_proof(
            data: object,
        ) -> (
            Literal["same_program"]
            | Literal["tests_may_miss"]
            | Literal["tests_would_notice"]
            | Literal["unproven"]
            | Unset
        ):
            if isinstance(data, Unset):
                return data
            try:
                if not (type(data) is str and data == "unproven"):
                    raise TypeError()
                componentsschemas_janitor_proof_level_type_0 = cast(Literal["unproven"], data)
                if componentsschemas_janitor_proof_level_type_0 != "unproven":
                    raise ValueError(
                        f"/components/schemas/JanitorProofLevel_type_0 must match const 'unproven', got '{componentsschemas_janitor_proof_level_type_0}'"
                    )
                return componentsschemas_janitor_proof_level_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "tests_may_miss"):
                    raise TypeError()
                componentsschemas_janitor_proof_level_type_1 = cast(Literal["tests_may_miss"], data)
                if componentsschemas_janitor_proof_level_type_1 != "tests_may_miss":
                    raise ValueError(
                        f"/components/schemas/JanitorProofLevel_type_1 must match const 'tests_may_miss', got '{componentsschemas_janitor_proof_level_type_1}'"
                    )
                return componentsschemas_janitor_proof_level_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "tests_would_notice"):
                    raise TypeError()
                componentsschemas_janitor_proof_level_type_2 = cast(
                    Literal["tests_would_notice"], data
                )
                if componentsschemas_janitor_proof_level_type_2 != "tests_would_notice":
                    raise ValueError(
                        f"/components/schemas/JanitorProofLevel_type_2 must match const 'tests_would_notice', got '{componentsschemas_janitor_proof_level_type_2}'"
                    )
                return componentsschemas_janitor_proof_level_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "same_program"):
                raise TypeError()
            componentsschemas_janitor_proof_level_type_3 = cast(Literal["same_program"], data)
            if componentsschemas_janitor_proof_level_type_3 != "same_program":
                raise ValueError(
                    f"/components/schemas/JanitorProofLevel_type_3 must match const 'same_program', got '{componentsschemas_janitor_proof_level_type_3}'"
                )
            return componentsschemas_janitor_proof_level_type_3

        automatic_proof = _parse_automatic_proof(d.pop("automatic_proof", UNSET))

        expires_days = d.pop("expires_days", UNSET)

        mention_people = d.pop("mention_people", UNSET)

        slack = d.pop("slack", UNSET)

        janitor_asking = cls(
            always=always,
            automatic_proof=automatic_proof,
            expires_days=expires_days,
            mention_people=mention_people,
            slack=slack,
        )

        janitor_asking.additional_properties = d
        return janitor_asking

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
