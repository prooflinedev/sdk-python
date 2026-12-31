from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.discovered_environment import DiscoveredEnvironment
    from ..models.discovered_text import DiscoveredText
    from ..models.workflow_facts import WorkflowFacts


T = TypeVar("T", bound="DiscoveredRepository")


@_attrs_define
class DiscoveredRepository:
    """
    Attributes:
        environments (list[DiscoveredEnvironment]): GitHub Environments, and environments a workflow or GitLab pipeline
            declares.
        id (UUID):
        name (DiscoveredText): Text a repository or its provider supplied.
        scan_state (Literal['NEVER_SCANNED'] | Literal['SCAN_FAILED'] | Literal['SCANNED'] | Literal['SCANNING']): Where
            scanning stands for one repository, as one honest state rather
             than a pile of flags.
        workflows (None | Unset | WorkflowFacts): What the latest finished scan read from the repository's workflow
             files. Null until a scan finishes.
    """

    environments: list[DiscoveredEnvironment]
    id: UUID
    name: DiscoveredText
    scan_state: (
        Literal["NEVER_SCANNED"] | Literal["SCAN_FAILED"] | Literal["SCANNED"] | Literal["SCANNING"]
    )
    workflows: None | Unset | WorkflowFacts = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.workflow_facts import WorkflowFacts  # noqa: PLC0415

        environments = []
        for environments_item_data in self.environments:
            environments_item = environments_item_data.to_dict()
            environments.append(environments_item)

        id = str(self.id)

        name = self.name.to_dict()

        scan_state: (
            Literal["NEVER_SCANNED"]
            | Literal["SCAN_FAILED"]
            | Literal["SCANNED"]
            | Literal["SCANNING"]
        )
        scan_state = self.scan_state

        workflows: dict[str, Any] | None | Unset
        if isinstance(self.workflows, Unset):
            workflows = UNSET
        elif isinstance(self.workflows, WorkflowFacts):
            workflows = self.workflows.to_dict()
        else:
            workflows = self.workflows

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "environments": environments,
                "id": id,
                "name": name,
                "scan_state": scan_state,
            }
        )
        if workflows is not UNSET:
            field_dict["workflows"] = workflows

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.discovered_environment import DiscoveredEnvironment  # noqa: PLC0415
        from ..models.discovered_text import DiscoveredText  # noqa: PLC0415
        from ..models.workflow_facts import WorkflowFacts  # noqa: PLC0415

        d = dict(src_dict)
        environments = []
        _environments = d.pop("environments")
        for environments_item_data in _environments:
            environments_item = DiscoveredEnvironment.from_dict(environments_item_data)

            environments.append(environments_item)

        id = UUID(d.pop("id"))

        name = DiscoveredText.from_dict(d.pop("name"))

        def _parse_scan_state(
            data: object,
        ) -> (
            Literal["NEVER_SCANNED"]
            | Literal["SCAN_FAILED"]
            | Literal["SCANNED"]
            | Literal["SCANNING"]
        ):
            try:
                if not (type(data) is str and data == "SCANNING"):
                    raise TypeError()
                componentsschemas_scan_state_type_0 = cast(Literal["SCANNING"], data)
                if componentsschemas_scan_state_type_0 != "SCANNING":
                    raise ValueError(
                        f"/components/schemas/ScanState_type_0 must match const 'SCANNING', got '{componentsschemas_scan_state_type_0}'"
                    )
                return componentsschemas_scan_state_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "NEVER_SCANNED"):
                    raise TypeError()
                componentsschemas_scan_state_type_1 = cast(Literal["NEVER_SCANNED"], data)
                if componentsschemas_scan_state_type_1 != "NEVER_SCANNED":
                    raise ValueError(
                        f"/components/schemas/ScanState_type_1 must match const 'NEVER_SCANNED', got '{componentsschemas_scan_state_type_1}'"
                    )
                return componentsschemas_scan_state_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "SCAN_FAILED"):
                    raise TypeError()
                componentsschemas_scan_state_type_2 = cast(Literal["SCAN_FAILED"], data)
                if componentsschemas_scan_state_type_2 != "SCAN_FAILED":
                    raise ValueError(
                        f"/components/schemas/ScanState_type_2 must match const 'SCAN_FAILED', got '{componentsschemas_scan_state_type_2}'"
                    )
                return componentsschemas_scan_state_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "SCANNED"):
                raise TypeError()
            componentsschemas_scan_state_type_3 = cast(Literal["SCANNED"], data)
            if componentsschemas_scan_state_type_3 != "SCANNED":
                raise ValueError(
                    f"/components/schemas/ScanState_type_3 must match const 'SCANNED', got '{componentsschemas_scan_state_type_3}'"
                )
            return componentsschemas_scan_state_type_3

        scan_state = _parse_scan_state(d.pop("scan_state"))

        def _parse_workflows(data: object) -> None | Unset | WorkflowFacts:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                workflows_type_0 = WorkflowFacts.from_dict(data)

                return workflows_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | WorkflowFacts, data)

        workflows = _parse_workflows(d.pop("workflows", UNSET))

        discovered_repository = cls(
            environments=environments,
            id=id,
            name=name,
            scan_state=scan_state,
            workflows=workflows,
        )

        discovered_repository.additional_properties = d
        return discovered_repository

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
