from __future__ import annotations

import json
import tomllib
from pathlib import Path
from typing import Any
from urllib.parse import parse_qs, urlsplit
from uuid import UUID

import pytest

from proofline import (
    CommitReviewRequest,
    CommitReviewResponse,
    CoverageUploadRequest,
    CoverageUploadResponse,
    CustomerAssessmentDetail,
    CustomerFinding,
    CustomerReviewDetail,
    FileReviewRequest,
    FileReviewResponse,
    PatchReviewRequest,
    PatchReviewResponse,
    ProoflineError,
    RepositoryGuidance,
    RepositoryNames,
    RerunResponse,
    ReviewPage,
    RunNowMode,
    RunNowRequest,
    RunNowResponse,
    SetupPlanItem,
    StopResponse,
    UploadedReport,
    models,
)
from proofline._generated.models.customer_code_assessment import CustomerCodeAssessment
from proofline._generated.models.finding_fix_prompt_type_0 import FindingFixPromptType0
from proofline._generated.models.finding_fix_prompt_type_1 import FindingFixPromptType1
from proofline._generated.types import UNSET

from .client_session import MODES, STRUCTURED_QUERY, Clock, call, collect, session
from .fixtures import (
    ASSESSMENT,
    FINDING,
    ORG,
    PRIVATE,
    REPOSITORY,
    REVIEW,
    TOKEN,
    assessment,
    code_assessment,
    finding,
    page,
    review,
)
from .http_server import Reply, Request, Server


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
            error = r"leaf repository name.*owner or group.*list_pull_request_reviews.*get_review"
            for path in ("owner/repo", "group/sub/project"):
                with pytest.raises(ValueError, match=error):
                    await call(client, "list_pull_request_reviews", ORG, path, 42)
                with pytest.raises(ValueError, match=error):
                    await call(client, "get_pull_request_review", ORG, path, 42, 3)
        assert server.requests == []


