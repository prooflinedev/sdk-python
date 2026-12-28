"""Typed errors parsed from the server's problem documents."""

from __future__ import annotations

import re
from collections.abc import Callable
from typing import Any, Literal, TypeAlias, cast

import httpx2
from pydantic import (
    BaseModel,
    SecretStr,
    SerializerFunctionWrapHandler,
    ValidationError,
    model_serializer,
    model_validator,
)

from ._generated.models import (
    RefusedEnvironment,
    RunNowRefusalViewType0,
    RunNowRefusalViewType1,
    RunNowRefusalViewType2,
    RunNowRefusalViewType3,
    RunNowRefusalViewType4,
    RunNowRefusalViewType5,
    RunNowRefusalViewType6,
    RunNowRefusalViewType7,
    RunNowRefusalViewType8,
    RunNowRefusalViewType9,
    RunNowRefused,
)
from ._generated.types import Unset

# Each variant has a literal `reason`; the other fields depend on it.
RunNowRefusal: TypeAlias = (
    RunNowRefusalViewType0
    | RunNowRefusalViewType1
    | RunNowRefusalViewType2
    | RunNowRefusalViewType3
    | RunNowRefusalViewType4
    | RunNowRefusalViewType5
    | RunNowRefusalViewType6
    | RunNowRefusalViewType7
    | RunNowRefusalViewType8
    | RunNowRefusalViewType9
)


class FileOwner(BaseModel):
    path: str
    commit_sha: str
    line: int


class LockOwner(BaseModel):
    layer: str
    resource_id: str


class ConfigurationViolation(BaseModel):
    key: str
    reason: str
    line: int | None = None

    @model_validator(mode="before")
    @classmethod
    def _optional_line(cls, value: object) -> object:
        if not isinstance(value, dict):
            return value
        line = value.get("line")
        if line is None or (type(line) is int and line >= 0):
            return value
        return {key: member for key, member in value.items() if key != "line"}

    @model_serializer(mode="wrap")
    def _serialize(self, handler: SerializerFunctionWrapHandler) -> dict[str, Any]:
        result = cast(dict[str, Any], handler(self))
        if "line" not in self.model_fields_set:
            result.pop("line", None)
        return result


class KeyOwnedByFileProblem(BaseModel):
    type: Literal["urn:proofline:api:v2:key_owned_by_file"]
    key: str
    owner: FileOwner


class KeyLockedProblem(BaseModel):
    type: Literal["urn:proofline:api:v2:key_locked"]
    key: str
    owner: LockOwner


class InvalidConfigurationProblem(BaseModel):
    type: Literal["urn:proofline:api:v2:invalid_configuration"]
    errors: list[ConfigurationViolation]
    notices: list[ConfigurationViolation] | None = None
    settings: dict[str, Any] | None = None

    @model_validator(mode="before")
    @classmethod
    def _optional_notices(cls, value: object) -> object:
        if not isinstance(value, dict) or "notices" not in value:
            return value
        body = dict(value)
        notices = body.pop("notices")
        if isinstance(notices, list):
            body["notices"] = [
                notice
                for notice in notices
                if isinstance(notice, dict)
                and isinstance(notice.get("key"), str)
                and isinstance(notice.get("reason"), str)
            ]
        return body

    @model_serializer(mode="wrap")
    def _serialize(self, handler: SerializerFunctionWrapHandler) -> dict[str, Any]:
        result = cast(dict[str, Any], handler(self))
        for field in ("notices", "settings"):
            if field not in self.model_fields_set:
                result.pop(field, None)
        return result


class ApprovalRequiredProblem(BaseModel):
    type: Literal["urn:proofline:api:v2:approval_required"]
    approval_id: str
    approval_url: str
    approval_categories: list[str]


ConfigurationProblem: TypeAlias = (
    KeyOwnedByFileProblem | KeyLockedProblem | InvalidConfigurationProblem | ApprovalRequiredProblem
)
CONFIGURATION_PROBLEMS: dict[str, type[ConfigurationProblem]] = {
    "urn:proofline:api:v2:key_owned_by_file": KeyOwnedByFileProblem,
    "urn:proofline:api:v2:key_locked": KeyLockedProblem,
    "urn:proofline:api:v2:invalid_configuration": InvalidConfigurationProblem,
    "urn:proofline:api:v2:approval_required": ApprovalRequiredProblem,
}


class ProoflineError(Exception):
    """An RFC 9457 problem. Inspect detail explicitly; repr contains only status.

    title names the server's problem class. A refused review request also
    carries the typed refusal, whose reason names the setting to change, and
    the repository_name it refers to.
    A refused API v2 configuration request can carry a configuration_problem.
    code is the problem's stable code when the server sends one, such as
    private_beta_required for a feature the organization is not admitted to.
    """

    def __init__(
        self,
        status: int,
        type: str,
        detail: str,
        *,
        title: str | None = None,
        refusal: RunNowRefusal | None = None,
        repository_name: str | None = None,
        configuration_problem: ConfigurationProblem | None = None,
        code: str | None = None,
    ) -> None:
        self.status = status
        self.type = type
        self.detail = detail
        self.title = title
        self.refusal = refusal
        self.repository_name = repository_name
        self.configuration_problem = configuration_problem
        self.code = code
        super().__init__(f"Proofline request failed (HTTP {status}).")

    def __repr__(self) -> str:
        return f"ProoflineError(status={self.status})"


