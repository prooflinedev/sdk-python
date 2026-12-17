"""Compare caller-supplied bytes with a file reference from a review."""

from __future__ import annotations

import re
from dataclasses import dataclass
from hashlib import sha256
from typing import Literal

from ._generated.models.customer_evidence_ref import CustomerEvidenceRef
from ._generated.types import Unset


@dataclass(frozen=True)
class FileEvidenceVerification:
    """A byte comparison with a reason when the reference cannot be checked."""

    status: Literal["MATCH", "MISMATCH", "UNVERIFIABLE"]
    reason: (
        Literal["NOT_FILE_REFERENCE", "UNVERIFIED_READ", "MISSING_DIGEST", "INVALID_DIGEST"] | None
    ) = None


def verify_file_evidence(ref: CustomerEvidenceRef, content: bytes) -> FileEvidenceVerification:
    """Check the complete file bytes against a verified repository read.

    The caller selects the file. This function never opens a path or URL and
    does not check the repository, commit, cited line range or finding itself.
    A missing or invalid digest is insufficient to conclude that bytes differ.
    """
    if not isinstance(content, bytes):
        raise TypeError("content must be bytes")
    if ref.kind not in ("repository_file", "companion_repository_file"):
        return FileEvidenceVerification("UNVERIFIABLE", "NOT_FILE_REFERENCE")
    if ref.provenance_status != "VERIFIED_REPOSITORY_READ":
        return FileEvidenceVerification("UNVERIFIABLE", "UNVERIFIED_READ")

    digest = ref.file_sha256
    if digest is None or isinstance(digest, Unset):
        return FileEvidenceVerification("UNVERIFIABLE", "MISSING_DIGEST")
    if not isinstance(digest, str) or not re.fullmatch(r"[0-9a-fA-F]{64}", digest):
        return FileEvidenceVerification("UNVERIFIABLE", "INVALID_DIGEST")

    if sha256(content).hexdigest() == digest.lower():
        return FileEvidenceVerification("MATCH")
    return FileEvidenceVerification("MISMATCH")
