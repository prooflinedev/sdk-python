"""Small sync and async facades over the generated review operations."""

from __future__ import annotations

import asyncio
import dis
import math
import threading
from asyncio import FIRST_COMPLETED
from asyncio import Event as AsyncEvent
from asyncio import Future as AsyncFuture
from asyncio import get_running_loop as async_get_running_loop
from asyncio import sleep as async_sleep
from asyncio import wait as async_wait
from collections import deque
from collections.abc import AsyncIterator, Awaitable, Callable, Iterator
from string import hexdigits
from time import monotonic, sleep
from types import TracebackType
from typing import Any, Self, TypedDict, TypeVar, Unpack, cast
from urllib.parse import quote
from uuid import UUID
from weakref import ref as weak_ref

import httpx2
from pydantic import SecretStr

from . import _transport
from ._generated.api.default import (
    get_agent_session,
    get_agent_session_prompt,
    get_assessment,
    get_deployment_review,
    get_finding,
    get_finding_fix_prompt,
    get_pull_request_review,
    get_review,
    get_review_guidance,
    get_review_routing,
    list_pull_request_reviews,
    list_repositories,
    list_reviews,
    request_commit_review,
    request_file_review,
    request_patch_review,
    request_review,
    rerun_review,
    start_agent_session,
    stop_review,
    upload_coverage_reports,
)
from ._generated.api.operations import AsyncOperations, Operations
from ._generated.client import AuthenticatedClient
from ._generated.models.agent_session import AgentSession
from ._generated.models.agent_session_prompt_type_0 import AgentSessionPromptType0
from ._generated.models.agent_session_prompt_type_1 import AgentSessionPromptType1
from ._generated.models.commit_review_request import CommitReviewRequest
from ._generated.models.commit_review_response import CommitReviewResponse
from ._generated.models.coverage_upload_request import CoverageUploadRequest
from ._generated.models.coverage_upload_response import CoverageUploadResponse
from ._generated.models.customer_assessment_detail import CustomerAssessmentDetail
from ._generated.models.customer_finding import CustomerFinding
from ._generated.models.customer_review_detail import CustomerReviewDetail
from ._generated.models.file_review_request import FileReviewRequest
from ._generated.models.file_review_response import FileReviewResponse
from ._generated.models.finding_fix_prompt_type_0 import FindingFixPromptType0
from ._generated.models.finding_fix_prompt_type_1 import FindingFixPromptType1
from ._generated.models.patch_review_request import PatchReviewRequest
from ._generated.models.patch_review_response import PatchReviewResponse
from ._generated.models.repository_guidance import RepositoryGuidance
from ._generated.models.repository_names import RepositoryNames
from ._generated.models.rerun_response import RerunResponse
from ._generated.models.review_page import ReviewPage
from ._generated.models.review_routing_view_type_0 import ReviewRoutingViewType0
from ._generated.models.review_routing_view_type_1 import ReviewRoutingViewType1
from ._generated.models.review_routing_view_type_2 import ReviewRoutingViewType2
from ._generated.models.review_summary import ReviewSummary
from ._generated.models.run_now_request import RunNowRequest
from ._generated.models.run_now_response import RunNowResponse
from ._generated.models.start_session import StartSession
from ._generated.models.stop_response import StopResponse
from ._generated.types import UNSET, Response, Unset
from ._mcp import AsyncMcpClient, McpClient
from ._transport import ProoflineError
from .exports import ExportDataset, ExportFormat, ExportPage, decode_export
from .fixes import AsyncFixesClient, FixesClient
from .knowledge import AsyncKnowledgeClient, KnowledgeClient
from .outcomes import ReviewOutcome, outcome

T = TypeVar("T")
AgentSessionPrompt = AgentSessionPromptType0 | AgentSessionPromptType1
_AgentSessionPromptModels = tuple[type[AgentSessionPromptType0], type[AgentSessionPromptType1]]
_AGENT_SESSION_PROMPT_MODELS: _AgentSessionPromptModels = (
    AgentSessionPromptType0,
    AgentSessionPromptType1,
)
FindingFixPrompt = FindingFixPromptType0 | FindingFixPromptType1
_FindingFixPromptModels = tuple[type[FindingFixPromptType0], type[FindingFixPromptType1]]
_FINDING_FIX_PROMPT_MODELS: _FindingFixPromptModels = (
    FindingFixPromptType0,
    FindingFixPromptType1,
)
ReviewRoutingView = ReviewRoutingViewType0 | ReviewRoutingViewType1 | ReviewRoutingViewType2
_ReviewRoutingModels = tuple[
    type[ReviewRoutingViewType0],
    type[ReviewRoutingViewType1],
    type[ReviewRoutingViewType2],
]
_REVIEW_ROUTING_MODELS: _ReviewRoutingModels = (
    ReviewRoutingViewType0,
    ReviewRoutingViewType1,
    ReviewRoutingViewType2,
)


class ReviewFilters(TypedDict, total=False):
    attention: str | None
    audits: str | None
    author: str | None
    cursor: str | None
    environment: UUID | None
    findings: str | None
    kind: str | None
    limit: int | None
    query: str | None
    repository: UUID | None
    search: str | None
    status: str | None


def _decoded(
    response: Response[Any],
    expected: type[T] | _ReviewRoutingModels | _FindingFixPromptModels | _AgentSessionPromptModels,
) -> T:
    if not isinstance(response.parsed, expected):
        raise _transport.invalid_response()
    return cast(T, response.parsed)


def _configuration(
    token: str | SecretStr | None, base_url: str, timeout: float
) -> AuthenticatedClient:
    if not math.isfinite(timeout) or timeout <= 0:
        raise ValueError("The HTTP timeout must be a finite positive number of seconds.")
    return AuthenticatedClient(
        base_url=_transport.base_url(base_url),
        token=_transport.token_value(token),
        timeout=httpx2.Timeout(timeout),
    )


def _review_url(base_url: str, organization_id: UUID, review_id: UUID) -> str:
    return (
        f"{base_url}/orgs/by-id/{quote(str(organization_id), safe='')}"
        f"/reviews/{quote(str(review_id), safe='')}"
    )


def _page_limits(page_size: int, max_pages: int, max_items: int) -> None:
    if not 1 <= page_size <= 100 or not 1 <= max_pages <= 1_000 or not 1 <= max_items <= 100_000:
        raise ValueError(
            "Pagination requires page_size 1..100, max_pages 1..1000, max_items 1..100000."
        )


def _head_commit(value: str | None) -> None:
    # Only a full SHA names one exact commit; a branch or an abbreviation does not.
    if value is not None and (
        not isinstance(value, str)
        or len(value) not in (40, 64)
        or any(character not in hexdigits for character in value)
    ):
        raise ValueError("The head commit must be a full 40 or 64 character hexadecimal SHA.")


def _next_cursor(page: ReviewPage, seen: set[str]) -> str | None:
    if not isinstance(page.truncated, bool):
        raise _transport.invalid_response()
    if not page.truncated:
        if isinstance(page.next_cursor, str) and page.next_cursor:
            raise _transport.invalid_response()
        return None
    cursor = page.next_cursor
    if not isinstance(cursor, str) or not cursor or cursor in seen:
        raise ProoflineError(
            0,
            "urn:proofline:sdk:invalid-pagination",
            "The review page has no new continuation cursor.",
        )
    seen.add(cursor)
    return cursor


def _pagination_limit(resource: str = "Review") -> ProoflineError:
    return ProoflineError(
        0,
        "urn:proofline:sdk:pagination-limit",
        f"{resource} pagination reached the configured bound.",
    )


_CANCEL_REASON = "The wait was cancelled by the caller."


def _instance_attributes(value: Any) -> dict[str, Any]:
    return getattr(value, "__dict__", {})


def _thread_event_is_set(event: threading.Event | AsyncEvent) -> bool:
    try:
        return bool(event.is_set())
    except Exception:
        return bool(getattr(event, "_flag", False))


_notify_lock = threading.RLock()
_publication_lock = threading.Lock()
# (deadline, sampled time, verification: True, False, or a deferred predicate)
_Verification = bool | Callable[[], bool] | None
_pending_notifications: list[tuple[_SignalDeadline, float, _Verification]] = []
# Synchronizes snapshots of an event's attributes with condition-hook installation.
_sync_set_lock = threading.Lock()


def _stage_signals(items: tuple[tuple[_SignalDeadline, float, _Verification], ...]) -> None:
    """Make sampled notifications visible before contending for the deadline lock."""
    with _publication_lock:
        _pending_notifications.extend(items)


def _drain_signals() -> None:
    """Publish staged notifications under one continuous deadline-lock section."""
    with _notify_lock:
        with _publication_lock:
            items = tuple(_pending_notifications)
            _pending_notifications.clear()
        for deadline, now, verification in items:
            if verification is True:
                deadline.record(now)
            elif verification is False or verification is None:
                deadline.defer(now)
            else:
                deadline.defer_verified(now, verification)


def _verify_deferred_signals(deadline: _SignalDeadline, end: float) -> None:
    """Resolve deferred predicates only after the condition lock has been released."""
    with _notify_lock:
        pending = tuple(deadline.pending)
        deadline.pending.clear()
    for _sampled, predicate in pending:
        # An unverified backing wake is only a hint. Timestamp the check after
        # the predicate returns, so a predicate that blocks across the deadline
        # cannot make a late cancellation look early.
        try:
            verified = bool(predicate())
        except Exception:
            verified = False
        checked = monotonic()
        with _notify_lock:
            if verified and checked < end:
                deadline.record(checked)
            elif deadline.signalled_at is None and checked < end:
                deadline.signal_event.set()


def _publish_signals(items: tuple[tuple[_SignalDeadline, float], ...]) -> None:
    """Stage and publish already-verified timestamps for the supplied deadlines."""
    _stage_signals(tuple((deadline, now, True) for deadline, now in items))
    _drain_signals()


