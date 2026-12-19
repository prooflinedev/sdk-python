from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.end_gate_requirement_exception import EndGateRequirementException
from ...models.gate_requirement_exception import GateRequirementException
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    env_id: UUID,
    target_id: UUID,
    entry_id: UUID,
    exception_id: UUID,
    *,
    body: EndGateRequirementException,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v2/orgs/{org_id}/environments/{env_id}/delivery-targets/{target_id}/gate-requirements/{entry_id}/exceptions/{exception_id}/end".format(
            org_id=quote(str(org_id), safe=""),
            env_id=quote(str(env_id), safe=""),
            target_id=quote(str(target_id), safe=""),
            entry_id=quote(str(entry_id), safe=""),
            exception_id=quote(str(exception_id), safe=""),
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
    exception_id: UUID,
    *,
    client: AuthenticatedClient,
    body: EndGateRequirementException,
) -> Response[GateRequirementException | Problem]:
    """End a delivery target gate requirement exception

     End an active gate requirement exception before it expires or is used. Requires a full browser
    session for a repository writer on GitHub or a root group Owner on GitLab.

    Args:
        org_id (UUID):
        env_id (UUID):
        target_id (UUID):
        entry_id (UUID):
        exception_id (UUID):
        body (EndGateRequirementException): A request to end an exception that can still apply,
            with a reason.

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
        exception_id=exception_id,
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
    exception_id: UUID,
    *,
    client: AuthenticatedClient,
    body: EndGateRequirementException,
) -> GateRequirementException | Problem | None:
    """End a delivery target gate requirement exception

     End an active gate requirement exception before it expires or is used. Requires a full browser
    session for a repository writer on GitHub or a root group Owner on GitLab.

    Args:
        org_id (UUID):
        env_id (UUID):
        target_id (UUID):
        entry_id (UUID):
        exception_id (UUID):
        body (EndGateRequirementException): A request to end an exception that can still apply,
            with a reason.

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
        exception_id=exception_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    env_id: UUID,
    target_id: UUID,
    entry_id: UUID,
    exception_id: UUID,
    *,
    client: AuthenticatedClient,
    body: EndGateRequirementException,
) -> Response[GateRequirementException | Problem]:
    """End a delivery target gate requirement exception

     End an active gate requirement exception before it expires or is used. Requires a full browser
    session for a repository writer on GitHub or a root group Owner on GitLab.

    Args:
        org_id (UUID):
        env_id (UUID):
        target_id (UUID):
        entry_id (UUID):
        exception_id (UUID):
        body (EndGateRequirementException): A request to end an exception that can still apply,
            with a reason.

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
        exception_id=exception_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    env_id: UUID,
    target_id: UUID,
    entry_id: UUID,
    exception_id: UUID,
    *,
    client: AuthenticatedClient,
    body: EndGateRequirementException,
) -> GateRequirementException | Problem | None:
    """End a delivery target gate requirement exception

     End an active gate requirement exception before it expires or is used. Requires a full browser
    session for a repository writer on GitHub or a root group Owner on GitLab.

    Args:
        org_id (UUID):
        env_id (UUID):
        target_id (UUID):
        entry_id (UUID):
        exception_id (UUID):
        body (EndGateRequirementException): A request to end an exception that can still apply,
            with a reason.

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
            exception_id=exception_id,
            client=client,
            body=body,
        )
    ).parsed
