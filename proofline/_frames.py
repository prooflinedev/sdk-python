"""Release SDK frame locals before an exception reaches the caller.

Error reporters can record the locals of every frame in a traceback. Request
bodies, responses and tokens pass through SDK and HTTP library frames, so each
public call clears those frames when it fails. Line numbers stay available.
"""

from __future__ import annotations

import sys
from collections.abc import Callable
from functools import wraps
from inspect import isasyncgenfunction, iscoroutinefunction, isfunction, isgeneratorfunction
from traceback import clear_frames
from typing import Any, TypeVar

C = TypeVar("C", bound=type[Any])


def release_locals(error: BaseException, handled: BaseException | None) -> None:
    """Clear finished frames and drop SDK-internal causes, whose frames hold locals too.

    handled is the exception the caller was already handling, which stays linked.
    """
    clear_frames(error.__traceback__)
    if error.__cause__ is not None:
        error.__cause__ = None
    error.__context__ = handled


def guarded(function: Callable[..., Any]) -> Callable[..., Any]:
    """Run one public call. The wrapper's own frame drops its arguments on failure."""
    if iscoroutinefunction(function):

        @wraps(function)
        async def call_async(*args: Any, **kwargs: Any) -> Any:
            handled = sys.exception()
            try:
                return await function(*args, **kwargs)
            except BaseException as error:
                del args, kwargs
                release_locals(error, handled)
                raise

        return call_async

    @wraps(function)
    def call(*args: Any, **kwargs: Any) -> Any:
        handled = sys.exception()
        try:
            return function(*args, **kwargs)
        except BaseException as error:
            del args, kwargs
            release_locals(error, handled)
            raise

    return call


def guard_public_methods(cls: C) -> C:
    """Guard the public methods a class defines.

    Iterators are left alone: they hold filters and pages, and read through
    guarded methods.
    """
    for name, member in list(vars(cls).items()):
        if (
            not name.startswith("_")
            and isfunction(member)
            and not isgeneratorfunction(member)
            and not isasyncgenfunction(member)
        ):
            setattr(cls, name, guarded(member))
    return cls
