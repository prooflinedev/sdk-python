from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.create_binding_request_required_substitutions import (
        CreateBindingRequestRequiredSubstitutions,
    )


T = TypeVar("T", bound="CreateBindingRequest")


@_attrs_define
class CreateBindingRequest:
    """
    Attributes:
        delivery_target_id (UUID):
        expected_revision (int):
        location (str):
        project_id (str):
        required_substitutions (CreateBindingRequestRequiredSubstitutions):
        trigger_id (UUID):
        artifact_substitution (None | str | Unset): The substitution through which each held build declares the image
             digest it deploys, such as `_IMAGE_DIGEST`. A build without a
             `sha256:` digest there is not admitted.
    """

    delivery_target_id: UUID
    expected_revision: int
    location: str
    project_id: str
    required_substitutions: CreateBindingRequestRequiredSubstitutions
    trigger_id: UUID
    artifact_substitution: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        delivery_target_id = str(self.delivery_target_id)

        expected_revision = self.expected_revision

        location = self.location

        project_id = self.project_id

        required_substitutions = self.required_substitutions.to_dict()

        trigger_id = str(self.trigger_id)

        artifact_substitution: None | str | Unset
        if isinstance(self.artifact_substitution, Unset):
            artifact_substitution = UNSET
        else:
            artifact_substitution = self.artifact_substitution

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "delivery_target_id": delivery_target_id,
                "expected_revision": expected_revision,
                "location": location,
                "project_id": project_id,
                "required_substitutions": required_substitutions,
                "trigger_id": trigger_id,
            }
        )
        if artifact_substitution is not UNSET:
            field_dict["artifact_substitution"] = artifact_substitution

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_binding_request_required_substitutions import (
            CreateBindingRequestRequiredSubstitutions,  # noqa: PLC0415
        )

        d = dict(src_dict)
        delivery_target_id = UUID(d.pop("delivery_target_id"))

        expected_revision = d.pop("expected_revision")

        location = d.pop("location")

        project_id = d.pop("project_id")

        required_substitutions = CreateBindingRequestRequiredSubstitutions.from_dict(
            d.pop("required_substitutions")
        )

        trigger_id = UUID(d.pop("trigger_id"))

        def _parse_artifact_substitution(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        artifact_substitution = _parse_artifact_substitution(d.pop("artifact_substitution", UNSET))

        create_binding_request = cls(
            delivery_target_id=delivery_target_id,
            expected_revision=expected_revision,
            location=location,
            project_id=project_id,
            required_substitutions=required_substitutions,
            trigger_id=trigger_id,
            artifact_substitution=artifact_substitution,
        )

        return create_binding_request
