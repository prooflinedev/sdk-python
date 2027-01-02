from __future__ import annotations

import json
import logging
import traceback
from pathlib import Path
from typing import Any
from urllib.parse import parse_qs, urlsplit

import pytest

from proofline import (
    FileReviewRequest,
    NotModified,
    PatchReviewRequest,
    ProoflineError,
    RevisionResponse,
    RunNowMode,
    RunNowRequest,
    ValidateRepositoryConfiguration,
    models,
)
from proofline._generated.types import UNSET
from proofline._transport import REFUSAL_SHAPES

from .client_session import COMMIT, MODES, call, refused, session
from .fixtures import (
    ASSESSMENT,
    FINDING,
    ORG,
    PRIVATE,
    REPOSITORY,
    REVIEW,
    TOKEN,
)
from .http_server import Reply, Request, Server

CONTRACT = json.loads(
    (Path(__file__).parents[1] / "openapi.public.json").read_text(encoding="utf-8")
)


REFUSAL_VARIANTS = CONTRACT["components"]["schemas"]["RunNowRefusalView"]["oneOf"]


ENVIRONMENT = {
    "id": str(ASSESSMENT),
    "external_key": "production",
    "display_name": "Production",
    "status": "PENDING",
}


REVIEW_REQUESTS = {
    "request_review": (42,),
    "request_patch_review": (),
    "request_file_review": (),
    "request_commit_review": (),
}


def review_request(name: str) -> tuple[tuple[Any, ...], dict[str, Any]]:
    bodies = {
        "request_review": UNSET,
        "request_patch_review": PatchReviewRequest(
            base_commit_sha="b" * 40, patch="diff --git a/x b/x\n"
        ),
        "request_file_review": FileReviewRequest(commit_sha="c" * 40, paths=["src/main.py"]),
        "request_commit_review": COMMIT,
    }
    return (ORG, REPOSITORY, *REVIEW_REQUESTS[name]), {"body": bodies[name]}


def refusal_view(variant: dict[str, Any]) -> dict[str, Any]:
    view: dict[str, Any] = {"reason": variant["properties"]["reason"]["const"]}
    for name in variant["required"]:
        if name == "environment":
            view[name] = dict(ENVIRONMENT, display_name=f"{PRIVATE} {TOKEN}")
        elif name == "detail":
            view[name] = f"Configuration names {TOKEN}."
    return view


@MODES
@pytest.mark.parametrize(
    "variant", REFUSAL_VARIANTS, ids=[v["properties"]["reason"]["const"] for v in REFUSAL_VARIANTS]
)
async def test_review_requests_return_each_documented_refusal(
    mode: str, variant: dict[str, Any]
) -> None:
    view = refusal_view(variant)
    with Server(
        lambda request, index: Reply(
            400, refused(view), {"Content-Type": "application/problem+json"}
        )
    ) as server:
        async with session(mode, server.url) as client:
            for name in REVIEW_REQUESTS:
                args, kwargs = review_request(name)
                with pytest.raises(ProoflineError) as raised:
                    await call(client, name, *args, **kwargs)
                error = raised.value
                assert (error.status, error.type) == (400, "about:blank")
                assert error.title == "invalid request"
                assert error.detail == "Nothing was created for [redacted]."
                assert error.repository_name == "api"
                assert error.refusal is not None
                assert error.refusal.reason == view["reason"]
                decoded = error.refusal.to_dict()
                assert TOKEN not in json.dumps(decoded)
                if "environment" in view:
                    assert decoded["environment"]["display_name"] == f"{PRIVATE} [redacted]"
                diagnostic = repr(error) + str(error) + "".join(traceback.format_exception(error))
                assert PRIVATE not in diagnostic and TOKEN not in diagnostic
        assert len(server.requests) == len(REVIEW_REQUESTS)


