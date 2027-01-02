from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.onboarding_checks import OnboardingChecks
from ..models.onboarding_risk_domain_mode import OnboardingRiskDomainMode
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.onboarding_cloud import OnboardingCloud
    from ..models.review_focus import ReviewFocus


T = TypeVar("T", bound="OnboardingEnvironmentDraft")


@_attrs_define
class OnboardingEnvironmentDraft:
    """
    Attributes:
        display_name (str):
        external_key (str):
        id (UUID):
        repository_id (UUID):
        checks (None | OnboardingChecks | Unset):
        cloud (None | OnboardingCloud | Unset): What cloud evidence this environment reads. Absent until the question
             is answered; present and empty is the answer "none".
        deferred (bool | Unset):  Default: False.
        delivery (Literal['AWS_AMPLIFY'] | Literal['AWS_CODEDEPLOY'] | Literal['AWS_CODEPIPELINE'] |
            Literal['CLOUD_BUILD'] | Literal['CLOUDFLARE'] | Literal['GITHUB_ACTIONS'] | Literal['UNREAD'] |
            Literal['VERCEL'] | None | Unset): What delivers this environment. Absent reads as GitHub Actions, which
             every draft written before the question existed meant.
        github_environment_name (None | str | Unset): The GitHub environment this draft selects, or null for a draft
            without one. Empty when the caller cannot read the repository. A save that sends it back empty keeps the stored
            name.
        protection_deferred (bool | Unset):  Default: False.
        review_focus (ReviewFocus | Unset): Explicit owner choices; absent settings preserve full coverage.
        risk_domain_mode (None | OnboardingRiskDomainMode | Unset):
        workflow_only (bool | Unset): The administrator declared that this GitHub Actions workflow uses no GitHub
            environment. Mutually exclusive with `github_environment_name`. Default: False.
    """

    display_name: str
    external_key: str
    id: UUID
    repository_id: UUID
    checks: None | OnboardingChecks | Unset = UNSET
    cloud: None | OnboardingCloud | Unset = UNSET
    deferred: bool | Unset = False
    delivery: (
        Literal["AWS_AMPLIFY"]
        | Literal["AWS_CODEDEPLOY"]
        | Literal["AWS_CODEPIPELINE"]
        | Literal["CLOUD_BUILD"]
        | Literal["CLOUDFLARE"]
        | Literal["GITHUB_ACTIONS"]
        | Literal["UNREAD"]
        | Literal["VERCEL"]
        | None
        | Unset
    ) = UNSET
    github_environment_name: None | str | Unset = UNSET
    protection_deferred: bool | Unset = False
    review_focus: ReviewFocus | Unset = UNSET
    risk_domain_mode: None | OnboardingRiskDomainMode | Unset = UNSET
    workflow_only: bool | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.onboarding_cloud import OnboardingCloud  # noqa: PLC0415

        display_name = self.display_name

        external_key = self.external_key

        id = str(self.id)

        repository_id = str(self.repository_id)

        checks: None | str | Unset
        if isinstance(self.checks, Unset):
            checks = UNSET
        elif isinstance(self.checks, OnboardingChecks):
            checks = self.checks.value
        else:
            checks = self.checks

        cloud: dict[str, Any] | None | Unset
        if isinstance(self.cloud, Unset):
            cloud = UNSET
        elif isinstance(self.cloud, OnboardingCloud):
            cloud = self.cloud.to_dict()
        else:
            cloud = self.cloud

        deferred = self.deferred

        delivery: (
            Literal["AWS_AMPLIFY"]
            | Literal["AWS_CODEDEPLOY"]
            | Literal["AWS_CODEPIPELINE"]
            | Literal["CLOUD_BUILD"]
            | Literal["CLOUDFLARE"]
            | Literal["GITHUB_ACTIONS"]
            | Literal["UNREAD"]
            | Literal["VERCEL"]
            | None
            | Unset
        )
        if isinstance(self.delivery, Unset):
            delivery = UNSET
        else:
            delivery = self.delivery

        github_environment_name: None | str | Unset
        if isinstance(self.github_environment_name, Unset):
            github_environment_name = UNSET
        else:
            github_environment_name = self.github_environment_name

        protection_deferred = self.protection_deferred

        review_focus: dict[str, Any] | Unset = UNSET
        if not isinstance(self.review_focus, Unset):
            review_focus = self.review_focus.to_dict()

        risk_domain_mode: None | str | Unset
        if isinstance(self.risk_domain_mode, Unset):
            risk_domain_mode = UNSET
        elif isinstance(self.risk_domain_mode, OnboardingRiskDomainMode):
            risk_domain_mode = self.risk_domain_mode.value
        else:
            risk_domain_mode = self.risk_domain_mode

        workflow_only = self.workflow_only

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "display_name": display_name,
                "external_key": external_key,
                "id": id,
                "repository_id": repository_id,
            }
        )
        if checks is not UNSET:
            field_dict["checks"] = checks
        if cloud is not UNSET:
            field_dict["cloud"] = cloud
        if deferred is not UNSET:
            field_dict["deferred"] = deferred
        if delivery is not UNSET:
            field_dict["delivery"] = delivery
        if github_environment_name is not UNSET:
            field_dict["github_environment_name"] = github_environment_name
        if protection_deferred is not UNSET:
            field_dict["protection_deferred"] = protection_deferred
        if review_focus is not UNSET:
            field_dict["review_focus"] = review_focus
        if risk_domain_mode is not UNSET:
            field_dict["risk_domain_mode"] = risk_domain_mode
        if workflow_only is not UNSET:
            field_dict["workflow_only"] = workflow_only

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.onboarding_cloud import OnboardingCloud  # noqa: PLC0415
        from ..models.review_focus import ReviewFocus  # noqa: PLC0415

        d = dict(src_dict)
        display_name = d.pop("display_name")

        external_key = d.pop("external_key")

        id = UUID(d.pop("id"))

        repository_id = UUID(d.pop("repository_id"))

        def _parse_checks(data: object) -> None | OnboardingChecks | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                checks_type_0 = OnboardingChecks(data)

                return checks_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | OnboardingChecks | Unset, data)

        checks = _parse_checks(d.pop("checks", UNSET))

        def _parse_cloud(data: object) -> None | OnboardingCloud | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                cloud_type_0 = OnboardingCloud.from_dict(data)

                return cloud_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | OnboardingCloud | Unset, data)

        cloud = _parse_cloud(d.pop("cloud", UNSET))

        deferred = d.pop("deferred", UNSET)

        def _parse_delivery(
            data: object,
        ) -> (
            Literal["AWS_AMPLIFY"]
            | Literal["AWS_CODEDEPLOY"]
            | Literal["AWS_CODEPIPELINE"]
            | Literal["CLOUD_BUILD"]
            | Literal["CLOUDFLARE"]
            | Literal["GITHUB_ACTIONS"]
            | Literal["UNREAD"]
            | Literal["VERCEL"]
            | None
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not (type(data) is str and data == "GITHUB_ACTIONS"):
                    raise TypeError()
                componentsschemas_delivery_mechanism_type_0 = cast(Literal["GITHUB_ACTIONS"], data)
                if componentsschemas_delivery_mechanism_type_0 != "GITHUB_ACTIONS":
                    raise ValueError(
                        f"/components/schemas/DeliveryMechanism_type_0 must match const 'GITHUB_ACTIONS', got '{componentsschemas_delivery_mechanism_type_0}'"
                    )
                return componentsschemas_delivery_mechanism_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "CLOUD_BUILD"):
                    raise TypeError()
                componentsschemas_delivery_mechanism_type_1 = cast(Literal["CLOUD_BUILD"], data)
                if componentsschemas_delivery_mechanism_type_1 != "CLOUD_BUILD":
                    raise ValueError(
                        f"/components/schemas/DeliveryMechanism_type_1 must match const 'CLOUD_BUILD', got '{componentsschemas_delivery_mechanism_type_1}'"
                    )
                return componentsschemas_delivery_mechanism_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "AWS_CODEPIPELINE"):
                    raise TypeError()
                componentsschemas_delivery_mechanism_type_2 = cast(
                    Literal["AWS_CODEPIPELINE"], data
                )
                if componentsschemas_delivery_mechanism_type_2 != "AWS_CODEPIPELINE":
                    raise ValueError(
                        f"/components/schemas/DeliveryMechanism_type_2 must match const 'AWS_CODEPIPELINE', got '{componentsschemas_delivery_mechanism_type_2}'"
                    )
                return componentsschemas_delivery_mechanism_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "AWS_CODEDEPLOY"):
                    raise TypeError()
                componentsschemas_delivery_mechanism_type_3 = cast(Literal["AWS_CODEDEPLOY"], data)
                if componentsschemas_delivery_mechanism_type_3 != "AWS_CODEDEPLOY":
                    raise ValueError(
                        f"/components/schemas/DeliveryMechanism_type_3 must match const 'AWS_CODEDEPLOY', got '{componentsschemas_delivery_mechanism_type_3}'"
                    )
                return componentsschemas_delivery_mechanism_type_3
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "AWS_AMPLIFY"):
                    raise TypeError()
                componentsschemas_delivery_mechanism_type_4 = cast(Literal["AWS_AMPLIFY"], data)
                if componentsschemas_delivery_mechanism_type_4 != "AWS_AMPLIFY":
                    raise ValueError(
                        f"/components/schemas/DeliveryMechanism_type_4 must match const 'AWS_AMPLIFY', got '{componentsschemas_delivery_mechanism_type_4}'"
                    )
                return componentsschemas_delivery_mechanism_type_4
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "VERCEL"):
                    raise TypeError()
                componentsschemas_delivery_mechanism_type_5 = cast(Literal["VERCEL"], data)
                if componentsschemas_delivery_mechanism_type_5 != "VERCEL":
                    raise ValueError(
                        f"/components/schemas/DeliveryMechanism_type_5 must match const 'VERCEL', got '{componentsschemas_delivery_mechanism_type_5}'"
                    )
                return componentsschemas_delivery_mechanism_type_5
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "CLOUDFLARE"):
                    raise TypeError()
                componentsschemas_delivery_mechanism_type_6 = cast(Literal["CLOUDFLARE"], data)
                if componentsschemas_delivery_mechanism_type_6 != "CLOUDFLARE":
                    raise ValueError(
                        f"/components/schemas/DeliveryMechanism_type_6 must match const 'CLOUDFLARE', got '{componentsschemas_delivery_mechanism_type_6}'"
                    )
                return componentsschemas_delivery_mechanism_type_6
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "UNREAD"):
                    raise TypeError()
                componentsschemas_delivery_mechanism_type_7 = cast(Literal["UNREAD"], data)
                if componentsschemas_delivery_mechanism_type_7 != "UNREAD":
                    raise ValueError(
                        f"/components/schemas/DeliveryMechanism_type_7 must match const 'UNREAD', got '{componentsschemas_delivery_mechanism_type_7}'"
                    )
                return componentsschemas_delivery_mechanism_type_7
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                Literal["AWS_AMPLIFY"]
                | Literal["AWS_CODEDEPLOY"]
                | Literal["AWS_CODEPIPELINE"]
                | Literal["CLOUD_BUILD"]
                | Literal["CLOUDFLARE"]
                | Literal["GITHUB_ACTIONS"]
                | Literal["UNREAD"]
                | Literal["VERCEL"]
                | None
                | Unset,
                data,
            )

        delivery = _parse_delivery(d.pop("delivery", UNSET))

        def _parse_github_environment_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        github_environment_name = _parse_github_environment_name(
            d.pop("github_environment_name", UNSET)
        )

        protection_deferred = d.pop("protection_deferred", UNSET)

        _review_focus = d.pop("review_focus", UNSET)
        review_focus: ReviewFocus | Unset
        if isinstance(_review_focus, Unset):
            review_focus = UNSET
        else:
            review_focus = ReviewFocus.from_dict(_review_focus)

        def _parse_risk_domain_mode(data: object) -> None | OnboardingRiskDomainMode | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                risk_domain_mode_type_0 = OnboardingRiskDomainMode(data)

                return risk_domain_mode_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | OnboardingRiskDomainMode | Unset, data)

        risk_domain_mode = _parse_risk_domain_mode(d.pop("risk_domain_mode", UNSET))

        workflow_only = d.pop("workflow_only", UNSET)

        onboarding_environment_draft = cls(
            display_name=display_name,
            external_key=external_key,
            id=id,
            repository_id=repository_id,
            checks=checks,
            cloud=cloud,
            deferred=deferred,
            delivery=delivery,
            github_environment_name=github_environment_name,
            protection_deferred=protection_deferred,
            review_focus=review_focus,
            risk_domain_mode=risk_domain_mode,
            workflow_only=workflow_only,
        )

        onboarding_environment_draft.additional_properties = d
        return onboarding_environment_draft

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