class _SignalDeadline:
    """One cancellation latch, bounded by that wait's own deadline."""

    def __init__(self, end: float) -> None:
        self.end = end
        self.signalled_at: float | None = None
        self.entry = False
        self.conditions: tuple[threading.Condition, ...] = ()
        self.signal_event = threading.Event()
        self.pending: list[tuple[float, Callable[[], bool]]] = []

    def record(self, now: float) -> bool:
        if self.signalled_at is None and now < self.end:
            self.signalled_at = now
            self.signal_event.set()
            return True
        return False

    def record_entry(self, now: float) -> None:
        """Latch a signal sampled before the deadline was established."""
        if self.signalled_at is None:
            self.signalled_at = now
            self.entry = True
            self.signal_event.set()

    def cap(self, end: float) -> None:
        """Apply the wait deadline to notifications observed during setup."""
        self.end = end
        if not self.entry and self.signalled_at is not None and self.signalled_at >= end:
            self.signalled_at = None

    def defer(self, now: float) -> None:
        """Wake the waiter without treating an unverified notification as evidence."""
        if self.signalled_at is None and now < self.end:
            self.signal_event.set()

    def defer_verified(self, now: float, predicate: Callable[[], bool]) -> None:
        """Wake now, with an out-of-lock predicate check deferred to a checkpoint."""
        if self.signalled_at is None and now < self.end:
            self.pending.append((now, predicate))
            self.signal_event.set()


def _event_attributes_snapshot(value: Any) -> tuple[Any, ...]:
    """Read an event's instance attributes without racing hook installation."""
    with _sync_set_lock:
        return tuple(_instance_attributes(value).values())


def _forwards_is_set(method: Any) -> bool:
    """Whether a method directly returns the inherited standard predicate."""
    function = getattr(method, "__func__", method)
    code = getattr(function, "__code__", None)
    if code is None or code.co_names != ("super", "is_set") or code.co_consts != (None,):
        return False
    operations = [
        instruction.opname
        for instruction in dis.get_instructions(code)
        if instruction.opname not in {"COPY_FREE_VARS", "RESUME", "PRECALL", "CACHE", "NOP"}
    ]
    return operations == [
        "LOAD_GLOBAL",
        "LOAD_DEREF",
        "LOAD_FAST",
        "LOAD_SUPER_ATTR",
        "CALL",
        "RETURN_VALUE",
    ]


def _event_has_standard_predicate(value: Any) -> bool:
    """Whether the resolved predicate is safe to read from the raw flag."""
    attributes = _instance_attributes(value)
    if "is_set" in attributes:
        candidate = attributes["is_set"]
        if getattr(candidate, "__func__", None) is threading.Event.is_set and (
            getattr(candidate, "__self__", None) is value
        ):
            return True
        return _forwards_is_set(candidate) and getattr(candidate, "__self__", None) is value
    for cls in type(value).__mro__:
        if "is_set" in cls.__dict__:
            raw = cls.__dict__["is_set"]
            return raw is threading.Event.is_set or _forwards_is_set(raw)
    return False


def _thread_predicate_for_notification(value: Any) -> Callable[[], bool] | None:
    """Resolve a callable predicate without invoking a property descriptor."""
    attributes = _instance_attributes(value)
    if "is_set" in attributes:
        candidate = attributes["is_set"]
        if callable(candidate) and not isinstance(candidate, property):
            return lambda: bool(candidate())
        return None
    for cls in type(value).__mro__:
        if "is_set" in cls.__dict__:
            raw = cls.__dict__["is_set"]
            if isinstance(raw, property) or not callable(raw):
                return None
            return lambda: bool(raw(value))
    return None


def _restore_method(target: Any, name: str, had_instance: bool, saved: Any, installed: Any) -> None:
    """Restore one hooked attribute only while it still holds our wrapper."""
    if getattr(target, name, None) is not installed:
        return
    if had_instance:
        setattr(target, name, saved)
    else:
        delattr(target, name)


def _rollback_condition_hook(
    condition: threading.Condition, name: str, had_instance: bool, saved: Any, installed: Any
) -> None:
    """Attempt one rollback without hiding the setup failure."""
    try:
        _restore_method(condition, name, had_instance, saved, installed)
    except Exception:
        pass


class _WeakBoundMethod:
    """A callable bound method that does not keep its owner alive."""

    def __init__(self, owner_ref: Any, func: Any) -> None:
        self._owner_ref = owner_ref
        self.__func__ = func

    def __call__(self, *args: Any, **kwargs: Any) -> Any:
        owner = self._owner_ref()
        if owner is None:
            raise ReferenceError("the condition owned by this hook was collected")
        return self.__func__(owner, *args, **kwargs)

    def __eq__(self, other: Any) -> bool:
        owner = self._owner_ref()
        return (
            owner is not None
            and getattr(other, "__self__", None) is owner
            and getattr(other, "__func__", None) is self.__func__
        )

    def __hash__(self) -> int:
        return hash((id(self._owner_ref()), self.__func__))


def _weak_bound_method(value: Any) -> Any:
    """Use a weak owner for bound methods, leaving other callables unchanged."""
    owner = getattr(value, "__self__", None)
    func = getattr(value, "__func__", None)
    if owner is None or func is None:
        return value
    try:
        owner_ref = weak_ref(owner)
    except TypeError:
        return value
    return _WeakBoundMethod(owner_ref, func)


def _restore_bound_method(value: Any) -> Any:
    """Rebuild a bound method stored through a weak owner."""
    if not isinstance(value, _WeakBoundMethod):
        return value
    owner = value._owner_ref()
    if owner is None:
        return value.__func__
    return value.__func__.__get__(owner, type(owner))


class _WeakTrackerRegistry:
    """Map conditions to trackers without keeping either side alive."""

    def __init__(self) -> None:
        self._conditions: dict[int, Any] = {}
        self._trackers: dict[int, Any] = {}

    def _discard(self, key: int, tracker_ref: Any = None) -> None:
        if tracker_ref is None or self._trackers.get(key) is tracker_ref:
            self._trackers.pop(key, None)
            self._conditions.pop(key, None)

    def __setitem__(self, condition: threading.Condition, tracker: Any) -> None:
        key = id(condition)
        self._discard(key)

        def tracker_gone(tracker_ref: Any) -> None:
            self._discard(key, tracker_ref)

        def condition_gone(_: Any) -> None:
            self._discard(key)

        self._conditions[key] = weak_ref(condition, condition_gone)
        self._trackers[key] = weak_ref(tracker, tracker_gone)

    def get(self, condition: threading.Condition) -> Any | None:
        key = id(condition)
        condition_ref = self._conditions.get(key)
        tracker_ref = self._trackers.get(key)
        if condition_ref is None or tracker_ref is None:
            return None
        tracker = tracker_ref()
        if tracker is None or condition_ref() is not condition:
            self._discard(key)
            return None
        return tracker

    def __getitem__(self, condition: threading.Condition) -> Any:
        tracker = self.get(condition)
        if tracker is None:
            raise KeyError(condition)
        return tracker

    def __contains__(self, condition: object) -> bool:
        return isinstance(condition, threading.Condition) and self.get(condition) is not None

    def __delitem__(self, condition: threading.Condition) -> None:
        self._discard(id(condition))

    def values(self) -> tuple[Any, ...]:
        live: list[Any] = []
        for key, tracker_ref in tuple(self._trackers.items()):
            condition_ref = self._conditions.get(key)
            tracker = tracker_ref()
            if tracker is None or condition_ref is None or condition_ref() is None:
                self._discard(key)
                continue
            live.append(tracker)
        return tuple(live)


