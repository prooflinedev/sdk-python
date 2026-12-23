"""request_connection_verification against the loopback peer.

Every reply is written from the public contract. Nothing here says what a live
server returns for a repeat with the same key after approval.
"""

from __future__ import annotations

import dataclasses
import json
import traceback
from pathlib import Path
from typing import Any
from uuid import UUID

import pytest

from proofline import ConnectionVerification, ProoflineError, VerificationProvider
from proofline._generated.models.problem import Problem
from proofline.outcomes import verified

from .client_session import MODES, call, session
from .fixtures import ORG, PRIVATE, REVIEW, TOKEN
from .http_server import Reply, Request, Server

CONNECTION = UUID("00000000-0000-4000-8000-000000000007")
OTHER = UUID("00000000-0000-4000-8000-000000000008")
KEY = UUID("00000000-0000-4000-8000-000000000009")
NAME = "request_connection_verification"
PROBLEM = {"Content-Type": "application/problem+json"}
INVALID = "urn:proofline:sdk:invalid-response"
APPROVAL_URL = f"https://proofline.example/approvals/{REVIEW}"


def approval(**extra: Any) -> Reply:
    body = {
        "type": "urn:proofline:api:v2:approval_required",
        "title": "approval required",
        "status": 409,
        "detail": "An administrator must approve this request.",
        "approval_id": str(REVIEW),
        "approval_url": APPROVAL_URL,
        "approval_categories": ["cloud_trust"],
        **extra,
    }
    return Reply(409, body, PROBLEM)


def conflict() -> Reply:
    body = {
        "type": "urn:proofline:api:v2:request_id_conflict",
        "title": "request id conflict",
        "status": 409,
        "detail": f"The key was used for another request by {TOKEN}.",
    }
    return Reply(409, body, PROBLEM)


def aws(watch: str = "FAST", connection: UUID = CONNECTION) -> dict[str, Any]:
    return {
        "provider": "AWS",
        "connection_id": str(connection),
        "verification_generation": 3,
        "verification_watch": watch,
    }


def gcp(state: str = "USABLE", connection: UUID = CONNECTION, **extra: Any) -> dict[str, Any]:
    report = {
        "capabilities": [],
        "connection_id": str(connection),
        "population": [],
        "state": state,
        **extra,
    }
    return {"provider": "GCP", "report": report}


def azure(state: str = "VERIFIED", connection: UUID = CONNECTION, **extra: Any) -> dict[str, Any]:
    return {
        "provider": "AZURE",
        "report": {"connection_id": str(connection), "state": state, **extra},
    }


def sent_key(request: Request) -> str:
    return next(
        value for name, value in request.headers.items() if name.lower() == "idempotency-key"
    )


def sent_body(request: Request) -> Any:
    return json.loads(request.body)


def diagnostic(error: BaseException) -> str:
    return repr(error) + str(error) + "".join(traceback.format_exception(error))


@MODES
async def test_a_call_without_a_key_sends_and_returns_a_new_uuid4_each_time(mode: str) -> None:
    with Server(lambda request, index: approval()) as server:
        async with session(mode, server.url) as client:
            first = await call(client, NAME, ORG, "AWS", CONNECTION)
            second = await call(client, NAME, ORG, "AWS", CONNECTION)
        keys = [UUID(sent_key(request)) for request in server.requests]
    assert [first.idempotency_key, second.idempotency_key] == keys
    assert all(key.version == 4 for key in keys)
    assert keys[0] != keys[1]


@MODES
@pytest.mark.parametrize("key", [KEY, str(KEY)])
async def test_a_passed_key_is_sent_and_returned_unchanged(mode: str, key: UUID | str) -> None:
    with Server(lambda request, index: approval()) as server:
        async with session(mode, server.url) as client:
            result = await call(client, NAME, ORG, "AWS", CONNECTION, idempotency_key=key)
        assert [sent_key(request) for request in server.requests] == [str(KEY)]
    assert result.idempotency_key == KEY
    assert isinstance(result.idempotency_key, UUID)


@MODES
async def test_approval_required_is_an_outcome_with_the_approval_link(mode: str) -> None:
    with Server(lambda request, index: approval()) as server:
        async with session(mode, server.url) as client:
            result = await call(client, NAME, str(ORG), "GCP", str(CONNECTION), idempotency_key=KEY)
        assert [(r.method, r.path) for r in server.requests] == [
            ("POST", f"/v2/orgs/{ORG}/connections:verify")
        ]
        assert sent_body(server.requests[0]) == {
            "connection_id": str(CONNECTION),
            "provider": "GCP",
        }
    assert result == ConnectionVerification(
        "APPROVAL_REQUIRED",
        KEY,
        VerificationProvider.GCP,
        CONNECTION,
        approval_id=str(REVIEW),
        approval_url=APPROVAL_URL,
        approval_categories=("cloud_trust",),
    )
    assert (result.verification_generation, result.verification_watch) == (None, None)
    assert (result.state, result.detail) == (None, None)


