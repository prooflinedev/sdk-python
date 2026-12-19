from http import HTTPStatus
from typing import Any

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.personal_service_notices import PersonalServiceNotices
from ...models.personal_service_notices_update import PersonalServiceNoticesUpdate
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    *,
    body: PersonalServiceNoticesUpdate,
    if_match: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["If-Match"] = if_match

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/v2/me/service-notices",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> PersonalServiceNotices | Problem:
    if response.status_code == 200:
        response_200 = PersonalServiceNotices.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[PersonalServiceNotices | Problem]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: PersonalServiceNoticesUpdate,
    if_match: str,
) -> Response[PersonalServiceNotices | Problem]:
    """Change your service notices choice

     Echo the displayed service wording version and the ETag from your read. Only the signed-in person
    may consent. Opt-in requires a verified delivery address and an active organization administrator
    role; withdrawal remains available if either ends.

    Args:
        if_match (str):
        body (PersonalServiceNoticesUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PersonalServiceNotices | Problem]
    """

    kwargs = _get_kwargs(
        body=body,
        if_match=if_match,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: PersonalServiceNoticesUpdate,
    if_match: str,
) -> PersonalServiceNotices | Problem | None:
    """Change your service notices choice

     Echo the displayed service wording version and the ETag from your read. Only the signed-in person
    may consent. Opt-in requires a verified delivery address and an active organization administrator
    role; withdrawal remains available if either ends.

    Args:
        if_match (str):
        body (PersonalServiceNoticesUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PersonalServiceNotices | Problem
    """

    return sync_detailed(
        client=client,
        body=body,
        if_match=if_match,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: PersonalServiceNoticesUpdate,
    if_match: str,
) -> Response[PersonalServiceNotices | Problem]:
    """Change your service notices choice

     Echo the displayed service wording version and the ETag from your read. Only the signed-in person
    may consent. Opt-in requires a verified delivery address and an active organization administrator
    role; withdrawal remains available if either ends.

    Args:
        if_match (str):
        body (PersonalServiceNoticesUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PersonalServiceNotices | Problem]
    """

    kwargs = _get_kwargs(
        body=body,
        if_match=if_match,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: PersonalServiceNoticesUpdate,
    if_match: str,
) -> PersonalServiceNotices | Problem | None:
    """Change your service notices choice

     Echo the displayed service wording version and the ETag from your read. Only the signed-in person
    may consent. Opt-in requires a verified delivery address and an active organization administrator
    role; withdrawal remains available if either ends.

    Args:
        if_match (str):
        body (PersonalServiceNoticesUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PersonalServiceNotices | Problem
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            if_match=if_match,
        )
    ).parsed
