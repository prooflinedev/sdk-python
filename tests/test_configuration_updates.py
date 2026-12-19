"""update_config and update_repo_config against a real loopback peer."""

from __future__ import annotations

import json
from collections.abc import Callable
from typing import Any
from uuid import UUID

import pytest

from proofline import ConfigurationUpdate, ProoflineError, configuration
from proofline import client as client_module

from .fixtures import ORG, REPOSITORY
from .http_server import Reply, Request, Server
from .test_http import MODES, Clock, call, session

REPO_PATH = f"/v2/orgs/{ORG}/repos/{REPOSITORY}/config"
ORG_PATH = f"/v2/orgs/{ORG}/config"
PROBLEM = {"Content-Type": "application/problem+json"}


def read(revision: str, overrides: dict[str, Any], *, etag: bool = True) -> Reply:
    body = {"revision": revision, "overrides": overrides, "effective": dict(overrides)}
    return Reply(body=body, headers={"ETag": f'"{revision}"'} if etag else {})


def receipt(revision: str) -> Reply:
    return Reply(body={"revision": revision}, headers={"ETag": f'"{revision}"'})


def problem(status: int, name: str, **extensions: Any) -> Reply:
    body = {
        "type": f"urn:proofline:api:v2:{name}",
        "title": name,
        "status": status,
        "detail": f"synthetic {name}",
        **extensions,
    }
    return Reply(status, body, PROBLEM)


def scripted(*replies: Reply) -> Callable[[Request, int], Reply]:
    """Answer each request with the next reply, so the test pins the exact exchange."""

    def respond(request: Request, index: int) -> Reply:
        assert request.path.split("?")[0] in (REPO_PATH, ORG_PATH)
        return replies[index]

    return respond


def writes(server: Server) -> list[Request]:
    return [request for request in server.requests if request.method == "PATCH"]


def sent(request: Request) -> dict[str, Any]:
    return dict(json.loads(request.body))


@MODES
async def test_nothing_is_written_when_every_override_is_already_in_place(mode: str) -> None:
    current = {"review.mode": "strict", "limits": {"a": 1, "b": [1, 2]}}
    with Server(scripted(read("r1", current))) as server:
        async with session(mode, server.url) as client:
            result = await call(
                client,
                "update_repo_config",
                ORG,
                REPOSITORY,
                # Object key order does not make a value differ.
                set={"review.mode": "strict", "limits": {"b": [1, 2], "a": 1}},
                unset=["never.set"],
            )
    assert result == ConfigurationUpdate("r1", False, None, 0)
    assert [(r.method, r.path) for r in server.requests] == [("GET", f"{REPO_PATH}?explain=false")]


@MODES
async def test_only_the_remaining_difference_is_written_under_the_read_revision(
    mode: str,
) -> None:
    current = {"same": 1, "changed": "old", "flag": 1, "obsolete": True}
    with Server(scripted(read("r1", current), receipt("r2"))) as server:
        async with session(mode, server.url) as client:
            result = await call(
                client,
                "update_repo_config",
                ORG,
                REPOSITORY,
                set={"same": 1, "changed": "new", "flag": True, "added": None},
                unset=["obsolete", "absent", "obsolete"],
            )
    assert isinstance(result, ConfigurationUpdate)
    assert (result.revision, result.written, result.conflicts) == ("r2", True, 0)
    assert result.patch is not None
    # 1 and True are different JSON values, so the flag is rewritten.
    expected = {"set": {"changed": "new", "flag": True, "added": None}, "unset": ["obsolete"]}
    assert result.patch.to_dict() == expected
    [write] = writes(server)
    assert write.path == REPO_PATH
    assert sent(write) == expected
    assert write.headers["If-Match"] == '"r1"'
    assert UUID(write.headers["Idempotency-Key"]).version == 4


@MODES
async def test_the_organization_layer_uses_its_own_operations(mode: str) -> None:
    with Server(scripted(read("o1", {}), receipt("o2"))) as server:
        async with session(mode, server.url) as client:
            result = await call(client, "update_config", ORG, unset=["absent"], set={"k": "v"})
    assert (result.revision, result.written) == ("o2", True)
    assert [(r.method, r.path) for r in server.requests] == [
        ("GET", f"{ORG_PATH}?explain=false"),
        ("PATCH", ORG_PATH),
    ]
    assert sent(server.requests[1]) == {"set": {"k": "v"}}


@MODES
async def test_a_read_without_etag_sends_the_quoted_body_revision(mode: str) -> None:
    with Server(scripted(read("r1", {}, etag=False), receipt("r2"))) as server:
        async with session(mode, server.url) as client:
            await call(client, "update_repo_config", ORG, REPOSITORY, set={"k": 1})
    assert writes(server)[0].headers["If-Match"] == '"r1"'


