from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.janitor_test_policy import JanitorTestPolicy


T = TypeVar("T", bound="JanitorJudgeSettings")


@_attrs_define
class JanitorJudgeSettings:
    """Judging tests by the team's policy ([`crate::judge`]). It is off until an
    administrator turns it on, because it spends credits on every pass. What it
    proposes always asks a person, whatever [`KindRule`] says.

       Attributes:
           also (list[str] | Unset): Paths where tests of access, permissions and secrets may be judged too.
           credits_ (int | Unset): The most credits one pass may spend on it. Default: 200.
           on (bool | Unset):  Default: False.
           policy (list[JanitorTestPolicy] | Unset): The sentences that decide whether a test stays. Without one, nothing
               is
                judged.
    """

    also: list[str] | Unset = UNSET
    credits_: int | Unset = 200
    on: bool | Unset = False
    policy: list[JanitorTestPolicy] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        also: list[str] | Unset = UNSET
        if not isinstance(self.also, Unset):
            also = self.also

        credits_ = self.credits_

        on = self.on

        policy: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.policy, Unset):
            policy = []
            for policy_item_data in self.policy:
                policy_item = policy_item_data.to_dict()
                policy.append(policy_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if also is not UNSET:
            field_dict["also"] = also
        if credits_ is not UNSET:
            field_dict["credits"] = credits_
        if on is not UNSET:
            field_dict["on"] = on
        if policy is not UNSET:
            field_dict["policy"] = policy

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.janitor_test_policy import JanitorTestPolicy  # noqa: PLC0415

        d = dict(src_dict)
        also = cast(list[str], d.pop("also", UNSET))

        credits_ = d.pop("credits", UNSET)

        on = d.pop("on", UNSET)

        _policy = d.pop("policy", UNSET)
        policy: list[JanitorTestPolicy] | Unset = UNSET
        if _policy is not UNSET:
            policy = []
            for policy_item_data in _policy:
                policy_item = JanitorTestPolicy.from_dict(policy_item_data)

                policy.append(policy_item)

        janitor_judge_settings = cls(
            also=also,
            credits_=credits_,
            on=on,
            policy=policy,
        )

        janitor_judge_settings.additional_properties = d
        return janitor_judge_settings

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