class _ConditionSignalTracker:
    """Watch one condition, preserving whether overrides were instance attributes."""

    def __init__(self, condition: threading.Condition) -> None:
        self.condition_ref = weak_ref(condition)
        attributes = vars(condition)
        self.had_notify_all = "notify_all" in attributes
        self.saved_notify_all: Any = attributes.get("notify_all")
        self.had_notify = "notify" in attributes
        self.saved_notify: Any = attributes.get("notify")
        self.original_notify_all = _weak_bound_method(condition.notify_all)
        self.original_notify = _weak_bound_method(condition.notify)
        # deadline -> entries of (event whose raw flag proves the signal, whether
        # it is a backing event, the event supplied by the caller). One deadline
        # can watch several backing events that share the same condition.
        self.subscribers: dict[_SignalDeadline, list[tuple[Any, bool, Any]]] = {}
        self._subscription_lock = threading.Lock()
        # Condition.notify_all() delegates to notify(); publish only once for
        # the outer dispatch so a subscriber added while an override delegates
        # cannot consume a notification that began before it subscribed.
        self._dispatching = False
        self.installed_notify_all: Any = None
        self.installed_notify: Any = None
        try:
            self._install_initial_hooks(condition)
        except BaseException:
            _rollback_condition_hook(
                condition,
                "notify_all",
                self.had_notify_all,
                self.saved_notify_all,
                self.installed_notify_all,
            )
            _rollback_condition_hook(
                condition,
                "notify",
                self.had_notify,
                self.saved_notify,
                self.installed_notify,
            )
            raise

    def _new_hook(self, delegate: Any) -> Callable[..., Any]:
        """Create a wrapper whose delegate is fixed at installation time."""

        def installed(*args: Any, **kwargs: Any) -> Any:
            return self._dispatch(delegate, *args, **kwargs)

        return installed

    def _install_initial_hooks(self, condition: threading.Condition) -> None:
        installed_all = self._new_hook(self.original_notify_all)
        installed_notify = self._new_hook(self.original_notify)
        changed: list[tuple[str, bool, Any, Any]] = []
        try:
            for name, had_name, saved_name, installed_name, installed in (
                (
                    "notify_all",
                    "had_notify_all",
                    "saved_notify_all",
                    "installed_notify_all",
                    installed_all,
                ),
                (
                    "notify",
                    "had_notify",
                    "saved_notify",
                    "installed_notify",
                    installed_notify,
                ),
            ):
                changed.append(
                    (name, getattr(self, had_name), getattr(self, saved_name), installed)
                )
                setattr(self, installed_name, installed)
                setattr(condition, name, installed)
        except BaseException:
            for name, had_instance, saved, installed in changed:
                _rollback_condition_hook(condition, name, had_instance, saved, installed)
            raise

    def _hooks_installed(self) -> bool:
        condition = self.condition_ref()
        return condition is not None and (
            getattr(condition, "notify_all", None) is self.installed_notify_all
            and getattr(condition, "notify", None) is self.installed_notify
        )

    def _rehook(self) -> None:
        """Wrap current methods with fresh wrappers after a caller replaces hooks."""
        condition = self.condition_ref()
        if condition is None:
            return
        attributes = _instance_attributes(condition)
        changed: list[tuple[str, bool, Any, Any]] = []
        try:
            for name, original_name, had_name, saved_name, installed_name in (
                (
                    "notify_all",
                    "original_notify_all",
                    "had_notify_all",
                    "saved_notify_all",
                    "installed_notify_all",
                ),
                (
                    "notify",
                    "original_notify",
                    "had_notify",
                    "saved_notify",
                    "installed_notify",
                ),
            ):
                installed = getattr(self, installed_name)
                if getattr(condition, name, None) is installed:
                    continue
                had_instance = name in attributes
                saved = attributes.get(name)
                method = getattr(condition, name)
                fresh = self._new_hook(method)
                # Journal the attempted assignment before invoking a setter that
                # may store the wrapper and then raise.
                changed.append((name, had_instance, saved, fresh))
                setattr(self, had_name, had_instance)
                setattr(self, saved_name, saved)
                setattr(self, original_name, _weak_bound_method(method))
                setattr(self, installed_name, fresh)
                setattr(condition, name, fresh)
        except BaseException:
            for name, had_instance, saved, installed in changed:
                _rollback_condition_hook(condition, name, had_instance, saved, installed)
            raise

    def record(self) -> None:
        # Sample the clock and snapshot subscribers in one critical section, so
        # a subscriber registered during this dispatch cannot receive its time.
        with self._subscription_lock:
            now = monotonic()
            subscribers = tuple(
                (deadline, entry)
                for deadline, entries in self.subscribers.items()
                for entry in entries
            )
        staged: list[tuple[_SignalDeadline, float, _Verification]] = []
        for deadline, (watched, backing, caller) in subscribers:
            if not bool(getattr(watched, "_flag", False)):
                continue
            if _event_has_standard_predicate(caller):
                # The raw flag is the standard predicate; it is safe to verify
                # here even while the condition lock is held.
                staged.append((deadline, now, bool(getattr(caller, "_flag", False))))
                continue
            predicate = _thread_predicate_for_notification(caller)
            if predicate is None:
                staged.append((deadline, now, False))
            else:
                # An override may re-enter the condition lock, so defer its
                # predicate to a checkpoint outside notification.
                staged.append((deadline, now, predicate))
        _stage_signals(tuple(staged))
        _drain_signals()

    def _dispatch(self, original: Callable[..., Any], *args: Any, **kwargs: Any) -> Any:
        if self._dispatching:
            return original(*args, **kwargs)
        self._dispatching = True
        try:
            self.record()
            return original(*args, **kwargs)
        finally:
            self._dispatching = False

    def notify_all(self) -> None:
        self._dispatch(self.original_notify_all)

    def notify(self, *args: Any, **kwargs: Any) -> None:
        self._dispatch(self.original_notify, *args, **kwargs)

    def restore(self) -> None:
        # Retained for explicit cleanup; teardown never unwraps caller hooks.
        condition = self.condition_ref()
        if condition is None:
            return
        # One failing restoration must not hide the other one.
        error: Exception | None = None
        for name, had_instance, saved, installed in (
            ("notify_all", self.had_notify_all, self.saved_notify_all, self.installed_notify_all),
            ("notify", self.had_notify, self.saved_notify, self.installed_notify),
        ):
            try:
                _restore_method(
                    condition, name, had_instance, _restore_bound_method(saved), installed
                )
            except Exception as exc:
                if error is None:
                    error = exc
        if error is not None:
            raise error


_notify_trackers = _WeakTrackerRegistry()


def _discover_thread_conditions(
    event: threading.Event,
) -> tuple[tuple[threading.Condition, Any, bool], ...]:
    """Snapshot the conditions reachable from an event's own attributes.

    Backing events are retained even when they share the supplied event's
    condition: the condition only needs one hook, but each exposed event's raw
    flag can independently prove a notification.
    """
    with _sync_set_lock:
        attributes = tuple(_instance_attributes(event).values())
        own_condition = getattr(event, "_cond", None)
    watched: list[tuple[threading.Condition, Any, bool]] = []
    seen_events: set[int] = {id(event)}
    if isinstance(own_condition, threading.Condition):
        watched.append((own_condition, event, False))
    for value in attributes:
        if not isinstance(value, threading.Event) or id(value) in seen_events:
            continue
        backing_condition = getattr(value, "_cond", None)
        if not isinstance(backing_condition, threading.Condition):
            continue
        seen_events.add(id(value))
        watched.append((backing_condition, value, True))
    return tuple(watched)


def _track_thread_signal(event: threading.Event, deadline: _SignalDeadline) -> _SignalDeadline:
    """Watch the event's condition and any backing event conditions it exposes."""
    watched = _discover_thread_conditions(event)
    conditions: dict[int, threading.Condition] = {}
    for tracked, _watched_event, _backing in watched:
        conditions.setdefault(id(tracked), tracked)
    deadline.conditions = tuple(conditions.values())
    added: list[tuple[_ConditionSignalTracker, tuple[Any, bool, Any]]] = []
    with _notify_lock:
        try:
            for tracked, watched_event, backing in watched:
                tracker = _notify_trackers.get(tracked)
                if tracker is None:
                    tracker = _ConditionSignalTracker(tracked)
                    _notify_trackers[tracked] = tracker
                elif not tracker._hooks_installed():
                    tracker._rehook()
                entry = (watched_event, backing, event)
                with tracker._subscription_lock:
                    tracker.subscribers.setdefault(deadline, []).append(entry)
                added.append((tracker, entry))
        except BaseException:
            for tracker, entry in added:
                with tracker._subscription_lock:
                    entries = tracker.subscribers.get(deadline)
                    if entries is not None:
                        entries[:] = [item for item in entries if item is not entry]
                        if not entries:
                            tracker.subscribers.pop(deadline, None)
            raise
    return deadline


def _untrack_thread_signal(event: threading.Event, deadline: _SignalDeadline) -> None:
    """Detach one deadline and restore SDK hooks when the last observer leaves."""
    with _notify_lock:
        for condition in deadline.conditions:
            tracker = _notify_trackers.get(condition)
            if tracker is None:
                continue
            with tracker._subscription_lock:
                tracker.subscribers.pop(deadline, None)
                empty = not tracker.subscribers
            if empty:
                # The tracker stays registered for reuse, but an idle wrapper
                # must not keep acquiring SDK locks on later caller `set()`s.
                # `_restore_method` restores each still-owned hook independently
                # and leaves caller replacements untouched.
                try:
                    tracker.restore()
                except Exception:
                    pass
    deadline.conditions = ()


def _track_sync_cancel(event: threading.Event, deadline: _SignalDeadline) -> None:
    # Observation uses only the event's condition(s), never the caller's set().
    _track_thread_signal(event, deadline)


def _initial_sync_signal(
    event: threading.Event, deadline: _SignalDeadline, entry_flag: bool, entry_time: float
) -> bool:
    """Install observers and verify a flag first seen during setup.

    The caller samples the entry flag before validation; this helper only
    records signals first observed after observer setup, and bounds them by the
    deadline derived from that original sample. Observers are registered without
    holding any caller-owned condition lock, so a setter that holds its own lock
    while forwarding to a backing event cannot deadlock setup.
    """
    standard_predicate = _event_has_standard_predicate(event)
    _track_sync_cancel(event, deadline)
    sampled = monotonic()
    flagged = bool(getattr(event, "_flag", False))
    if entry_flag:
        with _notify_lock:
            deadline.record_entry(entry_time)
    elif flagged and sampled < deadline.end:
        if standard_predicate or _thread_event_is_set(event):
            _publish_signals(((deadline, sampled),))
    _drain_signals()
    return entry_flag


def _untrack_sync_cancel(event: threading.Event, deadline: _SignalDeadline) -> None:
    _untrack_thread_signal(event, deadline)


def _cancelled(event: threading.Event | AsyncEvent | None) -> bool:
    return event is not None and event.is_set()


def _record_signal_before(
    event: threading.Event | AsyncEvent | None, deadline: _SignalDeadline, end: float
) -> bool:
    """Latch a verified signal only after reading the flag, under the lock."""
    if event is None:
        return False
    _drain_signals()
    _verify_deferred_signals(deadline, end)
    if deadline.signalled_at is not None:
        return True
    if not _thread_event_is_set(event):
        return False
    with _notify_lock:
        if deadline.signalled_at is not None:
            return True
        # An earlier unverified backing wake is only a hint; it cannot backdate
        # a flag that first became set after this point.
        now = monotonic()
        if now < end:
            deadline.record(now)
            return True
        return False


def _cancellation_signal(
    event: threading.Event | AsyncEvent | None, deadline: _SignalDeadline
) -> bool:
    """Honor a cancellation only when it was observed before the deadline."""
    return _record_signal_before(event, deadline, deadline.end)


def _invalid_response(error: ProoflineError) -> bool:
    return error.type == "urn:proofline:sdk:invalid-response"


def _stopped(
    url: str,
    last: CustomerReviewDetail | None,
    review_id: UUID,
    head_commit_sha: str | None = None,
) -> ReviewOutcome:
    """Build a STOPPED outcome, validating any review and keeping its gaps."""
    if last is None:
        return ReviewOutcome("STOPPED", url, reason=_CANCEL_REASON)
    result = outcome(
        last,
        url,
        "STOPPED",
        review_id=review_id,
        head_commit_sha=head_commit_sha,
    )
    assert result is not None
    return ReviewOutcome("STOPPED", url, last, result.gaps, _CANCEL_REASON)


