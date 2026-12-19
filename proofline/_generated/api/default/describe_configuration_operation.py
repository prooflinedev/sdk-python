from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.configuration_operation_description import ConfigurationOperationDescription
from ...models.describe_configuration_operation_map_of_string import (
    DescribeConfigurationOperationMapOfString,
)
from ...models.problem import Problem
from ...types import UNSET, Response, Unset


def _get_kwargs(
    org_id: UUID,
    operation: str,
    *,
    parameters: DescribeConfigurationOperationMapOfString | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_parameters: dict[str, Any] | Unset = UNSET
    if not isinstance(parameters, Unset):
        json_parameters = parameters.to_dict()
    if not isinstance(json_parameters, Unset):
        params.update(json_parameters)

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v2/orgs/{org_id}/config/operations/{operation}".format(
            org_id=quote(str(org_id), safe=""),
            operation=quote(str(operation), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ConfigurationOperationDescription | Problem:
    if response.status_code == 200:
        response_200 = ConfigurationOperationDescription.from_dict(response.json())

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
) -> Response[ConfigurationOperationDescription | Problem]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org_id: UUID,
    operation: str,
    *,
    client: AuthenticatedClient,
    parameters: DescribeConfigurationOperationMapOfString | Unset = UNSET,
) -> Response[ConfigurationOperationDescription | Problem]:
    """Describe a configuration operation

     Returns one catalog operation's sensitivity, summary, route and input schema, with its current value
    and revision when the caller may read it. Send the parameters the list names for the operation as
    query pairs. An operation an agent cannot read returns `unreadable` in place of a value. A current
    value needs a CLI or MCP sign-in a person approved with `org:configure` and that person's access to
    the value; `org:read` alone is refused it. An unknown operation or parameter is `invalid_request`.
    Changes nothing and starts no work. An organization outside the token is `not_found`.

    Args:
        org_id (UUID):
        operation (str): A catalog operation name, as the list returns it.
        parameters (DescribeConfigurationOperationMapOfString | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ConfigurationOperationDescription | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        operation=operation,
        parameters=parameters,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    operation: str,
    *,
    client: AuthenticatedClient,
    parameters: DescribeConfigurationOperationMapOfString | Unset = UNSET,
) -> ConfigurationOperationDescription | Problem | None:
    """Describe a configuration operation

     Returns one catalog operation's sensitivity, summary, route and input schema, with its current value
    and revision when the caller may read it. Send the parameters the list names for the operation as
    query pairs. An operation an agent cannot read returns `unreadable` in place of a value. A current
    value needs a CLI or MCP sign-in a person approved with `org:configure` and that person's access to
    the value; `org:read` alone is refused it. An unknown operation or parameter is `invalid_request`.
    Changes nothing and starts no work. An organization outside the token is `not_found`.

    Args:
        org_id (UUID):
        operation (str): A catalog operation name, as the list returns it.
        parameters (DescribeConfigurationOperationMapOfString | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ConfigurationOperationDescription | Problem
    """

    return sync_detailed(
        org_id=org_id,
        operation=operation,
        client=client,
        parameters=parameters,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    operation: str,
    *,
    client: AuthenticatedClient,
    parameters: DescribeConfigurationOperationMapOfString | Unset = UNSET,
) -> Response[ConfigurationOperationDescription | Problem]:
    """Describe a configuration operation

     Returns one catalog operation's sensitivity, summary, route and input schema, with its current value
    and revision when the caller may read it. Send the parameters the list names for the operation as
    query pairs. An operation an agent cannot read returns `unreadable` in place of a value. A current
    value needs a CLI or MCP sign-in a person approved with `org:configure` and that person's access to
    the value; `org:read` alone is refused it. An unknown operation or parameter is `invalid_request`.
    Changes nothing and starts no work. An organization outside the token is `not_found`.

    Args:
        org_id (UUID):
        operation (str): A catalog operation name, as the list returns it.
        parameters (DescribeConfigurationOperationMapOfString | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ConfigurationOperationDescription | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        operation=operation,
        parameters=parameters,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    operation: str,
    *,
    client: AuthenticatedClient,
    parameters: DescribeConfigurationOperationMapOfString | Unset = UNSET,
) -> ConfigurationOperationDescription | Problem | None:
    """Describe a configuration operation

     Returns one catalog operation's sensitivity, summary, route and input schema, with its current value
    and revision when the caller may read it. Send the parameters the list names for the operation as
    query pairs. An operation an agent cannot read returns `unreadable` in place of a value. A current
    value needs a CLI or MCP sign-in a person approved with `org:configure` and that person's access to
    the value; `org:read` alone is refused it. An unknown operation or parameter is `invalid_request`.
    Changes nothing and starts no work. An organization outside the token is `not_found`.

    Args:
        org_id (UUID):
        operation (str): A catalog operation name, as the list returns it.
        parameters (DescribeConfigurationOperationMapOfString | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ConfigurationOperationDescription | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            operation=operation,
            client=client,
            parameters=parameters,
        )
    ).parsed
