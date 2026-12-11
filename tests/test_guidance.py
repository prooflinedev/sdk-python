from __future__ import annotations

import os
from pathlib import Path
from uuid import UUID

import pytest

from proofline import RepositoryGuidance
from proofline.guidance import END, START, apply_review_guidance, main, write_review_guidance

from .fixtures import ORG, REPOSITORY, TOKEN
from .http_server import Reply, Request, Server

RULES = "Never call blocking I/O from a request handler.\nEvery migration is reversible."
AGENTS = "# Agents\n\nRun the tests before committing.\n"


def test_adds_one_block_after_a_blank_line_and_is_idempotent() -> None:
    added = apply_review_guidance(AGENTS, RULES)
    assert added.startswith(AGENTS + "\n" + START + "\n")
    assert added.endswith(RULES + "\n" + END + "\n")
    assert apply_review_guidance(added, RULES) == added
    assert apply_review_guidance(AGENTS.rstrip("\n"), RULES) == added
    assert apply_review_guidance("", RULES) == added.removeprefix(AGENTS + "\n")


def test_replaces_the_block_in_place_and_keeps_the_rest_byte_identical() -> None:
    old = apply_review_guidance("", "Old rule.")
    text = "# Top\n" + old + "\n## Bottom\n\ttabs  and trailing spaces  \n"
    replaced = apply_review_guidance(text, RULES)
    assert replaced == "# Top\n" + apply_review_guidance("", RULES) + text.split(old)[1]
    assert "Old rule." not in replaced


@pytest.mark.parametrize("guidance", [None, "", " \n\t", RepositoryGuidance(REPOSITORY)])
def test_no_guidance_removes_the_block_and_its_blank_line(
    guidance: RepositoryGuidance | str | None,
) -> None:
    assert apply_review_guidance(apply_review_guidance(AGENTS, RULES), guidance) == AGENTS
    assert apply_review_guidance(AGENTS, guidance) == AGENTS
    block = apply_review_guidance("", RULES)
    assert apply_review_guidance(block, guidance) == ""
    assert apply_review_guidance(block + "\nTail\n", guidance) == "Tail\n"
    assert apply_review_guidance("Head\n\n" + block + "\nTail\n", guidance) == "Head\n\nTail\n"


def test_accepts_the_api_model_and_normalizes_guidance_line_endings() -> None:
    model = RepositoryGuidance(REPOSITORY, additional_prompt="\n" + RULES.replace("\n", "\r\n"))
    assert apply_review_guidance(AGENTS, model) == apply_review_guidance(AGENTS, RULES)


def test_crlf_files_keep_crlf() -> None:
    text = AGENTS.replace("\n", "\r\n")
    added = apply_review_guidance(text, RULES)
    assert added.startswith(text)
    assert "\n" not in added.replace("\r\n", "")
    assert apply_review_guidance(added, None) == text


@pytest.mark.parametrize(
    ("text", "message"),
    [
        (f"{START}\n", "no matching"),
        (f"{END}\n", "no matching"),
        (f"{START}\n{START}\n{END}\n", "more than once"),
        (f"{START}\n{END}\n{END}\n", "more than once"),
        (f"{END}\n{START}\n", "before the start"),
    ],
)
def test_malformed_markers_are_refused(text: str, message: str) -> None:
    for guidance in (RULES, None):
        with pytest.raises(ValueError, match=message):
            apply_review_guidance(text, guidance)


@pytest.mark.parametrize("marker", [START, END])
def test_guidance_containing_a_marker_is_refused(marker: str) -> None:
    with pytest.raises(ValueError, match="contains a Proofline guidance marker"):
        apply_review_guidance(AGENTS, f"Rule one.\n{marker}\nRule two.")


