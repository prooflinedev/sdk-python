"""Shared client, session and call helpers for the HTTP tests."""

from __future__ import annotations

import asyncio
import inspect
from collections.abc import AsyncIterator, Awaitable, Callable
from contextlib import asynccontextmanager
from typing import Any

import pytest
from pydantic import SecretStr

from proofline import (
    AsyncProoflineClient,
    CommitReviewRequest,
    ProoflineClient,
    _sync_http,
    _transport,
)
from proofline.client import _async, _sync

from .fixtures import (
    ORG,
    TOKEN,
)

Client = ProoflineClient | AsyncProoflineClient


MODES = pytest.mark.parametrize("mode", ["sync", "async"])


STRUCTURED_QUERY = '(status:COMPLETED OR status:FAILED) AND -author:"release bot"'


@asynccontextmanager
async def session(mode: str, url: str, **kwargs: Any) -> AsyncIterator[Client]:
    if mode == "sync":
        with ProoflineClient(SecretStr(TOKEN), base_url=url, **kwargs) as client:
            yield client
    else:
        async with AsyncProoflineClient(SecretStr(TOKEN), base_url=url, **kwargs) as async_client:
            yield async_client


async def call(client: Client, name: str, *args: Any, **kwargs: Any) -> Any:
    result = getattr(client, name)(*args, **kwargs)
    return await result if inspect.isawaitable(result) else result


async def collect(client: Client, **kwargs: Any) -> list[Any]:
    iterator = client.iter_reviews(ORG, **kwargs)
    if hasattr(iterator, "__aiter__"):
        return [item async for item in iterator]
    return list(iterator)


def patch_client_sleep(
    monkeypatch: pytest.MonkeyPatch,
    sync_sleep: Callable[[float], None],
    async_sleep: Callable[[float], Awaitable[None]],
) -> None:
    """Replace the delays between requests in every client module that waits."""
    for sync_module in (_sync.exports, _sync.notifications, _sync.waits):
        monkeypatch.setattr(sync_module, "sleep", sync_sleep)
    for async_module in (_async.exports, _async.notifications, _async.waits):
        monkeypatch.setattr(async_module, "async_sleep", async_sleep)


class Clock:
    def __init__(self, monkeypatch: pytest.MonkeyPatch) -> None:
        self.now = 100.0
        self.delays: list[float] = []
        monkeypatch.setattr(_transport, "monotonic", lambda: self.now)
        monkeypatch.setattr(_sync_http, "monotonic", lambda: self.now)
        monkeypatch.setattr(_transport, "sleep", self.sleep)
        monkeypatch.setattr(_transport, "async_sleep", self.async_sleep)
        patch_client_sleep(monkeypatch, self.sleep, self.async_sleep)

    def sleep(self, delay: float) -> None:
        self.delays.append(delay)
        self.now += delay

    async def async_sleep(self, delay: float) -> None:
        self.sleep(delay)
        await asyncio.sleep(0)


COMMIT = CommitReviewRequest(base_commit_sha="b" * 40, head_commit_sha="c" * 40)


def refused(view: Any) -> dict[str, Any]:
    return {
        "title": "invalid request",
        "status": 400,
        "detail": f"Nothing was created for {TOKEN}.",
        "repository_name": "api",
        "refusal": view,
    }
