"""Exercise an installed artifact against a real local HTTP peer."""

from __future__ import annotations

import asyncio
import importlib.metadata
import json
import sys
import threading
from collections.abc import Iterator
from contextlib import contextmanager
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit
from uuid import UUID

import proofline
from proofline import AsyncProoflineClient, ProoflineClient, ReviewFilters, SecretStr, models

ORG = UUID("00000000-0000-4000-8000-000000000001")
REVIEW = UUID("00000000-0000-4000-8000-000000000002")
ASSESSMENT = UUID("00000000-0000-4000-8000-000000000003")
FINDING = UUID("00000000-0000-4000-8000-000000000004")
REPOSITORY = UUID("00000000-0000-4000-8000-000000000005")
HOST = "git.corp.example:8443/gitlab"
FULL_NAME = "group/sub/project"
TOKEN = "pln_synthetic_installed_package_token"
QUERY = '(status:COMPLETED OR status:FAILED) AND -author:"release bot"'


@contextmanager
def rejected_repository_path() -> Iterator[None]:
    try:
        yield
    except ValueError as error:
        assert "leaf repository name" in str(error)
    else:
        raise AssertionError("Expected a repository path to raise ValueError")


def main() -> None:
    if not Path(proofline.__file__).resolve().is_relative_to(Path(sys.prefix).resolve()):
        raise SystemExit("The smoke test must import the installed artifact, not checkout source.")
    package_version = importlib.metadata.version("proofline-sdk")
    assert proofline.__version__ == package_version
    calls: list[str] = []
    filters: ReviewFilters = {"query": QUERY}
    finding = {
        "id": str(FINDING),
        "severity": "HIGH",
        "risk_domain": "SECURITY",
        "claim": "Synthetic installed-package finding.",
        "impact": "Synthetic consequence.",
        "symbols": [],
        "lifecycle_state": "OPEN",
        "evidence_refs": [],
        "rule_refs": [],
        "comment_reactions": [],
    }
    review = {
        "id": str(REVIEW),
        "public_key": "synthetic-review",
        "kind": "PR",
        "status": "COMPLETED",
        "assessment_count": 1,
        "environment_display_names": [],
        "finding_count": 0,
        "trigger_origin": "MANUAL",
        "publication": "WITHHELD",
        "created_at": "2026-01-01T00:00:00Z",
        "stoppable": False,
        "related_reviews": [],
        "subjects": [],
        "actions": {
            "promote_findings": False,
            "publish": False,
            "rerun": False,
            "stop": False,
            "validate_findings": False,
        },
        "assessments": [
            {
                "id": str(ASSESSMENT),
                "environment_display_name": "Synthetic",
                "status": "INCOMPLETE",
                "domains": [],
                "findings": [],
                "reason_codes": ["WORLD_UNAVAILABLE"],
                "checks": {"families": [], "receipt_recorded": False, "status": "UNKNOWN"},
            }
        ],
    }

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, format: str, *args: object) -> None:
            pass

        def do_GET(self) -> None:
            assert self.headers["Authorization"] == f"Bearer {TOKEN}"
            assert self.headers["User-Agent"] == f"proofline-python/{package_version}"
            calls.append(self.path)
            body: object = finding if "/findings/" in self.path else review
            path = urlsplit(self.path)
            if path.path == f"/api/v1/organizations/{ORG}/repositories/source":
                assert parse_qs(path.query) == {
                    "provider": ["gitlab"],
                    "host": [HOST],
                    "full_name": [FULL_NAME],
                }
                body = {
                    "repository_id": str(REPOSITORY),
                    "provider": "gitlab",
                    "host": HOST,
                    "full_name": FULL_NAME,
                    "object_id": "17",
                    "permalink": f"{path.path}?repository_id={REPOSITORY}",
                }
            elif path.path in (
                f"/api/v1/organizations/{ORG}/reviews",
                f"/api/v1/organizations/{ORG}/reviews/pr/project/42",
            ):
                if "/reviews/pr/" in path.path:
                    assert parse_qs(path.query)["repository"] == [str(REPOSITORY)]
                assert parse_qs(path.query)["query"] == [QUERY]
                assert "search" not in parse_qs(path.query)
                body = {
                    "filters": {"repositories": [], "environments": [], "authors": []},
                    "items": [],
                    "truncated": False,
                }
            payload = json.dumps(body).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(payload)))
            self.end_headers()
            self.wfile.write(payload)

    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    thread = threading.Thread(target=server.serve_forever, kwargs={"poll_interval": 0.01})
    thread.start()
    url = f"http://127.0.0.1:{server.server_port}"

    async def asynchronous() -> None:
        async with AsyncProoflineClient(SecretStr(TOKEN), base_url=url) as client:
            assert (await client.list_reviews(ORG, query=QUERY)).items == []
            with rejected_repository_path():
                await client.list_pull_request_reviews(ORG, FULL_NAME, 42)
            with rejected_repository_path():
                await client.get_pull_request_review(ORG, FULL_NAME, 42, 1)
            repository = await client.resolve_source_repository(
                ORG, provider=models.SourceProvider.GITLAB, host=HOST, full_name=FULL_NAME
            )
            history = await client.list_pull_request_reviews(
                ORG, "project", 42, filters={"query": QUERY, "repository": repository.repository_id}
            )
            assert history.items == []
            assert [item async for item in client.iter_reviews(ORG, filters=filters)] == []
            pull_request_filters: ReviewFilters = {
                "query": QUERY,
                "repository": repository.repository_id,
            }
            assert [
                item
                async for item in client.iter_pull_request_reviews(
                    ORG, "project", 42, filters=pull_request_filters
                )
            ] == []
            assert (await client.get_finding(ORG, FINDING)).id == FINDING
            result = await client.wait_for_review(ORG, REVIEW, timeout=2)
            assert result.status == "INCOMPLETE"
            assert result.gaps[0].reason_codes[0] == "WORLD_UNAVAILABLE"
            assert TOKEN not in repr(client)

    try:
        with ProoflineClient(SecretStr(TOKEN), base_url=url) as client:
            assert client.list_reviews(ORG, query=QUERY).items == []
            with rejected_repository_path():
                client.list_pull_request_reviews(ORG, FULL_NAME, 42)
            with rejected_repository_path():
                client.get_pull_request_review(ORG, FULL_NAME, 42, 1)
            repository = client.resolve_source_repository(
                ORG, provider=models.SourceProvider.GITLAB, host=HOST, full_name=FULL_NAME
            )
            history = client.list_pull_request_reviews(
                ORG, "project", 42, filters={"query": QUERY, "repository": repository.repository_id}
            )
            assert history.items == []
            assert list(client.iter_reviews(ORG, filters=filters)) == []
            pull_request_filters: ReviewFilters = {
                "query": QUERY,
                "repository": repository.repository_id,
            }
            assert (
                list(
                    client.iter_pull_request_reviews(
                        ORG, "project", 42, filters=pull_request_filters
                    )
                )
                == []
            )
            assert client.get_finding(ORG, FINDING).id == FINDING
            result = client.wait_for_review(ORG, REVIEW, timeout=2)
            assert result.status == "INCOMPLETE"
            assert result.gaps[0].reason_codes[0] == "WORLD_UNAVAILABLE"
            assert TOKEN not in repr(client)
        asyncio.run(asynchronous())
        assert len(calls) == 14
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=2)
    print("Installed Python SDK sync/async HTTP smoke passed.")


if __name__ == "__main__":
    main()
