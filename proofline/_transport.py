"""Authentication and response policy shared by both generated HTTP clients."""

from __future__ import annotations

import ipaddress
import json
import math
import os
import re
from collections.abc import AsyncIterator, Callable, Generator, Iterator
from contextlib import contextmanager
from contextvars import ContextVar
from dataclasses import dataclass
from datetime import UTC, datetime
from email.utils import parsedate_to_datetime
from time import monotonic, sleep
from typing import Any, Generic, Literal, TypeAlias, TypeVar, cast
from urllib.parse import urlsplit

import anyio
import httpx2
from anyio import sleep as async_sleep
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
from ._sync_http import IO_DEADLINE
from ._sync_http import Transport as SyncHTTPTransport

VERSION = "12.19.1"
MAX_RESPONSE_BYTES = 8 * 1024 * 1024
WEEKDAY = r"(?:Mon|Tue|Wed|Thu|Fri|Sat|Sun)"
FULL_WEEKDAY = r"(?:Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday)"
MONTH = r"(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)"
HTTP_DATES = tuple(
    re.compile(pattern, re.IGNORECASE | re.ASCII)
    for pattern in (
        rf"{WEEKDAY}, \d{{2}} {MONTH} \d{{4}} \d{{2}}:\d{{2}}:\d{{2}} GMT",
        rf"{FULL_WEEKDAY}, \d{{2}}-{MONTH}-(\d{{2}}) \d{{2}}:\d{{2}}:\d{{2}} GMT",
        rf"{WEEKDAY} {MONTH} [ \d]\d \d{{2}}:\d{{2}}:\d{{2}} \d{{4}}",
    )
)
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
        if "notices" not in self.model_fields_set:
            result.pop("notices", None)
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

DEADLINE: ContextVar[float | None] = ContextVar("proofline_request_deadline", default=None)
RETRY_READS: ContextVar[bool] = ContextVar("proofline_retry_reads", default=True)
T = TypeVar("T")


@dataclass(frozen=True)
class RevisionResponse(Generic[T]):
    """A decoded response body and its quoted ETag, if present."""

    body: T
    etag: str | None


class BearerAuth(httpx2.Auth):
    def __init__(self, token: SecretStr) -> None:
        self._token = token

    def auth_flow(
        self, request: httpx2.Request
    ) -> Generator[httpx2.Request, httpx2.Response, None]:
        request.headers.pop("Cookie", None)
        request.headers["Authorization"] = f"Bearer {self._token.get_secret_value()}"
        yield request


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


def token_value(token: str | SecretStr | None) -> SecretStr:
    secret = (
        token
        if isinstance(token, SecretStr)
        else SecretStr(token if token is not None else os.environ.get("PROOFLINE_TOKEN", ""))
    )
    value = secret.get_secret_value()
    if not value or any(character.isspace() for character in value):
        raise ValueError("Pass a Proofline token or set PROOFLINE_TOKEN.")
    return secret


def base_url(value: str) -> str:
    try:
        parts = urlsplit(value)
        if (
            not parts.hostname
            or parts.username is not None
            or parts.password is not None
            or parts.query
            or parts.fragment
            or parts.path not in ("", "/")
            or any(ord(character) <= 32 for character in value)
        ):
            raise ValueError
        try:
            loopback = ipaddress.ip_address(parts.hostname).is_loopback
        except ValueError:
            loopback = False
        if parts.scheme != "https" and not (parts.scheme == "http" and loopback):
            raise ValueError
        httpx2.URL(value)
        parts.port
    except (ValueError, httpx2.InvalidURL):
        raise ValueError("Use an HTTPS origin, or HTTP with a literal loopback address.") from None
    return value.rstrip("/")


def invalid_response() -> ProoflineError:
    return ProoflineError(
        0, "urn:proofline:sdk:invalid-response", "Proofline returned an invalid API response."
    )


def network_error(error: httpx2.HTTPError) -> ProoflineError:
    if isinstance(error, httpx2.TimeoutException):
        return timeout_error()
    return ProoflineError(
        0, "urn:proofline:sdk:transport-unavailable", "Could not reach the Proofline API."
    )


@contextmanager
def operation_errors() -> Iterator[None]:
    try:
        yield
    except ProoflineError:
        raise
    except httpx2.HTTPError as error:
        raise network_error(error) from None
    except Exception:
        raise invalid_response() from None


def timeout_error() -> ProoflineError:
    return ProoflineError(0, "urn:proofline:sdk:timeout", "The request deadline expired.")


class RetryDeadlineExceeded(ProoflineError):
    """The review wait expires before another read can start."""


