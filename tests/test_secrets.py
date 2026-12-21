"""Organization secret model and SDK validation behavior."""

import pytest
from pydantic import SecretStr

from proofline import SecretValue
from proofline._secret_validation import validate_secret_name


@pytest.mark.parametrize("value", ["plain-secret", SecretStr("wrapped-secret")])
def test_secret_value_accepts_strings_and_secret_str(value: str | SecretStr) -> None:
    secret = SecretValue(value=value)
    actual = value if isinstance(value, str) else value.get_secret_value()
    assert isinstance(secret.value, SecretStr)
    assert secret.to_dict() == {"value": actual}


def test_secret_value_repr_masks_value() -> None:
    value = "plain-text-secret-should-not-appear"
    secret = SecretValue(value=value)
    assert value not in repr(secret)
    assert "**********" in repr(secret)


@pytest.mark.parametrize("value", ["", "x" * 32_769, "é" * 16_385])
def test_secret_value_rejects_invalid_utf8_length_without_disclosure(value: str) -> None:
    with pytest.raises(ValueError) as error:
        SecretValue(value=value)
    message = str(error.value)
    assert "Secret value must be between 1 and 32,768 UTF-8 bytes." in message
    if value:
        assert value not in message


@pytest.mark.parametrize("value", ["a", "x" * 32_768, "é" * 16_384])
def test_secret_value_accepts_utf8_byte_boundaries(value: str) -> None:
    secret = SecretValue(value=value)
    assert len(secret.value.get_secret_value().encode("utf-8")) <= 32_768


@pytest.mark.parametrize("name", ["A", "a_1-z", "A" + "x" * 63])
def test_secret_name_accepts_valid_ascii_names(name: str) -> None:
    validate_secret_name(name)


@pytest.mark.parametrize(
    "name",
    ["", "1name", "_name", "a.b", "a/..", "éname", "a" * 65],
)
def test_secret_name_rejects_invalid_names(name: str) -> None:
    with pytest.raises(ValueError):
        validate_secret_name(name)