@MODES
async def test_a_concurrent_change_is_reread_and_the_patch_recomputed(mode: str) -> None:
    replies = (
        read("r1", {"a": 0, "b": 0}),
        problem(412, "revision_mismatch"),
        # Another writer set a meanwhile; only b still differs.
        read("r2", {"a": 1, "b": 0, "theirs": "kept"}),
        receipt("r3"),
    )
    with Server(scripted(*replies)) as server:
        async with session(mode, server.url) as client:
            result = await call(client, "update_repo_config", ORG, REPOSITORY, set={"a": 1, "b": 1})
    assert (result.revision, result.written, result.conflicts) == ("r3", True, 1)
    first, second = writes(server)
    assert sent(first) == {"set": {"a": 1, "b": 1}}
    assert sent(second) == {"set": {"b": 1}}
    assert (first.headers["If-Match"], second.headers["If-Match"]) == ('"r1"', '"r2"')
    # A different body must never reuse an Idempotency-Key.
    assert first.headers["Idempotency-Key"] != second.headers["Idempotency-Key"]


@MODES
async def test_a_concurrent_writer_that_already_converged_leaves_nothing_to_write(
    mode: str,
) -> None:
    replies = (read("r1", {}), problem(412, "revision_mismatch"), read("r2", {"a": 1}))
    with Server(scripted(*replies)) as server:
        async with session(mode, server.url) as client:
            result = await call(client, "update_repo_config", ORG, REPOSITORY, set={"a": 1})
    assert result == ConfigurationUpdate("r2", False, None, 1)
    assert len(writes(server)) == 1


@MODES
@pytest.mark.parametrize("max_conflicts", [0, 2])
async def test_conflicts_beyond_the_bound_raise_the_412(mode: str, max_conflicts: int) -> None:
    def respond(request: Request, index: int) -> Reply:
        if request.method == "GET":
            return read(f"r{index}", {})
        return problem(412, "revision_mismatch")

    with Server(respond) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as raised:
                await call(
                    client,
                    "update_repo_config",
                    ORG,
                    REPOSITORY,
                    set={"a": 1},
                    max_conflicts=max_conflicts,
                )
    assert (raised.value.status, raised.value.type) == (
        412,
        "urn:proofline:api:v2:revision_mismatch",
    )
    assert len(writes(server)) == max_conflicts + 1
    assert len(server.requests) == 2 * (max_conflicts + 1)


@MODES
@pytest.mark.parametrize("status", [429, 502, 503, 504])
async def test_an_undecided_write_is_resent_unchanged_after_a_backoff(
    mode: str, status: int, monkeypatch: pytest.MonkeyPatch
) -> None:
    clock = Clock(monkeypatch)
    replies = (
        read("r1", {}),
        problem(status, "unavailable"),
        problem(status, "unavailable"),
        receipt("r2"),
    )
    with Server(scripted(*replies)) as server:
        async with session(mode, server.url) as client:
            result = await call(client, "update_repo_config", ORG, REPOSITORY, set={"a": 1})
    assert (result.revision, result.written, result.conflicts) == ("r2", True, 0)
    attempts = writes(server)
    assert len(attempts) == 3
    assert len(server.requests) == 4, "an undecided write is resent without a new read"
    for header in ("Idempotency-Key", "If-Match"):
        assert len({attempt.headers[header] for attempt in attempts}) == 1
    assert len({attempt.body for attempt in attempts}) == 1
    first, second = clock.delays
    assert 0.5 <= first <= 1 and 1 <= second <= 2


