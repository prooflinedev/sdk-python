"""Authentication and response policy shared by both generated HTTP clients."""

from __future__ import annotations

import re
from collections.abc import AsyncIterator, Generator, Iterator
from contextlib import contextmanager
from contextvars import ContextVar
from dataclasses import dataclass
from datetime import UTC, datetime
from email.utils import parsedate_to_datetime
from time import monotonic, sleep
from typing import Generic, TypeVar

import anyio
import httpx2
from anyio import sleep as async_sleep
from pydantic import SecretStr

from ._arguments import base_url as base_url
from ._arguments import parse_uuid_text as parse_uuid_text
from ._arguments import path_uuid as path_uuid
from ._arguments import token_value as token_value
from ._arguments import validate_path_number as validate_path_number
from ._arguments import validate_path_segment as validate_path_segment
from ._arguments import warn_ignored_base_url as warn_ignored_base_url
from ._problems import ConfigurationProblem as ConfigurationProblem
from ._problems import ProoflineError as ProoflineError
from ._problems import RunNowRefusal as RunNowRefusal
from ._problems import problem as problem
from ._sync_http import IO_DEADLINE
from ._sync_http import Transport as SyncHTTPTransport

VERSION = "13.5.4"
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


class RetryableBodyLost(ProoflineError):
    """A 429 or 503 lost its body; retry_after keeps the seconds its Retry-After asked for."""

    def __init__(self, retry_after: float | None) -> None:
        super().__init__(
            0, "urn:proofline:sdk:transport-unavailable", "Could not reach the Proofline API."
        )
        self.retry_after = retry_after


def retryable_body_lost(response: httpx2.Response, failure: httpx2.HTTPError) -> Exception:
    # A read that ran out of time stays a timeout; a lost body keeps the Retry-After.
    if isinstance(failure, httpx2.TimeoutException):
        return failure
    return RetryableBodyLost(retry_after(response.headers.get("Retry-After")))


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
    delay = retry_after(value)
    return delay if delay is not None and delay <= 60 else None


def retry_after(value: str | None) -> float | None:
    """The seconds a valid Retry-After asks for, or None. More digits than a float holds are inf."""
    if value is None:
        return None
    value = value.strip()
    if value.isascii() and value.isdigit():
        delay = float(value)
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
    return delay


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
                error = problem(response, self._token, request)
            except httpx2.HTTPError as failure:
                if response.status_code in (429, 503):
                    raise retryable_body_lost(response, failure) from None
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
                error = problem(response, self._token, request)
            except httpx2.HTTPError as failure:
                if response.status_code in (429, 503):
                    raise retryable_body_lost(response, failure) from None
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
