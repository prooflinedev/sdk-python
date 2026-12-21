"""Validation helpers for organization secret writes."""

import re

SECRET_NAME = re.compile(r"^[A-Za-z][A-Za-z0-9_-]{0,63}$", re.ASCII)
MAX_SECRET_BYTES = 32_768


def validate_secret_name(name: str) -> None:
    if not SECRET_NAME.fullmatch(name):
        raise ValueError(
            "Secret name must start with an ASCII letter and contain only ASCII letters, "
            "digits, '_' or '-' (1–64 characters)."
        )


def validate_secret_value(value: str) -> None:
    try:
        size = len(value.encode("utf-8"))
    except UnicodeEncodeError:
        raise ValueError("Secret value must be between 1 and 32,768 UTF-8 bytes.") from None
    if not 1 <= size <= MAX_SECRET_BYTES:
        raise ValueError("Secret value must be between 1 and 32,768 UTF-8 bytes.")
