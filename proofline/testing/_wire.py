"""What travels between a client and the fake server.

The request and answer types, the fixed token and IDs, and the problem document
every error uses. The other modules import from here.
"""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from typing import Any
from uuid import UUID

from .._generated.models.problem import Problem

TOKEN = "pln_test_fake_proofline_token"
ORGANIZATION_ID = UUID("00000000-0000-4000-8000-00000000f001")
REPOSITORY_ID = UUID("00000000-0000-4000-8000-00000000f002")


@dataclass(frozen=True)
class FakeRequest:
    """One request the fake received. Header names are lowercase."""

    method: str
    path: str
    query: dict[str, list[str]]
    headers: dict[str, str]
    body: bytes


Answer = tuple[int, Any]
Reply = tuple[int, Any, dict[str, str]]
Route = Callable[[FakeRequest], Answer]


def problem(status: int, detail: str) -> Answer:
    document = {"status": status, "title": detail, "detail": detail}
    return status, Problem.from_dict(document).to_dict()


def is_whole(value: object) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)