@contextmanager
def review_wait_budget(timeout: float) -> Iterator[None]:
    deadline = DEADLINE.set(monotonic() + timeout) if timeout else None
    retries = RETRY_READS.set(False) if timeout == 0 else None
    try:
        yield
    finally:
        if deadline is not None:
            DEADLINE.reset(deadline)
        if retries is not None:
            RETRY_READS.reset(retries)


def remaining() -> float | None:
    deadline = DEADLINE.get()
    return None if deadline is None else max(0.0, deadline - monotonic())


def limit_timeout(request: httpx2.Request) -> None:
    budget = remaining()
    if budget is None:
        return
    if budget <= 0:
        raise timeout_error()
    configured = request.extensions.get("timeout", {})
    request.extensions["timeout"] = {
        field: budget if configured.get(field) is None else min(budget, configured[field])
        for field in ("connect", "read", "write", "pool")
    }


def retry_delay(value: str | None, attempt: int) -> float | None:
    """An invalid or longer Retry-After returns the problem without an early retry."""
    if value is None:
        return float(2**attempt)
    value = value.strip()
    if value.isascii() and value.isdigit():
        try:
            delay = float(value)
        except (ValueError, OverflowError):
            return None
    else:
        if not any(pattern.fullmatch(value) for pattern in HTTP_DATES):
            return None
        try:
            date = parsedate_to_datetime(value)
            if date.tzinfo is None:
                date = date.replace(tzinfo=UTC)
            now = datetime.now(UTC)
            obsolete = HTTP_DATES[1].fullmatch(value)
            if obsolete:
                year = now.year // 100 * 100 + int(obsolete[1])
                date = date.replace(year=year)
                if date.year > now.year + 50 or (
                    date.year == now.year + 50 and date.timetuple()[1:6] > now.timetuple()[1:6]
                ):
                    date = date.replace(year=year - 100)
            if (
                value[:3].lower()
                != ("mon", "tue", "wed", "thu", "fri", "sat", "sun")[date.weekday()]
            ):
                return None
            delay = max(0.0, (date - now).total_seconds())
        except (ValueError, TypeError, OverflowError):
            return None
    return delay if math.isfinite(delay) and delay <= 60 else None


_JSON_TOKEN = re.compile(
    r"[ \t\r\n]*("
    r'"(?:[^"\\\x00-\x1f]|\\(?:["\\/bfnrt]|u[0-9a-fA-F]{4}))*"'
    r"|-?(?:0|[1-9]\d*)(?:\.\d+)?(?:[eE][+-]?\d+)?"
    r"|true|false|null|[{}\[\]:,]"
    r")[ \t\r\n]*"
)


def _open_or_scalar(token: str) -> tuple[Any, list[Any] | None]:
    if token == "[":
        items: list[Any] = []
        return items, [items, None, "list_first"]
    if token == "{":
        mapping: dict[str, Any] = {}
        return mapping, [mapping, None, "dict_first"]
    if token in ("]", "}", ":", ","):
        raise ValueError("Unexpected JSON punctuation.")
    return json.loads(token), None


def _loads_iterative(text: str) -> object:
    if not text or not text.strip():
        raise ValueError("Empty JSON document.")
    frames: list[list[Any]] = []
    root: object = None
    has_root = False
    position = 0
    end = len(text)
    while position < end:
        match = _JSON_TOKEN.match(text, position)
        if match is None:
            raise ValueError("Invalid JSON token.")
        token = match.group(1)
        position = match.end()
        if frames:
            frame = frames[-1]
            container, key, state = frame[0], frame[1], frame[2]
            if state in ("list_first", "list_value"):
                if token == "]" and state == "list_first":
                    frames.pop()
                    continue
                value, opened = _open_or_scalar(token)
                container.append(value)
                frame[2] = "list_after"
                if opened is not None:
                    frames.append(opened)
                continue
            if state == "list_after":
                if token == "]":
                    frames.pop()
                elif token == ",":
                    frame[2] = "list_value"
                else:
                    raise ValueError("Expected ',' or ']'.")
                continue
            if state in ("dict_first", "dict_key"):
                if token == "}" and state == "dict_first":
                    frames.pop()
                    continue
                if not token.startswith('"'):
                    raise ValueError("Expected object key.")
                frame[1] = json.loads(token)
                frame[2] = "dict_colon"
                continue
            if state == "dict_colon":
                if token != ":":
                    raise ValueError("Expected ':'.")
                frame[2] = "dict_value"
                continue
            if state == "dict_value":
                value, opened = _open_or_scalar(token)
                container[key] = value
                frame[1] = None
                frame[2] = "dict_after"
                if opened is not None:
                    frames.append(opened)
                continue
            if state == "dict_after":
                if token == "}":
                    frames.pop()
                elif token == ",":
                    frame[2] = "dict_key"
                else:
                    raise ValueError("Expected ',' or '}'.")
                continue
        if has_root:
            raise ValueError("Trailing JSON data.")
        root, opened = _open_or_scalar(token)
        has_root = True
        if opened is not None:
            frames.append(opened)
    if frames or not has_root:
        raise ValueError("Incomplete JSON document.")
    return root