def _sync_deadline_state(deadline: _SignalDeadline) -> tuple[float | None, float]:
    """Resolve deferred predicates, drain publications, then read the latch."""
    _drain_signals()
    _verify_deferred_signals(deadline, deadline.end)
    with _notify_lock:
        return deadline.signalled_at, monotonic()


def _wait_for_event(
    event: threading.Event, timeout: float, deadline: _SignalDeadline | None = None
) -> bool:
    """Return True when the event woke the wait, False when it timed out."""
    if deadline is None:
        return event.wait(timeout)
    # The deadline's own signal is set by observers installed on the event's
    # condition. Waiting on it never calls an overridable wait() and never polls
    # in short slices; a set/clear is latched by the notification timestamp.
    end = min(monotonic() + timeout, deadline.end)
    while True:
        if _record_signal_before(event, deadline, deadline.end):
            return True
        signalled_at, now = _sync_deadline_state(deadline)
        if signalled_at is not None:
            return True
        if now >= end:
            return False
        deadline.signal_event.wait(end - now)
        deadline.signal_event.clear()


_async_future_lock = threading.RLock()
_async_future_watches: dict[int, _AsyncFutureWatch] = {}
_async_signal_watches: dict[int, _AsyncSignalWatch] = {}


def _event_is_set(event: AsyncEvent) -> bool:
    try:
        return event.is_set()
    except Exception:
        return False


def _async_flag_is_set(event: AsyncEvent) -> bool:
    """Read asyncio's raw flag without calling an overridable predicate."""
    return bool(getattr(event, "_value", getattr(event, "_flag", False)))


def _initial_async_signal(
    event: AsyncEvent, deadline: _SignalDeadline, entry_flag: bool, entry_time: float
) -> bool:
    """Record a flag first observed after validation against the entry deadline."""
    now = monotonic()
    if entry_flag:
        with _notify_lock:
            deadline.record_entry(entry_time)
    elif _async_flag_is_set(event) and now < deadline.end and _event_is_set(event):
        _publish_signals(((deadline, now),))
    _drain_signals()
    return entry_flag


def _check_async_event_loop(event: asyncio.Event) -> None:
    """Reject foreign waiters before native registration can bind the event.

    The caller holds ``_async_future_lock``, so a competing native ``wait()``
    cannot register a waiter between the scan and the SDK attaching its own.
    """
    loop = async_get_running_loop()
    for pending in getattr(event, "_waiters", ()) or ():
        pending_loop = getattr(pending, "_loop", None)
        if pending_loop is not None and pending_loop is not loop:
            raise RuntimeError("cancel_event has waiters on a different event loop.")
    event_loop = getattr(event, "_loop", None)
    if event_loop is not None and event_loop is not loop:
        raise RuntimeError("cancel_event is already bound to a different event loop.")
    binder = getattr(event, "_get_loop", None)
    if binder is not None:
        try:
            binder()
        except BaseException as error:
            # A failing override may have bound the event before raising. Roll
            # back only a binding it created here, never a preexisting one, and
            # preserve the original exception for non-loop failures.
            if event_loop is None and getattr(event, "_loop", None) is loop:
                event._loop = None  # type: ignore[attr-defined]
            if isinstance(error, RuntimeError):
                raise RuntimeError(
                    "cancel_event is already bound to a different event loop."
                ) from None
            raise


class _AsyncSignalWatch:
    """One notification timestamp per event, shared by every waiting deadline."""

    def __init__(self, event: AsyncEvent) -> None:
        self.event = event
        self.deadlines: set[_SignalDeadline] = set()
        self.counts: dict[_SignalDeadline, int] = {}
        # One predicate verification per set() dispatch. The first future a
        # dispatch visits starts the generation; seeing a future again means a
        # back-to-back pulse began, so the predicate must be re-evaluated.
        self.verification: bool | None = None
        self.dispatch_seen: set[int] = set()

    def begin_dispatch(self, future: AsyncFuture[Any]) -> None:
        key = id(future)
        if key in self.dispatch_seen:
            self.dispatch_seen.clear()
            self.verification = None
        self.dispatch_seen.add(key)

    def reset_dispatch(self) -> None:
        self.dispatch_seen.clear()
        self.verification = None

    def add(self, deadline: _SignalDeadline) -> None:
        self.counts[deadline] = self.counts.get(deadline, 0) + 1
        self.deadlines.add(deadline)

    def remove(self, deadline: _SignalDeadline) -> bool:
        """Remove one registration; return True when it was the last one."""
        count = self.counts.get(deadline, 0)
        if count <= 1:
            self.counts.pop(deadline, None)
            self.deadlines.discard(deadline)
            return True
        self.counts[deadline] = count - 1
        return False

    def note(self, now: float) -> None:
        # The caller has already checked this dispatch's verification cache.
        # Publishing is bounded by the number of deadlines, never by the waiter
        # deque or by another pending future in the same dispatch.
        with _async_future_lock:
            deadlines = tuple(self.deadlines)
        _publish_signals(tuple((deadline, now) for deadline in deadlines))

    def defer(self, now: float) -> None:
        """Wake watchers without treating an overridden predicate as evidence."""
        with _async_future_lock:
            deadlines = tuple(self.deadlines)
        _stage_signals(tuple((deadline, now, False) for deadline in deadlines))
        _drain_signals()


class _AsyncFutureWatch:
    """One shared hook on a waiter future, with independent observers."""

    def __init__(
        self, future: AsyncFuture[Any], event: AsyncEvent, signal: _AsyncSignalWatch
    ) -> None:
        self.future = future
        self.event = event
        self.signal = signal
        attributes = _instance_attributes(future)
        self.had_instance = "set_result" in attributes
        self.saved: Any = attributes.get("set_result")
        self.original = future.set_result
        self.deadlines: set[_SignalDeadline] = set()

        def set_result(result: Any) -> None:
            # asyncio.Event.set() completes watched futures without yielding.
            # The first future in a dispatch verifies the supplied predicate and
            # publishes once for all deadlines; later futures reuse that result.
            # A rejected native pulse leaves the future pending so a later
            # verified pulse can still complete it.
            if not _async_flag_is_set(event):
                return
            self.signal.begin_dispatch(self.future)
            if self.signal.verification is None:
                if _event_is_set(event):
                    self.signal.note(monotonic())
                    self.signal.verification = True
                else:
                    self.signal.defer(monotonic())
                    self.signal.verification = False
            if self.signal.verification:
                self.original(result)

        self.installed = set_result
        try:
            future.set_result = self.installed  # type: ignore[method-assign]
        except BaseException:
            _restore_method(future, "set_result", self.had_instance, self.saved, self.installed)
            raise

    def restore(self) -> None:
        _restore_method(self.future, "set_result", self.had_instance, self.saved, self.installed)


def _watch_async_future(
    future: AsyncFuture[Any],
    event: AsyncEvent,
    deadline: _SignalDeadline,
    signal: _AsyncSignalWatch | None = None,
) -> None:
    with _async_future_lock:
        owns_signal = signal is None
        if signal is None:
            signal = _async_signal_watches.get(id(event))
            if signal is None:
                signal = _AsyncSignalWatch(event)
        watch = _async_future_watches.get(id(future))
        installed_watch: _AsyncFutureWatch | None = None
        try:
            if watch is None:
                watch = _AsyncFutureWatch(future, event, signal)
                installed_watch = watch
                _async_future_watches[id(future)] = watch
            watch.deadlines.add(deadline)
            signal.add(deadline)
        except BaseException:
            if installed_watch is not None:
                try:
                    installed_watch.restore()
                except Exception:
                    pass
            if watch is not None:
                watch.deadlines.discard(deadline)
                if not watch.deadlines and _async_future_watches.get(id(future)) is watch:
                    del _async_future_watches[id(future)]
            signal.remove(deadline)
            if not signal.deadlines and _async_signal_watches.get(id(event)) is signal:
                _async_signal_watches.pop(id(event), None)
            raise
        # Registration happens outside a set() dispatch, so it starts a new
        # publication generation. No overridable predicate is consulted here.
        signal.reset_dispatch()
        if owns_signal:
            _async_signal_watches[id(event)] = signal


def _unwatch_async_future(future: AsyncFuture[Any], deadline: _SignalDeadline) -> bool:
    """Remove one observer; return True when the future has no observers left."""
    with _async_future_lock:
        watch = _async_future_watches.get(id(future))
        if watch is None:
            return False
        watch.deadlines.discard(deadline)
        final_signal_registration = watch.signal.remove(deadline)
        last = not watch.deadlines
        if last:
            del _async_future_watches[id(future)]
            if final_signal_registration and not watch.signal.deadlines:
                if _async_signal_watches.get(id(watch.event)) is watch.signal:
                    _async_signal_watches.pop(id(watch.event), None)
            watch.restore()
        return last


class _AsyncLoopBinding:
    """SDK ownership of a native event binding, shared by every SDK waiter."""

    def __init__(self, loop: Any, owned: bool) -> None:
        self.loop = loop
        self.owned = owned
        self.count = 0
        self.cleanup_armed = False
        self.watched: set[int] = set()


class _AsyncBindingRegistry:
    """Identity-keyed weak bindings, including events that are unhashable."""

    def __init__(self) -> None:
        self._events: dict[int, Any] = {}
        self._bindings: dict[int, _AsyncLoopBinding] = {}

    def _discard(self, key: int, binding: _AsyncLoopBinding | None = None) -> None:
        if binding is None or self._bindings.get(key) is binding:
            self._bindings.pop(key, None)
            self._events.pop(key, None)

    def __setitem__(self, event: AsyncEvent, binding: _AsyncLoopBinding) -> None:
        key = id(event)
        self._discard(key)

        def event_gone(_: Any) -> None:
            self._discard(key)

        self._events[key] = weak_ref(event, event_gone)
        self._bindings[key] = binding

    def get(self, event: AsyncEvent) -> _AsyncLoopBinding | None:
        key = id(event)
        event_ref = self._events.get(key)
        binding = self._bindings.get(key)
        if event_ref is None or binding is None:
            return None
        if event_ref() is not event:
            self._discard(key)
            return None
        return binding

    def discard(self, event: AsyncEvent, binding: _AsyncLoopBinding) -> None:
        self._discard(id(event), binding)

    def __contains__(self, event: object) -> bool:
        return isinstance(event, asyncio.Event) and self.get(event) is not None

    def __delitem__(self, event: AsyncEvent) -> None:
        self._discard(id(event))


