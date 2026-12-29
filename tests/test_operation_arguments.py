"""Path, UUID and number arguments checked before a request."""

from __future__ import annotations

from typing import Any
from urllib.parse import parse_qs, urlsplit

import pytest

from proofline import ProoflineError

from .client_session import MODES, call, collect, session
from .fixtures import ASSESSMENT, FINDING, ORG, REPOSITORY, REVIEW, page, review
from .http_server import Reply, Server


@MODES
async def test_invalid_generated_paths_send_no_requests(mode: str) -> None:
    with Server(lambda request, index: Reply(body={})) as server:
        async with session(mode, server.url) as client:
            for value in ("not-a-uuid", f"-{ORG.hex}", 1, None):
                with pytest.raises(ValueError, match="org_id"):
                    await call(client, "describe_configuration_operation", value, "get")
                with pytest.raises(ValueError, match="repo_id"):
                    await call(client, "get_repo_config_with_revision", ORG, value)
            for value in (".", "..", "", "  ", "a/b", "a\\b", "a\x00b", "a\nb", "a\x7fb", 1, None):
                with pytest.raises(ValueError, match="operation"):
                    await call(client, "describe_configuration_operation", ORG, value)
            for value in (0, -1, True, False, 1 << 63, 1.5, "1", None):
                with pytest.raises(ValueError, match="number"):
                    await call(client, "list_open_findings", ORG, REPOSITORY, value)
        assert server.requests == []


@MODES
async def test_valid_generated_paths_preserve_segments_and_number_bounds(mode: str) -> None:
    maximum = (1 << 63) - 1
    with Server(lambda request, index: Reply(status=403, body={"type": "forbidden"})) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError):
                await call(client, "describe_configuration_operation", str(ORG), " .get? ")
            for number in (1, maximum):
                with pytest.raises(ProoflineError):
                    await call(client, "list_open_findings", ORG, REPOSITORY, number)
        assert [req.path for req in server.requests] == [
            f"/v2/orgs/{ORG}/config/operations/%20.get%3F%20",
            f"/v2/orgs/{ORG}/repos/{REPOSITORY}/pulls/1/open-findings",
            f"/v2/orgs/{ORG}/repos/{REPOSITORY}/pulls/{maximum}/open-findings",
        ]


@MODES
async def test_invalid_review_coordinates_send_no_requests(mode: str) -> None:
    with Server(lambda request, index: Reply(body=page())) as server:
        async with session(mode, server.url) as client:
            for value in ("..", ".", "", "   ", "a\x00b", "a\nb", "a\x7fb", 1, None):
                with pytest.raises(ValueError, match="public_key"):
                    await call(client, "get_deployment_review", ORG, value)
                with pytest.raises(ValueError, match="repository"):
                    await call(client, "list_pull_request_reviews", ORG, value, 42)
                with pytest.raises(ValueError, match="repository"):
                    await call(client, "get_pull_request_review", ORG, value, 42, 3)
                with pytest.raises(ValueError, match="repository"):
                    await call(client, "request_review", ORG, value, 42)
        assert server.requests == []


UUID_PATH_ARGUMENTS: list[tuple[str, dict[str, Any], dict[str, Any]]] = [
    ("list_reviews", {"organization_id": ORG}, {}),
    (
        "list_pull_request_reviews",
        {"organization_id": ORG},
        {"repository": "repo/name", "pull_request_number": 42},
    ),
    (
        "get_pull_request_review",
        {"organization_id": ORG},
        {"repository": "repo/name", "pull_request_number": 42, "run_number": 3},
    ),
    ("get_deployment_review", {"organization_id": ORG}, {"public_key": "key"}),
    ("get_review", {"organization_id": ORG, "review_id": REVIEW}, {}),
    ("get_review_routing", {"organization_id": ORG, "review_id": REVIEW}, {}),
    (
        "get_assessment",
        {"organization_id": ORG, "review_id": REVIEW, "assessment_id": ASSESSMENT},
        {},
    ),
    ("get_finding", {"organization_id": ORG, "finding_id": FINDING}, {}),
    ("get_agent_session", {"organization_id": ORG, "session_id": REVIEW}, {}),
    ("get_agent_session_prompt", {"organization_id": ORG, "finding_id": FINDING}, {}),
    ("start_agent_session", {"organization_id": ORG, "finding_id": FINDING}, {"body": None}),
    ("get_finding_fix_prompt", {"organization_id": ORG, "finding_id": FINDING}, {}),
    ("get_review_guidance", {"organization_id": ORG, "repository_id": REPOSITORY}, {}),
    ("list_repositories", {"organization_id": ORG}, {}),
    (
        "request_review",
        {"organization_id": ORG, "repository_id": REPOSITORY},
        {"pull_request_number": 42},
    ),
    ("request_patch_review", {"organization_id": ORG, "repository_id": REPOSITORY}, {"body": None}),
    (
        "upload_coverage_reports",
        {"organization_id": ORG, "repository_id": REPOSITORY},
        {"body": None},
    ),
    ("request_file_review", {"organization_id": ORG, "repository_id": REPOSITORY}, {"body": None}),
    ("stop_review", {"organization_id": ORG, "review_id": REVIEW}, {}),
    (
        "request_commit_review",
        {"organization_id": ORG, "repository_id": REPOSITORY},
        {"body": None},
    ),
    ("rerun_review", {"organization_id": ORG, "review_id": REVIEW}, {}),
    ("iter_reviews", {"organization_id": ORG}, {}),
]