def redacted(value: object, raw: str) -> object:
    if not raw:
        return value
    if isinstance(value, str):
        return value.replace(raw, "[redacted]")
    if not isinstance(value, list | dict):
        return value
    root: list[Any] | dict[Any, Any] = [] if isinstance(value, list) else {}
    pending: list[tuple[list[Any] | dict[Any, Any], list[Any] | dict[Any, Any]]] = [(value, root)]
    while pending:
        source, target = pending.pop()
        if isinstance(source, list) and isinstance(target, list):
            for item in source:
                if isinstance(item, list):
                    child_list: list[Any] = []
                    target.append(child_list)
                    pending.append((item, child_list))
                elif isinstance(item, dict):
                    child_dict: dict[Any, Any] = {}
                    target.append(child_dict)
                    pending.append((item, child_dict))
                elif isinstance(item, str):
                    target.append(item.replace(raw, "[redacted]"))
                else:
                    target.append(item)
        elif isinstance(source, dict) and isinstance(target, dict):
            for key, item in source.items():
                clean_key = key.replace(raw, "[redacted]") if isinstance(key, str) else key
                if isinstance(item, list):
                    nested_list: list[Any] = []
                    target[clean_key] = nested_list
                    pending.append((item, nested_list))
                elif isinstance(item, dict):
                    nested_dict: dict[Any, Any] = {}
                    target[clean_key] = nested_dict
                    pending.append((item, nested_dict))
                elif isinstance(item, str):
                    target[clean_key] = item.replace(raw, "[redacted]")
                else:
                    target[clean_key] = item
    return root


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


def problem(response: httpx2.Response, token: SecretStr) -> ProoflineError:
    try:
        body = response.json()
    except RecursionError:
        try:
            body = _loads_iterative(response.content.decode("utf-8"))
        except (ValueError, UnicodeError):
            body = None
    except (ValueError, UnicodeError):
        body = None
    if not isinstance(body, dict):
        return ProoflineError(
            response.status_code,
            "about:blank",
            "Proofline returned an HTTP error without a problem document.",
        )
    body = cast(dict[str, Any], redacted(body, token.get_secret_value()))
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
        except (ValidationError, RecursionError):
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
    except (KeyError, TypeError, ValueError, AttributeError, RecursionError):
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


def require_retry_budget(delay: float) -> None:
    budget = remaining()
    if budget is not None and delay >= budget:
        raise RetryDeadlineExceeded(
            0, "urn:proofline:sdk:timeout", "The review wait expires before the next retry."
        )


def redirect_error(status: int) -> ProoflineError:
    return ProoflineError(
        status,
        "urn:proofline:sdk:redirect-refused",
        "Redirects are refused; use the canonical Proofline origin.",
    )


def unreadable_problem(status: int) -> ProoflineError:
    return ProoflineError(status, "about:blank", "Proofline returned an unreadable HTTP problem.")


def encoded_response(response: httpx2.Response) -> bool:
    return response.headers.get("Content-Encoding", "identity").strip().lower() != "identity"


def encoding_error(status: int) -> ProoflineError:
    return ProoflineError(
        status,
        "urn:proofline:sdk:invalid-response",
        "Encoded responses are refused; the client requests identity encoding.",
    )


def check_stream(size: int, status: int, deadline: float) -> None:
    if size > MAX_RESPONSE_BYTES:
        raise ProoflineError(
            status, "urn:proofline:sdk:invalid-response", "The response exceeds 8 MiB."
        )
    budget = remaining()
    if monotonic() >= deadline or (budget is not None and budget <= 0):
        # Retryable statuses time out as an expired read does; other problems keep their status.
        if 200 <= status < 300 or status in (429, 503):
            raise timeout_error()
        raise unreadable_problem(status)


def io_deadline(deadline: float) -> float:
    caller = DEADLINE.get()
    return deadline if caller is None else min(deadline, caller)


def io_budget(deadline: float) -> float:
    budget = io_deadline(deadline) - monotonic()
    if budget <= 0:
        raise httpx2.ReadTimeout("The request deadline expired.")
    return budget


