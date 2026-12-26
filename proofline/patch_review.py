"""Build and validate local git patch review requests before calling the API."""

from __future__ import annotations

import re
import subprocess
from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path
from uuid import UUID

from ._generated.models.patch_review_request import PatchReviewRequest
from ._generated.models.patch_trigger_source import PatchTriggerSource
from ._generated.types import UNSET
from ._transport import path_uuid

MAX_PATCH_BYTES = 5 * 1024 * 1024
MAX_PATCH_FILES = 3000
MAX_VERIFY_FINDING_IDS = 20

_SHA_RE = re.compile(r"^[0-9a-fA-F]{40}$")
_DIFF_HEADER_RE = re.compile(r"^diff --git (\"[^\"]+\"|\S+) (\"[^\"]+\"|\S+)$")
_SPECIAL_MODE_RE = re.compile(r"^(?:new|deleted|old) (?:file )?mode (120000|160000)$")
_BINARY_MARKER_RE = re.compile(r"^(?:GIT binary patch$|Binary files .+ differ$)")
_SUBPROJECT_RE = re.compile(r"^Subproject commit ")
_HUNK_HEADER_RE = re.compile(r"^@@ -\d+(?:,\d+)? \+\d+(?:,\d+)? @@")


@dataclass(frozen=True)
class PatchSummary:
    """Validated metadata extracted from a unified git diff."""

    file_count: int
    byte_size: int
    hunk_count: int
    files: tuple[str, ...]


def _unquote_git_path(token: str) -> str:
    if len(token) >= 2 and token[0] == '"' and token[-1] == '"':
        token = token[1:-1].replace(r"\\", "\\").replace(r"\"", '"')
    if token.startswith(("a/", "b/")):
        return token[2:]
    return token


def validate_base_commit_sha(base_commit_sha: str) -> str:
    """Validate and normalize a 40-character hexadecimal base commit SHA."""
    if not isinstance(base_commit_sha, str) or not _SHA_RE.fullmatch(base_commit_sha):
        raise ValueError("base_commit_sha must be a full 40-character hexadecimal commit SHA.")
    return base_commit_sha.lower()


def validate_verify_finding_ids(
    finding_ids: Sequence[UUID | str] | None,
) -> list[UUID]:
    """Validate optional finding series IDs for local reverification."""
    if finding_ids is None:
        return []
    if isinstance(finding_ids, (str, bytes)) or not isinstance(finding_ids, Sequence):
        raise ValueError("verify_finding_ids must be a sequence of up to 20 UUID values.")
    if len(finding_ids) > MAX_VERIFY_FINDING_IDS:
        raise ValueError(f"verify_finding_ids accepts at most {MAX_VERIFY_FINDING_IDS} UUIDs.")
    seen: set[UUID] = set()
    normalized: list[UUID] = []
    for item in finding_ids:
        parsed = path_uuid("verify_finding_ids entry", item)
        if parsed in seen:
            raise ValueError("verify_finding_ids must contain distinct UUIDs.")
        seen.add(parsed)
        normalized.append(parsed)
    return normalized


def validate_patch(
    patch: str,
    *,
    max_bytes: int = MAX_PATCH_BYTES,
    max_files: int = MAX_PATCH_FILES,
) -> PatchSummary:
    """Validate a unified diff against the patch review API contract.

    Refuses empty diffs, NUL bytes, payloads exceeding ``max_bytes`` or
    ``max_files``, binary changes, symbolic links (mode 120000), and
    submodules (mode 160000 / ``Subproject commit``). Checks run only on
    diff metadata headers so added or removed source lines mentioning those
    strings are not rejected.
    """
    if not isinstance(patch, str):
        raise ValueError("patch must be a UTF-8 string.")
    if not patch.strip():
        raise ValueError("patch must not be empty.")
    if "\x00" in patch:
        raise ValueError("patch must not contain NUL bytes.")
    if max_bytes < 1:
        raise ValueError("max_bytes must be a positive integer.")
    if max_files < 1:
        raise ValueError("max_files must be a positive integer.")

    byte_size = len(patch.encode("utf-8"))
    if byte_size > max_bytes:
        raise ValueError(f"patch exceeds the {max_bytes} byte limit ({byte_size} bytes).")

    files: list[str] = []
    current_file: str | None = None
    in_header = False
    hunk_count = 0

    for line in patch.splitlines():
        if line.startswith("diff --git "):
            header = _DIFF_HEADER_RE.match(line)
            if header is None:
                raise ValueError(f"Malformed diff header: {line!r}")
            current_file = _unquote_git_path(header.group(2))
            files.append(current_file)
            if len(files) > max_files:
                raise ValueError(f"patch exceeds the {max_files} file limit.")
            in_header = True
            continue

        if not in_header:
            if _HUNK_HEADER_RE.match(line):
                hunk_count += 1
            continue

        if _HUNK_HEADER_RE.match(line):
            in_header = False
            hunk_count += 1
            continue

        mode_match = _SPECIAL_MODE_RE.match(line)
        if mode_match is not None:
            kind = "symbolic link" if mode_match.group(1) == "120000" else "submodule"
            label = current_file or "<unknown>"
            raise ValueError(
                f"patch contains unsupported {kind} change in {label!r}; "
                "only regular text file changes are supported."
            )

        if _SUBPROJECT_RE.match(line):
            label = current_file or "<unknown>"
            raise ValueError(
                f"patch contains unsupported submodule change in {label!r}; "
                "only regular text file changes are supported."
            )

        if _BINARY_MARKER_RE.match(line):
            label = current_file or "<unknown>"
            raise ValueError(
                f"patch contains unsupported binary change in {label!r}; "
                "only regular text file changes are supported."
            )

    if not files:
        raise ValueError(
            "patch must contain at least one unified diff header starting with 'diff --git '."
        )

    return PatchSummary(
        file_count=len(files),
        byte_size=byte_size,
        hunk_count=hunk_count,
        files=tuple(files),
    )


