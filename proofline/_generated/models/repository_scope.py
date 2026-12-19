from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.participation import Participation
from ..types import UNSET, Unset

T = TypeVar("T", bound="RepositoryScope")


@_attrs_define
class RepositoryScope:
    """One linked repository and the GitHub Environments it contributes to this
    Proofline environment.

    Discovery answers what a repository declares; it never answers which of
    those names is a deployment target of *this* environment. A repository that
    opens a preview GitHub Environment per pull request declares hundreds that
    are real and irrelevant, so the selection is operator input, checked against
    the discovered candidates when it is written.

    It is deliberately not re-derived at setup time: the allowlist survives the
    repository gaining and losing GitHub Environments, and only an explicit
    change here may move it.

       Attributes:
           github_environment_names (list[str]): Exact GitHub Environment names, each one the repository declares.
                Required for DELIVERY rows: an empty selection is a configuration gap,
                reported with the candidates to choose from, and never read as "every
                environment" -- unless `workflow_only` declares the gap closed. A
                `CODE_ONLY` row watches nothing and may select nothing; any names it
                does select must still be real.
           repository_id (UUID):
           participation (Participation | Unset): How a linked repository participates in an environment. `DELIVERY`
                covers the selected GitHub Environments and requires a non-empty
                selection. `CODE_ONLY` keeps the
                repository readable for review context at pinned SHAs, derives no source,
                raises no setup blocker, and may select nothing. Default: Participation.DELIVERY.
           workflow_only (bool | Unset): This repository has no GitHub Environment to key deployment coverage
                off of: an explicit operator declaration, never inferred,
                that an empty `github_environment_names` is the answer rather than an
                unmade choice. Valid only with DELIVERY and an empty selection;
                mirrors `delivery_targets.github_actions_workflow_only` one layer up. Default: False.
    """

    github_environment_names: list[str]
    repository_id: UUID
    participation: Participation | Unset = Participation.DELIVERY
    workflow_only: bool | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        github_environment_names = self.github_environment_names

        repository_id = str(self.repository_id)

        participation: str | Unset = UNSET
        if not isinstance(self.participation, Unset):
            participation = self.participation.value

        workflow_only = self.workflow_only

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "github_environment_names": github_environment_names,
                "repository_id": repository_id,
            }
        )
        if participation is not UNSET:
            field_dict["participation"] = participation
        if workflow_only is not UNSET:
            field_dict["workflow_only"] = workflow_only

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        github_environment_names = cast(list[str], d.pop("github_environment_names"))

        repository_id = UUID(d.pop("repository_id"))

        _participation = d.pop("participation", UNSET)
        participation: Participation | Unset
        if isinstance(_participation, Unset):
            participation = UNSET
        else:
            participation = Participation(_participation)

        workflow_only = d.pop("workflow_only", UNSET)

        repository_scope = cls(
            github_environment_names=github_environment_names,
            repository_id=repository_id,
            participation=participation,
            workflow_only=workflow_only,
        )

        repository_scope.additional_properties = d
        return repository_scope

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
