from __future__ import annotations

import pytest
from pydantic import SecretStr

from proofline import AsyncProoflineClient, ProoflineClient

from .fixtures import TOKEN

CLIENTS = pytest.mark.parametrize("client_type", [ProoflineClient, AsyncProoflineClient])


@CLIENTS
def test_missing_token_asks_for_one(monkeypatch: pytest.MonkeyPatch, client_type: type) -> None:
    monkeypatch.delenv("PROOFLINE_TOKEN", raising=False)
    with pytest.raises(ValueError, match=r"^Pass a Proofline token or set PROOFLINE_TOKEN\.$"):
        client_type()


@CLIENTS
def test_empty_environment_token_says_it_is_set(
    monkeypatch: pytest.MonkeyPatch, client_type: type
) -> None:
    monkeypatch.setenv("PROOFLINE_TOKEN", "")
    with pytest.raises(ValueError, match="PROOFLINE_TOKEN is set but empty"):
        client_type()


@CLIENTS
@pytest.mark.parametrize(
    "value", [f" {TOKEN}", f"{TOKEN} ", f"{TOKEN}\n", f"{TOKEN}\r\n", f"\t{TOKEN}"]
)
def test_environment_token_with_surrounding_whitespace_is_named(
    monkeypatch: pytest.MonkeyPatch, client_type: type, value: str
) -> None:
    monkeypatch.setenv("PROOFLINE_TOKEN", value)
    with pytest.raises(
        ValueError, match="PROOFLINE_TOKEN starts or ends with whitespace"
    ) as raised:
        client_type()
    assert TOKEN not in str(raised.value)


@CLIENTS
@pytest.mark.parametrize("value", [f" {TOKEN}", f"{TOKEN}\n", SecretStr(f"{TOKEN} ")])
def test_argument_token_with_surrounding_whitespace_is_named(
    monkeypatch: pytest.MonkeyPatch, client_type: type, value: str | SecretStr
) -> None:
    monkeypatch.setenv("PROOFLINE_TOKEN", TOKEN)
    with pytest.raises(
        ValueError, match="The token argument starts or ends with whitespace"
    ) as raised:
        client_type(value)
    assert TOKEN not in str(raised.value)


@CLIENTS
def test_token_with_inner_whitespace_is_refused(
    monkeypatch: pytest.MonkeyPatch, client_type: type
) -> None:
    monkeypatch.setenv("PROOFLINE_TOKEN", "pln_test sdk_credential")
    with pytest.raises(ValueError, match="PROOFLINE_TOKEN contains whitespace") as raised:
        client_type()
    assert "sdk_credential" not in str(raised.value)


@CLIENTS
def test_valid_token_is_kept_unchanged(monkeypatch: pytest.MonkeyPatch, client_type: type) -> None:
    monkeypatch.setenv("PROOFLINE_TOKEN", TOKEN)
    client = client_type()
    assert client._api.token.get_secret_value() == TOKEN