@MODES
@pytest.mark.parametrize(
    "body",
    [
        refused({"reason": "NOT_A_DOCUMENTED_REASON"}),
        refused({"reason": "ENVIRONMENT_REVIEWS_OFF"}),
        refused("NO_LINKED_ENVIRONMENT"),
        dict(refused({"reason": "NO_LINKED_ENVIRONMENT"}), repository_name=7),
        {k: v for k, v in refused({"reason": "NO_LINKED_ENVIRONMENT"}).items() if k != "detail"},
        refused({"reason": "INVALID_DELIVERY_CONFIGURATION", "detail": 7, "environment": 7}),
        refused({"reason": "INVALID_DELIVERY_CONFIGURATION", "detail": "d", "environment": 7}),
        refused({"reason": "ENVIRONMENT_REVIEWS_OFF", "environment": dict(ENVIRONMENT, id=7)}),
        refused(
            {
                "reason": "INVALID_DELIVERY_CONFIGURATION",
                "detail": "d",
                "environment": dict(ENVIRONMENT, id="not-a-uuid"),
            }
        ),
        refused({"reason": "ENVIRONMENT_REVIEWS_OFF", "environment": dict(ENVIRONMENT, id="x")}),
        refused(
            {"reason": "ENVIRONMENT_NOT_READY", "environment": ENVIRONMENT, "status_detail": 7}
        ),
    ],
    ids=[
        "unknown-reason",
        "missing-environment",
        "untyped-refusal",
        "repository-name",
        "detail",
        "numeric-delivery-fields",
        "numeric-delivery-environment",
        "environment-field",
        "delivery-environment-id",
        "required-environment-id",
        "status-detail",
    ],
)
async def test_malformed_refusal_keeps_fixed_sdk_problem_type(
    mode: str, body: dict[str, Any]
) -> None:
    with Server(lambda request, index: Reply(400, body)) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as raised:
                await call(client, "request_commit_review", ORG, REPOSITORY, body=COMMIT)
            error = raised.value
            assert (error.status, error.type) == (400, "urn:proofline:sdk:invalid-response")
            assert error.title == "invalid request"
            assert (error.refusal, error.repository_name) == (None, None)
            assert TOKEN not in error.detail


@MODES
@pytest.mark.parametrize(
    "view",
    [
        {"reason": "OUT_OF_CREDITS"},
        {"reason": "PLAN_CREDITS_SPENT", "resets": "2026-12-01T00:00:00Z"},
    ],
    ids=["out-of-credits", "plan-credits-spent"],
)
async def test_credit_refusal_keeps_the_server_problem(mode: str, view: dict[str, Any]) -> None:
    body = {
        "title": "payment required",
        "status": 402,
        "detail": f"Credits cannot pay for {TOKEN}.",
        "repository_name": "api",
        "refusal": view,
    }
    with Server(
        lambda request, index: Reply(402, body, {"Content-Type": "application/problem+json"})
    ) as server:
        async with session(mode, server.url) as client:
            for name in REVIEW_REQUESTS:
                args, kwargs = review_request(name)
                with pytest.raises(ProoflineError) as raised:
                    await call(client, name, *args, **kwargs)
                error = raised.value
                assert (error.status, error.type) == (402, "about:blank")
                assert error.title == "payment required"
                assert error.detail == "Credits cannot pay for [redacted]."
                assert (error.refusal, error.repository_name) == (None, None)
        assert len(server.requests) == len(REVIEW_REQUESTS)


@MODES
@pytest.mark.parametrize(
    ("extra", "code"),
    [
        ({"code": "private_beta_required"}, "private_beta_required"),
        ({}, None),
        ({"code": 403}, None),
    ],
    ids=["private-beta", "absent", "not-a-string"],
)
async def test_problem_code_is_exposed_only_when_it_is_a_string(
    mode: str, extra: dict[str, Any], code: str | None
) -> None:
    body = {
        "title": "forbidden",
        "status": 403,
        "detail": "Agentic QA is in private beta. Ask for access in Settings.",
        **extra,
    }
    with Server(
        lambda request, index: Reply(403, body, {"Content-Type": "application/problem+json"})
    ) as server:
        async with session(mode, server.url) as client:
            args, kwargs = review_request("request_commit_review")
            with pytest.raises(ProoflineError) as raised:
                await call(client, "request_commit_review", *args, **kwargs)
            error = raised.value
            assert (error.status, error.type, error.title) == (403, "about:blank", "forbidden")
            assert error.code == code
        assert len(server.requests) == 1


