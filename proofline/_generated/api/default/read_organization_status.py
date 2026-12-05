from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.organization_setup_status import OrganizationSetupStatus
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    org_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v2/orgs/{org_id}/status".format(
            org_id=quote(str(org_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> OrganizationSetupStatus | Problem:
    if response.status_code == 200:
        response_200 = OrganizationSetupStatus.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[OrganizationSetupStatus | Problem]:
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
) -> Response[OrganizationSetupStatus | Problem]:
    """Get the setup status

     Returns the setup gaps that keep the organization from a reviewed pull request, each with its code,
    its organization or repository scope, a sentence and the command that closes it. An empty list means
    nothing is missing that a person can close; Proofline's own waits, such as a running repository
    import, raise no gap. A token restricted to some repositories is refused, because the gaps cover
    every repository. An organization outside the token is `not_found`. Reads only: it starts no work.

    Args:
        org_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[OrganizationSetupStatus | Problem]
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
) -> OrganizationSetupStatus | Problem | None:
    """Get the setup status

     Returns the setup gaps that keep the organization from a reviewed pull request, each with its code,
    its organization or repository scope, a sentence and the command that closes it. An empty list means
    nothing is missing that a person can close; Proofline's own waits, such as a running repository
    import, raise no gap. A token restricted to some repositories is refused, because the gaps cover
    every repository. An organization outside the token is `not_found`. Reads only: it starts no work.

    Args:
        org_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        OrganizationSetupStatus | Problem
    """

    return sync_detailed(
        org_id=org_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[OrganizationSetupStatus | Problem]:
    """Get the setup status

     Returns the setup gaps that keep the organization from a reviewed pull request, each with its code,
    its organization or repository scope, a sentence and the command that closes it. An empty list means
    nothing is missing that a person can close; Proofline's own waits, such as a running repository
    import, raise no gap. A token restricted to some repositories is refused, because the gaps cover
    every repository. An organization outside the token is `not_found`. Reads only: it starts no work.

    Args:
        org_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[OrganizationSetupStatus | Problem]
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
) -> OrganizationSetupStatus | Problem | None:
    """Get the setup status

     Returns the setup gaps that keep the organization from a reviewed pull request, each with its code,
    its organization or repository scope, a sentence and the command that closes it. An empty list means
    nothing is missing that a person can close; Proofline's own waits, such as a running repository
    import, raise no gap. A token restricted to some repositories is refused, because the gaps cover
    every repository. An organization outside the token is `not_found`. Reads only: it starts no work.

    Args:
        org_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        OrganizationSetupStatus | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            client=client,
        )
    ).parsed
