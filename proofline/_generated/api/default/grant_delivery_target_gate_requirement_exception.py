from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.gate_requirement_exception import GateRequirementException
from ...models.grant_gate_requirement_exception import GrantGateRequirementException
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    env_id: UUID,
    target_id: UUID,
    entry_id: UUID,
    *,
    body: GrantGateRequirementException,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v2/orgs/{org_id}/environments/{env_id}/delivery-targets/{target_id}/gate-requirements/{entry_id}/exceptions".format(
            org_id=quote(str(org_id), safe=""),
            env_id=quote(str(env_id), safe=""),
            target_id=quote(str(target_id), safe=""),
            entry_id=quote(str(entry_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> GateRequirementException | Problem:
    if response.status_code == 200:
        response_200 = GateRequirementException.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[GateRequirementException | Problem]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org_id: UUID,
    env_id: UUID,
    target_id: UUID,
    entry_id: UUID,
    *,
    client: AuthenticatedClient,
    body: GrantGateRequirementException,
) -> Response[GateRequirementException | Problem]:
    """Grant a delivery target gate requirement exception

     Grant a commit-scoped or dated exception for a confirmed gate requirement. Requires a full browser
    session for a repository writer on GitHub or a root group Owner on GitLab.

    Args:
        org_id (UUID):
        env_id (UUID):
        target_id (UUID):
        entry_id (UUID):
        body (GrantGateRequirementException): A request to except one entry: a reason, and either
            the commit or the
             end.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GateRequirementException | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        env_id=env_id,
        target_id=target_id,
        entry_id=entry_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    env_id: UUID,
    target_id: UUID,
    entry_id: UUID,
    *,
    client: AuthenticatedClient,
    body: GrantGateRequirementException,
) -> GateRequirementException | Problem | None:
    """Grant a delivery target gate requirement exception

     Grant a commit-scoped or dated exception for a confirmed gate requirement. Requires a full browser
    session for a repository writer on GitHub or a root group Owner on GitLab.

    Args:
        org_id (UUID):
        env_id (UUID):
        target_id (UUID):
        entry_id (UUID):
        body (GrantGateRequirementException): A request to except one entry: a reason, and either
            the commit or the
             end.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GateRequirementException | Problem
    """

    return sync_detailed(
        org_id=org_id,
        env_id=env_id,
        target_id=target_id,
        entry_id=entry_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    env_id: UUID,
    target_id: UUID,
    entry_id: UUID,
    *,
    client: AuthenticatedClient,
    body: GrantGateRequirementException,
) -> Response[GateRequirementException | Problem]:
    """Grant a delivery target gate requirement exception

     Grant a commit-scoped or dated exception for a confirmed gate requirement. Requires a full browser
    session for a repository writer on GitHub or a root group Owner on GitLab.

    Args:
        org_id (UUID):
        env_id (UUID):
        target_id (UUID):
        entry_id (UUID):
        body (GrantGateRequirementException): A request to except one entry: a reason, and either
            the commit or the
             end.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GateRequirementException | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        env_id=env_id,
        target_id=target_id,
        entry_id=entry_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    env_id: UUID,
    target_id: UUID,
    entry_id: UUID,
    *,
    client: AuthenticatedClient,
    body: GrantGateRequirementException,
) -> GateRequirementException | Problem | None:
    """Grant a delivery target gate requirement exception

     Grant a commit-scoped or dated exception for a confirmed gate requirement. Requires a full browser
    session for a repository writer on GitHub or a root group Owner on GitLab.

    Args:
        org_id (UUID):
        env_id (UUID):
        target_id (UUID):
        entry_id (UUID):
        body (GrantGateRequirementException): A request to except one entry: a reason, and either
            the commit or the
             end.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GateRequirementException | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            env_id=env_id,
            target_id=target_id,
            entry_id=entry_id,
            client=client,
            body=body,
        )
    ).parsed
