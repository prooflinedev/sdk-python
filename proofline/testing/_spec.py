"""The review a test asks for with ``add_review``.

The arguments are validated here, so a setup that could never work raises in the
test. A rerun reuses the same spec.
"""

from __future__ import annotations

import re
from collections.abc import Sequence
from dataclasses import dataclass
from typing import Any
from uuid import UUID

from .._generated.models.customer_finding import CustomerFinding
from ._wire import REPOSITORY_ID, is_whole

_STATES = ("PENDING", "RUNNING", "COMPLETED", "INCOMPLETE", "FAILED", "STOPPED")
_COMMIT = re.compile(r"[0-9a-f]{40}")


@dataclass
class ReviewSpec:
    """The arguments of ``add_review``. A rerun reuses them."""

    pull_request: int
    repository_id: UUID
    repository: str | None
    states: Sequence[str]
    findings: Sequence[dict[str, Any]]
    head_commit_sha: str

    def __post_init__(self) -> None:
        self._check_target()
        self._check_repository()
        self._check_script()

    def _check_target(self) -> None:
        if not is_whole(self.pull_request) or self.pull_request < 1:
            raise ValueError("pull_request must be a positive whole number.")
        if not isinstance(self.repository_id, UUID):
            raise ValueError("repository_id must be a UUID.")

    def _check_repository(self) -> None:
        if self.repository is None:
            default = self.repository_id == REPOSITORY_ID
            self.repository = "repository" if default else f"repository-{self.repository_id.hex}"
        if not self.repository or "/" in self.repository:
            raise ValueError("repository must be a leaf name, such as 'api'.")

    def _check_script(self) -> None:
        self.states = tuple(self.states)
        if not self.states or any(state not in _STATES for state in self.states):
            raise ValueError(f"states must be a nonempty sequence of {', '.join(_STATES)}.")
        if not _COMMIT.fullmatch(self.head_commit_sha):
            raise ValueError("head_commit_sha must be 40 lowercase hexadecimal characters.")
        self.findings = [_checked(finding) for finding in self.findings]


def _checked(finding: dict[str, Any]) -> dict[str, Any]:
    try:
        return CustomerFinding.from_dict(dict(finding)).to_dict()
    except (KeyError, TypeError, ValueError) as error:
        raise ValueError(f"The finding does not match the public contract: {error!r}") from None