def test_every_documented_refusal_reason_has_a_field_check() -> None:
    reasons = {variant["properties"]["reason"]["const"] for variant in REFUSAL_VARIANTS}
    assert set(REFUSAL_SHAPES) == reasons


@MODES
async def test_configuration_reads_keep_legacy_bodies_and_expose_revisions(mode: str) -> None:
    canonical = {"revision": "body-revision", "overrides": {}, "effective": {}}
    explained = {**canonical, "explain": {}}
    etag = '"transport-revision"'

    def respond(request: Request, _index: int) -> Reply:
        if parse_qs(urlsplit(request.path).query).get("explain") == ["true"]:
            return Reply(body=explained)
        return Reply(body=canonical, headers={"ETag": etag})

    operations = (
        ("get_config", "get_config_with_revision", (ORG,), f"/v2/orgs/{ORG}/config"),
        (
            "get_repo_config",
            "get_repo_config_with_revision",
            (ORG, REPOSITORY),
            f"/v2/orgs/{ORG}/repos/{REPOSITORY}/config",
        ),
    )
    with Server(respond) as peer:
        async with session(mode, peer.url) as client:
            for legacy, companion, args, path in operations:
                for explain in (False, True):
                    body = explained if explain else canonical
                    expected_request = [("GET", f"{path}?explain={str(explain).lower()}")]
                    count = len(peer.requests)
                    result = await call(client, legacy, *args, explain=explain)
                    assert isinstance(result, models.Configuration)
                    assert result.to_dict() == body
                    assert [(r.method, r.path) for r in peer.requests[count:]] == expected_request
                    revision = await call(client, companion, *args, explain=explain)
                    assert isinstance(revision, RevisionResponse)
                    assert isinstance(revision.body, models.Configuration)
                    assert revision.body.to_dict() == body
                    assert revision.etag == (None if explain else etag)
                    assert [
                        (r.method, r.path) for r in peer.requests[count + 1 :]
                    ] == expected_request


@MODES
async def test_schema_reads_keep_the_body_and_expose_the_etag(mode: str) -> None:
    schema = {
        "$defs": {},
        "documents": {},
        "precedence": [],
        "registry_revision": "revision",
        "settings": [],
    }
    etag = '"registry-current"'
    with Server(lambda *_: Reply(body=schema, headers={"ETag": etag})) as peer:
        async with session(mode, peer.url) as client:
            body = await call(client, "get_configuration_schema", ORG)
            assert isinstance(body, models.ConfigurationSchema)
            assert body.to_dict() == schema
            revision = await call(
                client, "get_configuration_schema_with_revision", ORG, if_none_match='"old"'
            )
            assert revision.body == body
            assert revision.etag == etag
            assert peer.requests[-1].headers["If-None-Match"] == '"old"'


@MODES
async def test_a_matching_schema_validator_returns_not_modified(mode: str) -> None:
    schema = {
        "$defs": {},
        "documents": {},
        "precedence": [],
        "registry_revision": "revision",
        "settings": [],
    }
    etag = '"registry-current"'

    def respond(request: Request, _index: int) -> Reply:
        if request.headers.get("If-None-Match") == etag:
            return Reply(304, b"", {"ETag": etag})
        return Reply(body=schema, headers={"ETag": etag})

    read = "get_configuration_schema_with_revision"
    with Server(respond) as peer:
        async with session(mode, peer.url) as client:
            cached = await call(client, read, ORG)
            assert isinstance(cached, RevisionResponse)
            assert "If-None-Match" not in peer.requests[-1].headers
            unchanged = await call(client, read, ORG, if_none_match=cached.etag)
            assert unchanged == NotModified(etag)
            stale = await call(client, read, ORG, if_none_match='"old"')
            assert stale == cached
            # The body-only read has no way to say that the body is unchanged.
            with pytest.raises(ProoflineError) as raised:
                await call(client, "get_configuration_schema", ORG, if_none_match=etag)
            assert raised.value.status == 304
        assert len(peer.requests) == 4


