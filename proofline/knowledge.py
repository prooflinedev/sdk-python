"""Published knowledge operations through the scoped MCP server."""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from time import sleep
from typing import Literal, cast
from uuid import UUID

from anyio import sleep as async_sleep

from . import _transport
from ._mcp import AsyncMcpTools, KnowledgeResult, McpTools, _repository
from ._transport import ProoflineError

PlanImplementationStatus = Literal[
    "VALIDATED",
    "VALIDATION_FAILED",
    "REFUSED",
    "FAILED",
    "STOPPED",
    "INCOMPLETE",
    "TIMED_OUT",
]

_PENDING_STATUSES = frozenset(("PENDING", "RUNNING"))
_TERMINAL_FAILURE_STATUSES = frozenset(("VALIDATION_FAILED", "REFUSED", "FAILED", "STOPPED"))


@dataclass(frozen=True)
class LayerValidation:
    step: str = field(repr=False)
    status: str


@dataclass(frozen=True)
class LayerOutcome:
    layer: int | str = field(repr=False)
    status: str
    validations: tuple[LayerValidation, ...] = field(default=(), repr=False)


@dataclass(frozen=True)
class PlanImplementationOutcome:
    status: PlanImplementationStatus
    implementation_id: UUID
    plan_version: int | None = None
    attempt: int | None = None
    recorded_status: str | None = None
    layers: tuple[LayerOutcome, ...] = field(default=(), repr=False)
    result: KnowledgeResult | None = field(default=None, repr=False)
    is_error: bool = False
    error_code: str | None = field(default=None, repr=False)
    reason: str | None = None


def _parse_implementation_id(value: str | UUID) -> UUID:
    if isinstance(value, UUID):
        return value
    if isinstance(value, str) and value == value.strip():
        try:
            return UUID(value)
        except ValueError:
            pass
    raise ValueError("The implementation_id must be a valid UUID.")


def _validate_wait_args(
    timeout: float,
    plan_version: int | None,
    attempt: int | None,
) -> None:
    if (
        isinstance(timeout, bool)
        or not isinstance(timeout, (int, float))
        or not math.isfinite(timeout)
        or timeout < 0
    ):
        raise ValueError(
            "The plan implementation timeout must be a finite nonnegative number of seconds."
        )
    if plan_version is not None and (
        isinstance(plan_version, bool) or not isinstance(plan_version, int) or plan_version < 1
    ):
        raise ValueError("plan_version must be a positive integer.")
    if attempt is not None and (
        isinstance(attempt, bool) or not isinstance(attempt, int) or attempt < 1
    ):
        raise ValueError("attempt must be a positive integer.")


def _invalid_implementation() -> ProoflineError:
    return ProoflineError(
        0,
        "urn:proofline:sdk:invalid-response",
        "The plan implementation has invalid identity or layer metadata.",
    )


def _optional_positive_int(value: object) -> int | None:
    if value is None:
        return None
    if type(value) is not int or value < 1:
        raise _invalid_implementation()
    return value


def _parse_layers(raw_layers: object) -> tuple[LayerOutcome, ...]:
    if not isinstance(raw_layers, list):
        raise _invalid_implementation()
    parsed: list[LayerOutcome] = []
    for item in raw_layers:
        if not isinstance(item, dict):
            raise _invalid_implementation()
        layer_id = item.get("layer")
        if not (type(layer_id) is int or (isinstance(layer_id, str) and bool(layer_id))):
            raise _invalid_implementation()
        layer_status = item.get("status")
        if not isinstance(layer_status, str) or not layer_status:
            raise _invalid_implementation()
        raw_validations = item.get("validations")
        validations: list[LayerValidation] = []
        if raw_validations is not None:
            if not isinstance(raw_validations, list):
                raise _invalid_implementation()
            for entry in raw_validations:
                if not isinstance(entry, dict):
                    raise _invalid_implementation()
                step = entry.get("step")
                step_status = entry.get("status")
                if (
                    not isinstance(step, str)
                    or not step
                    or not isinstance(step_status, str)
                    or not step_status
                ):
                    raise _invalid_implementation()
                validations.append(LayerValidation(step=step, status=step_status))
        parsed.append(
            LayerOutcome(layer=layer_id, status=layer_status, validations=tuple(validations))
        )
    return tuple(parsed)


