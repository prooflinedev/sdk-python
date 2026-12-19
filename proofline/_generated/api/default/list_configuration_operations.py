from http import HTTPStatus
from typing import Any, Literal
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.configuration_operation_list import ConfigurationOperationList
from ...models.problem import Problem
from ...types import UNSET, Response, Unset


def _get_kwargs(
    org_id: UUID,
    *,
    agent_access: Literal["apply"]
    | Literal["approval"]
    | Literal["console_only"]
    | None
    | Unset = UNSET,
    area: None | str | Unset = UNSET,
    subject: None | str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_agent_access: (
        Literal["apply"] | Literal["approval"] | Literal["console_only"] | None | Unset
    )
    if isinstance(agent_access, Unset):
        json_agent_access = UNSET
    else:
        json_agent_access = agent_access
    params["agent_access"] = json_agent_access

    json_area: None | str | Unset
    if isinstance(area, Unset):
        json_area = UNSET
    else:
        json_area = area
    params["area"] = json_area

    json_subject: None | str | Unset
    if isinstance(subject, Unset):
        json_subject = UNSET
    else:
        json_subject = subject
    params["subject"] = json_subject

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v2/orgs/{org_id}/config/operations".format(
            org_id=quote(str(org_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ConfigurationOperationList | Problem:
    if response.status_code == 200:
        response_200 = ConfigurationOperationList.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Problem.from_dict(response.json())

        return response_400

    if response.status_code == 404:
        response_404 = Problem.from_dict(response.json())

        return response_404

    if response.status_code == 503:
        response_503 = Problem.from_dict(response.json())

        return response_503

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ConfigurationOperationList | Problem]:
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
    agent_access: Literal["apply"]
    | Literal["approval"]
    | Literal["console_only"]
    | None
    | Unset = UNSET,
    area: None | str | Unset = UNSET,
    subject: None | str | Unset = UNSET,
) -> Response[ConfigurationOperationList | Problem]:
    """List configuration operations

     Lists the configuration catalog's operations, each with its area, subject, sensitivity, summary,
    route, parameters and how an agent reaches it: `apply` for an ordinary setting an agent applies,
    `approval` for a sensitive one an administrator approves, or `console_only` for one a person makes
    in the console. Filter by `area`, `subject` and `agent_access`; an unknown area or subject is
    `invalid_request`. Private-beta operations appear only for an organization in the beta. Reads no
    configuration value and starts no work. An organization outside the token is `not_found`.

    Args:
        org_id (UUID):
        agent_access (Literal['apply'] | Literal['approval'] | Literal['console_only'] | None |
            Unset): Only operations an agent reaches this way: `apply` for those it
             applies itself, `approval` for those an administrator approves, or
             `console_only` for those a person makes in the Proofline console.
        area (None | str | Unset): Only operations in this area, such as
            `REPOSITORY_REVIEW_SETTINGS`.
        subject (None | str | Unset): Only operations about this subject: `organization`,
            `environment`,
             `repository`, `person` or `review`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ConfigurationOperationList | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        agent_access=agent_access,
        area=area,
        subject=subject,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
    agent_access: Literal["apply"]
    | Literal["approval"]
    | Literal["console_only"]
    | None
    | Unset = UNSET,
    area: None | str | Unset = UNSET,
    subject: None | str | Unset = UNSET,
) -> ConfigurationOperationList | Problem | None:
    """List configuration operations

     Lists the configuration catalog's operations, each with its area, subject, sensitivity, summary,
    route, parameters and how an agent reaches it: `apply` for an ordinary setting an agent applies,
    `approval` for a sensitive one an administrator approves, or `console_only` for one a person makes
    in the console. Filter by `area`, `subject` and `agent_access`; an unknown area or subject is
    `invalid_request`. Private-beta operations appear only for an organization in the beta. Reads no
    configuration value and starts no work. An organization outside the token is `not_found`.

    Args:
        org_id (UUID):
        agent_access (Literal['apply'] | Literal['approval'] | Literal['console_only'] | None |
            Unset): Only operations an agent reaches this way: `apply` for those it
             applies itself, `approval` for those an administrator approves, or
             `console_only` for those a person makes in the Proofline console.
        area (None | str | Unset): Only operations in this area, such as
            `REPOSITORY_REVIEW_SETTINGS`.
        subject (None | str | Unset): Only operations about this subject: `organization`,
            `environment`,
             `repository`, `person` or `review`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ConfigurationOperationList | Problem
    """

    return sync_detailed(
        org_id=org_id,
        client=client,
        agent_access=agent_access,
        area=area,
        subject=subject,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
    agent_access: Literal["apply"]
    | Literal["approval"]
    | Literal["console_only"]
    | None
    | Unset = UNSET,
    area: None | str | Unset = UNSET,
    subject: None | str | Unset = UNSET,
) -> Response[ConfigurationOperationList | Problem]:
    """List configuration operations

     Lists the configuration catalog's operations, each with its area, subject, sensitivity, summary,
    route, parameters and how an agent reaches it: `apply` for an ordinary setting an agent applies,
    `approval` for a sensitive one an administrator approves, or `console_only` for one a person makes
    in the console. Filter by `area`, `subject` and `agent_access`; an unknown area or subject is
    `invalid_request`. Private-beta operations appear only for an organization in the beta. Reads no
    configuration value and starts no work. An organization outside the token is `not_found`.

    Args:
        org_id (UUID):
        agent_access (Literal['apply'] | Literal['approval'] | Literal['console_only'] | None |
            Unset): Only operations an agent reaches this way: `apply` for those it
             applies itself, `approval` for those an administrator approves, or
             `console_only` for those a person makes in the Proofline console.
        area (None | str | Unset): Only operations in this area, such as
            `REPOSITORY_REVIEW_SETTINGS`.
        subject (None | str | Unset): Only operations about this subject: `organization`,
            `environment`,
             `repository`, `person` or `review`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ConfigurationOperationList | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        agent_access=agent_access,
        area=area,
        subject=subject,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
    agent_access: Literal["apply"]
    | Literal["approval"]
    | Literal["console_only"]
    | None
    | Unset = UNSET,
    area: None | str | Unset = UNSET,
    subject: None | str | Unset = UNSET,
) -> ConfigurationOperationList | Problem | None:
    """List configuration operations

     Lists the configuration catalog's operations, each with its area, subject, sensitivity, summary,
    route, parameters and how an agent reaches it: `apply` for an ordinary setting an agent applies,
    `approval` for a sensitive one an administrator approves, or `console_only` for one a person makes
    in the console. Filter by `area`, `subject` and `agent_access`; an unknown area or subject is
    `invalid_request`. Private-beta operations appear only for an organization in the beta. Reads no
    configuration value and starts no work. An organization outside the token is `not_found`.

    Args:
        org_id (UUID):
        agent_access (Literal['apply'] | Literal['approval'] | Literal['console_only'] | None |
            Unset): Only operations an agent reaches this way: `apply` for those it
             applies itself, `approval` for those an administrator approves, or
             `console_only` for those a person makes in the Proofline console.
        area (None | str | Unset): Only operations in this area, such as
            `REPOSITORY_REVIEW_SETTINGS`.
        subject (None | str | Unset): Only operations about this subject: `organization`,
            `environment`,
             `repository`, `person` or `review`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ConfigurationOperationList | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            client=client,
            agent_access=agent_access,
            area=area,
            subject=subject,
        )
    ).parsed
