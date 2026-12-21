from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.action_target_type_0 import ActionTargetType0
from ..types import UNSET, Unset

T = TypeVar("T", bound="BlockerAction")


@_attrs_define
class BlockerAction:
    """One action: an in-app target or an external URL, never both.

    Attributes:
        label (str):
        environment_key (None | str | Unset):
        external_url (None | str | Unset):
        target (ActionTargetType0 | Literal['DISCOVERY'] | Literal['ENVIRONMENT'] | Literal['ENVIRONMENT_REPOSITORIES']
            | Literal['ENVIRONMENT_SETUP'] | Literal['ENVIRONMENTS'] | Literal['SEATS'] | None | Unset):
    """

    label: str
    environment_key: None | str | Unset = UNSET
    external_url: None | str | Unset = UNSET
    target: (
        ActionTargetType0
        | Literal["DISCOVERY"]
        | Literal["ENVIRONMENT"]
        | Literal["ENVIRONMENT_REPOSITORIES"]
        | Literal["ENVIRONMENT_SETUP"]
        | Literal["ENVIRONMENTS"]
        | Literal["SEATS"]
        | None
        | Unset
    ) = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        label = self.label

        environment_key: None | str | Unset
        if isinstance(self.environment_key, Unset):
            environment_key = UNSET
        else:
            environment_key = self.environment_key

        external_url: None | str | Unset
        if isinstance(self.external_url, Unset):
            external_url = UNSET
        else:
            external_url = self.external_url

        target: (
            Literal["DISCOVERY"]
            | Literal["ENVIRONMENT"]
            | Literal["ENVIRONMENT_REPOSITORIES"]
            | Literal["ENVIRONMENT_SETUP"]
            | Literal["ENVIRONMENTS"]
            | Literal["SEATS"]
            | None
            | str
            | Unset
        )
        if isinstance(self.target, Unset):
            target = UNSET
        elif isinstance(self.target, ActionTargetType0):
            target = self.target.value
        else:
            target = self.target

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "label": label,
            }
        )
        if environment_key is not UNSET:
            field_dict["environment_key"] = environment_key
        if external_url is not UNSET:
            field_dict["external_url"] = external_url
        if target is not UNSET:
            field_dict["target"] = target

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        label = d.pop("label")

        def _parse_environment_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        environment_key = _parse_environment_key(d.pop("environment_key", UNSET))

        def _parse_external_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        external_url = _parse_external_url(d.pop("external_url", UNSET))

        def _parse_target(
            data: object,
        ) -> (
            ActionTargetType0
            | Literal["DISCOVERY"]
            | Literal["ENVIRONMENT"]
            | Literal["ENVIRONMENT_REPOSITORIES"]
            | Literal["ENVIRONMENT_SETUP"]
            | Literal["ENVIRONMENTS"]
            | Literal["SEATS"]
            | None
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_action_target_type_0 = ActionTargetType0(data)

                return componentsschemas_action_target_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "DISCOVERY"):
                    raise TypeError()
                componentsschemas_action_target_type_1 = cast(Literal["DISCOVERY"], data)
                if componentsschemas_action_target_type_1 != "DISCOVERY":
                    raise ValueError(
                        f"/components/schemas/ActionTarget_type_1 must match const 'DISCOVERY', got '{componentsschemas_action_target_type_1}'"
                    )
                return componentsschemas_action_target_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "ENVIRONMENT"):
                    raise TypeError()
                componentsschemas_action_target_type_2 = cast(Literal["ENVIRONMENT"], data)
                if componentsschemas_action_target_type_2 != "ENVIRONMENT":
                    raise ValueError(
                        f"/components/schemas/ActionTarget_type_2 must match const 'ENVIRONMENT', got '{componentsschemas_action_target_type_2}'"
                    )
                return componentsschemas_action_target_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "ENVIRONMENT_SETUP"):
                    raise TypeError()
                componentsschemas_action_target_type_3 = cast(Literal["ENVIRONMENT_SETUP"], data)
                if componentsschemas_action_target_type_3 != "ENVIRONMENT_SETUP":
                    raise ValueError(
                        f"/components/schemas/ActionTarget_type_3 must match const 'ENVIRONMENT_SETUP', got '{componentsschemas_action_target_type_3}'"
                    )
                return componentsschemas_action_target_type_3
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "ENVIRONMENTS"):
                    raise TypeError()
                componentsschemas_action_target_type_4 = cast(Literal["ENVIRONMENTS"], data)
                if componentsschemas_action_target_type_4 != "ENVIRONMENTS":
                    raise ValueError(
                        f"/components/schemas/ActionTarget_type_4 must match const 'ENVIRONMENTS', got '{componentsschemas_action_target_type_4}'"
                    )
                return componentsschemas_action_target_type_4
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "ENVIRONMENT_REPOSITORIES"):
                    raise TypeError()
                componentsschemas_action_target_type_5 = cast(
                    Literal["ENVIRONMENT_REPOSITORIES"], data
                )
                if componentsschemas_action_target_type_5 != "ENVIRONMENT_REPOSITORIES":
                    raise ValueError(
                        f"/components/schemas/ActionTarget_type_5 must match const 'ENVIRONMENT_REPOSITORIES', got '{componentsschemas_action_target_type_5}'"
                    )
                return componentsschemas_action_target_type_5
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "SEATS"):
                    raise TypeError()
                componentsschemas_action_target_type_6 = cast(Literal["SEATS"], data)
                if componentsschemas_action_target_type_6 != "SEATS":
                    raise ValueError(
                        f"/components/schemas/ActionTarget_type_6 must match const 'SEATS', got '{componentsschemas_action_target_type_6}'"
                    )
                return componentsschemas_action_target_type_6
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                ActionTargetType0
                | Literal["DISCOVERY"]
                | Literal["ENVIRONMENT"]
                | Literal["ENVIRONMENT_REPOSITORIES"]
                | Literal["ENVIRONMENT_SETUP"]
                | Literal["ENVIRONMENTS"]
                | Literal["SEATS"]
                | None
                | Unset,
                data,
            )

        target = _parse_target(d.pop("target", UNSET))

        blocker_action = cls(
            label=label,
            environment_key=environment_key,
            external_url=external_url,
            target=target,
        )

        blocker_action.additional_properties = d
        return blocker_action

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