@MODES
@pytest.mark.parametrize(
    ("status", "validator"),
    [(304, None), (302, '"current"'), (307, '"current"'), (403, '"current"'), (404, '"current"')],
)
async def test_only_an_answered_validator_is_not_modified(
    mode: str, status: int, validator: str | None
) -> None:
    headers = {"ETag": '"current"', "Location": "/elsewhere"}
    body = b"" if status == 304 else {"title": "refused", "status": status, "detail": "Refused."}
    conditional = {} if validator is None else {"if_none_match": validator}
    with Server(lambda *_: Reply(status, body, headers)) as peer:
        async with session(mode, peer.url) as client:
            with pytest.raises(ProoflineError) as raised:
                await call(client, "get_configuration_schema_with_revision", ORG, **conditional)
        assert raised.value.status == status
        redirected = raised.value.type == "urn:proofline:sdk:redirect-refused"
        assert redirected == (status < 400)
        assert len(peer.requests) == 1


@MODES
async def test_v2_configuration_problems_expose_only_typed_redacted_extensions(mode: str) -> None:
    # The v2 conventions define these problems before the live OpenAPI does.
    cases = [
        (
            409,
            "key_owned_by_file",
            {
                "key": "review.mode",
                "owner": {"path": f".proofline-{TOKEN}.yaml", "commit_sha": "a" * 40, "line": 12},
            },
            {"owner": {"path": ".proofline.yaml", "commit_sha": "a" * 40, "line": "12"}},
        ),
        (
            409,
            "key_locked",
            {"key": "review.mode", "owner": {"layer": "organization", "resource_id": str(ORG)}},
            {"owner": {"layer": "organization"}},
        ),
        (
            422,
            "invalid_configuration",
            {"errors": [{"key": "review.mode", "reason": f"{PRIVATE} {TOKEN}"}]},
            {"errors": [{"key": "review.mode", "reason": False}]},
        ),
        (
            409,
            "approval_required",
            {
                "approval_id": str(REVIEW),
                "approval_url": f"https://proofline.example/approvals/{REVIEW}#{TOKEN}",
                "approval_categories": ["automation_policy", "data_delivery"],
            },
            {"approval_categories": ["automation_policy", 7]},
        ),
    ]
    with Server(
        lambda request, index: Reply(status, body, {"Content-Type": "application/problem+json"})
    ) as server:
        async with session(mode, server.url) as client:

            async def assert_problem(kind: str, expected: dict[str, Any] | None) -> None:
                with pytest.raises(ProoflineError) as raised:
                    await call(client, "get_finding", ORG, FINDING)
                error = raised.value
                assert (error.status, error.type, error.title) == (
                    status,
                    kind,
                    "configuration refused",
                )
                assert error.detail == f"{PRIVATE} [redacted]"
                configuration = error.configuration_problem
                assert (configuration.model_dump() if configuration else None) == expected
                assert (error.refusal, error.repository_name) == (None, None)
                diagnostic = repr(error) + str(error) + "".join(traceback.format_exception(error))
                assert PRIVATE not in diagnostic and TOKEN not in diagnostic

            for status, name, extensions, malformed in cases:
                kind = f"urn:proofline:api:v2:{name}"
                body = {
                    "type": kind,
                    "title": "configuration refused",
                    "detail": f"{PRIVATE} {TOKEN}",
                    "extra": PRIVATE,
                    **extensions,
                }
                expected = json.loads(
                    json.dumps({"type": kind, **extensions}).replace(TOKEN, "[redacted]")
                )
                await assert_problem(kind, expected)
                body = {**body, **malformed}
                await assert_problem("urn:proofline:sdk:invalid-response", None)
            kind = "urn:proofline:api:v2:future_problem"
            body = {**body, **cases[-1][2], "type": kind}
            await assert_problem(kind, None)
        assert len(server.requests) == 2 * len(cases) + 1


