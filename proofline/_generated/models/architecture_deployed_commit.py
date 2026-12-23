from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.deployment_gap_type_0 import DeploymentGapType0
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.untrusted import Untrusted


T = TypeVar("T", bound="ArchitectureDeployedCommit")


@_attrs_define
class ArchitectureDeployedCommit:
    """
    Attributes:
        readable (bool):
        repository_id (UUID):
        source (Literal['DEPLOYED'] | Literal['NOT_OBSERVED']): Where a repository's deployed commit came from.
        commit_sha (None | str | Unset):
        gap (DeploymentGapType0 | Literal['PROVIDER_IDENTITY_MISSING'] | None | Unset):
        repository_full_name (None | Unset | Untrusted):
    """

    readable: bool
    repository_id: UUID
    source: Literal["DEPLOYED"] | Literal["NOT_OBSERVED"]
    commit_sha: None | str | Unset = UNSET
    gap: DeploymentGapType0 | Literal["PROVIDER_IDENTITY_MISSING"] | None | Unset = UNSET
    repository_full_name: None | Unset | Untrusted = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.untrusted import Untrusted  # noqa: PLC0415

        readable = self.readable

        repository_id = str(self.repository_id)

        source: Literal["DEPLOYED"] | Literal["NOT_OBSERVED"]
        source = self.source

        commit_sha: None | str | Unset
        if isinstance(self.commit_sha, Unset):
            commit_sha = UNSET
        else:
            commit_sha = self.commit_sha

        gap: Literal["PROVIDER_IDENTITY_MISSING"] | None | str | Unset
        if isinstance(self.gap, Unset):
            gap = UNSET
        elif isinstance(self.gap, DeploymentGapType0):
            gap = self.gap.value
        else:
            gap = self.gap

        repository_full_name: dict[str, Any] | None | Unset
        if isinstance(self.repository_full_name, Unset):
            repository_full_name = UNSET
        elif isinstance(self.repository_full_name, Untrusted):
            repository_full_name = self.repository_full_name.to_dict()
        else:
            repository_full_name = self.repository_full_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "readable": readable,
                "repository_id": repository_id,
                "source": source,
            }
        )
        if commit_sha is not UNSET:
            field_dict["commit_sha"] = commit_sha
        if gap is not UNSET:
            field_dict["gap"] = gap
        if repository_full_name is not UNSET:
            field_dict["repository_full_name"] = repository_full_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.untrusted import Untrusted  # noqa: PLC0415

        d = dict(src_dict)
        readable = d.pop("readable")

        repository_id = UUID(d.pop("repository_id"))

        def _parse_source(data: object) -> Literal["DEPLOYED"] | Literal["NOT_OBSERVED"]:
            try:
                if not (type(data) is str and data == "DEPLOYED"):
                    raise TypeError()
                componentsschemas_commit_source_type_0 = cast(Literal["DEPLOYED"], data)
                if componentsschemas_commit_source_type_0 != "DEPLOYED":
                    raise ValueError(
                        f"/components/schemas/CommitSource_type_0 must match const 'DEPLOYED', got '{componentsschemas_commit_source_type_0}'"
                    )
                return componentsschemas_commit_source_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "NOT_OBSERVED"):
                raise TypeError()
            componentsschemas_commit_source_type_1 = cast(Literal["NOT_OBSERVED"], data)
            if componentsschemas_commit_source_type_1 != "NOT_OBSERVED":
                raise ValueError(
                    f"/components/schemas/CommitSource_type_1 must match const 'NOT_OBSERVED', got '{componentsschemas_commit_source_type_1}'"
                )
            return componentsschemas_commit_source_type_1

        source = _parse_source(d.pop("source"))

        def _parse_commit_sha(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        commit_sha = _parse_commit_sha(d.pop("commit_sha", UNSET))

        def _parse_gap(
            data: object,
        ) -> DeploymentGapType0 | Literal["PROVIDER_IDENTITY_MISSING"] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_deployment_gap_type_0 = DeploymentGapType0(data)

                return componentsschemas_deployment_gap_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "PROVIDER_IDENTITY_MISSING"):
                    raise TypeError()
                componentsschemas_deployment_gap_type_1 = cast(
                    Literal["PROVIDER_IDENTITY_MISSING"], data
                )
                if componentsschemas_deployment_gap_type_1 != "PROVIDER_IDENTITY_MISSING":
                    raise ValueError(
                        f"/components/schemas/DeploymentGap_type_1 must match const 'PROVIDER_IDENTITY_MISSING', got '{componentsschemas_deployment_gap_type_1}'"
                    )
                return componentsschemas_deployment_gap_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                DeploymentGapType0 | Literal["PROVIDER_IDENTITY_MISSING"] | None | Unset, data
            )

        gap = _parse_gap(d.pop("gap", UNSET))

        def _parse_repository_full_name(data: object) -> None | Unset | Untrusted:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                repository_full_name_type_0 = Untrusted.from_dict(data)

                return repository_full_name_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | Untrusted, data)

        repository_full_name = _parse_repository_full_name(d.pop("repository_full_name", UNSET))

        architecture_deployed_commit = cls(
            readable=readable,
            repository_id=repository_id,
            source=source,
            commit_sha=commit_sha,
            gap=gap,
            repository_full_name=repository_full_name,
        )

        architecture_deployed_commit.additional_properties = d
        return architecture_deployed_commit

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