def _plan_implementation_outcome(
    result: KnowledgeResult | None,
    implementation_id: UUID,
    forced: PlanImplementationStatus | None = None,
    *,
    plan_version: int | None = None,
    attempt: int | None = None,
) -> PlanImplementationOutcome | None:
    if result is None:
        return PlanImplementationOutcome(
            forced or "INCOMPLETE",
            implementation_id,
            reason="No plan implementation result is available.",
        )
    if result.get("isError") is True:
        error_code: str | None = None
        structured = result.get("structuredContent")
        if isinstance(structured, dict):
            err = structured.get("error")
            if isinstance(err, dict) and isinstance(err.get("code"), str) and err["code"]:
                error_code = err["code"]
        return PlanImplementationOutcome(
            status="REFUSED",
            implementation_id=implementation_id,
            result=result,
            is_error=True,
            error_code=error_code,
            reason="The plan implementation read was refused.",
        )
    structured = result.get("structuredContent")
    if (
        not isinstance(structured, dict)
        or structured.get("ok") is not True
        or not isinstance(structured.get("data"), dict)
    ):
        raise _invalid_implementation()
    data = structured["data"]
    raw_id = data.get("id")
    if not isinstance(raw_id, str) or raw_id != raw_id.strip():
        raise _invalid_implementation()
    try:
        recorded_id = UUID(raw_id)
    except ValueError:
        raise _invalid_implementation() from None
    if recorded_id != implementation_id:
        raise _invalid_implementation()
    raw_status = data.get("status")
    if not isinstance(raw_status, str) or not raw_status:
        raise _invalid_implementation()
    recorded_version = _optional_positive_int(data.get("plan_version"))
    recorded_attempt = _optional_positive_int(data.get("attempt"))
    raw_layers = data.get("layers")
    layers_present = "layers" in data and raw_layers is not None
    layers = _parse_layers(raw_layers) if layers_present else ()

    mismatch_reason: str | None = None
    if (
        plan_version is not None
        and recorded_version is not None
        and recorded_version != plan_version
    ):
        mismatch_reason = "The implementation belongs to another plan version."
    elif attempt is not None and recorded_attempt is not None and recorded_attempt != attempt:
        mismatch_reason = "The implementation belongs to another attempt."

    unavailable_reason: str | None = None
    if plan_version is not None and recorded_version is None:
        unavailable_reason = "The implementation names no plan version."
    elif attempt is not None and recorded_attempt is None:
        unavailable_reason = "The implementation names no attempt number."

    reason: str | None = None
    if forced is not None:
        status: PlanImplementationStatus = forced
        reason = mismatch_reason or unavailable_reason
    elif mismatch_reason is not None:
        # Plan version and attempt number are immutable on a recorded attempt.
        status = "INCOMPLETE"
        reason = mismatch_reason
    elif raw_status in _PENDING_STATUSES:
        return None
    elif raw_status in _TERMINAL_FAILURE_STATUSES:
        status = cast(PlanImplementationStatus, raw_status)
        reason = unavailable_reason
    elif raw_status == "VALIDATED":
        if unavailable_reason is not None:
            status = "INCOMPLETE"
            reason = unavailable_reason
        elif not layers_present:
            status = "INCOMPLETE"
            reason = "Implementation layer metadata is unavailable."
        elif not layers or any(layer.status != "VALIDATED" for layer in layers):
            status = "INCOMPLETE"
            reason = "Not every implementation layer is validated."
        else:
            status = "VALIDATED"
    else:
        status = "INCOMPLETE"
        reason = unavailable_reason or "The implementation reported an unrecognized status."

    return PlanImplementationOutcome(
        status=status,
        implementation_id=implementation_id,
        plan_version=recorded_version,
        attempt=recorded_attempt,
        recorded_status=raw_status,
        layers=layers,
        result=result,
        is_error=False,
        error_code=None,
        reason=reason,
    )


