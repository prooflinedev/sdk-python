from __future__ import annotations

import subprocess
from pathlib import Path
from uuid import UUID, uuid4

import pytest

from proofline import (
    AsyncProoflineClient,
    PatchReviewRequest,
    PatchSummary,
    PatchTriggerSource,
    ProoflineClient,
    build_patch_review_request,
    read_git_patch,
    validate_patch,
)
from proofline._generated.types import UNSET

VALID_SHA = "A" * 20 + "b" * 20
VALID_PATCH = """\
diff --git a/src/app.py b/src/app.py
index 1111111..2222222 100644
--- a/src/app.py
+++ b/src/app.py
@@ -1,2 +1,3 @@
 def hello() -> str:
-    return "hi"
+    return "hello"
+
diff --git a/README.md b/README.md
index 3333333..4444444 100644
--- a/README.md
+++ b/README.md
@@ -1 +1 @@
-old
+new
"""


def _git(repo: Path, *args: str) -> str:
    completed = subprocess.run(
        ["git", "-C", str(repo), *args],
        check=True,
        capture_output=True,
        text=True,
    )
    return completed.stdout.strip()


def _init_repo(repo: Path) -> str:
    _git(repo, "init")
    _git(repo, "config", "user.email", "test@example.com")
    _git(repo, "config", "user.name", "Test User")
    (repo / "app.py").write_text("x = 1\n", encoding="utf-8")
    (repo / "notes.md").write_text("hello\n", encoding="utf-8")
    _git(repo, "add", ".")
    _git(repo, "commit", "-m", "initial")
    return _git(repo, "rev-parse", "HEAD")


def test_validate_patch_extracts_summary() -> None:
    summary = validate_patch(VALID_PATCH)
    assert summary == PatchSummary(
        file_count=2,
        byte_size=len(VALID_PATCH.encode("utf-8")),
        hunk_count=2,
        files=("src/app.py", "README.md"),
    )


def test_validate_patch_ignores_markers_inside_hunk_content() -> None:
    patch = """\
diff --git a/docs/patch_notes.md b/docs/patch_notes.md
index 1111111..2222222 100644
--- a/docs/patch_notes.md
+++ b/docs/patch_notes.md
@@ -1 +1,5 @@
 # Docs
+Binary files a/foo.bin and b/foo.bin differ
+GIT binary patch
+new file mode 120000
+Subproject commit 0123456789abcdef0123456789abcdef01234567
"""
    summary = validate_patch(patch)
    assert summary.file_count == 1
    assert summary.hunk_count == 1
    assert summary.files == ("docs/patch_notes.md",)


@pytest.mark.parametrize(
    ("bad_patch", "match"),
    [
        ("", "empty"),
        ("   \n\t ", "empty"),
        ("not a diff at all", "diff --git"),
        (VALID_PATCH + "\x00", "NUL"),
        (
            "diff --git a/img.png b/img.png\nBinary files a/img.png and b/img.png differ\n",
            "binary",
        ),
        (
            "diff --git a/img.png b/img.png\nGIT binary patch\nliteral 0\n",
            "binary",
        ),
        (
            "diff --git a/link b/link\nnew file mode 120000\nindex 0000000..1111111\n",
            "symbolic link",
        ),
        (
            "diff --git a/link b/link\nold mode 100644\nnew mode 120000\n",
            "symbolic link",
        ),
        (
            "diff --git a/sub b/sub\nnew file mode 160000\nindex 0000000..1111111\n",
            "submodule",
        ),
        (
            "diff --git a/sub b/sub\nindex 1111111..2222222 160000\n"
            "Subproject commit 0123456789abcdef0123456789abcdef01234567\n",
            "submodule",
        ),
    ],
)
def test_validate_patch_rejects_invalid_inputs(bad_patch: str, match: str) -> None:
    with pytest.raises(ValueError, match=match):
        validate_patch(bad_patch)


def test_validate_patch_enforces_byte_and_file_limits() -> None:
    with pytest.raises(ValueError, match="byte limit"):
        validate_patch(VALID_PATCH, max_bytes=16)
    with pytest.raises(ValueError, match="file limit"):
        validate_patch(VALID_PATCH, max_files=1)


def test_build_patch_review_request_normalizes_and_omits_unset() -> None:
    request = build_patch_review_request(VALID_SHA, VALID_PATCH)
    assert request.base_commit_sha == VALID_SHA.lower()
    assert request.trigger_source is UNSET
    assert request.verify_finding_ids is UNSET
    assert request.to_dict() == {
        "base_commit_sha": VALID_SHA.lower(),
        "patch": VALID_PATCH,
    }

    finding_id = uuid4()
    with_opts = build_patch_review_request(
        VALID_SHA,
        VALID_PATCH,
        trigger_source=PatchTriggerSource.HOOK_PRE_COMMIT,
        verify_finding_ids=[str(finding_id)],
    )
    assert with_opts.trigger_source is PatchTriggerSource.HOOK_PRE_COMMIT
    assert with_opts.verify_finding_ids == [finding_id]


