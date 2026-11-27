"""Coverage file reading, path containment and 30 MiB wire-bound tests."""

from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any

import pytest

from proofline.coverage import MAX_BODY_BYTES, CoverageFile, read_coverage_files

SHA = "c" * 40


def test_read_coverage_files_preserves_names_and_bom(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    nested = tmp_path / "nested"
    nested.mkdir()
    lcov = "\ufeffSF:pkg/mod.py\nDA:1,1\nend_of_record\n"
    go_cover = "mode: set\nexample.com/pkg/mod.go:1.1,2.2 1 1\n"
    (nested / "lcov.info").write_bytes(lcov.encode("utf-8"))
    (tmp_path / "cover.out").write_text(go_cover, encoding="utf-8")

    mixed_sha = "AbCdEf01" * 5
    request = read_coverage_files(
        mixed_sha,
        [
            Path("nested") / "lcov.info",
            CoverageFile(tmp_path / "cover.out", name="go/coverage.out"),
        ],
        root=tmp_path,
    )
    assert request.to_dict() == {
        "tested_sha": mixed_sha,
        "reports": [
            {"name": "nested/lcov.info", "content": lcov},
            {"name": "go/coverage.out", "content": go_cover},
        ],
    }

    monkeypatch.chdir(tmp_path)
    from_cwd = read_coverage_files(mixed_sha, ["nested/lcov.info"])
    assert from_cwd.reports[0].name == "nested/lcov.info"
    assert from_cwd.reports[0].content == lcov


def test_tested_sha_does_not_fall_back_to_github_sha(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    (tmp_path / "lcov.info").write_text("SF:a.py\nend_of_record\n", encoding="utf-8")
    monkeypatch.setenv("GITHUB_SHA", "a" * 40)
    with pytest.raises(ValueError, match="40-character"):
        read_coverage_files("", ["lcov.info"], root=tmp_path)


@pytest.mark.parametrize(
    "bad_sha",
    [
        "main",
        "c" * 12,
        "c" * 39,
        "c" * 41,
        "c" * 64,
        "g" * 40,
        f" {'c' * 39}",
    ],
)
def test_invalid_tested_sha_refused_locally(tmp_path: Path, bad_sha: str) -> None:
    (tmp_path / "lcov.info").write_text("SF:a.py\nend_of_record\n", encoding="utf-8")
    with pytest.raises(ValueError, match="40-character"):
        read_coverage_files(bad_sha, ["lcov.info"], root=tmp_path)


def test_non_sequence_files_rejected_with_type_error(tmp_path: Path) -> None:
    report = tmp_path / "lcov.info"
    report.write_text("SF:a.py\nend_of_record\n", encoding="utf-8")
    for invalid in ("lcov.info", b"lcov.info", report):
        with pytest.raises(TypeError, match="sequence"):
            read_coverage_files(SHA, invalid, root=tmp_path)  # type: ignore[arg-type]


def test_local_validation_refuses_bad_counts_duplicates_escapes_and_binary(tmp_path: Path) -> None:
    root = tmp_path / "workspace"
    root.mkdir()
    (root / "a.info").write_text("SF:a.py\nend_of_record\n", encoding="utf-8")
    (root / "b.info").write_text("SF:b.py\nend_of_record\n", encoding="utf-8")
    (root / "report.gz").write_bytes(b"\x1f\x8b\xff")

    outside = tmp_path / "outside.info"
    outside.write_text("secret", encoding="utf-8")

    cases: list[tuple[list[Any], str]] = [
        ([], "1 to 50"),
        (["a.info"] * 51, "1 to 50"),
        (["a.info", CoverageFile("a.info")], "unique"),
        (
            [
                CoverageFile("a.info", name="dup.info"),
                CoverageFile("b.info", name="dup.info"),
            ],
            "unique",
        ),
        (["../nonexistent.info"], "inside root"),
        ([outside], "inside root"),
        ([CoverageFile(outside, name="lcov.info")], "inside root"),
        ([""], "inside root"),
        (["."], "inside root"),
        ([CoverageFile("a.info", name="")], "relative POSIX path"),
        ([CoverageFile("a.info", name=".")], "relative POSIX path"),
        ([CoverageFile("a.info", name="..")], "relative POSIX path"),
        ([CoverageFile("a.info", name="./a.info")], "relative POSIX path"),
        ([CoverageFile("a.info", name="sub/./a.info")], "relative POSIX path"),
        ([CoverageFile("a.info", name="sub/../a.info")], "relative POSIX path"),
        ([CoverageFile("a.info", name="sub//a.info")], "relative POSIX path"),
        ([CoverageFile("a.info", name="/abs.info")], "relative POSIX path"),
        ([CoverageFile("a.info", name="sub/")], "relative POSIX path"),
        ([CoverageFile("a.info", name="sub\\a.info")], "relative POSIX path"),
        ([CoverageFile("a.info", name="C:a.info")], "relative POSIX path"),
        ([CoverageFile("a.info", name="a\x00b.info")], "relative POSIX path"),
        (["report.gz"], "report.gz.*not UTF-8"),
    ]
    for file_specs, pattern in cases:
        with pytest.raises(ValueError, match=pattern):
            read_coverage_files(SHA, file_specs, root=root)

    with pytest.raises(FileNotFoundError):
        read_coverage_files(SHA, ["missing.info"], root=root)

    sub_dir = root / "subdir"
    sub_dir.mkdir()
    with pytest.raises(IsADirectoryError):
        read_coverage_files(SHA, ["subdir"], root=root)


@pytest.mark.skipif(not hasattr(os, "symlink"), reason="OS does not support symlinks")
def test_symlinks_inside_root_work_while_escaping_symlinks_are_refused(tmp_path: Path) -> None:
    root = tmp_path / "root"
    sub = root / "sub"
    sub.mkdir(parents=True)
    target_in_root = sub / "real.info"
    target_in_root.write_text("SF:ok.py\nend_of_record\n", encoding="utf-8")

    outside = tmp_path / "outside.info"
    outside.write_text("outside", encoding="utf-8")

    in_link = root / "linked.info"
    out_link = root / "escape.info"
    try:
        in_link.symlink_to(target_in_root)
        out_link.symlink_to(outside)
    except OSError as exc:
        pytest.skip(f"Symlinks unavailable in test environment: {exc}")

    req = read_coverage_files(SHA, ["linked.info"], root=root)
    assert len(req.reports) == 1
    assert req.reports[0].name == "linked.info"
    assert req.reports[0].content == "SF:ok.py\nend_of_record\n"

    escape_specs: tuple[str | CoverageFile, ...] = (
        "escape.info",
        CoverageFile("escape.info", name="lcov.info"),
    )
    for spec in escape_specs:
        with pytest.raises(ValueError, match="inside root"):
            read_coverage_files(SHA, [spec], root=root)


@pytest.mark.skipif(not hasattr(os, "mkfifo"), reason="POSIX FIFO unavailable")
def test_fifo_special_file_is_refused_without_blocking(tmp_path: Path) -> None:
    fifo = tmp_path / "pipe.info"
    os.mkfifo(fifo)
    with pytest.raises(ValueError, match="regular file"):
        read_coverage_files(SHA, ["pipe.info"], root=tmp_path)


def test_thirty_mib_limit_enforced_for_sparse_files_and_exact_wire_json(tmp_path: Path) -> None:
    sparse = tmp_path / "huge.info"
    sparse.write_bytes(b"")
    os.truncate(sparse, MAX_BODY_BYTES + 1)
    with pytest.raises(ValueError, match="30 MiB"):
        read_coverage_files(SHA, ["huge.info"], root=tmp_path)

    empty_envelope = json.dumps(
        {"tested_sha": SHA, "reports": [{"name": "a.info", "content": ""}]},
        ensure_ascii=False,
        separators=(",", ":"),
    ).encode("utf-8")
    exact_content_len = MAX_BODY_BYTES - len(empty_envelope)

    exact = tmp_path / "a.info"
    exact.write_bytes(b"x" * exact_content_len)
    built = read_coverage_files(SHA, ["a.info"], root=tmp_path)
    assert len(built.reports[0].content) == exact_content_len

    exact.write_bytes(b"x" * (exact_content_len + 1))
    with pytest.raises(ValueError, match="30 MiB"):
        read_coverage_files(SHA, ["a.info"], root=tmp_path)

    exact.write_bytes(b'"' + b"x" * (exact_content_len - 1))
    with pytest.raises(ValueError, match="30 MiB"):
        read_coverage_files(SHA, ["a.info"], root=tmp_path)