class KnowledgeClient(McpTools):
    def list_wiki_pages(
        self, repository: str, *, commit: str | None = None, organization_id: str | None = None
    ) -> KnowledgeResult:
        return self._call(
            "list_wiki_pages", _repository(repository, commit), organization_id=organization_id
        )

    def get_wiki_page(
        self,
        repository: str,
        page_key: str,
        *,
        commit: str | None = None,
        organization_id: str | None = None,
    ) -> KnowledgeResult:
        return self._call(
            "get_wiki_page",
            {**_repository(repository, commit), "page_key": page_key},
            organization_id=organization_id,
        )

    def ask_codebase(
        self,
        repository: str,
        question: str,
        *,
        commit: str | None = None,
        organization_id: str | None = None,
    ) -> KnowledgeResult:
        return self._call(
            "ask_codebase",
            {**_repository(repository, commit), "question": question},
            organization_id=organization_id,
        )

    def get_architecture_document(
        self, environment_id: str, *, organization_id: str | None = None
    ) -> KnowledgeResult:
        return self._call(
            "get_architecture_document",
            {"environment_id": environment_id},
            organization_id=organization_id,
        )

    def get_plan(self, plan_id: str, *, organization_id: str | None = None) -> KnowledgeResult:
        return self._call("get_plan", {"plan_id": plan_id}, organization_id=organization_id)

    def start_plan_implementation(
        self, plan_id: str, *, organization_id: str | None = None
    ) -> KnowledgeResult:
        return self._call(
            "start_plan_implementation", {"plan_id": plan_id}, organization_id=organization_id
        )

    def get_plan_implementation(
        self, implementation_id: str, *, organization_id: str | None = None
    ) -> KnowledgeResult:
        return self._call(
            "get_plan_implementation",
            {"implementation_id": implementation_id},
            organization_id=organization_id,
        )

    def wait_for_plan_implementation(
        self,
        implementation_id: str | UUID,
        *,
        timeout: float = 300,
        plan_version: int | None = None,
        attempt: int | None = None,
        organization_id: str | None = None,
    ) -> PlanImplementationOutcome:
        """Wait for a plan implementation attempt to end or return TIMED_OUT.

        Each poll makes one MCP read without retries. Tool refusals end the wait
        with status="REFUSED" and is_error=True while retaining the raw result.
        plan_version and attempt hold the outcome to the started attempt; a
        mismatch ends the wait on that read and is never VALIDATED.
        """
        parsed_id = _parse_implementation_id(implementation_id)
        _validate_wait_args(timeout, plan_version, attempt)
        last: KnowledgeResult | None = None
        interval = 5.0
        with _transport.review_wait_budget(timeout):
            while timeout == 0 or (_transport.remaining() or 0) > 0:
                try:
                    last = self.get_plan_implementation(
                        str(parsed_id), organization_id=organization_id
                    )
                except ProoflineError as error:
                    if (
                        timeout > 0
                        and error.status == 0
                        and error.type == "urn:proofline:sdk:timeout"
                        and (_transport.remaining() or 0) <= 0
                    ):
                        break
                    raise
                evaluated = _plan_implementation_outcome(
                    last,
                    parsed_id,
                    plan_version=plan_version,
                    attempt=attempt,
                )
                if evaluated is not None:
                    return evaluated
                budget = _transport.remaining()
                if timeout == 0 or not budget:
                    break
                sleep(min(interval, budget))
                interval = min(60.0, interval * 2)
            timed_out = _plan_implementation_outcome(
                last,
                parsed_id,
                "TIMED_OUT",
                plan_version=plan_version,
                attempt=attempt,
            )
            return timed_out or PlanImplementationOutcome(
                "TIMED_OUT",
                parsed_id,
                reason="No plan implementation result is available.",
            )