_async_loop_bindings = _AsyncBindingRegistry()


class _AsyncSignalWaiter:
    """A future registered directly on the event, without driving overrides."""

    def __init__(self) -> None:
        self.event: AsyncEvent | None = None
        self.future: AsyncFuture[Any] | None = None
        self.binding: _AsyncLoopBinding | None = None


def _schedule_binding_recheck(event: AsyncEvent, binding: _AsyncLoopBinding) -> None:
    """Ask the owning loop to recheck native waiters once they settle."""
    try:
        binding.loop.call_soon(_clear_temporary_async_binding, event, binding)
    except RuntimeError:
        pass


def _arm_native_waiter_cleanup(
    event: AsyncEvent,
    binding: _AsyncLoopBinding,
    waiters: tuple[AsyncFuture[Any], ...],
    *,
    recheck: bool,
) -> None:
    """Watch each pending native waiter, including ones added after teardown.

    Pending futures wake cleanup through their completion callbacks. Only
    already-completed futures that still occupy the waiter deque need an
    immediate retry, so an unset event never causes per-turn rescheduling.
    """
    binding.cleanup_armed = True
    completed = False
    for pending in waiters:
        key = id(pending)
        if key in binding.watched:
            continue
        binding.watched.add(key)

        def done(_: Any, key: int = key) -> None:
            binding.watched.discard(key)
            _schedule_binding_recheck(event, binding)

        try:
            pending.add_done_callback(done)
        except Exception:
            binding.watched.discard(key)
            continue
        if pending.done():
            completed = True
    if recheck and completed:
        _schedule_binding_recheck(event, binding)


def _clear_temporary_async_binding(event: AsyncEvent, binding: _AsyncLoopBinding) -> None:
    """Clear a temporary ownership once every native waiter has drained."""
    with _async_future_lock:
        if binding.count or _async_loop_bindings.get(event) is not binding:
            return
        # A done future can still occupy the native waiter deque until its task
        # resumes and removes it; ownership must survive that interval too.
        waiters = tuple(getattr(event, "_waiters", None) or ())
        if waiters:
            _arm_native_waiter_cleanup(event, binding, waiters, recheck=True)
            return
        _async_loop_bindings.discard(event, binding)
        if binding.owned and getattr(event, "_loop", None) is binding.loop:
            event._loop = None  # type: ignore[attr-defined]


def _release_async_binding(waiter: _AsyncSignalWaiter) -> None:
    """Release one SDK waiter, retaining ownership until native waiters drain."""
    binding = waiter.binding
    event = waiter.event
    waiter.binding = None
    if binding is None or event is None:
        return
    binding.count -= 1
    if binding.count > 0:
        return
    waiters = tuple(getattr(event, "_waiters", None) or ())
    if waiters:
        _arm_native_waiter_cleanup(event, binding, waiters, recheck=True)
        return
    _clear_temporary_async_binding(event, binding)


def _watch_async_waiter(event: AsyncEvent, deadline: _SignalDeadline) -> _AsyncSignalWaiter:
    """Observe a signal with native loop ownership shared by all SDK waiters."""
    waiter = _AsyncSignalWaiter()
    if not isinstance(event, asyncio.Event):
        return waiter
    with _async_future_lock:
        binding = _async_loop_bindings.get(event)
        previous_loop = getattr(event, "_loop", None)
        _check_async_event_loop(event)
        loop = async_get_running_loop()
        if binding is None:
            binding = _AsyncLoopBinding(
                loop, previous_loop is None and getattr(event, "_loop", None) is loop
            )
            _async_loop_bindings[event] = binding
        elif binding.loop is not loop:
            # A native check may have rebound a temporarily cleared event to
            # this loop; undo that before rejecting the foreign registration.
            if previous_loop is None and getattr(event, "_loop", None) is loop:
                event._loop = None  # type: ignore[attr-defined]
            raise RuntimeError("cancel_event is already bound to a different event loop.")
        binding.count += 1
        waiter.event = event
        waiter.binding = binding
        try:
            waiters = getattr(event, "_waiters", None)
            if waiters is None:
                waiters = deque()
                event._waiters = waiters
            created_future: AsyncFuture[Any] = loop.create_future()
            waiters.append(created_future)
            waiter.future = created_future
            _watch_async_future(created_future, event, deadline)
        except BaseException:
            future = waiter.future
            if future is not None:
                try:
                    _unwatch_async_future(future, deadline)
                except Exception:
                    pass
                waiters = getattr(event, "_waiters", None)
                if waiters is not None:
                    try:
                        waiters.remove(future)
                    except ValueError:
                        pass
                future.cancel()
            _release_async_binding(waiter)
            waiter.event = None
            waiter.future = None
            raise
        return waiter


def _unwatch_async_waiter(waiter: _AsyncSignalWaiter, deadline: _SignalDeadline) -> None:
    with _async_future_lock:
        try:
            if waiter.future is not None:
                _unwatch_async_future(waiter.future, deadline)
        finally:
            future = waiter.future
            event = waiter.event
            if future is not None:
                if event is not None:
                    waiters = getattr(event, "_waiters", None)
                    if waiters is not None:
                        try:
                            waiters.remove(future)
                        except ValueError:
                            pass
                if not future.done():
                    future.cancel()
            _release_async_binding(waiter)
            waiter.event = None
            waiter.future = None


def _schedule_cutoff_timer(
    loop: Any, when: float, callback: Any, args: tuple[Any, ...], *, deadline: float
) -> Any:
    """Schedule one helper cutoff, with its absolute deadline visible to tests."""
    return loop.call_at(when, callback, *args)


async def _async_wait_for_event(
    event: AsyncEvent, cutoff: float, signal: _SignalDeadline | None = None
) -> bool:
    """Return True when the event is signalled before cutoff, False on timeout."""
    _drain_signals()
    loop = async_get_running_loop()
    if monotonic() >= cutoff:
        return False
    deadline = signal if signal is not None else _SignalDeadline(cutoff)
    timer: AsyncFuture[None] = loop.create_future()
    handle = _schedule_cutoff_timer(
        loop,
        loop.time() + max(0.0, cutoff - monotonic()),
        timer.set_result,
        (None,),
        deadline=cutoff,
    )
    waiter = _AsyncSignalWaiter()
    try:
        waiter = _watch_async_waiter(event, deadline)
        if _event_is_set(event):
            _publish_signals(((deadline, monotonic()),))
        _drain_signals()
        if deadline.signalled_at is not None:
            return True
        awaited: tuple[AsyncFuture[Any], ...] = (timer,)
        if waiter.future is not None:
            awaited += (waiter.future,)
        await async_wait(awaited, return_when=FIRST_COMPLETED)
        _drain_signals()
        return deadline.signalled_at is not None
    finally:
        handle.cancel()
        _unwatch_async_waiter(waiter, deadline)


def _cancel_end(delay: float, cutoff: float | None) -> float:
    end = monotonic() + delay
    return min(end, cutoff) if cutoff is not None else end


def _sleep_with_cancel(
    delay: float,
    event: threading.Event | None,
    cutoff: float | None = None,
    signal: _SignalDeadline | None = None,
) -> bool:
    """Wait on the event until the delay or cutoff, returning False if cancelled."""
    if event is None:
        sleep(delay)
        return True
    end = _cancel_end(delay, cutoff)
    owns_signal = signal is None
    deadline: _SignalDeadline = _SignalDeadline(end) if signal is None else signal
    try:
        if owns_signal:
            _track_sync_cancel(event, deadline)
        while True:
            signalled_at, now = _sync_deadline_state(deadline)
            if signalled_at is not None:
                return False
            # A backing notification can be timestamped before this check even
            # when the setter resumes after the backoff cutoff. Verify it before
            # giving the cutoff precedence. The flag is read before the clock so
            # a signal first delivered at or after the deadline is still ignored.
            if _record_signal_before(event, deadline, deadline.end):
                return False
            if now >= end:
                return True
            if not _wait_for_event(event, end - now, deadline):
                signalled_at, now = _sync_deadline_state(deadline)
                if signalled_at is not None:
                    return False
                if _record_signal_before(event, deadline, deadline.end):
                    return False
                return True
    finally:
        if owns_signal:
            _untrack_sync_cancel(event, deadline)


async def _async_sleep_with_cancel(
    delay: float,
    event: AsyncEvent | None,
    cutoff: float | None = None,
    signal: _SignalDeadline | None = None,
) -> bool:
    if event is None:
        await async_sleep(delay)
        return True
    end = _cancel_end(delay, cutoff)
    while True:
        if monotonic() >= end:
            return True
        if await _async_wait_for_event(event, end, signal):
            return False
        if monotonic() >= end:
            return True


def _export_page_limit(max_pages: int) -> None:
    if isinstance(max_pages, bool) or not isinstance(max_pages, int) or not 1 <= max_pages <= 1_000:
        raise ValueError("Export pagination requires max_pages 1..1000.")


def _export_next_cursor(page: ExportPage, seen: set[str]) -> str | None:
    cursor = page.next_cursor
    if cursor is None:
        return None
    if not cursor or cursor in seen:
        raise ProoflineError(
            0,
            "urn:proofline:sdk:invalid-pagination",
            "The export page has no new continuation cursor.",
        )
    seen.add(cursor)
    return cursor


