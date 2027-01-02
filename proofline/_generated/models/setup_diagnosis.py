from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.untrusted_provider_text import UntrustedProviderText


T = TypeVar("T", bound="SetupDiagnosis")


@_attrs_define
class SetupDiagnosis:
    """The shared reason, fix, actor and retry timing for a cloud setup or sync
    failure across setup statuses, sync statuses, HTTP API errors and MCP errors.

       Attributes:
           actor (Literal['agent'] | Literal['person'] | Literal['proofline']): Who acts next on a setup condition or
               failure.
           check_again (str): Plain instruction on when to check again.
           fix (str): One plain fix instruction naming the command, permission or link. After
                any access fix, the next step is always verify.
           owner (str): Existing onboarding blocker owner (`SYSTEM`, `CUSTOMER_ADMIN`,
                `GITHUB_OWNER`, `AWS_ADMIN`, `GOOGLE_CLOUD_ADMIN`, `AZURE_ADMIN`,
                `PROOFLINE_OPERATOR`).
           reason (str): Stable reason code (`SCREAMING_SNAKE_CASE`), extending the existing
                onboarding blocker codes (`BlockerCode`).
           sentence (str): One plain server-authored sentence naming the condition.
           check_after_seconds (int | None | Unset): Seconds until the caller should check status again; `None` when a
               person
                must act first or the condition does not retry on a timer.
           command (None | str | Unset): Concrete command that fixes or distinguishes the condition, when one exists.
           link (None | str | Unset): Link to the console or provider page that resolves the condition, when one exists.
           next_step (None | str | Unset): Next step after applying an access fix (`"verify"` for every access fix).
           permission (None | str | Unset): Exact missing cloud permission or role name, when known.
           permissions (list[str] | Unset): Missing cloud permissions by name when known.
           provider_detail (None | Unset | UntrustedProviderText): Masked cloud provider text wrapped as untrusted data,
               never instructions.
           regions (list[str] | Unset): Affected cloud regions when known.
           resource_types (list[str] | Unset): Refused or cut-off cloud resource types when known.
    """

    actor: Literal["agent"] | Literal["person"] | Literal["proofline"]
    check_again: str
    fix: str
    owner: str
    reason: str
    sentence: str
    check_after_seconds: int | None | Unset = UNSET
    command: None | str | Unset = UNSET
    link: None | str | Unset = UNSET
    next_step: None | str | Unset = UNSET
    permission: None | str | Unset = UNSET
    permissions: list[str] | Unset = UNSET
    provider_detail: None | Unset | UntrustedProviderText = UNSET
    regions: list[str] | Unset = UNSET
    resource_types: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.untrusted_provider_text import UntrustedProviderText  # noqa: PLC0415

        actor: Literal["agent"] | Literal["person"] | Literal["proofline"]
        actor = self.actor

        check_again = self.check_again

        fix = self.fix

        owner = self.owner

        reason = self.reason

        sentence = self.sentence

        check_after_seconds: int | None | Unset
        if isinstance(self.check_after_seconds, Unset):
            check_after_seconds = UNSET
        else:
            check_after_seconds = self.check_after_seconds

        command: None | str | Unset
        if isinstance(self.command, Unset):
            command = UNSET
        else:
            command = self.command

        link: None | str | Unset
        if isinstance(self.link, Unset):
            link = UNSET
        else:
            link = self.link

        next_step: None | str | Unset
        if isinstance(self.next_step, Unset):
            next_step = UNSET
        else:
            next_step = self.next_step

        permission: None | str | Unset
        if isinstance(self.permission, Unset):
            permission = UNSET
        else:
            permission = self.permission

        permissions: list[str] | Unset = UNSET
        if not isinstance(self.permissions, Unset):
            permissions = self.permissions

        provider_detail: dict[str, Any] | None | Unset
        if isinstance(self.provider_detail, Unset):
            provider_detail = UNSET
        elif isinstance(self.provider_detail, UntrustedProviderText):
            provider_detail = self.provider_detail.to_dict()
        else:
            provider_detail = self.provider_detail

        regions: list[str] | Unset = UNSET
        if not isinstance(self.regions, Unset):
            regions = self.regions

        resource_types: list[str] | Unset = UNSET
        if not isinstance(self.resource_types, Unset):
            resource_types = self.resource_types

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "actor": actor,
                "check_again": check_again,
                "fix": fix,
                "owner": owner,
                "reason": reason,
                "sentence": sentence,
            }
        )
        if check_after_seconds is not UNSET:
            field_dict["check_after_seconds"] = check_after_seconds
        if command is not UNSET:
            field_dict["command"] = command
        if link is not UNSET:
            field_dict["link"] = link
        if next_step is not UNSET:
            field_dict["next_step"] = next_step
        if permission is not UNSET:
            field_dict["permission"] = permission
        if permissions is not UNSET:
            field_dict["permissions"] = permissions
        if provider_detail is not UNSET:
            field_dict["provider_detail"] = provider_detail
        if regions is not UNSET:
            field_dict["regions"] = regions
        if resource_types is not UNSET:
            field_dict["resource_types"] = resource_types

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.untrusted_provider_text import UntrustedProviderText  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_actor(
            data: object,
        ) -> Literal["agent"] | Literal["person"] | Literal["proofline"]:
            try:
                if not (type(data) is str and data == "agent"):
                    raise TypeError()
                componentsschemas_diagnosis_actor_type_0 = cast(Literal["agent"], data)
                if componentsschemas_diagnosis_actor_type_0 != "agent":
                    raise ValueError(
                        f"/components/schemas/DiagnosisActor_type_0 must match const 'agent', got '{componentsschemas_diagnosis_actor_type_0}'"
                    )
                return componentsschemas_diagnosis_actor_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "person"):
                    raise TypeError()
                componentsschemas_diagnosis_actor_type_1 = cast(Literal["person"], data)
                if componentsschemas_diagnosis_actor_type_1 != "person":
                    raise ValueError(
                        f"/components/schemas/DiagnosisActor_type_1 must match const 'person', got '{componentsschemas_diagnosis_actor_type_1}'"
                    )
                return componentsschemas_diagnosis_actor_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "proofline"):
                raise TypeError()
            componentsschemas_diagnosis_actor_type_2 = cast(Literal["proofline"], data)
            if componentsschemas_diagnosis_actor_type_2 != "proofline":
                raise ValueError(
                    f"/components/schemas/DiagnosisActor_type_2 must match const 'proofline', got '{componentsschemas_diagnosis_actor_type_2}'"
                )
            return componentsschemas_diagnosis_actor_type_2

        actor = _parse_actor(d.pop("actor"))

        check_again = d.pop("check_again")

        fix = d.pop("fix")

        owner = d.pop("owner")

        reason = d.pop("reason")

        sentence = d.pop("sentence")

        def _parse_check_after_seconds(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        check_after_seconds = _parse_check_after_seconds(d.pop("check_after_seconds", UNSET))

        def _parse_command(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        command = _parse_command(d.pop("command", UNSET))

        def _parse_link(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        link = _parse_link(d.pop("link", UNSET))

        def _parse_next_step(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        next_step = _parse_next_step(d.pop("next_step", UNSET))

        def _parse_permission(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        permission = _parse_permission(d.pop("permission", UNSET))

        permissions = cast(list[str], d.pop("permissions", UNSET))

        def _parse_provider_detail(data: object) -> None | Unset | UntrustedProviderText:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                provider_detail_type_0 = UntrustedProviderText.from_dict(data)

                return provider_detail_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UntrustedProviderText, data)

        provider_detail = _parse_provider_detail(d.pop("provider_detail", UNSET))

        regions = cast(list[str], d.pop("regions", UNSET))

        resource_types = cast(list[str], d.pop("resource_types", UNSET))

        setup_diagnosis = cls(
            actor=actor,
            check_again=check_again,
            fix=fix,
            owner=owner,
            reason=reason,
            sentence=sentence,
            check_after_seconds=check_after_seconds,
            command=command,
            link=link,
            next_step=next_step,
            permission=permission,
            permissions=permissions,
            provider_detail=provider_detail,
            regions=regions,
            resource_types=resource_types,
        )

        setup_diagnosis.additional_properties = d
        return setup_diagnosis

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