@MODES
async def test_a_write_that_times_out_is_resent_with_the_same_key(
    mode: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(configuration, "uniform", lambda low, high: 0.0)

    def respond(request: Request, index: int) -> Reply:
        if request.method == "GET":
            return read("r1", {})
        if index == 1:
            return Reply(body={"revision": "r2"}, header_pause=1.0)
        return receipt("r2")

    with Server(respond) as server:
        async with session(mode, server.url, timeout=0.3) as client:
            result = await call(client, "update_repo_config", ORG, REPOSITORY, set={"a": 1})
    assert (result.revision, result.written) == ("r2", True)
    first, second = writes(server)
    assert first.headers["Idempotency-Key"] == second.headers["Idempotency-Key"]


@MODES
async def test_caller_mutations_never_change_the_body_under_one_idempotency_key(
    mode: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    targets = ["main"]
    limits: dict[str, Any] = {"paths": targets, "budget": {"daily": 5}}
    original = {"limits": {"paths": ["main"], "budget": {"daily": 5}}}
    clock = Clock(monkeypatch)
    backoff = clock.sleep

    def mutate_during_backoff(delay: float) -> None:
        # Another task edits the caller's nested values between the
        # transient failure and the resend.
        targets.append("release/*")
        limits["budget"]["daily"] = 50
        backoff(delay)

    monkeypatch.setattr(clock, "sleep", mutate_during_backoff)
    monkeypatch.setattr(client_module, "sleep", mutate_during_backoff)

    def respond(request: Request, index: int) -> Reply:
        if request.method == "GET":
            # The caller also changes them while the first read is in flight.
            targets.append("during-read")
            return read("r1", {})
        if index == 1:
            return problem(503, "unavailable")
        return receipt("r2")

    with Server(respond) as server:
        async with session(mode, server.url) as client:
            result = await call(
                client, "update_repo_config", ORG, REPOSITORY, set={"limits": limits}
            )
    assert (result.revision, result.written) == ("r2", True)
    first, second = writes(server)
    assert targets == ["main", "during-read", "release/*"], "the caller's value really changed"
    assert first.body == second.body
    assert sent(first)["set"] == original
    for header in ("Idempotency-Key", "If-Match"):
        assert first.headers[header] == second.headers[header]
    assert result.patch is not None
    assert result.patch.to_dict()["set"] == original, "the result reports what was sent"


@MODES
@pytest.mark.parametrize("max_retries", [0, 1])
async def test_undecided_writes_beyond_the_bound_raise(
    mode: str, max_retries: int, monkeypatch: pytest.MonkeyPatch
) -> None:
    Clock(monkeypatch)

    def respond(request: Request, index: int) -> Reply:
        if request.method == "GET":
            return read("r1", {})
        return problem(503, "unavailable")

    with Server(respond) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as raised:
                await call(
                    client,
                    "update_repo_config",
                    ORG,
                    REPOSITORY,
                    set={"a": 1},
                    max_retries=max_retries,
                )
    assert raised.value.status == 503
    assert len(writes(server)) == max_retries + 1


@MODES
async def test_decided_refusals_raise_without_a_resend(
    mode: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    clock = Clock(monkeypatch)
    approval = problem(
        409,
        "approval_required",
        approval_id="00000000-0000-4000-8000-0000000000aa",
        approval_url="https://proofline.example/approvals/1",
        approval_categories=["automation_policy"],
    )
    for refusal, kind in (
        (approval, "urn:proofline:api:v2:approval_required"),
        (problem(500, "internal"), "urn:proofline:api:v2:internal"),
        (problem(422, "invalid_configuration", errors=[]), None),
    ):
        with Server(scripted(read("r1", {}), refusal)) as server:
            async with session(mode, server.url) as client:
                with pytest.raises(ProoflineError) as raised:
                    await call(client, "update_repo_config", ORG, REPOSITORY, set={"a": 1})
        assert raised.value.status == refusal.status
        if kind is not None:
            assert raised.value.type == kind
        assert len(writes(server)) == 1
    assert clock.delays == []
    approval_problem = None
    with Server(scripted(read("r1", {}), approval)) as server:
        async with session(mode, server.url) as client:
            try:
                await call(client, "update_repo_config", ORG, REPOSITORY, set={"a": 1})
            except ProoflineError as error:
                approval_problem = error.configuration_problem
    assert approval_problem is not None
    assert getattr(approval_problem, "approval_url") == "https://proofline.example/approvals/1"


@MODES
async def test_a_read_without_an_override_map_is_an_invalid_response(mode: str) -> None:
    body = {"revision": "r1", "overrides": ["not", "a", "map"], "effective": {}}
    with Server(scripted(Reply(body=body, headers={"ETag": '"r1"'}))) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as raised:
                await call(client, "update_repo_config", ORG, REPOSITORY, set={"a": 1})
    assert raised.value.type == "urn:proofline:sdk:invalid-response"
    assert writes(server) == []


@MODES
@pytest.mark.parametrize(
    ("arguments", "message"),
    [
        ({}, "at least one"),
        ({"set": {}, "unset": []}, "at least one"),
        ({"set": {"a": 1}, "unset": ["a"]}, "both set and unset: a"),
        ({"unset": "review.mode"}, "collection"),
        ({"set": {"": 1}}, "nonempty"),
        ({"unset": [7]}, "nonempty"),
        ({"set": {"a": object()}}, "not JSON"),
        ({"set": {"a": float("nan")}}, "not JSON"),
        ({"set": {"a": 1}, "max_conflicts": -1}, "max_conflicts"),
        ({"set": {"a": 1}, "max_conflicts": 11}, "max_conflicts"),
        ({"set": {"a": 1}, "max_retries": True}, "max_retries"),
        ({"set": {"a": 1}, "max_retries": 1.0}, "max_retries"),
    ],
)
async def test_invalid_requests_fail_before_any_request(
    mode: str, arguments: dict[str, Any], message: str
) -> None:
    with Server(scripted()) as server:
        async with session(mode, server.url) as client:
            for name, args in (
                ("update_config", (ORG,)),
                ("update_repo_config", (ORG, REPOSITORY)),
            ):
                with pytest.raises(ValueError, match=message):
                    await call(client, name, *args, **arguments)
    assert server.requests == []


def test_retry_delay_grows_with_jitter_and_stays_bounded() -> None:
    for retry, (low, high) in enumerate([(0.5, 1), (1, 2), (2, 4), (4, 8), (4, 8), (4, 8)]):
        for _ in range(50):
            assert low <= configuration.retry_delay(retry) <= high
