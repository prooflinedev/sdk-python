from __future__ import annotations

import errno
import inspect
import json
from pathlib import Path

import pytest

from proofline import (
    CoverageFile,
    ProoflineError,
    read_coverage_files,
)
from proofline.coverage import MAX_BODY_BYTES

from .fixtures import FINDING, ORG, REPOSITORY, TOKEN
from .http_server import Reply, Request, Server
from .test_http import MODES, call, session


@MODES
async def test_upload_coverage_files_reads_verbatim_utf8_and_posts_reports(
    mode: str, tmp_path: Path
) -> None:
    lcov = "\ufeffSF:src/app.ts\r\nDA:1,1\r\nend_of_record\r\n"
    go_cov = "mode: set\nexample/main.go:1.1,1.2 1 0\n"
    sub = tmp_path / "web"
    sub.mkdir()
    (sub / "lcov.info").write_bytes(lcov.encode("utf-8"))
    (tmp_path / "go.out").write_bytes(go_cov.encode("utf-8"))
    sha = "c" * 40

    def respond(request: Request, index: int) -> Reply:
        return Reply(
            status=201,
            body={
                "report_id": str(FINDING),
                "tested_sha": sha,
                "created": True,
                "formats": ["LCOV", "GO_PROFILE"],
                "instrumented_lines": 2,
                "covered_lines": 1,
            },
        )

    with Server(respond) as server:
        async with session(mode, server.url) as client:
            uploaded = await call(
                client,
                "upload_coverage_files",
                ORG,
                REPOSITORY,
                tested_sha=sha,
                root=tmp_path,
                files=[
                    Path("web/lcov.info"),
                    CoverageFile(path=tmp_path / "go.out", name="go/coverage:nightly.out"),
                ],
            )
            assert uploaded.created is True
            assert uploaded.report_id == FINDING

    assert len(server.requests) == 1
    req = server.requests[0]
    assert req.method == "POST"
    assert req.path == f"/api/v1/organizations/{ORG}/repositories/{REPOSITORY}/coverage-reports"
    assert json.loads(req.body) == {
        "tested_sha": sha,
        "reports": [
            {"name": "web/lcov.info", "content": lcov},
            {"name": "go/coverage:nightly.out", "content": go_cov},
        ],
    }


def test_read_coverage_files_validates_inputs_paths_encoding_and_limits(tmp_path: Path) -> None:
    sha = "a" * 40
    lcov = tmp_path / "lcov.info"
    lcov.write_text("SF:a.py\nend_of_record\n", encoding="utf-8")
    outside = tmp_path.parent / "outside-coverage.info"
    outside.write_text("SF:x.py\n", encoding="utf-8")
    try:
        bad_bytes = tmp_path / "report.gz"
        bad_bytes.write_bytes(b"\x1f\x8b\xff")
        huge = tmp_path / "huge.info"
        with huge.open("wb") as handle:
            handle.seek(MAX_BODY_BYTES)
            handle.write(b"x")
        subdir = tmp_path / "dir"
        subdir.mkdir()

        for bad_sha in ("main", "c" * 12, sha.upper(), f"{sha}\n"):
            with pytest.raises(ValueError, match="40-character lowercase"):
                read_coverage_files(bad_sha, ["lcov.info"], root=tmp_path)

        with pytest.raises(ValueError, match="1 to 50"):
            read_coverage_files(sha, [], root=tmp_path)
        with pytest.raises(ValueError, match="1 to 50"):
            read_coverage_files(sha, ["lcov.info"] * 51, root=tmp_path)

        with pytest.raises(ValueError, match="unique"):
            read_coverage_files(sha, ["lcov.info", CoverageFile(path="lcov.info")], root=tmp_path)

        for bad_entry in (
            outside,
            "../outside-coverage.info",
            CoverageFile(path="lcov.info", name="/abs.info"),
            CoverageFile(path="lcov.info", name="C:/coverage/lcov.info"),
            CoverageFile(path="lcov.info", name="a\\b.info"),
            CoverageFile(path="lcov.info", name="report\0.info"),
            CoverageFile(path="lcov.info", name="a/../b.info"),
            CoverageFile(path="lcov.info", name=""),
        ):
            with pytest.raises(ValueError, match="inside root"):
                read_coverage_files(sha, [bad_entry], root=tmp_path)

        with pytest.raises(ValueError, match="regular file"):
            read_coverage_files(sha, ["dir"], root=tmp_path)
        with pytest.raises(ValueError, match="not UTF-8"):
            read_coverage_files(sha, ["report.gz"], root=tmp_path)
        with pytest.raises(ValueError, match="30 MiB"):
            read_coverage_files(sha, ["huge.info"], root=tmp_path)
        with pytest.raises(FileNotFoundError) as missing:
            read_coverage_files(sha, ["absent.info"], root=tmp_path)
        assert missing.value.errno == errno.ENOENT
    finally:
        outside.unlink(missing_ok=True)


def test_read_coverage_files_rejects_symlink_escape(tmp_path: Path) -> None:
    sha = "b" * 40
    outside = tmp_path.parent / "secret-outside.info"
    outside.write_text("SECRET", encoding="utf-8")
    link = tmp_path / "escape.info"
    try:
        try:
            link.symlink_to(outside)
        except (OSError, NotImplementedError):
            pytest.skip("symlinks unavailable without elevation on this host")
        with pytest.raises(ValueError, match="inside root"):
            read_coverage_files(sha, ["escape.info"], root=tmp_path)
    finally:
        outside.unlink(missing_ok=True)


@MODES
async def test_mcp_accepts_case_insensitive_json_content_type(mode: str) -> None:
    def respond(request: Request, index: int) -> Reply:
        payload = json.loads(request.body)
        if payload["method"] == "initialize":
            return Reply(
                headers={"Content-Type": "Application/JSON; charset=utf-8"},
                body={"jsonrpc": "2.0", "id": 1, "result": {"protocolVersion": "2025-11-25"}},
            )
        if payload["method"] == "notifications/initialized":
            return Reply(status=202, body=b"")
        return Reply(
            headers={"Content-Type": "APPLICATION/JSON"},
            body={
                "jsonrpc": "2.0",
                "id": 2,
                "result": {
                    "content": [{"type": "text", "text": "ok"}],
                    "structuredContent": {"ok": True, "data": {"organizations": []}},
                },
            },
        )

    with Server(respond) as server:
        async with session(mode, server.url) as client:
            reply = client.mcp.list_organizations()
            res = await reply if inspect.isawaitable(reply) else reply
            assert res["structuredContent"]["data"]["organizations"] == []
            assert server.requests[0].headers["Authorization"] == f"Bearer {TOKEN}"


def test_upload_coverage_files_surfaces_server_problem(tmp_path: Path) -> None:
    (tmp_path / "lcov.info").write_text("SF:a.py\nend_of_record\n", encoding="utf-8")

    def respond(request: Request, index: int) -> Reply:
        return Reply(
            status=422,
            headers={"Content-Type": "application/problem+json"},
            body={
                "title": "coverage upload refused",
                "status": 422,
                "detail": "Unsupported report",
            },
        )

    with Server(respond) as server:
        with pytest.raises(ProoflineError) as raised:
            from proofline import ProoflineClient

            with ProoflineClient(TOKEN, base_url=server.url) as client:
                client.upload_coverage_files(
                    ORG, REPOSITORY, tested_sha="d" * 40, root=tmp_path, files=["lcov.info"]
                )
        assert raised.value.status == 422
        assert raised.value.title == "coverage upload refused"