@MODES
async def test_invalid_uuid_path_arguments_send_no_requests(mode: str) -> None:
    with Server(lambda request, index: Reply(body=page())) as server:
        async with session(mode, server.url) as client:
            for operation, identifiers, others in UUID_PATH_ARGUMENTS:
                for field in identifiers:
                    for value in ("not-a-uuid", "../other", "..", "", 1, None):
                        arguments = {**identifiers, field: value, **others}
                        with pytest.raises(ValueError, match=f"^{field} must be a UUID"):
                            if operation == "iter_reviews":
                                iterator: Any = client.iter_reviews(**arguments)
                                await anext(iterator) if mode == "async" else next(iterator)
                            else:
                                await call(client, operation, **arguments)
        assert server.requests == []


@MODES
async def test_uuid_strings_and_instances_reach_the_same_path(mode: str) -> None:
    with Server(lambda request, index: Reply(status=403, body={"type": "forbidden"})) as server:
        async with session(mode, server.url) as client:
            for identifiers in (
                (ORG, REVIEW, ASSESSMENT),
                (str(ORG), str(REVIEW), str(ASSESSMENT)),
            ):
                with pytest.raises(ProoflineError):
                    await call(client, "get_assessment", *identifiers)
        path = f"/api/v1/organizations/{ORG}/reviews/{REVIEW}/assessments/{ASSESSMENT}"
        assert [req.path for req in server.requests] == [path, path]


@MODES
@pytest.mark.parametrize("field", ["repository", "environment"])
async def test_invalid_uuid_filters_send_no_requests(mode: str, field: str) -> None:
    with Server(lambda request, index: Reply(body=page())) as server:
        async with session(mode, server.url) as client:
            for value in ("not-a-uuid", "", 123, True):
                filters = {field: value}
                error = f"^{field} must be a UUID"
                with pytest.raises(ValueError, match=error):
                    await call(client, "list_reviews", ORG, **filters)
                with pytest.raises(ValueError, match=error):
                    await call(
                        client, "list_pull_request_reviews", ORG, "repo/name", 42, filters=filters
                    )
                with pytest.raises(ValueError, match=error):
                    await collect(client, filters=filters)
        assert server.requests == []


@MODES
async def test_uuid_filters_accept_strings_instances_and_none(mode: str) -> None:
    sent = {"repository": [str(REPOSITORY)], "environment": [str(REVIEW)]}
    cases: list[tuple[dict[str, Any], dict[str, list[str]]]] = [
        ({"repository": REPOSITORY, "environment": REVIEW}, sent),
        ({"repository": str(REPOSITORY), "environment": str(REVIEW)}, sent),
        ({"repository": str(REPOSITORY).upper(), "environment": str(REVIEW).upper()}, sent),
        ({"repository": None, "environment": None}, {}),
    ]
    with Server(lambda request, index: Reply(body=page())) as server:
        async with session(mode, server.url) as client:
            for filters, expected in cases:
                original = dict(filters)
                start = len(server.requests)
                await call(client, "list_reviews", ORG, **filters)
                await call(
                    client, "list_pull_request_reviews", ORG, "repo/name", 42, filters=filters
                )
                await collect(client, filters=filters)
                queries = [
                    parse_qs(urlsplit(request.path).query) for request in server.requests[start:]
                ]
                assert queries == [expected, expected, {**expected, "limit": ["100"]}]
                assert filters == original


@MODES
async def test_invalid_review_numbers_send_no_requests(mode: str) -> None:
    with Server(lambda request, index: Reply(body=page())) as server:
        async with session(mode, server.url) as client:
            for value in (0, -1, True, False, 1 << 63, 1.5, "1", None):
                with pytest.raises(ValueError, match="pull_request_number"):
                    await call(client, "list_pull_request_reviews", ORG, "repo/name", value)
                with pytest.raises(ValueError, match="pull_request_number"):
                    await call(client, "get_pull_request_review", ORG, "repo/name", value, 3)
                with pytest.raises(ValueError, match="pull_request_number"):
                    await call(client, "request_review", ORG, REPOSITORY, value)
                with pytest.raises(ValueError, match="run_number"):
                    await call(client, "get_pull_request_review", ORG, "repo/name", 42, value)
        assert server.requests == []


@MODES
async def test_review_paths_preserve_coordinates_and_number_bounds(mode: str) -> None:
    maximum = (1 << 63) - 1
    with Server(lambda request, index: Reply(body=review())) as server:
        async with session(mode, server.url) as client:
            await call(client, "get_pull_request_review", ORG, " org/repo ", maximum, 1)
            await call(client, "get_pull_request_review", ORG, ".repo", 1, maximum)
            await call(client, "get_deployment_review", ORG, " key/1? ")
        prefix = f"/api/v1/organizations/{ORG}/reviews"
        assert [req.path for req in server.requests] == [
            f"{prefix}/pr/%20org%2Frepo%20/{maximum}/runs/1",
            f"{prefix}/pr/.repo/1/runs/{maximum}",
            f"{prefix}/deployments/%20key%2F1%3F%20",
        ]