@MODES
async def test_a_repeat_with_the_returned_key_that_gets_409_again_keeps_the_key(mode: str) -> None:
    with Server(lambda request, index: approval()) as server:
        async with session(mode, server.url) as client:
            first = await call(client, NAME, ORG, VerificationProvider.AZURE, CONNECTION)
            second = await call(
                client,
                NAME,
                ORG,
                VerificationProvider.AZURE,
                CONNECTION,
                idempotency_key=first.idempotency_key,
            )
        sent = [sent_key(request) for request in server.requests]
    assert sent == [str(first.idempotency_key)] * 2
    assert second.status == "APPROVAL_REQUIRED"
    assert (second.idempotency_key, second.approval_id) == (first.idempotency_key, str(REVIEW))


@MODES
async def test_request_id_conflict_is_raised_unchanged(mode: str) -> None:
    with Server(lambda request, index: conflict()) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as raised:
                await call(client, NAME, ORG, "AWS", CONNECTION, idempotency_key=KEY)
        assert len(server.requests) == 1
    error = raised.value
    assert (error.status, error.type, error.title) == (
        409,
        "urn:proofline:api:v2:request_id_conflict",
        "request id conflict",
    )
    assert error.detail == "The key was used for another request by [redacted]."
    assert error.configuration_problem is None
    assert TOKEN not in diagnostic(error)


@MODES
@pytest.mark.parametrize("watch", ["FAST", "SLOW"])
async def test_aws_200_is_a_watch_receipt(mode: str, watch: str) -> None:
    with Server(lambda request, index: Reply(body=aws(watch))) as server:
        async with session(mode, server.url) as client:
            result = await call(client, NAME, ORG, "AWS", CONNECTION, idempotency_key=KEY)
        assert [sent_body(request) for request in server.requests] == [
            {"connection_id": str(CONNECTION), "provider": "AWS"}
        ]
    assert result == ConnectionVerification(
        "WATCHING",
        KEY,
        VerificationProvider.AWS,
        CONNECTION,
        verification_generation=3,
        verification_watch=watch,
    )
    assert type(result.verification_generation) is int
    assert (result.state, result.detail) == (None, None)
    assert (result.approval_id, result.approval_url, result.approval_categories) == (None, None, ())


@MODES
@pytest.mark.parametrize(
    ("provider", "state", "extra", "detail"),
    [
        pytest.param("GCP", "USABLE", {}, None, id="gcp-usable-detail-omitted"),
        pytest.param("GCP", "PENDING", {"detail": None}, None, id="gcp-pending-detail-null"),
        pytest.param("GCP", "FAILING", {"detail": PRIVATE}, PRIVATE, id="gcp-failing"),
        pytest.param("GCP", "EMPTY", {"detail": ""}, "", id="gcp-empty-detail-empty"),
        pytest.param("AZURE", "VERIFIED", {}, None, id="azure-verified-detail-omitted"),
        pytest.param("AZURE", "PENDING", {"detail": None}, None, id="azure-pending-detail-null"),
        pytest.param("AZURE", "REFUSED", {"detail": PRIVATE}, PRIVATE, id="azure-refused"),
    ],
)
async def test_gcp_and_azure_200_is_a_verdict_in_the_servers_word(
    mode: str, provider: str, state: str, extra: dict[str, Any], detail: str | None
) -> None:
    body = (gcp if provider == "GCP" else azure)(state, **extra)
    with Server(lambda request, index: Reply(body=body)) as server:
        async with session(mode, server.url) as client:
            result = await call(client, NAME, ORG, provider, CONNECTION, idempotency_key=KEY)
        assert [sent_body(request) for request in server.requests] == [
            {"connection_id": str(CONNECTION), "provider": provider}
        ]
    assert result == ConnectionVerification(
        "VERDICT", KEY, VerificationProvider(provider), CONNECTION, state=state, detail=detail
    )
    assert type(result.state) is str
    assert PRIVATE not in repr(result)
    assert (result.verification_generation, result.verification_watch) == (None, None)
    assert (result.approval_id, result.approval_url, result.approval_categories) == (None, None, ())