@MODES
async def test_repository_file_validation_retains_typed_line_numbers_and_notices(mode: str) -> None:
    kind = "urn:proofline:api:v2:invalid_configuration"
    violation = {"key": "strictness", "reason": "use a supported value"}
    notice = {"key": "guidance", "reason": "trim the value [redacted]"}
    cases = [
        (
            {
                "errors": [{**violation, "line": 7}],
                "notices": [{**notice, "reason": f"trim the value {TOKEN}", "line": None}],
            },
            {"errors": [{**violation, "line": 7}], "notices": [{**notice, "line": None}]},
        ),
        ({"errors": [violation]}, {"errors": [violation]}),
        (
            {"errors": [{**violation, "line": None}], "notices": None},
            {"errors": [{**violation, "line": None}]},
        ),
        (
            {
                "errors": [{**violation, "line": "7"}, {**violation, "line": -1}],
                "notices": [{**notice, "line": True}, {"key": "guidance", "reason": False}],
            },
            {"errors": [violation, violation], "notices": [notice]},
        ),
    ]
    yaml = "version: 2\nstrictness: unknown\n"
    with Server(
        lambda request, index: Reply(
            422,
            {
                "type": kind,
                "title": "invalid configuration",
                "detail": "edit the file",
                **cases[index][0],
            },
            {"Content-Type": "application/problem+json"},
        )
    ) as server:
        async with session(mode, server.url) as client:
            for _, expected in cases:
                before = len(server.requests)
                with pytest.raises(ProoflineError) as raised:
                    await call(
                        client,
                        "validate_repo_config",
                        ORG,
                        REPOSITORY,
                        body=ValidateRepositoryConfiguration(yaml=yaml),
                    )
                error = raised.value
                assert (error.status, error.type) == (422, kind)
                configuration = error.configuration_problem
                assert configuration is not None
                assert configuration.model_dump() == {"type": kind, **expected}
                assert TOKEN not in repr(error) + str(error)
                assert [
                    (r.method, r.path, json.loads(r.body)) for r in server.requests[before:]
                ] == [
                    ("POST", f"/v2/orgs/{ORG}/repos/{REPOSITORY}/config:validate", {"yaml": yaml})
                ]


@MODES
@pytest.mark.parametrize("by_name", [False, True], ids=["by-id", "by-name"])
async def test_repository_validation_error_retains_effective_settings(
    mode: str, by_name: bool
) -> None:
    kind = "urn:proofline:api:v2:invalid_configuration"
    diagnostic = {"key": "strictness", "reason": "unsupported", "line": 4}
    base = {
        "type": kind,
        "title": "invalid configuration",
        "detail": "edit the file",
        "status": 422,
        "errors": [diagnostic],
        "notices": [],
        "other": "not a documented extension",
    }
    settings = {"guidance": {"value": [TOKEN, {f"source-{TOKEN}": "file"}]}, "review": False}
    expected = {
        "guidance": {"value": ["[redacted]", {"source-[redacted]": "file"}]},
        "review": False,
    }
    cases: list[tuple[dict[str, Any], dict[str, Any]]] = [
        ({"settings": settings}, {"settings": expected}),
        ({"settings": {}}, {"settings": {}}),
        ({}, {}),
        ({"settings": None}, {}),
        ({"settings": ["not an object"]}, {}),
    ]
    body = ValidateRepositoryConfiguration(yaml="version: 2\nstrictness: bad\n")
    with Server(lambda _req, i: Reply(422, {**base, **cases[i][0]})) as server:
        async with session(mode, server.url) as client:
            for _, extension in cases:
                with pytest.raises(ProoflineError) as raised:
                    if by_name:
                        await call(
                            client, "validate_named_repo_config", ORG, full_name="o/r", body=body
                        )
                    else:
                        await call(client, "validate_repo_config", ORG, REPOSITORY, body=body)
                error = raised.value
                assert (error.status, error.type) == (422, kind)
                assert error.configuration_problem is not None
                assert error.configuration_problem.model_dump() == {
                    "type": kind,
                    "errors": [diagnostic],
                    "notices": [],
                    **extension,
                }
                assert TOKEN not in repr(error) + str(error)
        assert len(server.requests) == len(cases)


