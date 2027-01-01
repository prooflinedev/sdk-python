"""The real clients pointed at the fake server.

``connect`` yields the sync or the async client, so one test body covers both.
"""

from __future__ import annotations

from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from typing import Any

from proofline import AsyncProoflineClient, ProoflineClient
from proofline.testing import FakeProofline


@asynccontextmanager
async def connect(mode: str, fake: FakeProofline) -> AsyncIterator[Any]:
    if mode == "sync":
        with ProoflineClient(fake.token, base_url=fake.url) as client:
            yield client
    else:
        async with AsyncProoflineClient(fake.token, base_url=fake.url) as async_client:
            yield async_client
