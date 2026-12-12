from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.active_security_policy import ActiveSecurityPolicy
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    org_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v2/orgs/{org_id}/security-policy".format(
            org_id=quote(str(org_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ActiveSecurityPolicy | Problem:
    if response.status_code == 200:
        response_200 = ActiveSecurityPolicy.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ActiveSecurityPolicy | Problem]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[ActiveSecurityPolicy | Problem]:
    """Read the active security policy revision

     Returns the security policy revision that new reviews capture: its ID, revision number, criteria
    version, criteria, digest and write time, with the administrator's reason as untrusted text.
    `active` is null while the organization has stated no revision. Earlier revisions and the author are
    not returned. A bearer needs org:read. Reads only.

    Args:
        org_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ActiveSecurityPolicy | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
) -> ActiveSecurityPolicy | Problem | None:
    """Read the active security policy revision

     Returns the security policy revision that new reviews capture: its ID, revision number, criteria
    version, criteria, digest and write time, with the administrator's reason as untrusted text.
    `active` is null while the organization has stated no revision. Earlier revisions and the author are
    not returned. A bearer needs org:read. Reads only.

    Args:
        org_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ActiveSecurityPolicy | Problem
    """

    return sync_detailed(
        org_id=org_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[ActiveSecurityPolicy | Problem]:
    """Read the active security policy revision

     Returns the security policy revision that new reviews capture: its ID, revision number, criteria
    version, criteria, digest and write time, with the administrator's reason as untrusted text.
    `active` is null while the organization has stated no revision. Earlier revisions and the author are
    not returned. A bearer needs org:read. Reads only.

    Args:
        org_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ActiveSecurityPolicy | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
) -> ActiveSecurityPolicy | Problem | None:
    """Read the active security policy revision

     Returns the security policy revision that new reviews capture: its ID, revision number, criteria
    version, criteria, digest and write time, with the administrator's reason as untrusted text.
    `active` is null while the organization has stated no revision. Earlier revisions and the author are
    not returned. A bearer needs org:read. Reads only.

    Args:
        org_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ActiveSecurityPolicy | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            client=client,
        )
    ).parsed