@MODES
@pytest.mark.parametrize(
    ("provider", "body"),
    [
        pytest.param("AWS", gcp(), id="aws-answered-gcp"),
        pytest.param("AWS", azure(), id="aws-answered-azure"),
        pytest.param("GCP", aws(), id="gcp-answered-aws"),
        pytest.param("GCP", azure(), id="gcp-answered-azure"),
        pytest.param("AZURE", aws(), id="azure-answered-aws"),
        pytest.param("AZURE", gcp(), id="azure-answered-gcp"),
        pytest.param("AWS", aws(connection=OTHER), id="aws-other-connection"),
        pytest.param("GCP", gcp(connection=OTHER), id="gcp-other-connection"),
        pytest.param("AZURE", azure(connection=OTHER), id="azure-other-connection"),
    ],
)
async def test_a_200_for_another_provider_or_connection_is_an_invalid_response(
    mode: str, provider: str, body: dict[str, Any]
) -> None:
    # Each body is a valid answer to the request it names, so only the
    # comparison with the request can refuse it.
    named = body.get("report", body)["connection_id"]
    with Server(lambda request, index: Reply(body=body)) as server:
        async with session(mode, server.url) as client:
            control = await call(client, NAME, ORG, body["provider"], named)
            with pytest.raises(ProoflineError) as raised:
                await call(client, NAME, ORG, provider, CONNECTION)
        assert len(server.requests) == 2
    assert (control.provider, control.connection_id) == (body["provider"], UUID(named))
    assert (raised.value.status, raised.value.type) == (0, INVALID)
    assert raised.value.configuration_problem is None


@MODES
@pytest.mark.parametrize(
    ("provider", "body"),
    [
        pytest.param("AWS", {**aws(), "verification_generation": True}, id="generation-boolean"),
        pytest.param("AWS", {**aws(), "verification_generation": "3"}, id="generation-string"),
        pytest.param("AWS", {**aws(), "verification_generation": 3.5}, id="generation-fraction"),
        pytest.param("AWS", {**aws(), "verification_generation": None}, id="generation-null"),
        pytest.param("GCP", gcp(detail=7), id="gcp-detail-number"),
        pytest.param("GCP", gcp(detail=False), id="gcp-detail-boolean"),
        pytest.param("GCP", gcp(detail=["denied"]), id="gcp-detail-list"),
        pytest.param("AZURE", azure(detail=7), id="azure-detail-number"),
        pytest.param("AZURE", azure(detail={"text": "refused"}), id="azure-detail-object"),
    ],
)
async def test_a_200_with_a_mistyped_generation_or_detail_is_an_invalid_response(
    mode: str, provider: str, body: dict[str, Any]
) -> None:
    with Server(lambda request, index: Reply(body=body)) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as raised:
                await call(client, NAME, ORG, provider, CONNECTION, idempotency_key=KEY)
        assert len(server.requests) == 1
    assert (raised.value.status, raised.value.type) == (0, INVALID)


@pytest.mark.parametrize(
    "result",
    [
        pytest.param(None, id="none"),
        pytest.param(gcp(), id="undecoded-body"),
        pytest.param(Problem(detail="d", status=409, title="t"), id="problem-model"),
    ],
)
def test_a_result_of_no_approved_type_is_an_invalid_response(result: Any) -> None:
    # No HTTP reply reaches this guard: the generated parser returns one of the
    # three approved types or fails, and the transport reports that failure as
    # an invalid response before verified runs. So verified is called directly.
    with pytest.raises(ProoflineError) as raised:
        verified(result, KEY, VerificationProvider.GCP, CONNECTION)
    assert (raised.value.status, raised.value.type) == (0, INVALID)


@MODES
async def test_a_200_the_generated_parser_cannot_decode_is_an_invalid_response(mode: str) -> None:
    body = {"provider": "OCI", "report": {"connection_id": str(CONNECTION), "state": "USABLE"}}
    with Server(lambda request, index: Reply(body=body)) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as raised:
                await call(client, NAME, ORG, "GCP", CONNECTION)
    assert (raised.value.status, raised.value.type) == (0, INVALID)


