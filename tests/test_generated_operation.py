"""Compatibility of generated SDK models and methods."""

import json
import os
import shutil
import subprocess
import sys
from datetime import UTC, datetime
from pathlib import Path
from uuid import UUID

import httpx2
import pytest

from proofline import models
from proofline._generated.api.default import validate_named_repo_config, validate_repo_config
from proofline._generated.client import AuthenticatedClient

from .http_server import Reply, Request, Server

SDK = Path(__file__).resolve().parents[1]


def test_gcp_connection_preserves_positional_cluster_and_accepts_project_only():
    environment = UUID(int=1)
    project = dict(
        environment_id=environment, project_id="orbit-project", project_number="123456789"
    )
    expected = {**project, "environment_id": str(environment)}
    assert models.CreateGcpConnection(**project).to_dict() == expected
    cluster = models.CreateGcpConnection(
        "us-central1", "cluster", environment, "orbit-project", "123456789", None
    )
    assert cluster.to_dict() == {
        **expected,
        "cluster_location": "us-central1",
        "cluster_name": "cluster",
        "service_account": None,
    }
    with pytest.raises(TypeError, match="project_number"):
        models.CreateGcpConnection(environment_id=environment, project_id="orbit-project")


@pytest.mark.parametrize(
    ("status", "kind", "title", "detail"),
    [
        (403, "not_authorized", "forbidden", "this needs your GitLab project write access"),
        (404, "not_found", "Not Found", "Not found."),
    ],
)
def test_generated_validation_decodes_access_refusals(
    status: int, kind: str, title: str, detail: str
) -> None:
    problem_type = f"urn:proofline:api:v2:{kind}"

    def respond(request: httpx2.Request) -> httpx2.Response:
        return httpx2.Response(
            status,
            json={"type": problem_type, "status": status, "title": title, "detail": detail},
            headers={"Content-Type": "application/problem+json"},
            request=request,
        )

    origin = "https://proofline.test"
    with httpx2.Client(base_url=origin, transport=httpx2.MockTransport(respond)) as http:
        client = AuthenticatedClient(
            base_url=origin, token="fixture", raise_on_unexpected_status=True
        )
        client.set_httpx_client(http)
        org_id = UUID("00000000-0000-4000-8000-000000000001")
        repo_id = UUID("00000000-0000-4000-8000-000000000002")
        body = models.ValidateRepositoryConfiguration(yaml="version: 2")
        for reply in (
            validate_repo_config.sync_detailed(org_id, repo_id, client=client, body=body),
            validate_named_repo_config.sync_detailed(
                org_id, full_name="acme/project", client=client, body=body
            ),
        ):
            assert reply.status_code == status
            assert isinstance(reply.parsed, models.Problem)
            assert (reply.parsed.type_, reply.parsed.detail) == (problem_type, detail)


def test_checkpoint_keeps_its_positional_result() -> None:
    due = datetime(2026, 11, 1, tzinfo=UTC)
    checkpoint = models.DeployCoverageCheckpoint(models.DeployCheckpoint.HOUR_1, due, "REGRESSED")
    assert checkpoint.to_dict()["result"] == "REGRESSED"
    recorded = models.DeployCoverageCheckpoint.from_dict(
        {**checkpoint.to_dict(), "gaps": ["CHANGE_CHECK_MISSING"]}
    )
    assert recorded.result == "REGRESSED"
    assert recorded.gaps == ["CHANGE_CHECK_MISSING"]
    # A later server's gap, state or result reads as its string.
    deploy = models.CommitDeploy.from_dict(
        {
            "environment_id": "00000000-0000-4000-8000-000000000003",
            "state": "LATER_STATE",
            "regressed": False,
            "gaps": ["LATER_GAP", "CHANGE_CHECK_MISSING"],
            "checkpoints": [
                {**checkpoint.to_dict(), "result": "LATER_RESULT", "gaps": ["LATER_GAP"]}
            ],
        }
    )
    assert (deploy.state, deploy.gaps) == ("LATER_STATE", ["LATER_GAP", "CHANGE_CHECK_MISSING"])
    later = deploy.checkpoints[0]
    assert (later.result, later.gaps) == ("LATER_RESULT", ["LATER_GAP"])
    # So does a later review cause, which would otherwise fail a whole review page.
    review = models.ReviewSummary.from_dict(
        {
            "id": "00000000-0000-4000-8000-000000000004",
            "public_key": "rev_00000000000040008000000000000004",
            "kind": "PULL_REQUEST",
            "status": "INCOMPLETE",
            "assessment_count": 0,
            "environment_display_names": [],
            "finding_count": 0,
            "trigger_origin": "AUTOMATIC",
            "publication": "PUBLISHED",
            "created_at": "2026-11-01T00:00:00Z",
            "incomplete_causes": ["LATER_CAUSE", "EVIDENCE_UNAVAILABLE"],
            "counted_incomplete_causes": ["LATER_CAUSE", "GITHUB_REFUSED"],
        }
    )
    assert review.incomplete_causes == [
        "LATER_CAUSE",
        models.IncompleteCauseType0.EVIDENCE_UNAVAILABLE,
    ]
    assert review.counted_incomplete_causes == ["LATER_CAUSE", "GITHUB_REFUSED"]


