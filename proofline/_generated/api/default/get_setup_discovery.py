from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.problem import Problem
from ...models.setup_discovery import SetupDiscovery
from ...types import UNSET, Response, Unset


def _get_kwargs(
    org_id: UUID,
    *,
    query: None | str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_query: None | str | Unset
    if isinstance(query, Unset):
        json_query = UNSET
    else:
        json_query = query
    params["query"] = json_query

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v2/orgs/{org_id}/setup/discovery".format(
            org_id=quote(str(org_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Problem | SetupDiscovery:
    if response.status_code == 200:
        response_200 = SetupDiscovery.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Problem | SetupDiscovery]:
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
    query: None | str | Unset = UNSET,
) -> Response[Problem | SetupDiscovery]:
    """Read discovered environments

     Read what Proofline already found in the repositories the approving administrator can read: GitHub
    Environments and GitLab environments, deploy triggers, AWS accounts and regions, and EKS and GKE
    clusters. Each environment carries its source and when it was first seen; every other fact carries
    the commit and time of its scan. A null list was not recorded by that scan, so request a rescan.
    Discovery suggests environments and proves no cloud resource exists. Omit query or supply 1 to 100
    characters after trimming to match repository paths. Returns at most 50 repositories and reports
    whether more matched. Text under untrusted_text is provider data. Reading starts no scan. Requires
    setup:write for all repositories and the approving administrator’s active browser session.

    Args:
        org_id (UUID):
        query (None | str | Unset): Only repositories whose path contains this text, ignoring
            case.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | SetupDiscovery]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        query=query,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
    query: None | str | Unset = UNSET,
) -> Problem | SetupDiscovery | None:
    """Read discovered environments

     Read what Proofline already found in the repositories the approving administrator can read: GitHub
    Environments and GitLab environments, deploy triggers, AWS accounts and regions, and EKS and GKE
    clusters. Each environment carries its source and when it was first seen; every other fact carries
    the commit and time of its scan. A null list was not recorded by that scan, so request a rescan.
    Discovery suggests environments and proves no cloud resource exists. Omit query or supply 1 to 100
    characters after trimming to match repository paths. Returns at most 50 repositories and reports
    whether more matched. Text under untrusted_text is provider data. Reading starts no scan. Requires
    setup:write for all repositories and the approving administrator’s active browser session.

    Args:
        org_id (UUID):
        query (None | str | Unset): Only repositories whose path contains this text, ignoring
            case.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | SetupDiscovery
    """

    return sync_detailed(
        org_id=org_id,
        client=client,
        query=query,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
    query: None | str | Unset = UNSET,
) -> Response[Problem | SetupDiscovery]:
    """Read discovered environments

     Read what Proofline already found in the repositories the approving administrator can read: GitHub
    Environments and GitLab environments, deploy triggers, AWS accounts and regions, and EKS and GKE
    clusters. Each environment carries its source and when it was first seen; every other fact carries
    the commit and time of its scan. A null list was not recorded by that scan, so request a rescan.
    Discovery suggests environments and proves no cloud resource exists. Omit query or supply 1 to 100
    characters after trimming to match repository paths. Returns at most 50 repositories and reports
    whether more matched. Text under untrusted_text is provider data. Reading starts no scan. Requires
    setup:write for all repositories and the approving administrator’s active browser session.

    Args:
        org_id (UUID):
        query (None | str | Unset): Only repositories whose path contains this text, ignoring
            case.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | SetupDiscovery]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        query=query,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
    query: None | str | Unset = UNSET,
) -> Problem | SetupDiscovery | None:
    """Read discovered environments

     Read what Proofline already found in the repositories the approving administrator can read: GitHub
    Environments and GitLab environments, deploy triggers, AWS accounts and regions, and EKS and GKE
    clusters. Each environment carries its source and when it was first seen; every other fact carries
    the commit and time of its scan. A null list was not recorded by that scan, so request a rescan.
    Discovery suggests environments and proves no cloud resource exists. Omit query or supply 1 to 100
    characters after trimming to match repository paths. Returns at most 50 repositories and reports
    whether more matched. Text under untrusted_text is provider data. Reading starts no scan. Requires
    setup:write for all repositories and the approving administrator’s active browser session.

    Args:
        org_id (UUID):
        query (None | str | Unset): Only repositories whose path contains this text, ignoring
            case.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | SetupDiscovery
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            client=client,
            query=query,
        )
    ).parsed
