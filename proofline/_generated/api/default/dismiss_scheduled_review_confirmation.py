from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.dismissed_schedule_confirmation import DismissedScheduleConfirmation
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v2/orgs/{org_id}/scheduled-reviews/needs-confirmation/{id}".format(
            org_id=quote(str(org_id), safe=""),
            id=quote(str(id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> DismissedScheduleConfirmation | Problem:
    if response.status_code == 200:
        response_200 = DismissedScheduleConfirmation.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[DismissedScheduleConfirmation | Problem]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org_id: UUID,
    id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[DismissedScheduleConfirmation | Problem]:
    """Dismiss a schedule that needs confirmation

     Dismisses a stopped legacy schedule that needs confirmation. The reviews it started stay. Requires
    admission to the Scheduled scans private beta and a browser session of an organization
    administrator. Without admission, otherwise authorized callers receive HTTP 403 with
    `private_beta_required`. An organization administrator can open Settings → Workspace → General &
    Notifications → Private beta, select Show features in private beta if the list is collapsed, then
    select Request access for Scheduled scans. Listing scheduled reviews remains available without
    Scheduled scans admission.

    Args:
        org_id (UUID):
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DismissedScheduleConfirmation | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        id=id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    id: UUID,
    *,
    client: AuthenticatedClient,
) -> DismissedScheduleConfirmation | Problem | None:
    """Dismiss a schedule that needs confirmation

     Dismisses a stopped legacy schedule that needs confirmation. The reviews it started stay. Requires
    admission to the Scheduled scans private beta and a browser session of an organization
    administrator. Without admission, otherwise authorized callers receive HTTP 403 with
    `private_beta_required`. An organization administrator can open Settings → Workspace → General &
    Notifications → Private beta, select Show features in private beta if the list is collapsed, then
    select Request access for Scheduled scans. Listing scheduled reviews remains available without
    Scheduled scans admission.

    Args:
        org_id (UUID):
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DismissedScheduleConfirmation | Problem
    """

    return sync_detailed(
        org_id=org_id,
        id=id,
        client=client,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[DismissedScheduleConfirmation | Problem]:
    """Dismiss a schedule that needs confirmation

     Dismisses a stopped legacy schedule that needs confirmation. The reviews it started stay. Requires
    admission to the Scheduled scans private beta and a browser session of an organization
    administrator. Without admission, otherwise authorized callers receive HTTP 403 with
    `private_beta_required`. An organization administrator can open Settings → Workspace → General &
    Notifications → Private beta, select Show features in private beta if the list is collapsed, then
    select Request access for Scheduled scans. Listing scheduled reviews remains available without
    Scheduled scans admission.

    Args:
        org_id (UUID):
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DismissedScheduleConfirmation | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        id=id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    id: UUID,
    *,
    client: AuthenticatedClient,
) -> DismissedScheduleConfirmation | Problem | None:
    """Dismiss a schedule that needs confirmation

     Dismisses a stopped legacy schedule that needs confirmation. The reviews it started stay. Requires
    admission to the Scheduled scans private beta and a browser session of an organization
    administrator. Without admission, otherwise authorized callers receive HTTP 403 with
    `private_beta_required`. An organization administrator can open Settings → Workspace → General &
    Notifications → Private beta, select Show features in private beta if the list is collapsed, then
    select Request access for Scheduled scans. Listing scheduled reviews remains available without
    Scheduled scans admission.

    Args:
        org_id (UUID):
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DismissedScheduleConfirmation | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            id=id,
            client=client,
        )
    ).parsed