class AsyncKnowledgeClient(AsyncMcpTools):
    async def list_wiki_pages(
        self, repository: str, *, commit: str | None = None, organization_id: str | None = None
    ) -> KnowledgeResult:
        return await self._call(
            "list_wiki_pages", _repository(repository, commit), organization_id=organization_id
        )

    async def get_wiki_page(
        self,
        repository: str,
        page_key: str,
        *,
        commit: str | None = None,
        organization_id: str | None = None,
    ) -> KnowledgeResult:
        return await self._call(
            "get_wiki_page",
            {**_repository(repository, commit), "page_key": page_key},
            organization_id=organization_id,
        )

    async def ask_codebase(
        self,
        repository: str,
        question: str,
        *,
        commit: str | None = None,
        organization_id: str | None = None,
    ) -> KnowledgeResult:
        return await self._call(
            "ask_codebase",
            {**_repository(repository, commit), "question": question},
            organization_id=organization_id,
        )

    async def get_architecture_document(
        self, environment_id: str, *, organization_id: str | None = None
    ) -> KnowledgeResult:
        return await self._call(
            "get_architecture_document",
            {"environment_id": environment_id},
            organization_id=organization_id,
        )

    async def get_plan(
        self, plan_id: str, *, organization_id: str | None = None
    ) -> KnowledgeResult:
        return await self._call("get_plan", {"plan_id": plan_id}, organization_id=organization_id)

    async def start_plan_implementation(
        self, plan_id: str, *, organization_id: str | None = None
    ) -> KnowledgeResult:
        return await self._call(
            "start_plan_implementation", {"plan_id": plan_id}, organization_id=organization_id
        )

    async def get_plan_implementation(
        self, implementation_id: str, *, organization_id: str | None = None
    ) -> KnowledgeResult:
        return await self._call(
            "get_plan_implementation",
            {"implementation_id": implementation_id},
            organization_id=organization_id,
        )

    async def wait_for_plan_implementation(
        self,
        implementation_id: str | UUID,
        *,
        timeout: float = 300,
        plan_version: int | None = None,
        attempt: int | None = None,
        organization_id: str | None = None,
    ) -> PlanImplementationOutcome:
        """Wait for a plan implementation attempt to end or return TIMED_OUT.

        Each poll makes one MCP read without retries. Tool refusals end the wait
        with status="REFUSED" and is_error=True while retaining the raw result.
        plan_version and attempt hold the outcome to the started attempt; a
        mismatch ends the wait on that read and is never VALIDATED.
        """
        parsed_id = _parse_implementation_id(implementation_id)
        _validate_wait_args(timeout, plan_version, attempt)
        last: KnowledgeResult | None = None
        interval = 5.0
        with _transport.review_wait_budget(timeout):
            while timeout == 0 or (_transport.remaining() or 0) > 0:
                try:
                    last = await self.get_plan_implementation(
                        str(parsed_id), organization_id=organization_id
                    )
                except ProoflineError as error:
                    if (
                        timeout > 0
                        and error.status == 0
                        and error.type == "urn:proofline:sdk:timeout"
                        and (_transport.remaining() or 0) <= 0
                    ):
                        break
                    raise
                evaluated = _plan_implementation_outcome(
                    last,
                    parsed_id,
                    plan_version=plan_version,
                    attempt=attempt,
                )
                if evaluated is not None:
                    return evaluated
                budget = _transport.remaining()
                if timeout == 0 or not budget:
                    break
                await async_sleep(min(interval, budget))
                interval = min(60.0, interval * 2)
            timed_out = _plan_implementation_outcome(
                last,
                parsed_id,
                "TIMED_OUT",
                plan_version=plan_version,
                attempt=attempt,
            )
            return timed_out or PlanImplementationOutcome(
                "TIMED_OUT",
                parsed_id,
                reason="No plan implementation result is available.",
            )