class ProoflineClient(Operations):
    """Synchronous typed HTTP operations.

    Name resolution, connection, TLS and socket operations stop at the configured
    HTTP timeout and at a wait deadline.
    """

    def __init__(
        self,
        token: str | SecretStr | None = None,
        *,
        base_url: str = "https://proofline.sh",
        timeout: float = 30,
    ) -> None:
        self._api = _configuration(token, base_url, timeout)
        self._base_url = _transport.base_url(base_url)
        self._http = httpx2.Client(
            base_url=self._base_url,
            auth=_transport.BearerAuth(self._api.token),
            headers={
                "User-Agent": f"proofline-python/{_transport.VERSION}",
                "Accept-Encoding": "identity",
            },
            timeout=httpx2.Timeout(timeout),
            follow_redirects=False,
            trust_env=False,
            transport=_transport.RetryTransport(self._api.token, timeout),
        )
        self._api.set_httpx_client(self._http)
        self.mcp = McpClient(self._http)
        self.knowledge = KnowledgeClient(self._http)
        self.fixes = FixesClient(self._http)

    def close(self) -> None:
        self._http.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_value: BaseException | None,
        traceback: TracebackType | None,
    ) -> None:
        self.close()

    def _call(
        self,
        operation: Callable[..., Response[Any]],
        expected: type[T]
        | _ReviewRoutingModels
        | _FindingFixPromptModels
        | _AgentSessionPromptModels,
        *args: object,
        **kwargs: object,
    ) -> T:
        with _transport.operation_errors():
            return _decoded(operation(*args, client=self._api, **kwargs), expected)

    def export_reviews(
        self,
        organization_id: UUID,
        dataset: ExportDataset,
        *,
        from_time: str,
        to_time: str,
        format: ExportFormat = "ndjson",
        cursor: str | None = None,
        group_by: str | None = None,
    ) -> ExportPage:
        """Read one export page. Repeat with next_cursor and the same filters."""
        if dataset not in (
            "reviews",
            "finding_outcomes",
            "finding_validations",
            "spend",
            "findings",
        ):
            raise ValueError("Unknown export dataset.")
        if format not in ("csv", "ndjson"):
            raise ValueError("Export format must be csv or ndjson.")
        params = {"from": from_time, "to": to_time, "format": format}
        if cursor is not None:
            params["cursor"] = cursor
        if group_by is not None:
            params["group_by"] = group_by
        try:
            response = self._http.get(
                f"/api/v1/organizations/{organization_id}/exports/{dataset}",
                params=params,
                headers={"Accept": "text/csv" if format == "csv" else "application/x-ndjson"},
            )
            return decode_export(response, format, dataset)
        except httpx2.HTTPError as error:
            raise _transport.network_error(error) from None

    def iter_export_pages(
        self,
        organization_id: UUID,
        dataset: ExportDataset,
        *,
        from_time: str,
        to_time: str,
        format: ExportFormat = "ndjson",
        cursor: str | None = None,
        group_by: str | None = None,
        max_pages: int = 100,
    ) -> Iterator[ExportPage]:
        """Stream export pages, refusing cursor cycles and incomplete bounded traversals."""
        _export_page_limit(max_pages)
        seen = {cursor} if cursor is not None else set()
        for _ in range(max_pages):
            page = self.export_reviews(
                organization_id,
                dataset,
                from_time=from_time,
                to_time=to_time,
                format=format,
                cursor=cursor,
                group_by=group_by,
            )
            cursor = _export_next_cursor(page, seen)
            yield page
            if cursor is None:
                return
        raise _pagination_limit("Export")

    def list_reviews(self, organization_id: UUID, **filters: Unpack[ReviewFilters]) -> ReviewPage:
        return self._call(list_reviews.sync_detailed, ReviewPage, organization_id, **filters)

    def list_pull_request_reviews(
        self,
        organization_id: UUID,
        repository: str,
        pull_request_number: int,
        *,
        filters: ReviewFilters | None = None,
    ) -> ReviewPage:
        params = dict(filters or {})
        params["repository_query"] = params.pop("repository", None)
        return self._call(
            list_pull_request_reviews.sync_detailed,
            ReviewPage,
            organization_id,
            repository,
            pull_request_number,
            **params,
        )

    def get_pull_request_review(
        self, organization_id: UUID, repository: str, pull_request_number: int, run_number: int
    ) -> CustomerReviewDetail:
        return self._call(
            get_pull_request_review.sync_detailed,
            CustomerReviewDetail,
            organization_id,
            repository,
            pull_request_number,
            run_number,
        )

    def get_deployment_review(self, organization_id: UUID, public_key: str) -> CustomerReviewDetail:
        return self._call(
            get_deployment_review.sync_detailed, CustomerReviewDetail, organization_id, public_key
        )

    def get_review(self, organization_id: UUID, review_id: UUID) -> CustomerReviewDetail:
        return self._call(
            get_review.sync_detailed, CustomerReviewDetail, organization_id, review_id
        )

    def get_review_routing(self, organization_id: UUID, review_id: UUID) -> ReviewRoutingView:
        return self._call(
            get_review_routing.sync_detailed,
            _REVIEW_ROUTING_MODELS,
            organization_id,
            review_id,
        )

    def get_assessment(
        self, organization_id: UUID, review_id: UUID, assessment_id: UUID
    ) -> CustomerAssessmentDetail:
        return self._call(
            get_assessment.sync_detailed,
            CustomerAssessmentDetail,
            organization_id,
            review_id,
            assessment_id,
        )

    def get_finding(self, organization_id: UUID, finding_id: UUID) -> CustomerFinding:
        return self._call(get_finding.sync_detailed, CustomerFinding, organization_id, finding_id)

    def get_agent_session(self, organization_id: UUID, session_id: UUID) -> AgentSession:
        return self._call(
            get_agent_session.sync_detailed, AgentSession, organization_id, session_id
        )

    def get_agent_session_prompt(
        self, organization_id: UUID, finding_id: UUID
    ) -> AgentSessionPrompt:
        return self._call(
            get_agent_session_prompt.sync_detailed,
            _AGENT_SESSION_PROMPT_MODELS,
            organization_id,
            finding_id,
        )

    def start_agent_session(
        self, organization_id: UUID, finding_id: UUID, *, body: StartSession
    ) -> AgentSession:
        return self._call(
            start_agent_session.sync_detailed, AgentSession, organization_id, finding_id, body=body
        )

    def get_finding_fix_prompt(self, organization_id: UUID, finding_id: UUID) -> FindingFixPrompt:
        return self._call(
            get_finding_fix_prompt.sync_detailed,
            _FINDING_FIX_PROMPT_MODELS,
            organization_id,
            finding_id,
        )

    def get_review_guidance(self, organization_id: UUID, repository_id: UUID) -> RepositoryGuidance:
        return self._call(
            get_review_guidance.sync_detailed, RepositoryGuidance, organization_id, repository_id
        )

    def list_repositories(self, organization_id: UUID) -> RepositoryNames:
        return self._call(list_repositories.sync_detailed, RepositoryNames, organization_id)

    def request_review(
        self,
        organization_id: UUID,
        repository_id: UUID,
        pull_request_number: int,
        *,
        body: RunNowRequest | Unset = UNSET,
    ) -> RunNowResponse:
        return self._call(
            request_review.sync_detailed,
            RunNowResponse,
            organization_id,
            repository_id,
            pull_request_number,
            body=body,
        )

    def request_patch_review(
        self, organization_id: UUID, repository_id: UUID, *, body: PatchReviewRequest
    ) -> PatchReviewResponse:
        return self._call(
            request_patch_review.sync_detailed,
            PatchReviewResponse,
            organization_id,
            repository_id,
            body=body,
        )

    def upload_coverage_reports(
        self, organization_id: UUID, repository_id: UUID, *, body: CoverageUploadRequest
    ) -> CoverageUploadResponse:
        return self._call(
            upload_coverage_reports.sync_detailed,
            CoverageUploadResponse,
            organization_id,
            repository_id,
            body=body,
        )

    def request_file_review(
        self, organization_id: UUID, repository_id: UUID, *, body: FileReviewRequest
    ) -> FileReviewResponse:
        return self._call(
            request_file_review.sync_detailed,
            FileReviewResponse,
            organization_id,
            repository_id,
            body=body,
        )

    def stop_review(self, organization_id: UUID, review_id: UUID) -> StopResponse:
        return self._call(stop_review.sync_detailed, StopResponse, organization_id, review_id)

    def request_commit_review(
        self, organization_id: UUID, repository_id: UUID, *, body: CommitReviewRequest
    ) -> CommitReviewResponse:
        return self._call(
            request_commit_review.sync_detailed,
            CommitReviewResponse,
            organization_id,
            repository_id,
            body=body,
        )

    def rerun_review(self, organization_id: UUID, review_id: UUID) -> RerunResponse:
        return self._call(rerun_review.sync_detailed, RerunResponse, organization_id, review_id)

    def iter_reviews(
        self,
        organization_id: UUID,
        *,
        page_size: int = 100,
        max_pages: int = 100,
        max_items: int = 10_000,
        filters: ReviewFilters | None = None,
    ) -> Iterator[ReviewSummary]:
        _page_limits(page_size, max_pages, max_items)
        params: ReviewFilters = {}
        if filters:
            params.update(filters)
        params["limit"] = page_size
        seen: set[str] = set()
        cursor = params.get("cursor")
        if cursor:
            seen.add(cursor)
        count = 0
        for _ in range(max_pages):
            page = self.list_reviews(organization_id, **params)
            for item in page.items:
                if count == max_items:
                    raise _pagination_limit()
                yield item
                count += 1
            cursor = _next_cursor(page, seen)
            if cursor is None:
                return
            params["cursor"] = cursor
        raise _pagination_limit()

    def wait_for_review(
        self,
        organization_id: UUID,
        review_id: UUID,
        *,
        timeout: float = 300,
        head_commit_sha: str | None = None,
        cancel_event: threading.Event | None = None,
    ) -> ReviewOutcome:
        """Wait for recorded review completion or return TIMED_OUT.

        A name lookup still running at the deadline returns TIMED_OUT; it never
        reports completion.

        head_commit_sha holds the outcome to that commit. A review pinned to
        another head ends the wait on that read and is never COMPLETED.

        An event already set at entry stops the wait before any request, even
        when ``timeout`` is zero, once argument validation has succeeded.
        cancel_event then stops the wait before another request. It is checked
        before each poll, during the backoff, and after each read. An in-flight
        read is not interrupted: cancellation waits for that read to finish,
        including transport retries and their delays. Those
        delays count toward the overall wait deadline rather than a single HTTP
        timeout. A cancellable wait samples its deadline before validation, so
        validation and URL construction count toward the polling budget and can
        exhaust it without a request; notifications observed during setup use
        that same deadline. Without a cancellation event, validation and URL
        construction happen before the timeout clock starts. A signal first
        delivered at or after the deadline is ignored; it does not change the
        wait's result, override a head mismatch, or suppress a read error that
        would otherwise propagate.

        The signal must notify a condition reachable from the event passed here.
        Call ``set()`` on that event. The SDK never assigns to its ``set()``
        attribute, so a cached bound standard setter and a getter-only property
        exposing the standard setter both work through the event's condition. A
        setter that bypasses the observed condition, or a direct mutation of a
        backing object the caller does not expose, cannot wake an in-progress
        backoff. Verified backing notifications are timestamped when they occur;
        unverified wakes are rechecked against the supplied event's flag at the
        next checkpoint. A subclass whose ``is_set()`` directly delegates to the
        standard predicate is verified from the raw flag under the condition;
        other overrides are checked after the lock is released. An override
        that hides the event's flag is not supported.
        """

        # A cancellable wait's budget and entry state are both sampled before
        # validation, so a slow conversion cannot extend the deadline or turn a
        # flag raised during validation into an entry cancellation. Observers are
        # installed before that conversion and arithmetic so a set()/clear()
        # during either one is still latched.
        start = monotonic() if cancel_event is not None else None
        if cancel_event is not None and not isinstance(cancel_event, threading.Event):
            raise TypeError("cancel_event must be a threading.Event.")
        entry_flag = _thread_event_is_set(cancel_event) if cancel_event is not None else False
        read_signal = _SignalDeadline(float("inf"))
        initially_set = False
        deadline_set = False
        try:
            if cancel_event is not None:
                assert start is not None
                initially_set = _initial_sync_signal(cancel_event, read_signal, entry_flag, start)
            if not math.isfinite(timeout) or timeout < 0:
                raise ValueError(
                    "The review timeout must be a finite nonnegative number of seconds."
                )
            if cancel_event is not None:
                assert start is not None
                deadline_at = start + timeout
                read_signal.cap(deadline_at)
                _head_commit(head_commit_sha)
                url = _review_url(self._base_url, organization_id, review_id)
            else:
                _head_commit(head_commit_sha)
                url = _review_url(self._base_url, organization_id, review_id)
                deadline_at = monotonic() + timeout
            if initially_set:
                return _stopped(url, None, review_id, head_commit_sha)
            last: CustomerReviewDetail | None = None
            deadline = _transport.DEADLINE.set(deadline_at)
            deadline_set = True
            interval = 5.0
            while (_transport.remaining() or 0) > 0:
                if _cancellation_signal(cancel_event, read_signal):
                    return _stopped(url, last, review_id, head_commit_sha)
                try:
                    last = self.get_review(organization_id, review_id)
                except ProoflineError as error:
                    if error.status in (401, 403):
                        raise
                    cancelled = _cancellation_signal(cancel_event, read_signal)
                    if _invalid_response(error) and cancelled:
                        raise
                    if cancelled:
                        return _stopped(url, last, review_id, head_commit_sha)
                    if error.status == 0 and (_transport.remaining() or 0) <= 0:
                        break
                    raise
                if _cancellation_signal(cancel_event, read_signal):
                    return _stopped(url, last, review_id, head_commit_sha)
                if (_transport.remaining() or 0) <= 0:
                    break
                result = outcome(last, url, review_id=review_id, head_commit_sha=head_commit_sha)
                if result is not None:
                    return result
                remaining = _transport.remaining() or 0
                if not _sleep_with_cancel(
                    min(interval, remaining), cancel_event, deadline_at, read_signal
                ):
                    return _stopped(url, last, review_id, head_commit_sha)
                interval = min(60, interval * 2)
            if _cancellation_signal(cancel_event, read_signal):
                return _stopped(url, last, review_id, head_commit_sha)
            timed_out = outcome(last, url, "TIMED_OUT", head_commit_sha=head_commit_sha)
            return timed_out or ReviewOutcome("TIMED_OUT", url)
        finally:
            try:
                if cancel_event is not None:
                    _untrack_sync_cancel(cancel_event, read_signal)
            finally:
                if deadline_set:
                    _transport.DEADLINE.reset(deadline)


