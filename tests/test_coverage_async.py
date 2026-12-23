import gc
import json
import tracemalloc
from functools import partial

import anyio
import httpx2
import pytest

from proofline import AsyncProoflineClient, CoverageUploadRequest, UploadedReport
from tests.fixtures import ORG, REPOSITORY, REVIEW, TOKEN


@pytest.mark.parametrize("backend", ["asyncio", "trio"])
def test_large_coverage_upload_yields_and_preserves_wire_bytes(backend: str) -> None:
    async def check() -> None:
        content = ("a" * (128 * 1024 - 1) + '😀"\\\n') * 4
        body = CoverageUploadRequest(
            reports=[UploadedReport(content=content, name="é")], tested_sha="a" * 40
        )
        expected = json.dumps(
            body.to_dict(), ensure_ascii=False, separators=(",", ":"), allow_nan=False
        ).encode()
        ran = False

        async def observer() -> None:
            nonlocal ran
            await anyio.sleep(0)
            ran = True

        async def respond(request: httpx2.Request) -> httpx2.Response:
            assert ran
            assert request.content == expected
            assert request.headers["content-type"] == "application/json"
            assert request.headers["content-length"] == str(len(expected))
            return httpx2.Response(
                201,
                json={
                    "report_id": str(REVIEW),
                    "tested_sha": "a" * 40,
                    "created": True,
                    "formats": ["LCOV"],
                    "instrumented_lines": 1,
                    "covered_lines": 1,
                },
            )

        async with AsyncProoflineClient(TOKEN, base_url="http://127.0.0.1") as client:
            async with httpx2.AsyncClient(
                base_url="http://127.0.0.1", transport=httpx2.MockTransport(respond)
            ) as http:
                client._api.set_async_httpx_client(http)
                async with anyio.create_task_group() as group:
                    group.start_soon(observer)
                    await client.upload_coverage_reports(ORG, REPOSITORY, body=body)

    anyio.run(check, backend=backend)


@pytest.mark.parametrize("backend", ["asyncio", "trio"])
def test_coverage_serialization_can_be_cancelled_before_send(backend: str) -> None:
    async def check() -> None:
        called = False

        async def respond(request: httpx2.Request) -> httpx2.Response:
            nonlocal called
            called = True
            return httpx2.Response(500)

        body = CoverageUploadRequest(
            reports=[UploadedReport(content="x" * 2_000_000, name="coverage")],
            tested_sha="a" * 40,
        )
        async with AsyncProoflineClient(TOKEN, base_url="http://127.0.0.1") as client:
            async with httpx2.AsyncClient(
                base_url="http://127.0.0.1", transport=httpx2.MockTransport(respond)
            ) as http:
                client._api.set_async_httpx_client(http)
                with anyio.CancelScope() as scope:
                    async with anyio.create_task_group() as group:

                        async def cancel() -> None:
                            await anyio.sleep(0)
                            scope.cancel()

                        group.start_soon(cancel)
                        await client.upload_coverage_reports(ORG, REPOSITORY, body=body)
        assert not called

    anyio.run(check, backend=backend)


@pytest.mark.parametrize("backend", ["asyncio", "trio"])
def test_concurrent_coverage_uploads_keep_their_own_bodies(backend: str) -> None:
    async def check() -> None:
        received: set[str] = set()

        async def respond(request: httpx2.Request) -> httpx2.Response:
            payload = json.loads(request.content)
            received.add(payload["reports"][0]["name"])
            return httpx2.Response(
                201,
                json={
                    "report_id": str(REVIEW),
                    "tested_sha": "a" * 40,
                    "created": True,
                    "formats": ["LCOV"],
                    "instrumented_lines": 1,
                    "covered_lines": 1,
                },
            )

        async with AsyncProoflineClient(TOKEN, base_url="http://127.0.0.1") as client:
            async with httpx2.AsyncClient(
                base_url="http://127.0.0.1", transport=httpx2.MockTransport(respond)
            ) as http:
                client._api.set_async_httpx_client(http)
                async with anyio.create_task_group() as group:
                    for name in ("first", "second"):
                        body = CoverageUploadRequest(
                            reports=[UploadedReport(content=name * 50000, name=name)],
                            tested_sha="a" * 40,
                        )
                        group.start_soon(
                            partial(client.upload_coverage_reports, ORG, REPOSITORY, body=body)
                        )
        assert received == {"first", "second"}

    anyio.run(check, backend=backend)