def test_write_check_mode_and_missing_files(tmp_path: Path) -> None:
    agents = tmp_path / "AGENTS.md"
    agents.write_bytes(AGENTS.encode())
    assert write_review_guidance(agents, RULES, check=True)
    assert agents.read_bytes() == AGENTS.encode()
    assert write_review_guidance(agents, RULES)
    assert not write_review_guidance(agents, RULES)
    assert not write_review_guidance(agents, RULES, check=True)
    missing = tmp_path / "CLAUDE.md"
    assert not write_review_guidance(missing, None)
    assert not missing.exists()
    assert write_review_guidance(missing, RULES, check=True)
    assert not missing.exists()
    assert write_review_guidance(missing, RULES)
    assert missing.read_text() == apply_review_guidance("", RULES)


def test_writes_through_a_symlink_and_keeps_it(tmp_path: Path) -> None:
    agents = tmp_path / "AGENTS.md"
    agents.write_bytes(AGENTS.replace("\n", "\r\n").encode())
    claude = tmp_path / "CLAUDE.md"
    claude.symlink_to("AGENTS.md")
    assert write_review_guidance(claude, RULES)
    assert claude.is_symlink() and os.readlink(claude) == "AGENTS.md"
    assert (
        agents.read_bytes() == apply_review_guidance(AGENTS, RULES).replace("\n", "\r\n").encode()
    )
    assert not write_review_guidance(agents, RULES)


def serve(prompt: str | None) -> Server:
    path = f"/api/v1/organizations/{ORG}/repositories/{REPOSITORY}/review-guidance"

    def respond(request: Request, index: int) -> Reply:
        assert (request.method, request.path) == ("GET", path)
        assert request.headers["Authorization"] == f"Bearer {TOKEN}"
        return Reply(body={"repository_id": str(REPOSITORY), "additional_prompt": prompt})

    return Server(respond)


def run(server: Server, *args: str) -> int:
    return main(
        ["--organization-id", str(ORG), "--repository-id", str(REPOSITORY)]
        + ["--base-url", server.url, *args]
    )


def test_cli_fetches_once_and_syncs_every_file(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setenv("PROOFLINE_TOKEN", TOKEN)
    agents, claude = tmp_path / "AGENTS.md", tmp_path / "CLAUDE.md"
    agents.write_text(AGENTS)
    with serve(RULES) as server:
        assert run(server, "--check", str(agents), str(claude)) == 1
        diff = capsys.readouterr().out
        assert f"--- a/{agents}" in diff and f"+++ b/{claude}" in diff and f"+{START}" in diff
        assert agents.read_text() == AGENTS and not claude.exists()
        assert run(server, str(agents), str(claude)) == 0
        assert agents.read_text() == apply_review_guidance(AGENTS, RULES)
        assert claude.read_text() == apply_review_guidance("", RULES)
        capsys.readouterr()
        assert run(server, "--check", str(agents), str(claude)) == 0
        assert capsys.readouterr().out == ""
        assert len(server.requests) == 3
    with serve(None) as server:
        assert run(server, str(agents)) == 0
    assert agents.read_text() == AGENTS


def test_cli_changes_nothing_when_any_file_is_malformed(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setenv("PROOFLINE_TOKEN", TOKEN)
    agents, broken = tmp_path / "AGENTS.md", tmp_path / "CLAUDE.md"
    agents.write_text(AGENTS)
    broken.write_text(f"{START}\n")
    with serve(RULES) as server:
        assert run(server, str(agents), str(broken)) == 2
    assert agents.read_text() == AGENTS
    assert "no matching" in capsys.readouterr().err


def test_cli_reports_a_refused_request(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setenv("PROOFLINE_TOKEN", TOKEN)
    problem = {"type": "about:blank", "title": "Forbidden", "status": 403, "detail": "No scope."}
    with Server(
        lambda request, index: Reply(403, problem, {"Content-Type": "application/problem+json"})
    ) as server:
        assert run(server, str(tmp_path / "AGENTS.md")) == 2
    error = capsys.readouterr().err
    assert "HTTP 403" in error and TOKEN not in error


def test_cli_requires_both_ids(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("PROOFLINE_ORGANIZATION_ID", raising=False)
    monkeypatch.setenv("PROOFLINE_REPOSITORY_ID", str(UUID(int=1)))
    with pytest.raises(SystemExit) as caught:
        main(["AGENTS.md"])
    assert caught.value.code == 2