class AsyncProoflineClient(AsyncOperations):
    def __init__(
        self,
        token: str | SecretStr | None = None,
        *,
        base_url: str = "https://proofline.sh",
        timeout: float = 30,
    ) -> None:
        self._api = _configuration(token, base_url, timeout)
        self._base_url = _transport.base_url(base_url)
        self._http = httpx2.AsyncClient(
            base_url=self._base_url,
            auth=_transport.BearerAuth(self._api.token),
            headers={
                "User-Agent": f"proofline-python/{_transport.VERSION}",
                "Accept-Encoding": "identity",
            },
            timeout=httpx2.Timeout(timeout),
            follow_redirects=False,
            trust_env=False,
            transport=_transport.AsyncRetryTransport(self._api.token, timeout),
        )
        self._api.set_async_httpx_client(self._http)
        self.mcp = AsyncMcpClient(self._http)
        self.knowledge = AsyncKnowledgeClient(self._http)
        self.fixes = AsyncFixesClient(self._http)

    async def aclose(self) -> None:
        await self._http.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self,
        exc_type: type[BaseException] | None,
        exc_value: BaseException | None,
        traceback: TracebackType | None,
    ) -> None:
        await self.aclose()

    async def _call(
        self,
        operation: Callable[..., Awaitable[Response[Any]]],
        expected: type[T]
        | _ReviewRoutingModels
        | _FindingFixPromptModels
        | _AgentSessionPromptModels,
        *args: object,
        **kwargs: object,
    ) -> T:
        with _transport.operation_errors():
            return _decoded(await operation(*args, client=self._api, **kwargs), expected)

    async def export_reviews(
        self,
        organization_id: UUID,
        dataset: ExportDataset,
        *,
        from_time: str,
        to_time: str,
        format: ExportFormat = "ndjson",
        cursor: str | None = None,
        group_by: str | None = None,
    ) -> ExportPage:
        """Read one export page. Repeat with next_cursor and the same filters."""
        if dataset not in (
            "reviews",
            "finding_outcomes",
            "finding_validations",
            "spend",
            "findings",
        ):
            raise ValueError("Unknown export dataset.")
        if format not in ("csv", "ndjson"):
            raise ValueError("Export format must be csv or ndjson.")
        params = {"from": from_time, "to": to_time, "format": format}
        if cursor is not None:
            params["cursor"] = cursor
        if group_by is not None:
            params["group_by"] = group_by
        try:
            response = await self._http.get(
                f"/api/v1/organizations/{organization_id}/exports/{dataset}",
                params=params,
                headers={"Accept": "text/csv" if format == "csv" else "application/x-ndjson"},
            )
            return decode_export(response, format, dataset)
        except httpx2.HTTPError as error:
            raise _transport.network_error(error) from None

    async def iter_export_pages(
        self,
        organization_id: UUID,
        dataset: ExportDataset,
        *,
        from_time: str,
        to_time: str,
        format: ExportFormat = "ndjson",
        cursor: str | None = None,
        group_by: str | None = None,
        max_pages: int = 100,
    ) -> AsyncIterator[ExportPage]:
        """Stream export pages, refusing cursor cycles and incomplete bounded traversals."""
        _export_page_limit(max_pages)
        seen = {cursor} if cursor is not None else set()
        for _ in range(max_pages):
            page = await self.export_reviews(
                organization_id,
                dataset,
                from_time=from_time,
                to_time=to_time,
                format=format,
                cursor=cursor,
                group_by=group_by,
            )
            cursor = _export_next_cursor(page, seen)
            yield page
            if cursor is None:
                return
        raise _pagination_limit("Export")

    async def list_reviews(
        self, organization_id: UUID, **filters: Unpack[ReviewFilters]
    ) -> ReviewPage:
        return await self._call(
            list_reviews.asyncio_detailed, ReviewPage, organization_id, **filters
        )

    async def list_pull_request_reviews(
        self,
        organization_id: UUID,
        repository: str,
        pull_request_number: int,
        *,
        filters: ReviewFilters | None = None,
    ) -> ReviewPage:
        params = dict(filters or {})
        params["repository_query"] = params.pop("repository", None)
        return await self._call(
            list_pull_request_reviews.asyncio_detailed,
            ReviewPage,
            organization_id,
            repository,
            pull_request_number,
            **params,
        )

    async def get_pull_request_review(
        self, organization_id: UUID, repository: str, pull_request_number: int, run_number: int
    ) -> CustomerReviewDetail:
        return await self._call(
            get_pull_request_review.asyncio_detailed,
            CustomerReviewDetail,
            organization_id,
            repository,
            pull_request_number,
            run_number,
        )

    async def get_deployment_review(
        self, organization_id: UUID, public_key: str
    ) -> CustomerReviewDetail:
        return await self._call(
            get_deployment_review.asyncio_detailed,
            CustomerReviewDetail,
            organization_id,
            public_key,
        )

    async def get_review(self, organization_id: UUID, review_id: UUID) -> CustomerReviewDetail:
        return await self._call(
            get_review.asyncio_detailed, CustomerReviewDetail, organization_id, review_id
        )

    async def get_review_routing(self, organization_id: UUID, review_id: UUID) -> ReviewRoutingView:
        return await self._call(
            get_review_routing.asyncio_detailed,
            _REVIEW_ROUTING_MODELS,
            organization_id,
            review_id,
        )

    async def get_assessment(
        self, organization_id: UUID, review_id: UUID, assessment_id: UUID
    ) -> CustomerAssessmentDetail:
        return await self._call(
            get_assessment.asyncio_detailed,
            CustomerAssessmentDetail,
            organization_id,
            review_id,
            assessment_id,
        )

    async def get_finding(self, organization_id: UUID, finding_id: UUID) -> CustomerFinding:
        return await self._call(
            get_finding.asyncio_detailed, CustomerFinding, organization_id, finding_id
        )

    async def get_agent_session(self, organization_id: UUID, session_id: UUID) -> AgentSession:
        return await self._call(
            get_agent_session.asyncio_detailed, AgentSession, organization_id, session_id
        )

    async def get_agent_session_prompt(
        self, organization_id: UUID, finding_id: UUID
    ) -> AgentSessionPrompt:
        return await self._call(
            get_agent_session_prompt.asyncio_detailed,
            _AGENT_SESSION_PROMPT_MODELS,
            organization_id,
            finding_id,
        )

    async def start_agent_session(
        self, organization_id: UUID, finding_id: UUID, *, body: StartSession
    ) -> AgentSession:
        return await self._call(
            start_agent_session.asyncio_detailed,
            AgentSession,
            organization_id,
            finding_id,
            body=body,
        )

    async def get_finding_fix_prompt(
        self, organization_id: UUID, finding_id: UUID
    ) -> FindingFixPrompt:
        return await self._call(
            get_finding_fix_prompt.asyncio_detailed,
            _FINDING_FIX_PROMPT_MODELS,
            organization_id,
            finding_id,
        )

    async def get_review_guidance(
        self, organization_id: UUID, repository_id: UUID
    ) -> RepositoryGuidance:
        return await self._call(
            get_review_guidance.asyncio_detailed, RepositoryGuidance, organization_id, repository_id
        )

    async def list_repositories(self, organization_id: UUID) -> RepositoryNames:
        return await self._call(
            list_repositories.asyncio_detailed, RepositoryNames, organization_id
        )

    async def request_review(
        self,
        organization_id: UUID,
        repository_id: UUID,
        pull_request_number: int,
        *,
        body: RunNowRequest | Unset = UNSET,
    ) -> RunNowResponse:
        return await self._call(
            request_review.asyncio_detailed,
            RunNowResponse,
            organization_id,
            repository_id,
            pull_request_number,
            body=body,
        )

    async def request_patch_review(
        self, organization_id: UUID, repository_id: UUID, *, body: PatchReviewRequest
    ) -> PatchReviewResponse:
        return await self._call(
            request_patch_review.asyncio_detailed,
            PatchReviewResponse,
            organization_id,
            repository_id,
            body=body,
        )

    async def upload_coverage_reports(
        self, organization_id: UUID, repository_id: UUID, *, body: CoverageUploadRequest
    ) -> CoverageUploadResponse:
        return await self._call(
            upload_coverage_reports.asyncio_detailed,
            CoverageUploadResponse,
            organization_id,
            repository_id,
            body=body,
        )

    async def request_file_review(
        self, organization_id: UUID, repository_id: UUID, *, body: FileReviewRequest
    ) -> FileReviewResponse:
        return await self._call(
            request_file_review.asyncio_detailed,
            FileReviewResponse,
            organization_id,
            repository_id,
            body=body,
        )

    async def stop_review(self, organization_id: UUID, review_id: UUID) -> StopResponse:
        return await self._call(
            stop_review.asyncio_detailed, StopResponse, organization_id, review_id
        )

    async def request_commit_review(
        self, organization_id: UUID, repository_id: UUID, *, body: CommitReviewRequest
    ) -> CommitReviewResponse:
        return await self._call(
            request_commit_review.asyncio_detailed,
            CommitReviewResponse,
            organization_id,
            repository_id,
            body=body,
        )

    async def rerun_review(self, organization_id: UUID, review_id: UUID) -> RerunResponse:
        return await self._call(
            rerun_review.asyncio_detailed, RerunResponse, organization_id, review_id
        )

    async def iter_reviews(
        self,
        organization_id: UUID,
        *,
        page_size: int = 100,
        max_pages: int = 100,
        max_items: int = 10_000,
        filters: ReviewFilters | None = None,
    ) -> AsyncIterator[ReviewSummary]:
        _page_limits(page_size, max_pages, max_items)
        params: ReviewFilters = {}
        if filters:
            params.update(filters)
        params["limit"] = page_size
        seen: set[str] = set()
        cursor = params.get("cursor")
        if cursor:
            seen.add(cursor)
        count = 0
        for _ in range(max_pages):
            page = await self.list_reviews(organization_id, **params)
            for item in page.items:
                if count == max_items:
                    raise _pagination_limit()
                yield item
                count += 1
            cursor = _next_cursor(page, seen)
            if cursor is None:
                return
            params["cursor"] = cursor
        raise _pagination_limit()

    async def wait_for_review(
        self,
        organization_id: UUID,
        review_id: UUID,
        *,
        timeout: float = 300,
        head_commit_sha: str | None = None,
        cancel_event: AsyncEvent | None = None,
    ) -> ReviewOutcome:
        """Wait for recorded review completion or return TIMED_OUT.

        An event already set at entry stops the wait before any request, even
        when ``timeout`` is zero, once argument validation has succeeded.
        cancel_event then stops the wait before another request. It is checked
        before each poll, during the backoff, and after each read. An in-flight
        read is not interrupted. A cancellable wait samples its deadline before
        validation, so validation and URL
        construction count toward the polling budget and can exhaust it without
        a request; notifications observed during setup use that same deadline.
        Without a cancellation event, validation and URL construction happen
        before the timeout clock starts. A signal first delivered at or after
        the deadline is ignored; it does not change the wait's result, override
        a head mismatch, or suppress a read error that would otherwise propagate.
        The signal must notify waiters
        registered on the event passed here: call ``set()`` on that event and do
        not only mutate a backing object's flag, which can still be observed at
        a check after a read but will not wake an in-progress backoff. Native
        event registration establishes loop ownership under the waiter lock;
        an event or existing waiter already bound to another loop is rejected
        before the early check or the first request. An SDK-owned temporary
        binding is released when its last waiter is removed; if native waiters
        remain, ownership is retained until they drain, so reuse on another loop
        is possible only after both SDK and native waiters are gone. Native
        delivery verifies the supplied event's predicate inline; a rejected
        pulse leaves the waiter pending for a later verified signal.
        """
        # A cancellable wait's budget and entry state are both sampled before
        # validation, so a slow conversion cannot extend the deadline or turn a
        # flag raised during validation into an entry cancellation. Observers are
        # installed before that conversion and arithmetic so a set()/clear()
        # during either one is still latched.
        start = monotonic() if cancel_event is not None else None
        if cancel_event is not None and not isinstance(cancel_event, AsyncEvent):
            raise TypeError("cancel_event must be an asyncio.Event.")
        entry_flag = _event_is_set(cancel_event) if cancel_event is not None else False
        read_signal = _SignalDeadline(float("inf"))
        read_waiter = _AsyncSignalWaiter()
        initially_set = False
        deadline_set = False
        try:
            if cancel_event is not None:
                assert start is not None
                read_waiter = _watch_async_waiter(cancel_event, read_signal)
            if not math.isfinite(timeout) or timeout < 0:
                raise ValueError(
                    "The review timeout must be a finite nonnegative number of seconds."
                )
            if cancel_event is not None:
                assert start is not None
                deadline_at = start + timeout
                read_signal.cap(deadline_at)
                initially_set = _initial_async_signal(cancel_event, read_signal, entry_flag, start)
                _head_commit(head_commit_sha)
                url = _review_url(self._base_url, organization_id, review_id)
            else:
                _head_commit(head_commit_sha)
                url = _review_url(self._base_url, organization_id, review_id)
                deadline_at = monotonic() + timeout
            if initially_set:
                return _stopped(url, None, review_id, head_commit_sha)
            if cancel_event is not None and _cancellation_signal(cancel_event, read_signal):
                return _stopped(url, None, review_id, head_commit_sha)
            last: CustomerReviewDetail | None = None
            deadline = _transport.DEADLINE.set(deadline_at)
            deadline_set = True
            interval = 5.0
            while (_transport.remaining() or 0) > 0:
                if _cancellation_signal(cancel_event, read_signal):
                    return _stopped(url, last, review_id, head_commit_sha)
                try:
                    last = await self.get_review(organization_id, review_id)
                except ProoflineError as error:
                    if error.status in (401, 403):
                        raise
                    cancelled = _cancellation_signal(cancel_event, read_signal)
                    if _invalid_response(error) and cancelled:
                        raise
                    if cancelled:
                        return _stopped(url, last, review_id, head_commit_sha)
                    if error.status == 0 and (_transport.remaining() or 0) <= 0:
                        break
                    raise
                if _cancellation_signal(cancel_event, read_signal):
                    return _stopped(url, last, review_id, head_commit_sha)
                if (_transport.remaining() or 0) <= 0:
                    break
                result = outcome(last, url, review_id=review_id, head_commit_sha=head_commit_sha)
                if result is not None:
                    return result
                remaining = _transport.remaining() or 0
                if not await _async_sleep_with_cancel(
                    min(interval, remaining), cancel_event, deadline_at, read_signal
                ):
                    return _stopped(url, last, review_id, head_commit_sha)
                interval = min(60, interval * 2)
            if _cancellation_signal(cancel_event, read_signal):
                return _stopped(url, last, review_id, head_commit_sha)
            timed_out = outcome(last, url, "TIMED_OUT", head_commit_sha=head_commit_sha)
            return timed_out or ReviewOutcome("TIMED_OUT", url)
        finally:
            try:
                if cancel_event is not None:
                    _unwatch_async_waiter(read_waiter, read_signal)
            finally:
                if deadline_set:
                    _transport.DEADLINE.reset(deadline)