@MODES
async def test_generic_configuration_problem_does_not_gain_repository_settings(mode: str) -> None:
    kind = "urn:proofline:api:v2:invalid_configuration"
    body = {"type": kind, "status": 422, "errors": [], "settings": {"unexpected": True}}
    with Server(lambda _req, _i: Reply(422, body)) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as raised:
                await call(
                    client,
                    "plan_organization_configuration",
                    ORG,
                    body=models.ConfigurationPlanRequest.from_dict(
                        {"method": "PATCH", "input": {}}
                    ),
                )
            configuration = raised.value.configuration_problem
            assert configuration is not None
            assert configuration.model_dump() == {"type": kind, "errors": []}


@MODES
async def test_problem_without_detail_keeps_status_and_title(mode: str) -> None:
    with Server(
        lambda request, index: Reply(
            500, {"title": "internal error", "status": 500, "detail": None}
        )
    ) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as raised:
                await call(client, "get_finding", ORG, FINDING)
            error = raised.value
            assert (error.status, error.type, error.title) == (500, "about:blank", "internal error")
            assert "without a problem document" not in error.detail
            assert "internal error" in error.detail
            assert error.refusal is None
        assert len(server.requests) == 1


@MODES
@pytest.mark.parametrize("status", [401, 403, 404])
async def test_authority_problems_do_not_retry_or_disclose_secrets(
    mode: str, status: int, caplog: pytest.LogCaptureFixture
) -> None:
    caplog.set_level(logging.DEBUG)
    with Server(
        lambda request, index: Reply(
            status,
            {"type": "urn:proofline:forbidden", "detail": f"{PRIVATE} {TOKEN}"},
        )
    ) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as raised:
                await call(client, "get_finding", ORG, FINDING)
            error = raised.value
            assert error.status == status
            assert error.type == "urn:proofline:forbidden"
            assert PRIVATE in error.detail
            assert "[redacted]" in error.detail
            diagnostic = repr(error) + str(error) + "".join(traceback.format_exception(error))
            assert PRIVATE not in diagnostic
            assert TOKEN not in diagnostic
            assert PRIVATE not in caplog.text
            assert TOKEN not in caplog.text
            assert len(server.requests) == 1
            with pytest.raises(ProoflineError) as mutation:
                await call(
                    client,
                    "request_review",
                    ORG,
                    REPOSITORY,
                    42,
                    body=RunNowRequest(mode=RunNowMode.FULL),
                )
            assert mutation.value.status == status
            assert PRIVATE not in repr(mutation.value) + str(mutation.value)
            assert TOKEN not in caplog.text
        assert len(server.requests) == 2
        assert server.requests[1].method == "POST"
        assert json.loads(server.requests[1].body) == {"mode": "FULL"}


@MODES
async def test_successful_private_body_decoder_failure_is_static(mode: str) -> None:
    with Server(lambda request, index: Reply(body={"id": PRIVATE, "claim": TOKEN})) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as raised:
                await call(client, "get_finding", ORG, FINDING)
            error = raised.value
            assert error.type == "urn:proofline:sdk:invalid-response"
            assert PRIVATE not in str(error) + repr(error) + error.detail
            assert TOKEN not in "".join(traceback.format_exception(error))