def test_generated_revision_round_trip(tmp_path: Path) -> None:
    for name in ("proofline", "scripts", "templates"):
        shutil.copytree(SDK / name, tmp_path / name, ignore=shutil.ignore_patterns("__pycache__"))
    for name in ("generator.json", "pyproject.toml"):
        shutil.copyfile(SDK / name, tmp_path / name)
    spec = json.loads((SDK / "openapi.public.json").read_bytes())
    spec["components"]["schemas"]["ExampleResult"] = {
        "type": "object",
        "required": ["answer"],
        "properties": {"answer": {"type": "string"}},
    }
    response = {
        "description": "Example",
        "content": {
            "application/json": {
                "schema": {"$ref": "#/components/schemas/ExampleResult"},
            },
        },
    }

    def write(operation_id: str, precondition: str) -> dict:
        return {
            "operationId": operation_id,
            "tags": ["samples"],
            "parameters": [
                {
                    "name": name,
                    "in": "header",
                    "required": True,
                    "schema": (
                        {"type": "string", "format": "uuid"}
                        if name == "Idempotency-Key"
                        else {"type": "string"}
                    ),
                }
                for name in (precondition, "Idempotency-Key")
            ],
            "requestBody": {"required": True, "content": response["content"]},
            "responses": {"200": response},
        }

    description = r'Read a value containing """ and \n literally.'
    spec["paths"]["/api/v2/example/{item}"] = {
        "parameters": [
            {"name": "item", "in": "path", "required": True, "schema": {"type": "integer"}}
        ],
        "get": {
            "operationId": "read_example",
            "description": description,
            "tags": ["samples"],
            "responses": {
                "200": {**response, "headers": {"eTaG": {"schema": {"type": "string"}}}},
            },
        },
        "put": write("replace_example", "If-Match"),
        "post": write("create_example", "If-None-Match"),
    }
    (tmp_path / "openapi.public.json").write_text(json.dumps(spec))
    subprocess.run([sys.executable, "scripts/generate.py"], cwd=tmp_path, check=True)
    # Import both clients from the newly generated package in a fresh interpreter.
    probe = f"""
import asyncio
import inspect
import sys
from uuid import UUID
import pytest
from proofline import ProoflineClient, AsyncProoflineClient, ProoflineError, models

async def result(call):
    return await call if inspect.isawaitable(call) else call

async def round_trip(client):
    assert inspect.getdoc(client.read_example) == {description!r}
    key = UUID(sys.argv[2])
    for item in (0, -1, True, 1.5, 1 << 63):
        with pytest.raises(ValueError, match="item"):
            await result(client.read_example(item))
    read = await result(client.read_example(7))
    assert read.body.answer == "seven"
    assert read.etag == '"rev-7"'
    assert (await result(client.read_example(9))).etag is None
    with pytest.raises(ProoflineError) as forbidden:
        await result(client.read_example(8))
    assert forbidden.value.status == 403
    updated = await result(client.replace_example(
        7, body=read.body, if_match=read.etag, idempotency_key=key,
    ))
    assert updated.answer == "seven"
    body = models.ExampleResult(answer="eight")
    created = await result(client.create_example(
        8, body=body, if_none_match="*", idempotency_key=key,
    ))
    assert created.answer == "eight"
    with pytest.raises(ProoflineError) as unavailable:
        await result(client.replace_example(
            9, body=read.body, if_match=read.etag, idempotency_key=key,
        ))
    assert unavailable.value.status == 503
    assert unavailable.value.detail == "Unavailable for [redacted]"
    with pytest.raises(ProoflineError) as redirected:
        await result(client.create_example(10, body=body, if_none_match="*", idempotency_key=key))
    assert redirected.value.status == 307

async def run():
    with ProoflineClient("sample-token", base_url=sys.argv[1]) as client:
        await round_trip(client)
    async with AsyncProoflineClient("sample-token", base_url=sys.argv[1]) as client:
        await round_trip(client)

asyncio.run(run())
"""
    key = "a0000000-0000-4000-8000-000000000001"
    with Server(lambda *_: Reply(body={})) as target:

        def respond(request: Request, _: int) -> Reply:
            item = request.path.rsplit("/", 1)[-1]
            if request.method == "GET":
                if item == "8":
                    return Reply(status=403, body={"type": "forbidden", "detail": "Unavailable"})
                headers = {"ETag": '"rev-7"'} if item == "7" else {}
                return Reply(body={"answer": "seven"}, headers=headers)
            if item == "9":
                return Reply(
                    status=503,
                    body={"detail": "Unavailable for sample-token"},
                    headers={"Retry-After": "0"},
                )
            if item == "10":
                return Reply(status=307, headers={"Location": f"{target.url}/elsewhere"})
            return Reply(body={"answer": "seven" if request.method == "PUT" else "eight"})

        with Server(respond) as peer:
            subprocess.run(
                [sys.executable, "-c", probe, peer.url, key],
                cwd=tmp_path,
                env={**os.environ, "PYTHONPATH": str(tmp_path)},
                check=True,
            )
        assert not target.requests
    assert [request.path for request in peer.requests if request.method == "GET"] == [
        "/api/v2/example/7",
        "/api/v2/example/9",
        "/api/v2/example/8",
    ] * 2
    writes = []
    for request in peer.requests:
        headers = {name.lower(): value for name, value in request.headers.items()}
        assert headers.get("authorization") == "Bearer sample-token"
        if request.method != "GET":
            writes.append(
                (
                    request.method,
                    request.path,
                    json.loads(request.body),
                    headers.get("if-match"),
                    headers.get("if-none-match"),
                    headers.get("idempotency-key"),
                )
            )
    assert (
        writes
        == [
            ("PUT", "/api/v2/example/7", {"answer": "seven"}, '"rev-7"', None, key),
            ("POST", "/api/v2/example/8", {"answer": "eight"}, None, "*", key),
            ("PUT", "/api/v2/example/9", {"answer": "seven"}, '"rev-7"', None, key),
            ("POST", "/api/v2/example/10", {"answer": "eight"}, None, "*", key),
        ]
        * 2
    )