def build_patch_review_request(
    base_commit_sha: str,
    patch: str,
    *,
    trigger_source: PatchTriggerSource | None = None,
    verify_finding_ids: Sequence[UUID | str] | None = None,
    max_bytes: int = MAX_PATCH_BYTES,
    max_files: int = MAX_PATCH_FILES,
) -> PatchReviewRequest:
    """Validate inputs and construct a ``PatchReviewRequest``."""
    sha = validate_base_commit_sha(base_commit_sha)
    validate_patch(patch, max_bytes=max_bytes, max_files=max_files)
    if trigger_source is not None and not isinstance(trigger_source, PatchTriggerSource):
        raise ValueError("trigger_source must be a PatchTriggerSource or None.")
    finding_ids = validate_verify_finding_ids(verify_finding_ids)

    return PatchReviewRequest(
        base_commit_sha=sha,
        patch=patch,
        trigger_source=trigger_source if trigger_source is not None else UNSET,
        verify_finding_ids=finding_ids if finding_ids else UNSET,
    )


def _run_git(repo_path: Path, args: Sequence[str]) -> bytes:
    try:
        completed = subprocess.run(
            ["git", "-C", str(repo_path), "--no-pager", *args],
            check=False,
            capture_output=True,
        )
    except OSError as error:
        raise ValueError(f"Failed to invoke git: {error}") from error
    if completed.returncode != 0:
        detail = completed.stderr.decode("utf-8", errors="replace").strip()
        raise ValueError(f"git command failed ({completed.returncode}): {detail}")
    return completed.stdout


def read_git_patch(
    repo_path: str | Path = ".",
    *,
    base: str = "HEAD",
    staged: bool = False,
    paths: Sequence[str] | None = None,
    max_bytes: int = MAX_PATCH_BYTES,
    max_files: int = MAX_PATCH_FILES,
) -> tuple[str, str]:
    """Read and validate a unified diff from a local git repository.

    Returns ``(base_commit_sha, patch)`` ready for ``PatchReviewRequest``.
    """
    if not isinstance(base, str) or not base.strip() or base.startswith("-"):
        raise ValueError("base must be a non-empty git revision that does not start with '-'.")
    if paths is not None and (isinstance(paths, (str, bytes)) or not isinstance(paths, Sequence)):
        raise ValueError("paths must be a sequence of repository path strings or None.")

    root = Path(repo_path)
    if not root.exists():
        raise ValueError(f"Repository path does not exist: {root}")

    raw_sha = _run_git(root, ["rev-parse", "--verify", "--end-of-options", f"{base}^{{commit}}"])
    base_commit_sha = validate_base_commit_sha(raw_sha.decode("ascii", errors="strict").strip())

    diff_args = ["diff", "--no-ext-diff", "--no-color"]
    if staged:
        diff_args.append("--cached")
    diff_args.append(base_commit_sha)
    if paths:
        diff_args.append("--")
        diff_args.extend(str(p) for p in paths)

    raw_patch = _run_git(root, diff_args)
    if len(raw_patch) > max_bytes:
        raise ValueError(f"patch exceeds the {max_bytes} byte limit ({len(raw_patch)} bytes).")
    try:
        patch = raw_patch.decode("utf-8", errors="strict")
    except UnicodeDecodeError as error:
        raise ValueError("patch output from git is not valid UTF-8 text.") from error

    validate_patch(patch, max_bytes=max_bytes, max_files=max_files)
    return base_commit_sha, patch
