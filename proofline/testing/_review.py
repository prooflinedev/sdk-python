"""One review run and the documents that describe it.

A run knows which scripted state it is in and renders the summary and detail
documents the API returns. ``fake_finding`` lives here too.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import UTC, datetime, timedelta
from typing import Any
from uuid import UUID, uuid4

from ._spec import ReviewSpec

ACTIVE = ("PENDING", "RUNNING")
EPOCH = datetime(2026, 1, 1, tzinfo=UTC)
_BASE_COMMIT = "b" * 40


def fake_finding(
    *,
    severity: str = "SERIOUS",
    claim: str = "A fake finding.",
    impact: str = "A fake impact.",
    risk_domain: str = "CORRECTNESS",
) -> dict[str, Any]:
    """One finding in the public wire shape, for ``add_review(findings=...)``."""
    return {
        "id": str(uuid4()),
        "severity": severity,
        "risk_domain": risk_domain,
        "claim": claim,
        "impact": impact,
        "symbols": [],
        "lifecycle_state": "NEW",
        "evidence_refs": [],
        "rule_refs": [],
        "comment_reactions": [],
    }


@dataclass
class Review:
    id: UUID
    assessment_id: UUID
    spec: ReviewSpec
    run_number: int
    sequence: int
    trigger_origin: str
    reads: int = 0
    stopped: bool = False

    def state(self) -> str:
        """The state of the latest read, or the first one before any read."""
        if self.stopped:
            return "STOPPED"
        return self.spec.states[max(0, min(self.reads, len(self.spec.states)) - 1)]

    def summary(self) -> dict[str, Any]:
        return {
            "id": str(self.id),
            "public_key": f"rev_{self.id.hex}",
            "kind": "PULL_REQUEST",
            "status": self.state(),
            "assessment_count": 0,
            "environment_display_names": [],
            "finding_count": len(self.spec.findings),
            "trigger_origin": self.trigger_origin,
            "publication": "WITHHELD",
            "created_at": (EPOCH + timedelta(seconds=self.sequence)).isoformat(),
            "repository_id": str(self.spec.repository_id),
            "repository_name": self.spec.repository,
            "pull_request_number": self.spec.pull_request,
            "run_number": self.run_number,
            "head_commit_sha": self.spec.head_commit_sha,
        }

    def detail(self) -> dict[str, Any]:
        state = self.state()
        # A code assessment has no FAILED or STOPPED state: those end as INCOMPLETE.
        assessed = state if state in (*ACTIVE, "COMPLETED") else "INCOMPLETE"
        return {
            **self.summary(),
            "base_commit_sha": _BASE_COMMIT,
            "assessments": [],
            "code_assessment": {
                "id": str(self.assessment_id),
                "status": assessed,
                "base_commit_sha": _BASE_COMMIT,
                "head_commit_sha": self.spec.head_commit_sha,
                "findings": self.spec.findings,
            },
            "stoppable": state in ACTIVE,
            "related_reviews": [],
            "subjects": [],
            "actions": {
                "promote_findings": False,
                "publish": False,
                "rerun": False,
                "stop": False,
                "validate_findings": False,
            },
        }
