"""Sync a repository's reviewer guidance into coding-agent instruction files.

Coding agents read files such as ``AGENTS.md`` and ``CLAUDE.md`` before they
write code. Keeping the repository's Proofline reviewer guidance in one
managed block there lets an agent follow the rules the reviewer checks before
a pull request exists. Run ``python -m proofline.guidance [--check] PATH...``.
"""

from __future__ import annotations

import argparse
import difflib
import os
import sys
from pathlib import Path
from uuid import UUID

from ._generated.models.repository_guidance import RepositoryGuidance
from ._transport import ProoflineError
from .client import ProoflineClient

START = "<!-- proofline:review-guidance:start -->"
END = "<!-- proofline:review-guidance:end -->"
HEADER = (
    "## Proofline review guidance",
    "",
    "Proofline reviews pull requests in this repository against this guidance.",
    "It is synced by `python -m proofline.guidance`; change it in Proofline, not here.",
    "",
)


def _prompt(guidance: RepositoryGuidance | str | None) -> str:
    if isinstance(guidance, RepositoryGuidance):
        guidance = guidance.additional_prompt if isinstance(guidance.additional_prompt, str) else ""
    return (guidance or "").strip()


def apply_review_guidance(text: str, guidance: RepositoryGuidance | str | None) -> str:
    """Return ``text`` with its managed guidance block added, replaced or removed.

    Guidance that is unset or blank removes the block. Text outside the block
    stays byte-identical, except that a new block is appended after one blank
    line and a removed block takes one adjacent blank line with it. The block
    uses the line ending of the text's first line.
    """
    prompt = _prompt(guidance)
    if START in prompt or END in prompt:
        raise ValueError("The review guidance contains a Proofline guidance marker.")
    starts, ends = text.count(START), text.count(END)
    if starts > 1 or ends > 1:
        raise ValueError("A Proofline guidance marker appears more than once.")
    if starts != ends:
        raise ValueError("A Proofline guidance marker has no matching start or end marker.")
    first = text.find("\n")
    eol = "\r\n" if first > 0 and text[first - 1] == "\r" else "\n"
    lines = [START, *HEADER, *prompt.replace("\r\n", "\n").split("\n"), END]
    block = eol.join(lines) if prompt else ""
    if not starts:
        if not block:
            return text
        if not text:
            return block + eol
        return text + ("" if text.endswith("\n") else eol) + eol + block + eol
    begin, end = text.index(START), text.index(END) + len(END)
    if end < begin:
        raise ValueError("The Proofline guidance end marker comes before the start marker.")
    before, after = text[:begin], text[end:]
    if block:
        return before + block + after
    if before and not before.endswith("\n"):
        return before + after
    after = after.removeprefix(eol)
    if before.endswith(eol + eol) or before == eol:
        before = before[: -len(eol)]
    elif not before:
        after = after.removeprefix(eol)
    return before + after


def _change(file: Path, guidance: RepositoryGuidance | str | None) -> tuple[str, str] | None:
    current = file.read_bytes().decode() if file.exists() else None
    if current is None and not _prompt(guidance):
        return None
    updated = apply_review_guidance(current or "", guidance)
    return None if updated == current else (current or "", updated)


def write_review_guidance(
    path: str | os.PathLike[str],
    guidance: RepositoryGuidance | str | None,
    *,
    check: bool = False,
) -> bool:
    """Sync the guidance block in the file at ``path``; return whether it changed.

    With ``check=True`` nothing is written. The file is rewritten in place, so a
    symbolic link stays a link, and a missing file is created only when there
    is guidance to write.
    """
    change = _change(Path(path), guidance)
    if change is not None and not check:
        Path(path).write_bytes(change[1].encode())
    return change is not None


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="python -m proofline.guidance",
        description="Sync a repository's Proofline reviewer guidance into agent instruction files.",
    )
    parser.add_argument(
        "paths", nargs="+", type=Path, metavar="PATH", help="file to sync, such as AGENTS.md"
    )
    parser.add_argument(
        "--check", action="store_true", help="write nothing; print a diff and exit 1 when stale"
    )
    parser.add_argument(
        "--organization-id",
        type=UUID,
        default=os.environ.get("PROOFLINE_ORGANIZATION_ID"),
        help="default: $PROOFLINE_ORGANIZATION_ID",
    )
    parser.add_argument(
        "--repository-id",
        type=UUID,
        default=os.environ.get("PROOFLINE_REPOSITORY_ID"),
        help="default: $PROOFLINE_REPOSITORY_ID",
    )
    parser.add_argument("--base-url", default="https://proofline.sh")
    args = parser.parse_args(argv)
    if args.organization_id is None or args.repository_id is None:
        parser.error(
            "pass --organization-id and --repository-id, or set "
            "PROOFLINE_ORGANIZATION_ID and PROOFLINE_REPOSITORY_ID"
        )
    try:
        with ProoflineClient(base_url=args.base_url) as client:
            guidance = client.get_review_guidance(args.organization_id, args.repository_id)
        # Read and apply every file before writing any, so a bad file changes nothing.
        changes = [(path, _change(path, guidance)) for path in args.paths]
        pending = [(path, *change) for path, change in changes if change is not None]
    except ProoflineError as error:
        detail = ": ".join(part for part in (error.title, error.detail) if part)
        print(f"{parser.prog}: HTTP {error.status} {detail}", file=sys.stderr)
        return 2
    except (OSError, ValueError) as error:
        print(f"{parser.prog}: {error}", file=sys.stderr)
        return 2
    for path, current, updated in pending:
        if args.check:
            sys.stdout.writelines(
                difflib.unified_diff(
                    current.splitlines(keepends=True),
                    updated.splitlines(keepends=True),
                    f"a/{path}",
                    f"b/{path}",
                )
            )
        else:
            path.write_bytes(updated.encode())
            print(f"Updated {path}")
    return 1 if args.check and pending else 0


if __name__ == "__main__":
    sys.exit(main())
