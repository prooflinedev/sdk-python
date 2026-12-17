"""Authentication and response policy shared by both generated HTTP clients."""

from __future__ import annotations

import ipaddress
import json
import math
import os
import re
import warnings
from collections.abc import AsyncIterator, Callable, Generator, Iterator
from contextlib import contextmanager
from contextvars import ContextVar
from dataclasses import dataclass
from datetime import UTC, datetime
from email.utils import parsedate_to_datetime
from functools import wraps
from time import monotonic, sleep
from types import TracebackType
from typing import Any, Generic, Literal, ParamSpec, TypeAlias, TypeVar, cast
from urllib.parse import urlsplit
from uuid import UUID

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

VERSION = "13.2.0"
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
P = ParamSpec("P")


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
    if not value:
        raise ValueError("Pass a Proofline token or set PROOFLINE_TOKEN.")
    if any(character.isspace() for character in value):
        raise ValueError("Proofline token must not contain whitespace.")
    if any(not 0x21 <= ord(character) <= 0x7E for character in value):
        raise ValueError("Proofline token must contain only printable ASCII characters.")
    return secret


def warn_ignored_base_url(init: Callable[P, None]) -> Callable[P, None]:
    """Check keyword presence before Python fills in the public base_url default."""

    @wraps(init)
    def wrapped(*args: P.args, **kwargs: P.kwargs) -> None:
        if "base_url" not in kwargs:
            value = os.environ.get("PROOFLINE_BASE_URL")
            if value and not re.fullmatch(
                r"https://proofline[.]sh(?::0*443)?/?", value, re.IGNORECASE | re.ASCII
            ):
                warnings.warn(
                    "PROOFLINE_BASE_URL is not used by the Python SDK. "
                    "To use a different server, pass base_url explicitly.",
                    stacklevel=2,
                )
        init(*args, **kwargs)

    return wrapped


def base_url(value: str) -> str:
    try:
        parts = urlsplit(value)
        if (
            not parts.hostname
            or parts.username is not None
            or parts.password is not None
            or "?" in value
            or "#" in value
            or parts.path not in ("", "/")
            or any(ord(character) <= 32 or character == "\x7f" for character in value)
        ):
            raise ValueError
        try:
            loopback = (
                parts.hostname == "localhost" or ipaddress.ip_address(parts.hostname).is_loopback
            )
        except ValueError:
            loopback = False
        if parts.scheme != "https" and not (parts.scheme == "http" and loopback):
            raise ValueError
        httpx2.URL(value)
        parts.port
    except (ValueError, httpx2.InvalidURL):
        raise ValueError("Use an HTTPS origin, or HTTP on localhost or loopback.") from None
    return value.rstrip("/")


def parse_uuid_text(field: str, value: str) -> UUID:
    if isinstance(value, str):
        text = value.lower()
        try:
            parsed = UUID(text)
        except ValueError:
            pass
        else:
            # UUID() also accepts misplaced hyphens, which the server rejects.
            if text in (parsed.hex, str(parsed), f"{{{parsed}}}", parsed.urn):
                return parsed
    raise ValueError(f"{field} must be a UUID string.")


def path_uuid(field: str, value: UUID | str) -> UUID:
    if isinstance(value, UUID):
        return value
    return parse_uuid_text(field, value)


def validate_path_segment(field: str, value: object) -> None:
    if (
        not isinstance(value, str)
        or not value.strip()
        or value in (".", "..")
        or any(c in "/\\" or ord(c) < 32 or ord(c) == 127 for c in value)
    ):
        raise ValueError(
            f"{field} must be a nonblank path segment without slashes or ASCII control "
            "characters and cannot be '.' or '..'."
        )


def validate_path_number(field: str, value: object, maximum: int = (1 << 63) - 1) -> None:
    if not isinstance(value, int) or isinstance(value, bool) or not 1 <= value <= maximum:
        raise ValueError(f"{field} must be an integer between 1 and {maximum}.")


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


class OperationErrors:
    """Raise only ProoflineError from an operation, with no frames or chained exceptions.

    A frame in a raised error's traceback keeps its locals, such as the request
    a secret write sent, and a chained exception can keep the request or the
    response text. The error leaves with neither. A context manager class
    clears the traceback in place; a generator-based one would have it restored.
    """

    def __enter__(self) -> None:
        return None

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_value: BaseException | None,
        traceback: TracebackType | None,
    ) -> Literal[False]:
        if not isinstance(exc_value, Exception):
            return False
        error = exc_value
        if not isinstance(error, ProoflineError):
            error = (
                network_error(exc_value)
                if isinstance(exc_value, httpx2.HTTPError)
                else invalid_response()
            )
            # The new error keeps the one it replaces as its context, so that one is emptied.
            emptied = getattr(exc_value, "__dict__", None)
            if emptied is not None:
                emptied.clear()
            exc_value.args = ()
        for chained in (exc_value, error):
            chained.__traceback__ = None
            chained.__cause__ = None
            chained.__context__ = None
        if error is exc_value:
            return False
        # The arguments are frame locals, so drop the old traceback before raising.
        del traceback
        raise error from None


def operation_errors() -> OperationErrors:
    return OperationErrors()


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


REDACTED = "[redacted]"
# A sent value shorter than this is redacted only where it cannot garble other
# text: as a whole string, or between quote characters. Longer values are
# redacted wherever they appear.
MIN_FREE_REDACTION = 8
QUOTES = "\"'`"


def sent_secret(request: httpx2.Request) -> str | None:
    """The text value a request stores as an organization secret, if it is one."""
    if request.method != "PUT" or request.url.path.rstrip("/").split("/")[-2:-1] != ["secrets"]:
        return None
    try:
        body = json.loads(request.content)
    except (ValueError, httpx2.StreamError):
        return None
    value = body.get("value") if isinstance(body, dict) else None
    return value if isinstance(value, str) and value else None


def spellings(value: str) -> set[str]:
    """The value as sent, JSON-escaped (with and without ASCII escapes) and as a Python repr."""
    return {
        value,
        json.dumps(value)[1:-1],
        json.dumps(value, ensure_ascii=False)[1:-1],
        repr(value)[1:-1],
    }


def redaction(token: str, sent: str | None) -> re.Pattern[str]:
    anywhere = spellings(token)
    guarded: set[str] = set()
    if sent is not None:
        (anywhere if len(sent) >= MIN_FREE_REDACTION else guarded).update(spellings(sent))
    # One pass with the longest spelling first, so no spelling matches inside
    # another's replacement or leaves the tail of a longer one behind.
    patterns = [re.escape(form) for form in sorted(anywhere, key=len, reverse=True) if form]
    for form in sorted(guarded, key=len, reverse=True):
        escaped = re.escape(form)
        patterns += [rf"\A{escaped}\Z", rf"(?<=[{QUOTES}]){escaped}(?=[{QUOTES}])"]
    return re.compile("|".join(patterns))


def redacted(value: object, pattern: re.Pattern[str]) -> object:
    if isinstance(value, str):
        return pattern.sub(REDACTED, value)
    if isinstance(value, list):
        return [redacted(item, pattern) for item in value]
    if isinstance(value, dict):
        return {key: redacted(item, pattern) for key, item in value.items()}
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


def problem(response: httpx2.Response, token: SecretStr, sent: str | None = None) -> ProoflineError:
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
    body = cast(dict[str, Any], redacted(body, redaction(token.get_secret_value(), sent)))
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
                error = problem(response, self._token, sent_secret(request))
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
                error = problem(response, self._token, sent_secret(request))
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
