from __future__ import annotations

import pytest

from proofline import AsyncProoflineClient, ProoflineClient

from .fixtures import TOKEN

CLIENTS = pytest.mark.parametrize("client_type", [ProoflineClient, AsyncProoflineClient])


@CLIENTS
@pytest.mark.parametrize(
    ("origin", "message"),
    [
        (" https://proofline.sh", "starts or ends with whitespace"),
        ("https://proofline.sh\n", "starts or ends with whitespace"),
        ("https://proof line.sh", "contains whitespace or control characters"),
        ("proofline.sh", "needs a scheme"),
        ("https://", "has no host name"),
        ("https://user:password@proofline.sh", "must not contain a username or password"),
        ("https://proofline.sh?token=secret", "must not contain a query or fragment"),
        ("https://proofline.sh#section", "must not contain a query or fragment"),
        ("https://proofline.sh/api", "must be an origin without a path"),
        ("http://proofline.sh", "Use HTTPS"),
        ("http://localhost", "Use HTTPS"),
        ("ftp://proofline.sh", "must use https://"),
        ("https://proofline.sh:99999", "is not a valid URL"),
    ],
)
def test_invalid_base_url_names_the_problem(client_type: type, origin: str, message: str) -> None:
    with pytest.raises(ValueError, match=message) as raised:
        client_type(TOKEN, base_url=origin)
    assert "password" not in str(raised.value).replace("username or password", "")
    assert "secret" not in str(raised.value)


@CLIENTS
@pytest.mark.parametrize(
    "origin",
    ["https://proofline.sh", "https://proofline.sh/", "http://127.0.0.1:8080", "http://[::1]:8080"],
)
def test_valid_base_url_is_accepted(client_type: type, origin: str) -> None:
    client_type(TOKEN, base_url=origin)
