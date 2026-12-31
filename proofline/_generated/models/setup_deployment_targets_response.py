from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.setup_finish_evaluation import SetupFinishEvaluation
    from ..models.setup_repository_deployment_target import SetupRepositoryDeploymentTarget


T = TypeVar("T", bound="SetupDeploymentTargetsResponse")


@_attrs_define
class SetupDeploymentTargetsResponse:
    """
    Attributes:
        finish (SetupFinishEvaluation): Authoritative server-side setup completion verdict.
        targets (list[SetupRepositoryDeploymentTarget]):
        finished_as (Literal['aws_inventory_declined'] | Literal['cloud_later'] | Literal['deployments_only'] |
            Literal['mixed_hosting'] | Literal['supported_cloud'] | Literal['unsupported_host_or_none'] | None | Unset):
            Server-evaluated setup completion kind, or null while setup is
             unfinished or on an unsupported source host.
    """

    finish: SetupFinishEvaluation
    targets: list[SetupRepositoryDeploymentTarget]
    finished_as: (
        Literal["aws_inventory_declined"]
        | Literal["cloud_later"]
        | Literal["deployments_only"]
        | Literal["mixed_hosting"]
        | Literal["supported_cloud"]
        | Literal["unsupported_host_or_none"]
        | None
        | Unset
    ) = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        finish = self.finish.to_dict()

        targets = []
        for targets_item_data in self.targets:
            targets_item = targets_item_data.to_dict()
            targets.append(targets_item)

        finished_as: (
            Literal["aws_inventory_declined"]
            | Literal["cloud_later"]
            | Literal["deployments_only"]
            | Literal["mixed_hosting"]
            | Literal["supported_cloud"]
            | Literal["unsupported_host_or_none"]
            | None
            | Unset
        )
        if isinstance(self.finished_as, Unset):
            finished_as = UNSET
        else:
            finished_as = self.finished_as

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "finish": finish,
                "targets": targets,
            }
        )
        if finished_as is not UNSET:
            field_dict["finished_as"] = finished_as

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.setup_finish_evaluation import SetupFinishEvaluation  # noqa: PLC0415
        from ..models.setup_repository_deployment_target import SetupRepositoryDeploymentTarget  # noqa: PLC0415

        d = dict(src_dict)
        finish = SetupFinishEvaluation.from_dict(d.pop("finish"))

        targets = []
        _targets = d.pop("targets")
        for targets_item_data in _targets:
            targets_item = SetupRepositoryDeploymentTarget.from_dict(targets_item_data)

            targets.append(targets_item)

        def _parse_finished_as(
            data: object,
        ) -> (
            Literal["aws_inventory_declined"]
            | Literal["cloud_later"]
            | Literal["deployments_only"]
            | Literal["mixed_hosting"]
            | Literal["supported_cloud"]
            | Literal["unsupported_host_or_none"]
            | None
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not (type(data) is str and data == "supported_cloud"):
                    raise TypeError()
                componentsschemas_setup_finished_as_type_0 = cast(Literal["supported_cloud"], data)
                if componentsschemas_setup_finished_as_type_0 != "supported_cloud":
                    raise ValueError(
                        f"/components/schemas/SetupFinishedAs_type_0 must match const 'supported_cloud', got '{componentsschemas_setup_finished_as_type_0}'"
                    )
                return componentsschemas_setup_finished_as_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "aws_inventory_declined"):
                    raise TypeError()
                componentsschemas_setup_finished_as_type_1 = cast(
                    Literal["aws_inventory_declined"], data
                )
                if componentsschemas_setup_finished_as_type_1 != "aws_inventory_declined":
                    raise ValueError(
                        f"/components/schemas/SetupFinishedAs_type_1 must match const 'aws_inventory_declined', got '{componentsschemas_setup_finished_as_type_1}'"
                    )
                return componentsschemas_setup_finished_as_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "mixed_hosting"):
                    raise TypeError()
                componentsschemas_setup_finished_as_type_2 = cast(Literal["mixed_hosting"], data)
                if componentsschemas_setup_finished_as_type_2 != "mixed_hosting":
                    raise ValueError(
                        f"/components/schemas/SetupFinishedAs_type_2 must match const 'mixed_hosting', got '{componentsschemas_setup_finished_as_type_2}'"
                    )
                return componentsschemas_setup_finished_as_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "unsupported_host_or_none"):
                    raise TypeError()
                componentsschemas_setup_finished_as_type_3 = cast(
                    Literal["unsupported_host_or_none"], data
                )
                if componentsschemas_setup_finished_as_type_3 != "unsupported_host_or_none":
                    raise ValueError(
                        f"/components/schemas/SetupFinishedAs_type_3 must match const 'unsupported_host_or_none', got '{componentsschemas_setup_finished_as_type_3}'"
                    )
                return componentsschemas_setup_finished_as_type_3
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "cloud_later"):
                    raise TypeError()
                componentsschemas_setup_finished_as_type_4 = cast(Literal["cloud_later"], data)
                if componentsschemas_setup_finished_as_type_4 != "cloud_later":
                    raise ValueError(
                        f"/components/schemas/SetupFinishedAs_type_4 must match const 'cloud_later', got '{componentsschemas_setup_finished_as_type_4}'"
                    )
                return componentsschemas_setup_finished_as_type_4
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "deployments_only"):
                    raise TypeError()
                componentsschemas_setup_finished_as_type_5 = cast(Literal["deployments_only"], data)
                if componentsschemas_setup_finished_as_type_5 != "deployments_only":
                    raise ValueError(
                        f"/components/schemas/SetupFinishedAs_type_5 must match const 'deployments_only', got '{componentsschemas_setup_finished_as_type_5}'"
                    )
                return componentsschemas_setup_finished_as_type_5
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                Literal["aws_inventory_declined"]
                | Literal["cloud_later"]
                | Literal["deployments_only"]
                | Literal["mixed_hosting"]
                | Literal["supported_cloud"]
                | Literal["unsupported_host_or_none"]
                | None
                | Unset,
                data,
            )

        finished_as = _parse_finished_as(d.pop("finished_as", UNSET))

        setup_deployment_targets_response = cls(
            finish=finish,
            targets=targets,
            finished_as=finished_as,
        )

        setup_deployment_targets_response.additional_properties = d
        return setup_deployment_targets_response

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
