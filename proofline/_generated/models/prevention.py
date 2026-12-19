from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.prevention_row import PreventionRow


T = TypeVar("T", bound="Prevention")


@_attrs_define
class Prevention:
    """The incident a rule came from, as the rule's revisions retain it.

    Attributes:
        commit_sha (str): The commit the incident's confirmed cause names.
        condition (str): What the incident needed in the environment, as a finding states it.
             It names Kian tables, change kinds and fields, never a row's values.
        environment_id (UUID): The environment the incident happened in. The rule binds only in an
             assessment of this environment.
        investigation_id (UUID):
        proposal_id (UUID):
        rows (list[PreventionRow]): The rows whose state the incident needed. Empty when the
             investigation cited no configuration change: nothing in the
             environment ends the rule, and it applies until it is retired.
    """

    commit_sha: str
    condition: str
    environment_id: UUID
    investigation_id: UUID
    proposal_id: UUID
    rows: list[PreventionRow]

    def to_dict(self) -> dict[str, Any]:
        commit_sha = self.commit_sha

        condition = self.condition

        environment_id = str(self.environment_id)

        investigation_id = str(self.investigation_id)

        proposal_id = str(self.proposal_id)

        rows = []
        for rows_item_data in self.rows:
            rows_item = rows_item_data.to_dict()
            rows.append(rows_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "commit_sha": commit_sha,
                "condition": condition,
                "environment_id": environment_id,
                "investigation_id": investigation_id,
                "proposal_id": proposal_id,
                "rows": rows,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.prevention_row import PreventionRow  # noqa: PLC0415

        d = dict(src_dict)
        commit_sha = d.pop("commit_sha")

        condition = d.pop("condition")

        environment_id = UUID(d.pop("environment_id"))

        investigation_id = UUID(d.pop("investigation_id"))

        proposal_id = UUID(d.pop("proposal_id"))

        rows = []
        _rows = d.pop("rows")
        for rows_item_data in _rows:
            rows_item = PreventionRow.from_dict(rows_item_data)

            rows.append(rows_item)

        prevention = cls(
            commit_sha=commit_sha,
            condition=condition,
            environment_id=environment_id,
            investigation_id=investigation_id,
            proposal_id=proposal_id,
            rows=rows,
        )

        return prevention
