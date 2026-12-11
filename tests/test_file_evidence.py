from __future__ import annotations

from hashlib import sha256
from typing import Any

import pytest

from proofline import FileEvidenceVerification, models, verify_file_evidence


def reference(**fields: Any) -> models.CustomerEvidenceRef:
    return models.CustomerEvidenceRef.from_dict(
        {
            "kind": "repository_file",
            "label": "src/app.py:2",
            "provenance_status": "VERIFIED_REPOSITORY_READ",
            "repository_path": "src/app.py",
            "start_line": 2,
            "end_line": 2,
            **fields,
        }
    )


def test_compare_whole_file_even_when_only_one_line_is_cited() -> None:
    data = b"first\r\nsecond\r\n"
    ref = reference(file_sha256=sha256(data).hexdigest(), commit_sha=None)
    assert verify_file_evidence(ref, data) == FileEvidenceVerification("MATCH")
    for changed in (b"second\r\n", b"changed\r\nsecond\r\n", b"first\nsecond\n"):
        assert verify_file_evidence(ref, changed) == FileEvidenceVerification("MISMATCH")


@pytest.mark.parametrize("data", [b"", b"\x00\xff\x80"])
def test_companion_file_accepts_uppercase_hex_and_arbitrary_bytes(data: bytes) -> None:
    ref = reference(
        kind="companion_repository_file",
        companion_repository="example/other",
        file_sha256=sha256(data).hexdigest().upper(),
    )
    assert verify_file_evidence(ref, data).status == "MATCH"


def test_old_or_partial_reads_cannot_establish_a_mismatch() -> None:
    for ref in (reference(), reference(file_sha256=None)):
        assert verify_file_evidence(ref, b"contents") == FileEvidenceVerification(
            "UNVERIFIABLE", "MISSING_DIGEST"
        )


@pytest.mark.parametrize("digest", ["", "f" * 63, "f" * 65, "g" * 64, "0" * 64 + "\n", 1, [], {}])
def test_malformed_wire_digest_is_unverifiable(digest: object) -> None:
    assert verify_file_evidence(reference(file_sha256=digest), b"") == FileEvidenceVerification(
        "UNVERIFIABLE", "INVALID_DIGEST"
    )


def test_matching_digest_is_insufficient_for_non_file_or_unverified_read() -> None:
    digest = sha256(b"").hexdigest()
    non_file = reference(kind="commit", file_sha256=digest)
    legacy = reference(provenance_status="LEGACY_UNSTRUCTURED", file_sha256=digest)
    assert verify_file_evidence(non_file, b"") == FileEvidenceVerification(
        "UNVERIFIABLE", "NOT_FILE_REFERENCE"
    )
    assert verify_file_evidence(legacy, b"") == FileEvidenceVerification(
        "UNVERIFIABLE", "UNVERIFIED_READ"
    )


def test_result_does_not_echo_reference_or_contents() -> None:
    ref = reference(repository_path="private/path", file_sha256="a" * 64)
    before = ref.to_dict()
    result = verify_file_evidence(ref, b"private contents")
    assert result.status == "MISMATCH"
    assert "private" not in repr(result)
    assert "a" * 64 not in repr(result)
    assert ref.to_dict() == before


def test_text_inputs_do_not_get_silently_encoded() -> None:
    with pytest.raises(TypeError, match="content must be bytes"):
        verify_file_evidence(reference(), "text")  # type: ignore[arg-type]