class DeadlineStream(httpx2.SyncByteStream):
    def __init__(self, inner: httpx2.SyncByteStream, status: int, deadline: float) -> None:
        self._inner = inner
        self._status = status
        self._deadline = deadline

    def __iter__(self) -> Iterator[bytes]:
        size = 0
        deadline = IO_DEADLINE.set(io_deadline(self._deadline))
        try:
            for chunk in self._inner:
                size += len(chunk)
                check_stream(size, self._status, self._deadline)
                yield chunk
            check_stream(size, self._status, self._deadline)
        finally:
            IO_DEADLINE.reset(deadline)

    def close(self) -> None:
        self._inner.close()


class AsyncDeadlineStream(httpx2.AsyncByteStream):
    def __init__(self, inner: httpx2.AsyncByteStream, status: int, deadline: float) -> None:
        self._inner = inner
        self._status = status
        self._deadline = deadline

    async def __aiter__(self) -> AsyncIterator[bytes]:
        size = 0
        iterator = self._inner.__aiter__()
        while True:
            try:
                with anyio.fail_after(io_budget(self._deadline)):
                    chunk = await anext(iterator)
            except StopAsyncIteration:
                break
            except TimeoutError:
                raise httpx2.ReadTimeout("The request deadline expired.") from None
            size += len(chunk)
            check_stream(size, self._status, self._deadline)
            yield chunk
        check_stream(size, self._status, self._deadline)

    async def aclose(self) -> None:
        await self._inner.aclose()


class RetryTransport(httpx2.BaseTransport):
    def __init__(self, token: SecretStr, timeout: float) -> None:
        self._token = token
        self._timeout = timeout
        self._inner = SyncHTTPTransport()

    def handle_request(self, request: httpx2.Request) -> httpx2.Response:
        for attempt in range(4):
            limit_timeout(request)
            deadline = monotonic() + self._timeout
            marker = IO_DEADLINE.set(io_deadline(deadline))
            try:
                response = self._inner.handle_request(request)
            finally:
                IO_DEADLINE.reset(marker)
            if 300 <= response.status_code < 400:
                response.close()
                raise redirect_error(response.status_code) from None
            if encoded_response(response):
                response.close()
                raise encoding_error(response.status_code) from None
            if not isinstance(response.stream, httpx2.SyncByteStream):
                response.close()
                raise unreadable_problem(response.status_code)
            response.stream = DeadlineStream(response.stream, response.status_code, deadline)
            if 200 <= response.status_code < 300:
                return response
            try:
                response.read()
                error = problem(response, self._token)
            except httpx2.HTTPError:
                if response.status_code in (429, 503):
                    raise
                error = unreadable_problem(response.status_code)
            finally:
                response.close()
            delay = retry_delay(response.headers.get("Retry-After"), attempt)
            if (
                request.method != "GET"
                or not RETRY_READS.get()
                or response.status_code not in (429, 503)
                or attempt == 3
                or delay is None
            ):
                raise error from None
            require_retry_budget(delay)
            sleep(delay)
        raise timeout_error()

    def close(self) -> None:
        self._inner.close()


class AsyncRetryTransport(httpx2.AsyncBaseTransport):
    def __init__(self, token: SecretStr, timeout: float) -> None:
        self._token = token
        self._timeout = timeout
        self._inner = httpx2.AsyncHTTPTransport()

    async def handle_async_request(self, request: httpx2.Request) -> httpx2.Response:
        for attempt in range(4):
            limit_timeout(request)
            deadline = monotonic() + self._timeout
            try:
                with anyio.fail_after(io_budget(deadline)):
                    response = await self._inner.handle_async_request(request)
            except TimeoutError:
                raise httpx2.ReadTimeout("The request deadline expired.") from None
            if 300 <= response.status_code < 400:
                await response.aclose()
                raise redirect_error(response.status_code) from None
            if encoded_response(response):
                await response.aclose()
                raise encoding_error(response.status_code) from None
            if not isinstance(response.stream, httpx2.AsyncByteStream):
                await response.aclose()
                raise unreadable_problem(response.status_code)
            response.stream = AsyncDeadlineStream(response.stream, response.status_code, deadline)
            if 200 <= response.status_code < 300:
                return response
            try:
                await response.aread()
                error = problem(response, self._token)
            except httpx2.HTTPError:
                if response.status_code in (429, 503):
                    raise
                error = unreadable_problem(response.status_code)
            finally:
                await response.aclose()
            delay = retry_delay(response.headers.get("Retry-After"), attempt)
            if (
                request.method != "GET"
                or not RETRY_READS.get()
                or response.status_code not in (429, 503)
                or attempt == 3
                or delay is None
            ):
                raise error from None
            require_retry_budget(delay)
            await async_sleep(delay)
        raise timeout_error()

    async def aclose(self) -> None:
        await self._inner.aclose()