def test_build_patch_review_request_rejects_bad_sha_and_findings() -> None:
    with pytest.raises(ValueError, match="40-character"):
        build_patch_review_request("deadbeef", VALID_PATCH)
    with pytest.raises(ValueError, match="sequence"):
        build_patch_review_request(VALID_SHA, VALID_PATCH, verify_finding_ids=str(uuid4()))
    dup = uuid4()
    with pytest.raises(ValueError, match="distinct"):
        build_patch_review_request(VALID_SHA, VALID_PATCH, verify_finding_ids=[dup, str(dup)])
    too_many = [uuid4() for _ in range(21)]
    with pytest.raises(ValueError, match="at most 20"):
        build_patch_review_request(VALID_SHA, VALID_PATCH, verify_finding_ids=too_many)
    with pytest.raises(ValueError, match="PatchTriggerSource"):
        build_patch_review_request(VALID_SHA, VALID_PATCH, trigger_source="pre-commit")  # type: ignore[arg-type]


def test_read_git_patch_staged_unstaged_and_paths(tmp_path: Path) -> None:
    sha = _init_repo(tmp_path)
    (tmp_path / "app.py").write_text("x = 2\n", encoding="utf-8")
    (tmp_path / "notes.md").write_text("updated\n", encoding="utf-8")

    # Unstaged full diff
    got_sha, patch = read_git_patch(tmp_path)
    assert got_sha == sha
    summary = validate_patch(patch)
    assert summary.files == ("app.py", "notes.md")

    # Filtered by path
    _, filtered = read_git_patch(tmp_path, paths=["app.py"])
    assert validate_patch(filtered).files == ("app.py",)

    # Staged only
    _git(tmp_path, "add", "notes.md")
    _, staged_patch = read_git_patch(tmp_path, staged=True)
    assert validate_patch(staged_patch).files == ("notes.md",)


def test_read_git_patch_rejects_bad_base_and_binary_change(tmp_path: Path) -> None:
    _init_repo(tmp_path)
    with pytest.raises(ValueError, match="must not be empty"):
        read_git_patch(tmp_path)
    with pytest.raises(ValueError, match="start with '-'"):
        read_git_patch(tmp_path, base="--output=oops")
    with pytest.raises(ValueError, match="git command failed"):
        read_git_patch(tmp_path, base="nonexistent-ref")

    (tmp_path / "blob.bin").write_bytes(b"\x00\x01\x02\x03")
    _git(tmp_path, "add", "blob.bin")
    with pytest.raises(ValueError, match="binary"):
        read_git_patch(tmp_path, staged=True)


def test_client_request_patch_review_from_git_delegates(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    sha = _init_repo(tmp_path)
    (tmp_path / "app.py").write_text("x = 42\n", encoding="utf-8")
    org_id = uuid4()
    repo_id = uuid4()
    captured: dict[str, object] = {}

    sentinel = object()

    def fake_request_patch_review(
        self: ProoflineClient, o_id: UUID, r_id: UUID, *, body: object
    ) -> object:
        captured["org_id"] = o_id
        captured["repo_id"] = r_id
        captured["body"] = body
        return sentinel

    monkeypatch.setattr(ProoflineClient, "request_patch_review", fake_request_patch_review)
    with ProoflineClient("test-token") as client:
        result = client.request_patch_review_from_git(
            org_id,
            repo_id,
            repo_path=tmp_path,
            trigger_source=PatchTriggerSource.HOOK_PRE_PUSH,
        )
    assert result is sentinel
    assert captured["org_id"] == org_id
    assert captured["repo_id"] == repo_id
    body = captured["body"]
    assert isinstance(body, PatchReviewRequest)
    assert body.base_commit_sha == sha
    assert body.trigger_source is PatchTriggerSource.HOOK_PRE_PUSH


async def test_async_client_request_patch_review_from_git_delegates(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    sha = _init_repo(tmp_path)
    (tmp_path / "app.py").write_text("x = 99\n", encoding="utf-8")
    org_id = uuid4()
    repo_id = uuid4()
    captured: dict[str, object] = {}
    sentinel = object()

    async def fake_request_patch_review(
        self: AsyncProoflineClient, o_id: UUID, r_id: UUID, *, body: object
    ) -> object:
        captured["org_id"] = o_id
        captured["repo_id"] = r_id
        captured["body"] = body
        return sentinel

    monkeypatch.setattr(AsyncProoflineClient, "request_patch_review", fake_request_patch_review)
    async with AsyncProoflineClient("test-token") as client:
        result = await client.request_patch_review_from_git(org_id, repo_id, repo_path=tmp_path)
    assert result is sentinel
    assert captured["org_id"] == org_id
    assert captured["repo_id"] == repo_id
    body = captured["body"]
    assert isinstance(body, PatchReviewRequest)
    assert body.base_commit_sha == sha