def redacted(value: object, raw: str, *, keys: bool = False) -> object:
    if isinstance(value, str):
        return value.replace(raw, "[redacted]")
    if isinstance(value, list):
        return [redacted(item, raw, keys=keys) for item in value]
    if isinstance(value, dict):
        return {
            key.replace(raw, "[redacted]") if keys else key: redacted(item, raw, keys=keys)
            for key, item in value.items()
        }
    return value


def environment(value: object) -> bool:
    return isinstance(value, dict) and all(
        isinstance(value.get(key), str) for key in ("id", "external_key", "display_name", "status")
    )


def optional(value: object, check: Callable[[object], bool]) -> bool:
    return value is None or check(value)


def text(value: object) -> bool:
    return isinstance(value, str)


# The generated parser copies reason fields without checking their types, so
# each documented reason's fields are checked here before a refusal is typed.
REFUSAL_SHAPES: dict[str, Callable[[dict[str, Any]], bool]] = {
    "TRIGGER_DISABLED": lambda view: True,
    "REPOSITORY_DISABLED": lambda view: True,
    "NO_LINKED_ENVIRONMENT": lambda view: True,
    "ENVIRONMENT_REVIEWS_OFF": lambda view: environment(view.get("environment")),
    "ENVIRONMENT_NOT_READY": lambda view: (
        environment(view.get("environment")) and optional(view.get("status_detail"), text)
    ),
    "ENVIRONMENT_EVIDENCE_UNAVAILABLE": lambda view: environment(view.get("environment")),
    "INVALID_DELIVERY_CONFIGURATION": lambda view: (
        text(view.get("detail")) and optional(view.get("environment"), environment)
    ),
    "PULL_REQUEST_UNKNOWN": lambda view: True,
    "AUTHOR_HAS_NO_SEAT": lambda view: True,
    "PULL_REQUEST_CLOSED": lambda view: True,
}


def problem(response: httpx2.Response, token: SecretStr, request: httpx2.Request) -> ProoflineError:
    try:
        body = response.json()
    except (ValueError, UnicodeError):
        body = None
    if not isinstance(body, dict):
        return ProoflineError(
            response.status_code,
            "about:blank",
            "Proofline returned an HTTP error without a problem document.",
        )
    # Other configuration failures use the same problem type but do not expose settings.
    raw = token.get_secret_value()
    settings = (
        body.pop("settings", None)
        if body.get("type") == "urn:proofline:api:v2:invalid_configuration"
        else None
    )
    body = cast(dict[str, Any], redacted(body, raw))
    if (
        isinstance(settings, dict)
        and response.status_code == 422
        and request.method == "POST"
        and re.fullmatch(r"/v2/orgs/[^/]+/repos(?:/[^/]+)?/config:validate", request.url.path)
    ):
        # These keys, unlike the keys in the problem envelope, are application data.
        body["settings"] = redacted(settings, raw, keys=True)
    kind = body["type"] if isinstance(body.get("type"), str) else "about:blank"
    title = body["title"] if isinstance(body.get("title"), str) else None
    code = body["code"] if isinstance(body.get("code"), str) else None
    if isinstance(body.get("detail"), str):
        detail = body["detail"]
    elif title is not None:
        # Logged internal errors omit detail; the problem itself still arrived.
        detail = f"Proofline returned the problem {title!r} without a detail."
    else:
        detail = "Proofline returned an HTTP error without a problem document."
    schema = CONFIGURATION_PROBLEMS.get(kind)
    if schema is not None:
        try:
            configuration = schema.model_validate(body, strict=True)
        except ValidationError:
            return ProoflineError(
                response.status_code,
                "urn:proofline:sdk:invalid-response",
                detail,
                title=title,
                code=code,
            )
        return ProoflineError(
            response.status_code,
            kind,
            detail,
            title=title,
            code=code,
            configuration_problem=configuration,
        )
    # The contract types a refusal only as a review request's 400. The 402 a
    # credit refusal answers is undocumented, so it stays a plain problem.
    if response.status_code != 400 or "refusal" not in body:
        return ProoflineError(response.status_code, kind, detail, title=title, code=code)
    try:
        view = body["refusal"]
        shape = isinstance(view, dict) and REFUSAL_SHAPES.get(str(view.get("reason")))
        if not shape or not shape(view):
            raise TypeError("refusal fields")
        refused = RunNowRefused.from_dict(body)
        if title is None or not isinstance(body.get("detail"), str):
            raise TypeError("problem fields")
        if not isinstance(refused.repository_name, str):
            raise TypeError("repository_name")
        # The generated optional parser keeps the raw value when a nested
        # environment does not parse, for example an id that is not a UUID.
        nested = getattr(refused.refusal, "environment", None)
        if not isinstance(nested, RefusedEnvironment | Unset | None):
            raise TypeError("environment")
    except (KeyError, TypeError, ValueError, AttributeError):
        return ProoflineError(
            response.status_code,
            "urn:proofline:sdk:invalid-response",
            detail,
            title=title,
            code=code,
        )
    return ProoflineError(
        response.status_code,
        kind,
        detail,
        title=title,
        code=code,
        refusal=refused.refusal,
        repository_name=refused.repository_name,
    )