@pytest.mark.parametrize("backend", ["asyncio", "trio"])
def test_coverage_upload_cancellation_during_request(backend: str) -> None:
    async def check() -> None:
        entered = anyio.Event()
        calls = 0

        async def respond(request: httpx2.Request) -> httpx2.Response:
            nonlocal calls
            calls += 1
            entered.set()
            await anyio.sleep_forever()

        async with AsyncProoflineClient(TOKEN, base_url="http://127.0.0.1") as client:
            async with httpx2.AsyncClient(
                base_url="http://127.0.0.1", transport=httpx2.MockTransport(respond)
            ) as http:
                client._api.set_async_httpx_client(http)
                async with anyio.create_task_group() as group:

                    async def upload() -> None:
                        body = CoverageUploadRequest(
                            reports=[UploadedReport(content="coverage", name="report")],
                            tested_sha="a" * 40,
                        )
                        await client.upload_coverage_reports(ORG, REPOSITORY, body=body)

                    group.start_soon(upload)
                    await entered.wait()
                    group.cancel_scope.cancel()
        assert calls == 1

    anyio.run(check, backend=backend)


@pytest.mark.parametrize("backend", ["asyncio", "trio"])
def test_successful_upload_reclaims_encoded_buffers_without_cyclic_gc(backend: str) -> None:
    async def check() -> None:
        receipt = {
            "report_id": str(REVIEW),
            "tested_sha": "a" * 40,
            "created": True,
            "formats": ["LCOV"],
            "instrumented_lines": 1,
            "covered_lines": 1,
        }

        async def respond(request: httpx2.Request) -> httpx2.Response:
            _ = request.content
            return httpx2.Response(201, json=receipt)

        body = CoverageUploadRequest(
            reports=[UploadedReport(content="x" * (2 * 1024 * 1024), name="coverage")],
            tested_sha="a" * 40,
        )
        async with AsyncProoflineClient(TOKEN, base_url="http://127.0.0.1") as client:
            async with httpx2.AsyncClient(
                base_url="http://127.0.0.1", transport=httpx2.MockTransport(respond)
            ) as http:
                client._api.set_async_httpx_client(http)
                await client.upload_coverage_reports(ORG, REPOSITORY, body=body)
                gc.collect()
                was_enabled = gc.isenabled()
                gc.disable()
                try:
                    tracemalloc.start()
                    baseline = tracemalloc.get_traced_memory()[0]
                    await client.upload_coverage_reports(ORG, REPOSITORY, body=body)
                    retained = tracemalloc.get_traced_memory()[0] - baseline
                finally:
                    tracemalloc.stop()
                    if was_enabled:
                        gc.enable()
                    gc.collect()
        assert retained < 256 * 1024

    anyio.run(check, backend=backend)


@pytest.mark.parametrize("backend", ["asyncio", "trio"])
def test_cancelled_upload_reclaims_encoded_buffers_without_cyclic_gc(backend: str) -> None:
    async def check() -> None:
        from proofline import client as client_module

        called = False

        async def respond(request: httpx2.Request) -> httpx2.Response:
            nonlocal called
            called = True
            return httpx2.Response(500)

        body = CoverageUploadRequest(
            reports=[UploadedReport(content="x" * (2 * 1024 * 1024), name="coverage")],
            tested_sha="a" * 40,
        )
        real_checkpoint = client_module.checkpoint
        calls = 0
        scopes: list[anyio.CancelScope] = []

        async def cancel_after_checkpoints() -> None:
            nonlocal calls
            calls += 1
            if calls == 5:
                scopes[0].cancel()
            await real_checkpoint()

        client_module.checkpoint = cancel_after_checkpoints
        try:
            async with AsyncProoflineClient(TOKEN, base_url="http://127.0.0.1") as client:
                async with httpx2.AsyncClient(
                    base_url="http://127.0.0.1", transport=httpx2.MockTransport(respond)
                ) as http:
                    client._api.set_async_httpx_client(http)
                    gc.collect()
                    was_enabled = gc.isenabled()
                    gc.disable()
                    try:
                        tracemalloc.start()
                        baseline = tracemalloc.get_traced_memory()[0]
                        with anyio.CancelScope() as scope:
                            scopes.append(scope)
                            await client.upload_coverage_reports(ORG, REPOSITORY, body=body)
                        await anyio.sleep(0)
                        await anyio.sleep(0)
                        retained = tracemalloc.get_traced_memory()[0] - baseline
                    finally:
                        tracemalloc.stop()
                        if was_enabled:
                            gc.enable()
                        gc.collect()
        finally:
            client_module.checkpoint = real_checkpoint
        assert calls == 5
        assert not called
        assert retained < 256 * 1024

    anyio.run(check, backend=backend)
