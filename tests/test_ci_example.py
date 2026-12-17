"""Executable CI example. Decisions here belong to the caller, not the SDK."""

from collections.abc import Callable
from urllib.parse import parse_qs, urlsplit
from uuid import UUID

import pytest

from proofline import ProoflineClient

from .fixtures import ORG, REPOSITORY, REVIEW, TOKEN, code_assessment, finding, page, review
from .http_server import Reply, Request, Server

A, B = "a" * 40, "b" * 40


def check_head(
    client: ProoflineClient,
    organization_id: UUID,
    repository_id: UUID,
    target: str,
    read_head: Callable[[], str],
) -> str:
    """One attempt. The CI runner must bind any result to target, never to a moving ref."""
    runs = client.iter_reviews(
        organization_id,
        pull_request=("project", 12),
        filters={"repository": repository_id, "exclude_status": "SUPERSEDED"},
    )
    matches = [run for run in runs if run.head_commit_sha == target]
    if read_head() != target:
        return "STALE"
    if not matches:
        return "LOOKUP"
    if len(matches) != 1:
        return "BLOCK"  # An ambiguous rerun needs an explicit review ID.
    outcome = client.wait_for_review(
        organization_id, matches[0].id, head_commit_sha=target, timeout=0
    )
    if read_head() != target:
        return "STALE"
    if outcome.status == "TIMED_OUT":
        return "WAIT"
    detail = outcome.review
    if outcome.status != "COMPLETED" or detail is None:
        return "BLOCK"
    if detail.repository_id != repository_id or detail.pull_request_number != 12:
        return "BLOCK"
    if type(detail.finding_count) is not int or detail.finding_count != 0:
        return "BLOCK"
    code = detail.code_assessment
    if code and (code.status != "COMPLETED" or code.head_commit_sha != target or code.findings):
        return "BLOCK"
    for assessment in detail.assessments:
        if assessment.findings:
            return "BLOCK"
        for check in assessment.checks.families:
            if check.lifecycle == "GATING" and check.outcome not in ("READY", "NOT_APPLICABLE"):
                return "BLOCK"
    return "PASS"


@pytest.mark.parametrize(
    "case, decision, requests",
    [
        ("stale", "LOOKUP", 2),
        ("empty", "LOOKUP", 2),
        ("push_between_pages", "STALE", 2),
        ("push_during_detail", "STALE", 3),
        ("stale_detail", "BLOCK", 3),
        ("duplicate", "BLOCK", 2),
        ("running", "WAIT", 3),
        ("findings", "BLOCK", 3),
        ("wrong_repo", "BLOCK", 3),
        ("wrong_pr", "BLOCK", 3),
        ("false_count", "BLOCK", 3),
        ("code_findings", "BLOCK", 3),
        ("code_incomplete", "BLOCK", 3),
        ("gate_blocked", "BLOCK", 3),
        ("code_clean", "PASS", 3),
        ("clean", "PASS", 3),
    ],
)
def test_ci_example(case: str, decision: str, requests: int) -> None:
    target = A if case.startswith("push_") else B
    head = target

    def respond(request: Request, index: int) -> Reply:
        nonlocal head
        if index == 0:
            body = page(cursor="next", truncated=True)
            body["items"][0].update(
                id=str(UUID(int=REVIEW.int + 1)),
                head_commit_sha=target if case == "duplicate" else "c" * 40,
            )
            if case == "empty":
                body["items"] = []
            return Reply(body=body)
        if index == 1:
            if case == "push_between_pages":
                head = B
            body = page()
            body["items"][0].update(head_commit_sha=A if case == "stale" else target)
            if case == "empty":
                body["items"] = []
            return Reply(body=body)
        if case == "push_during_detail":
            head = B
        body = review("RUNNING" if case == "running" else "COMPLETED")
        body.update(
            head_commit_sha=A if case == "stale_detail" else target,
            repository_id=str(ORG if case == "wrong_repo" else REPOSITORY),
            pull_request_number=13 if case == "wrong_pr" else 12,
            finding_count=1 if case == "findings" else 0,
        )
        if case == "false_count":
            body["finding_count"] = False
        if case.startswith("code_"):
            code = code_assessment()
            code["head_commit_sha"] = target
            if case == "code_findings":
                code["findings"] = [finding()]
            elif case == "code_incomplete":
                code.update(status="INCOMPLETE", incompleteness_kind="EVIDENCE_UNAVAILABLE")
            body["code_assessment"] = code
        if case == "gate_blocked":
            body["assessments"][0]["checks"]["families"] = [
                {"name": "deploy", "lifecycle": "GATING", "outcome": "BLOCKED", "files": []}
            ]
        return Reply(body=body)

    with Server(respond) as server:
        with ProoflineClient(TOKEN, base_url=server.url) as client:
            assert check_head(client, ORG, REPOSITORY, target, lambda: head) == decision
        assert len(server.requests) == requests
        for index, request in enumerate(server.requests[:2]):
            url = urlsplit(request.path)
            assert url.path == f"/api/v1/organizations/{ORG}/reviews/pr/project/12"
            query = parse_qs(url.query)
            assert query["repository"] == [str(REPOSITORY)]
            assert query["exclude_status"] == ["SUPERSEDED"]
            assert query.get("cursor") == (["next"] if index else None)
        if requests == 3:
            assert str(REVIEW) in server.requests[2].path
