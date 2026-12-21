from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.delegated_setup_status import DelegatedSetupStatus
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    org_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v2/orgs/{org_id}/setup/status".format(
            org_id=quote(str(org_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> DelegatedSetupStatus | Problem:
    if response.status_code == 200:
        response_200 = DelegatedSetupStatus.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[DelegatedSetupStatus | Problem]:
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
) -> Response[DelegatedSetupStatus | Problem]:
    """Read delegated setup progress and the next step

     Returns the setup revision, cursor, blockers, readiness, checklist, next action, console links and
    up to five open changes for the first review. Titles are masked, untrusted text. Requires an
    organization-wide setup:write grant and the live browser session of the administrator who approved
    it. This read changes nothing.

    Args:
        org_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DelegatedSetupStatus | Problem]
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
) -> DelegatedSetupStatus | Problem | None:
    """Read delegated setup progress and the next step

     Returns the setup revision, cursor, blockers, readiness, checklist, next action, console links and
    up to five open changes for the first review. Titles are masked, untrusted text. Requires an
    organization-wide setup:write grant and the live browser session of the administrator who approved
    it. This read changes nothing.

    Args:
        org_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DelegatedSetupStatus | Problem
    """

    return sync_detailed(
        org_id=org_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[DelegatedSetupStatus | Problem]:
    """Read delegated setup progress and the next step

     Returns the setup revision, cursor, blockers, readiness, checklist, next action, console links and
    up to five open changes for the first review. Titles are masked, untrusted text. Requires an
    organization-wide setup:write grant and the live browser session of the administrator who approved
    it. This read changes nothing.

    Args:
        org_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DelegatedSetupStatus | Problem]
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
) -> DelegatedSetupStatus | Problem | None:
    """Read delegated setup progress and the next step

     Returns the setup revision, cursor, blockers, readiness, checklist, next action, console links and
    up to five open changes for the first review. Titles are masked, untrusted text. Requires an
    organization-wide setup:write grant and the live browser session of the administrator who approved
    it. This read changes nothing.

    Args:
        org_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DelegatedSetupStatus | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            client=client,
        )
    ).parsed
