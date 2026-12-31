from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.problem import Problem
from ...models.rescan_window import RescanWindow
from ...types import Response


def _get_kwargs(
    org_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v2/orgs/{org_id}/setup/discovery/rescan".format(
            org_id=quote(str(org_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Problem | RescanWindow:
    if response.status_code == 200:
        response_200 = RescanWindow.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Problem | RescanWindow]:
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
) -> Response[Problem | RescanWindow]:
    """Rescan for environments

     Scan the repositories the approving administrator can read again, as Rescan workflows does in the
    console. An organization may rescan once every 10 minutes, shared with the console. The response
    gives next_allowed_at; a refused request answers 429 with Retry-After. Read get_setup_discovery for
    progress and results. Requires setup:write for all repositories and a browser session that can
    manage environments and cloud trust.

    Args:
        org_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | RescanWindow]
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
) -> Problem | RescanWindow | None:
    """Rescan for environments

     Scan the repositories the approving administrator can read again, as Rescan workflows does in the
    console. An organization may rescan once every 10 minutes, shared with the console. The response
    gives next_allowed_at; a refused request answers 429 with Retry-After. Read get_setup_discovery for
    progress and results. Requires setup:write for all repositories and a browser session that can
    manage environments and cloud trust.

    Args:
        org_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | RescanWindow
    """

    return sync_detailed(
        org_id=org_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[Problem | RescanWindow]:
    """Rescan for environments

     Scan the repositories the approving administrator can read again, as Rescan workflows does in the
    console. An organization may rescan once every 10 minutes, shared with the console. The response
    gives next_allowed_at; a refused request answers 429 with Retry-After. Read get_setup_discovery for
    progress and results. Requires setup:write for all repositories and a browser session that can
    manage environments and cloud trust.

    Args:
        org_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | RescanWindow]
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
) -> Problem | RescanWindow | None:
    """Rescan for environments

     Scan the repositories the approving administrator can read again, as Rescan workflows does in the
    console. An organization may rescan once every 10 minutes, shared with the console. The response
    gives next_allowed_at; a refused request answers 429 with Retry-After. Read get_setup_discovery for
    progress and results. Requires setup:write for all repositories and a browser session that can
    manage environments and cloud trust.

    Args:
        org_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | RescanWindow
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            client=client,
        )
    ).parsed