UUID_PATH_ARGUMENTS: list[tuple[str, dict[str, Any], dict[str, Any]]] = [
    ("list_reviews", {"organization_id": ORG}, {}),
    (
        "list_pull_request_reviews",
        {"organization_id": ORG},
        {"repository": "project", "pull_request_number": 42},
    ),
    (
        "get_pull_request_review",
        {"organization_id": ORG},
        {"repository": "project", "pull_request_number": 42, "run_number": 3},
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
                        client, "list_pull_request_reviews", ORG, "project", 42, filters=filters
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
                await call(client, "list_pull_request_reviews", ORG, "project", 42, filters=filters)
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
                    await call(client, "list_pull_request_reviews", ORG, "project", value)
                with pytest.raises(ValueError, match="pull_request_number"):
                    await call(client, "get_pull_request_review", ORG, "project", value, 3)
                with pytest.raises(ValueError, match="pull_request_number"):
                    await call(client, "request_review", ORG, REPOSITORY, value)
                with pytest.raises(ValueError, match="run_number"):
                    await call(client, "get_pull_request_review", ORG, "project", 42, value)
        assert server.requests == []


@MODES
async def test_review_paths_preserve_coordinates_and_number_bounds(mode: str) -> None:
    maximum = (1 << 63) - 1
    with Server(lambda request, index: Reply(body=review())) as server:
        async with session(mode, server.url) as client:
            await call(client, "get_pull_request_review", ORG, " repo ", maximum, 1)
            await call(client, "get_pull_request_review", ORG, ".repo", 1, maximum)
            await call(client, "get_deployment_review", ORG, " key/1? ")
        prefix = f"/api/v1/organizations/{ORG}/reviews"
        assert [req.path for req in server.requests] == [
            f"{prefix}/pr/%20repo%20/{maximum}/runs/1",
            f"{prefix}/pr/.repo/1/runs/{maximum}",
            f"{prefix}/deployments/%20key%2F1%3F%20",
        ]


@MODES
async def test_all_public_operations_use_generated_models_and_scoped_paths(mode: str) -> None:
    metadata = Path(__file__).resolve().parents[1] / "pyproject.toml"
    package_version = tomllib.loads(metadata.read_text(encoding="utf-8"))["project"]["version"]
    prefix = f"/api/v1/organizations/{ORG}"
    paths = [
        ("GET", f"{prefix}/reviews", page(), ReviewPage),
        ("GET", f"{prefix}/reviews/pr/project/42", page(), ReviewPage),
        (
            "GET",
            f"{prefix}/reviews/pr/project/42/runs/3",
            review(),
            CustomerReviewDetail,
        ),
        (
            "GET",
            f"{prefix}/reviews/deployments/key%2Fwith%3Fquery",
            review(),
            CustomerReviewDetail,
        ),
        ("GET", f"{prefix}/reviews/{REVIEW}", review(), CustomerReviewDetail),
        (
            "GET",
            f"{prefix}/reviews/{REVIEW}/assessments/{ASSESSMENT}",
            {**assessment(), "review_id": str(REVIEW), "subjects": []},
            CustomerAssessmentDetail,
        ),
        ("GET", f"{prefix}/findings/{FINDING}", finding(), CustomerFinding),
        (
            "GET",
            f"{prefix}/findings/{FINDING}/fix-prompt",
            {"status": "AVAILABLE", "untrusted_text": PRIVATE},
            FindingFixPromptType0,
        ),
        (
            "GET",
            f"{prefix}/findings/{FINDING}/fix-prompt",
            {"status": "UNAVAILABLE", "reason": "The recorded finding cannot supply a prompt."},
            FindingFixPromptType1,
        ),
        (
            "GET",
            f"{prefix}/repositories/{REPOSITORY}/review-guidance",
            {"repository_id": str(REPOSITORY), "additional_prompt": PRIVATE},
            RepositoryGuidance,
        ),
        (
            "GET",
            f"{prefix}/repository-names",
            {"repositories": [{"id": str(REPOSITORY), "full_name": "repo/name"}]},
            RepositoryNames,
        ),
        (
            "GET",
            f"{prefix}/repositories/source",
            {
                "repository_id": str(REPOSITORY),
                "provider": "gitlab",
                "host": "git.corp.example:8443/gitlab",
                "object_id": "17",
                "full_name": "group/sub/project",
                "permalink": f"{prefix}/repositories/source?repository_id={REPOSITORY}",
            },
            models.RepositoryAddress,
        ),
        (
            "POST",
            f"/v2/orgs/{ORG}/repos/{REPOSITORY}/pulls/42/reviews",
            {
                "review_id": str(REVIEW),
                "run_number": 1,
                "existing": False,
                "automatic_reviews_paused": False,
            },
            RunNowResponse,
        ),
        (
            "POST",
            f"{prefix}/reviews/{REVIEW}/stop",
            {
                "review_id": str(REVIEW),
                "status": "STOPPED",
                "stopped_by": {"github_user_id": 42, "login": "synthetic-user"},
                "stopped_at": "2026-01-01T00:00:00Z",
            },
            StopResponse,
        ),
        (
            "POST",
            f"{prefix}/reviews/{REVIEW}/rerun",
            {"review_id": str(REVIEW), "public_key": "synthetic-review"},
            RerunResponse,
        ),
    ]

    def respond(request: Request, index: int) -> Reply:
        method, path, body, _ = paths[index]
        assert request.method == method
        url = urlsplit(request.path)
        assert url.path == path
        if path.endswith("/repositories/source"):
            assert parse_qs(url.query) == {
                "full_name": [body["full_name"]],
                "host": [body["host"]],
                "provider": [body["provider"]],
            }
        return Reply(body=body, headers={"Set-Cookie": "session=must-not-replay; Path=/"})

    with Server(respond) as server:
        async with session(mode, server.url) as client:
            calls = [
                (
                    "list_reviews",
                    (ORG,),
                    {"limit": 7, "repository": REPOSITORY, "query": STRUCTURED_QUERY},
                ),
                (
                    "list_pull_request_reviews",
                    (ORG, "project", 42),
                    {
                        "filters": {
                            "repository": REPOSITORY,
                            "search": "text & space",
                            "query": STRUCTURED_QUERY,
                        }
                    },
                ),
                ("get_pull_request_review", (ORG, "project", 42, 3), {}),
                ("get_deployment_review", (ORG, "key/with?query"), {}),
                ("get_review", (ORG, REVIEW), {}),
                ("get_assessment", (ORG, REVIEW, ASSESSMENT), {}),
                ("get_finding", (ORG, FINDING), {}),
                ("get_finding_fix_prompt", (ORG, FINDING), {}),
                ("get_finding_fix_prompt", (ORG, FINDING), {}),
                ("get_review_guidance", (ORG, REPOSITORY), {}),
                ("list_repositories", (ORG,), {}),
                (
                    "resolve_source_repository",
                    (ORG,),
                    {
                        "full_name": "group/sub/project",
                        "host": "git.corp.example:8443/gitlab",
                        "provider": models.SourceProvider.GITLAB,
                    },
                ),
                ("request_review", (ORG, REPOSITORY, 42), {}),
                ("stop_review", (ORG, REVIEW), {}),
                ("rerun_review", (ORG, REVIEW), {}),
            ]
            for index, (name, args, kwargs) in enumerate(calls):
                result = await call(client, name, *args, **kwargs)
                assert isinstance(result, paths[index][3])
                if isinstance(result, CustomerFinding):
                    assert result.rule_refs[0].key == "no-sync-io-in-handlers"
                    revision = result.rule_refs[0].revisions[0]
                    assert (revision.scope, revision.source.value, revision.revision) == (
                        "ORGANIZATION",
                        "CONSOLE",
                        1,
                    )
                elif isinstance(result, models.RepositoryAddress):
                    assert (result.repository_id, result.object_id) == (REPOSITORY, "17")
                elif isinstance(result, StopResponse):
                    assert result.review_id == REVIEW
                    assert result.status == "STOPPED"
                    assert result.stopped_by.github_user_id == 42
                elif isinstance(result, FindingFixPromptType0):
                    assert result.untrusted_text == PRIVATE
                elif isinstance(result, FindingFixPromptType1):
                    assert result.reason == paths[index][2]["reason"]
            assert TOKEN not in repr(client)
            assert TOKEN not in repr(client._api)
        assert len(server.requests) == len(paths)
        assert len({request.peer_port for request in server.requests}) == 1
        for request in server.requests:
            assert request.headers["Authorization"] == f"Bearer {TOKEN}"
            assert request.headers["User-Agent"] == f"proofline-python/{package_version}"
            assert request.headers["Accept-Encoding"] == "identity"
            assert "Cookie" not in request.headers
            assert "Content-Type" not in request.headers
            assert request.body == b""
        assert parse_qs(urlsplit(server.requests[0].path).query) == {
            "limit": ["7"],
            "repository": [str(REPOSITORY)],
            "query": [STRUCTURED_QUERY],
        }
        assert parse_qs(urlsplit(server.requests[1].path).query) == {
            "repository": [str(REPOSITORY)],
            "search": ["text & space"],
            "query": [STRUCTURED_QUERY],
        }

    bodies = [
        RunNowRequest(mode=UNSET),
        RunNowRequest(mode=RunNowMode.EXISTING_OR_NEW),
        RunNowRequest(mode=RunNowMode.FULL),
        None,
    ]
    expected = [{}, {"mode": "EXISTING_OR_NEW"}, {"mode": "FULL"}, None]

    def respond_run_now(request: Request, index: int) -> Reply:
        assert request.method == "POST"
        assert request.path == f"/v2/orgs/{ORG}/repos/{REPOSITORY}/pulls/42/reviews"
        assert request.headers["Authorization"] == f"Bearer {TOKEN}"
        assert "Cookie" not in request.headers
        if expected[index] is None:
            assert request.body == b""
            assert "Content-Type" not in request.headers
        else:
            assert request.headers["Content-Type"] == "application/json"
            assert json.loads(request.body) == expected[index]
        return Reply(
            body={
                "review_id": str(REVIEW),
                "run_number": 7,
                "existing": True,
                "automatic_reviews_paused": True,
            },
            headers={"Set-Cookie": "session=must-not-replay; Path=/"},
        )

    with Server(respond_run_now) as server:
        async with session(mode, server.url) as client:
            for body in bodies:
                kwargs = {} if body is None else {"body": body}
                result = await call(client, "request_review", ORG, REPOSITORY, 42, **kwargs)
                assert isinstance(result, RunNowResponse)
                assert result.review_id == REVIEW
                assert result.run_number == 7
                assert result.existing is True
                assert result.automatic_reviews_paused is True
        assert len(server.requests) == len(bodies)
        assert len({request.peer_port for request in server.requests}) == 1


@MODES
@pytest.mark.parametrize(
    ("operation", "route", "sent", "request_model", "response_model", "extra"),
    [
        (
            "request_patch_review",
            "patch-reviews",
            {"base_commit_sha": "a" * 40, "patch": "diff --git a/x b/x\n"},
            PatchReviewRequest,
            PatchReviewResponse,
            {"patch_digest": "b" * 64, "verify": []},
        ),
        (
            "request_file_review",
            "file-reviews",
            {"commit_sha": "a" * 40, "paths": ["src/main.py"]},
            FileReviewRequest,
            FileReviewResponse,
            {},
        ),
        (
            "request_commit_review",
            "commit-reviews",
            {"base_commit_sha": "a" * 40, "head_commit_sha": "c" * 40},
            CommitReviewRequest,
            CommitReviewResponse,
            {},
        ),
    ],
)
async def test_local_and_commit_reviews_post_their_subject_and_decode_the_review(
    mode: str,
    operation: str,
    route: str,
    sent: dict[str, Any],
    request_model: Any,
    response_model: Any,
    extra: dict[str, Any],
) -> None:
    body = request_model(**sent)

    def respond(request: Request, index: int) -> Reply:
        assert request.method == "POST"
        assert request.path == f"/api/v1/organizations/{ORG}/repositories/{REPOSITORY}/{route}"
        assert request.headers["Content-Type"] == "application/json"
        assert json.loads(request.body) == sent
        return Reply(body={"review_id": str(REVIEW), "existing": True, **extra})

    with Server(respond) as server:
        async with session(mode, server.url) as client:
            result = await call(client, operation, ORG, REPOSITORY, body=body)
            assert isinstance(result, response_model)
            assert (result.review_id, result.existing) == (REVIEW, True)
        assert len(server.requests) == 1


@MODES
async def test_coverage_upload_preserves_reports_commit_and_server_refusal(mode: str) -> None:
    content = "SF:src/main.py\nDA:1,1\nDA:2,0\nend_of_record\n"
    body = CoverageUploadRequest(
        tested_sha="a" * 40,
        reports=[UploadedReport(name="python/lcov.info", content=content)],
    )

    def respond(request: Request, index: int) -> Reply:
        assert request.method == "POST"
        assert request.path == (
            f"/api/v1/organizations/{ORG}/repositories/{REPOSITORY}/coverage-reports"
        )
        assert request.headers["Authorization"] == f"Bearer {TOKEN}"
        assert request.headers["Content-Type"] == "application/json"
        assert json.loads(request.body) == {
            "tested_sha": "a" * 40,
            "reports": [{"name": "python/lcov.info", "content": content}],
        }
        if index == 2:
            return Reply(
                status=422,
                body={
                    "title": "unprocessable coverage upload",
                    "status": 422,
                    "detail": "The coverage upload was refused.",
                },
            )
        return Reply(
            status=201 if index == 0 else 200,
            body={
                "report_id": str(REVIEW),
                "tested_sha": "a" * 40,
                "created": index == 0,
                "formats": ["LCOV"],
                "instrumented_lines": 2,
                "covered_lines": 1,
            },
        )

    with Server(respond) as server:
        async with session(mode, server.url) as client:
            for created in (True, False):
                result = await call(client, "upload_coverage_reports", ORG, REPOSITORY, body=body)
                assert isinstance(result, CoverageUploadResponse)
                assert result.report_id == REVIEW
                assert result.tested_sha == "a" * 40
                assert result.created is created
                assert result.formats == ["LCOV"]
                assert (result.covered_lines, result.instrumented_lines) == (1, 2)
            with pytest.raises(ProoflineError) as refused:
                await call(client, "upload_coverage_reports", ORG, REPOSITORY, body=body)
            error = refused.value
            assert (error.status, error.type) == (422, "about:blank")
            assert error.title == "unprocessable coverage upload"
            assert error.detail == "The coverage upload was refused."
            assert (error.refusal, error.repository_name) == (None, None)
        assert len(server.requests) == 3


@MODES
@pytest.mark.parametrize("summary_state", ["absent", "null", "published", "withheld"])
async def test_review_reads_preserve_summary_and_exact_code_identity(
    mode: str, summary_state: str
) -> None:
    body = review()
    body.update(head_commit_sha="a" * 40, base_commit_sha="b" * 40)
    if summary_state != "absent":
        body["change_summary"] = (
            None
            if summary_state == "null"
            else {
                "head_sha": "a" * 40,
                "base_sha": "b" * 40,
                "files": [
                    {
                        "path": "src/new.py",
                        "previous_path": "src/old.py",
                        "status": "renamed",
                        "additions": 3,
                        "deletions": 1,
                        "depth": "STANDARD",
                    }
                ],
                "route": "SHORT",
                "prose_outcome": "PUBLISHED",
                "prose": None
                if summary_state == "withheld"
                else {
                    "headline": "[withheld] <script>literal text</script>",
                    "paragraphs": ["Moves the request handler."],
                    "notable_paths": ["src/new.py"],
                },
            }
        )

    def respond(request: Request, index: int) -> Reply:
        assert request.method == "GET"
        assert request.headers["Authorization"] == f"Bearer {TOKEN}"
        return Reply(body=body)

    with Server(respond) as server:
        async with session(mode, server.url) as client:
            for operation, args in [
                ("get_review", (ORG, REVIEW)),
                ("get_pull_request_review", (ORG, "project", 42, 3)),
                ("get_deployment_review", (ORG, "deployment")),
            ]:
                result = await call(client, operation, *args)
                assert result.publication == "WITHHELD"
                assert result.head_commit_sha == "a" * 40
                assert result.base_commit_sha == "b" * 40
                summary = result.change_summary
                if summary_state in {"absent", "null"}:
                    assert summary is (UNSET if summary_state == "absent" else None)
                    continue
                assert isinstance(summary, models.ChangeSummary)
                assert (summary.head_sha, summary.base_sha) == ("a" * 40, "b" * 40)
                assert summary.route is models.SummaryRoute.SHORT
                assert summary.prose_outcome == "PUBLISHED"
                assert len(summary.files) == 1
                file = summary.files[0]
                assert (file.path, file.previous_path, file.status) == (
                    "src/new.py",
                    "src/old.py",
                    "renamed",
                )
                assert (file.additions, file.deletions, file.depth) == (
                    3,
                    1,
                    models.ReviewDepth.STANDARD,
                )
                if summary_state == "withheld":
                    assert summary.prose is None
                else:
                    assert isinstance(summary.prose, models.Prose)
                    assert summary.prose.headline == "[withheld] <script>literal text</script>"
                    assert summary.prose.paragraphs == ["Moves the request handler."]
                    assert summary.prose.notable_paths == ["src/new.py"]


@MODES
async def test_shared_finding_vocabulary_survives_review_decode(mode: str) -> None:
    vocabulary = json.loads(
        (Path(__file__).parent / "fixtures/finding-vocabulary.json").read_text(encoding="utf-8")
    )
    pairs = [
        (severity, domain)
        for severity in vocabulary["severities"]
        for domain in vocabulary["code_domains"]
    ]
    code = code_assessment()
    code["findings"] = [
        {**finding(), "severity": severity, "risk_domain": domain} for severity, domain in pairs
    ]
    body = {**review(), "code_assessment": code}
    with Server(lambda request, index: Reply(body=body)) as server:
        async with session(mode, server.url) as client:
            result = await call(client, "get_review", ORG, REVIEW)
    assert isinstance(result.code_assessment, CustomerCodeAssessment)
    assert [(item.severity, item.risk_domain) for item in result.code_assessment.findings] == pairs


@MODES
async def test_shared_review_outcome_contract(mode: str, monkeypatch: pytest.MonkeyPatch) -> None:
    Clock(monkeypatch)
    fixture = json.loads(
        (Path(__file__).parent / "fixtures/review-outcomes.json").read_text(encoding="utf-8")
    )
    for case in fixture["cases"]:
        body = case["review"]
        pending = case["outcome"] is None
        settled = next(
            item["review"] for item in fixture["cases"] if item["name"] == "review-completed"
        )
        with Server(
            lambda request, index: Reply(body=settled if pending and index else body)
        ) as server:
            async with session(mode, server.url) as client:
                result = await call(client, "wait_for_review", ORG, UUID(body["id"]))
            assert result.status == ("COMPLETED" if pending else case["outcome"]), case["name"]
            assert len(server.requests) == (2 if pending else 1), case["name"]
            assert [
                {
                    "assessment_id": str(gap.assessment_id) if gap.assessment_id else None,
                    "reason_codes": list(gap.reason_codes),
                }
                for gap in result.gaps
            ] == case["gaps"], case["name"]
            answered = settled if pending else body
            assert [finding.title for finding in result.environment_findings] == [
                finding["title"] for finding in answered.get("investigation_findings", [])
            ], case["name"]
            if any("ENVIRONMENT_FINDING_WITHHELD" in gap.reason_codes for gap in result.gaps):
                assert "keeps them for 30 days" in (result.reason or "")
            else:
                assert result.reason is None, case["name"]


def test_setup_plan_item_selects_the_model_from_the_kind() -> None:
    base = {"account": "111111111111", "provider": "aws", "region": "us-east-1"}
    for item in [
        {**base, "kind": "connection", "installer": "terraform", "actor": "agent"},
        {**base, "kind": "environment", "environment": "staging"},
    ]:
        assert SetupPlanItem.from_dict(item).to_dict() == item
    with pytest.raises(ValueError):
        SetupPlanItem.from_dict(base)
