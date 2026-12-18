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

     Lists the setup gaps that a person can close to get the organization's first GitHub pull request or
    GitLab merge request reviewed. For GitLab, this read returns only the gaps. Each gap gives its code,
    organization or repository scope, explanation and repair command. An empty list does not confirm a
    completed review. Proofline's own waits, such as a running repository import, raise no gap. Use the
    full onboarding snapshot for the GitLab connection and first-review progress. This read requires
    organization-wide `org:read` access, refuses repository-restricted tokens and returns `not_found`
    for an organization outside the token. It changes nothing and starts no work.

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

     Lists the setup gaps that a person can close to get the organization's first GitHub pull request or
    GitLab merge request reviewed. For GitLab, this read returns only the gaps. Each gap gives its code,
    organization or repository scope, explanation and repair command. An empty list does not confirm a
    completed review. Proofline's own waits, such as a running repository import, raise no gap. Use the
    full onboarding snapshot for the GitLab connection and first-review progress. This read requires
    organization-wide `org:read` access, refuses repository-restricted tokens and returns `not_found`
    for an organization outside the token. It changes nothing and starts no work.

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

     Lists the setup gaps that a person can close to get the organization's first GitHub pull request or
    GitLab merge request reviewed. For GitLab, this read returns only the gaps. Each gap gives its code,
    organization or repository scope, explanation and repair command. An empty list does not confirm a
    completed review. Proofline's own waits, such as a running repository import, raise no gap. Use the
    full onboarding snapshot for the GitLab connection and first-review progress. This read requires
    organization-wide `org:read` access, refuses repository-restricted tokens and returns `not_found`
    for an organization outside the token. It changes nothing and starts no work.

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

     Lists the setup gaps that a person can close to get the organization's first GitHub pull request or
    GitLab merge request reviewed. For GitLab, this read returns only the gaps. Each gap gives its code,
    organization or repository scope, explanation and repair command. An empty list does not confirm a
    completed review. Proofline's own waits, such as a running repository import, raise no gap. Use the
    full onboarding snapshot for the GitLab connection and first-review progress. This read requires
    organization-wide `org:read` access, refuses repository-restricted tokens and returns `not_found`
    for an organization outside the token. It changes nothing and starts no work.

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
