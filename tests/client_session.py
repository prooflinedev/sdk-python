"""Shared client, session and call helpers for the HTTP tests."""

from __future__ import annotations

import asyncio
import inspect
from collections.abc import AsyncIterator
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
from proofline import client as client_module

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


async def drain(iterator: Any) -> list[Any]:
    if hasattr(iterator, "__aiter__"):
        return [item async for item in iterator]
    return list(iterator)


async def collect(client: Client, **kwargs: Any) -> list[Any]:
    return await drain(client.iter_reviews(ORG, **kwargs))


async def collect_pull_request_reviews(
    client: Client,
    repository: str = "project",
    pull_request_number: int = 42,
    **kwargs: Any,
) -> list[Any]:
    iterator = client.iter_pull_request_reviews(ORG, repository, pull_request_number, **kwargs)
    return await drain(iterator)


class Clock:
    def __init__(self, monkeypatch: pytest.MonkeyPatch) -> None:
        self.now = 100.0
        self.delays: list[float] = []
        monkeypatch.setattr(_transport, "monotonic", lambda: self.now)
        monkeypatch.setattr(_sync_http, "monotonic", lambda: self.now)
        monkeypatch.setattr(client_module, "sleep", self.sleep)
        monkeypatch.setattr(_transport, "sleep", self.sleep)
        monkeypatch.setattr(client_module, "async_sleep", self.async_sleep)
        monkeypatch.setattr(_transport, "async_sleep", self.async_sleep)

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
