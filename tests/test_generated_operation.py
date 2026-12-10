"""Compatibility of generated SDK models and methods."""

import json
import os
import shutil
import subprocess
import sys
from datetime import UTC, datetime
from pathlib import Path

from proofline import models

from .http_server import Reply, Request, Server

SDK = Path(__file__).resolve().parents[1]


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

    spec["paths"]["/api/v2/example/{item}"] = {
        "parameters": [
            {"name": "item", "in": "path", "required": True, "schema": {"type": "integer"}}
        ],
        "get": {
            "operationId": "read_example",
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
    probe = """
import asyncio
import inspect
import sys
from uuid import UUID
import pytest
from proofline import ProoflineClient, AsyncProoflineClient, ProoflineError, models

async def result(call):
    return await call if inspect.isawaitable(call) else call

async def round_trip(client):
    key = UUID(sys.argv[2])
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
                # PUT is now retried (idempotent). Return 503 with Retry-After: 0
                # to trigger retries. The probe expects this to fail after retries.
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
    # PUT to example/9 is retried 4 times (initial + 3 retries) due to 503 + Retry-After: 0
    # The probe runs twice (sync + async), so 8 PUTs to example/9 total.
    expected_writes = [
        ("PUT", "/api/v2/example/7", {"answer": "seven"}, '"rev-7"', None, key),
        ("POST", "/api/v2/example/8", {"answer": "eight"}, None, "*", key),
    ] + [("PUT", "/api/v2/example/9", {"answer": "seven"}, '"rev-7"', None, key)] * 4 + [
        ("POST", "/api/v2/example/10", {"answer": "eight"}, None, "*", key),
    ]
    assert writes == expected_writes * 2
