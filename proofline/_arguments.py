"""Token, origin and path argument checks shared by both clients."""

from __future__ import annotations

import ipaddress
import os
import re
import warnings
from collections.abc import Callable
from functools import wraps
from typing import ParamSpec
from urllib.parse import urlsplit
from uuid import UUID

import httpx2
from pydantic import SecretStr

P = ParamSpec("P")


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