@MODES
@pytest.mark.parametrize(
    ("reply", "expected"),
    [
        pytest.param(
            Reply(
                403,
                {
                    "title": "forbidden",
                    "status": 403,
                    "detail": f"Not admitted: {TOKEN}.",
                    "code": "private_beta_required",
                },
                PROBLEM,
            ),
            (403, "about:blank", "private_beta_required"),
            id="forbidden",
        ),
        pytest.param(
            approval(approval_categories=["cloud_trust", 7], detail=f"Malformed for {TOKEN}."),
            (409, INVALID, None),
            id="malformed-approval",
        ),
    ],
)
async def test_unrelated_errors_are_raised_unchanged(
    mode: str, reply: Reply, expected: tuple[int, str, str | None]
) -> None:
    with Server(lambda request, index: reply) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as raised:
                await call(client, NAME, ORG, "AWS", CONNECTION)
        assert len(server.requests) == 1
    error = raised.value
    assert (error.status, error.type, error.code) == expected
    assert error.configuration_problem is None
    assert "[redacted]" in error.detail
    assert TOKEN not in diagnostic(error) + error.detail


@MODES
@pytest.mark.parametrize(
    ("field", "args", "kwargs"),
    [
        pytest.param("organization_id", ("not-a-uuid", "AWS", CONNECTION), {}, id="organization"),
        pytest.param("provider", (ORG, "aws", CONNECTION), {}, id="provider-lowercase"),
        pytest.param("provider", (ORG, "OCI", CONNECTION), {}, id="provider-unknown"),
        pytest.param("provider", (ORG, 7, CONNECTION), {}, id="provider-number"),
        pytest.param("provider", (ORG, None, CONNECTION), {}, id="provider-none"),
        pytest.param("connection_id", (ORG, "AWS", "not-a-uuid"), {}, id="connection"),
        pytest.param("connection_id", (ORG, "AWS", None), {}, id="connection-none"),
        pytest.param(
            "idempotency_key",
            (ORG, "AWS", CONNECTION),
            {"idempotency_key": "not-a-uuid"},
            id="key-text",
        ),
        pytest.param(
            "idempotency_key", (ORG, "AWS", CONNECTION), {"idempotency_key": 7}, id="key-number"
        ),
    ],
)
async def test_invalid_arguments_raise_before_any_request(
    mode: str, field: str, args: tuple[Any, ...], kwargs: dict[str, Any]
) -> None:
    with Server(lambda request, index: approval()) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ValueError, match=f"^{field} must be "):
                await call(client, NAME, *args, **kwargs)
        assert server.requests == []


@MODES
async def test_the_token_is_absent_from_an_approval_outcome(mode: str) -> None:
    reply = approval(detail=f"Approve for {TOKEN}.", approval_url=f"{APPROVAL_URL}#{TOKEN}")
    with Server(lambda request, index: reply) as server:
        async with session(mode, server.url) as client:
            result = await call(client, NAME, ORG, "AWS", CONNECTION)
    assert result.approval_url == f"{APPROVAL_URL}#[redacted]"
    assert TOKEN not in repr(result) + repr(dataclasses.asdict(result))


def test_the_outcome_type_is_public_and_frozen() -> None:
    result = ConnectionVerification("WATCHING", KEY, VerificationProvider.AWS, CONNECTION)
    with pytest.raises(dataclasses.FrozenInstanceError):
        result.status = "VERDICT"
    assert "detail" not in repr(result)


@MODES
@pytest.mark.parametrize(
    ("provider", "reply", "printed"),
    [
        pytest.param(
            "GCP",
            approval(),
            f"Ask an administrator to approve: {APPROVAL_URL}\n"
            f"Then ask again with idempotency_key={KEY}\n",
            id="approval-required",
        ),
        pytest.param("AWS", Reply(body=aws("SLOW")), "Watch 3 started (SLOW).\n", id="watching"),
        pytest.param(
            "GCP", Reply(body=gcp("FAILING", detail=PRIVATE)), f"FAILING {PRIVATE}\n", id="verdict"
        ),
    ],
)
async def test_the_readme_example_runs_as_written(
    mode: str, provider: str, reply: Reply, printed: str, capsys: pytest.CaptureFixture[str]
) -> None:
    readme = (Path(__file__).parents[1] / "README.md").read_text(encoding="utf-8")
    section = readme.partition("## Verify a cloud connection\n")[2].partition("\n## ")[0]
    example = section.partition("```python\n")[2].partition("```")[0]
    assert "client.request_connection_verification(" in example

    class Fixed:
        def request_connection_verification(self, *args: Any) -> ConnectionVerification:
            return outcome

    with Server(lambda request, index: reply) as server:
        async with session(mode, server.url) as client:
            # The example is synchronous, so the real client makes the call here
            # and the example reads its outcome.
            outcome = await call(client, NAME, ORG, provider, CONNECTION, idempotency_key=KEY)
        assert len(server.requests) == 1
    exec(example, {"client": Fixed(), "organization_id": ORG, "connection_id": CONNECTION})
    assert capsys.readouterr().out == printed
