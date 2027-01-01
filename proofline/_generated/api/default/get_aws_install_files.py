from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.aws_install_files import AwsInstallFiles
from ...models.problem import Problem
from ...types import UNSET, Response, Unset


def _get_kwargs(
    org_id: UUID,
    conn_id: UUID,
    *,
    account: str,
    boundary: str | Unset = "",
    installed: bool | Unset = False,
    inventory_regions: None | str | Unset = UNSET,
    profile: str | Unset = "",
    region: str,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["account"] = account

    params["boundary"] = boundary

    params["installed"] = installed

    json_inventory_regions: None | str | Unset
    if isinstance(inventory_regions, Unset):
        json_inventory_regions = UNSET
    else:
        json_inventory_regions = inventory_regions
    params["inventory_regions"] = json_inventory_regions

    params["profile"] = profile

    params["region"] = region

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v2/orgs/{org_id}/connections/aws/{conn_id}/install-files".format(
            org_id=quote(str(org_id), safe=""),
            conn_id=quote(str(conn_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AwsInstallFiles | Problem:
    if response.status_code == 200:
        response_200 = AwsInstallFiles.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[AwsInstallFiles | Problem]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org_id: UUID,
    conn_id: UUID,
    *,
    client: AuthenticatedClient,
    account: str,
    boundary: str | Unset = "",
    installed: bool | Unset = False,
    inventory_regions: None | str | Unset = UNSET,
    profile: str | Unset = "",
    region: str,
) -> Response[AwsInstallFiles | Problem]:
    """Render AWS connection installation files

     Returns CloudFormation, Terraform and a CloudFormation deploy command for the connection's read
    role. Pass every planned region in inventory_regions to include the inventory grant, and omit it
    only when the person declined the grant. Without the grant the connection works but no inventory is
    collected. To add a region, the grant or a permission boundary, call this again with every region
    and installed=true, then apply the result to the same role. No change is applied in AWS. Requires an
    organization-wide setup:write approval and cloud:connect, or a member's browser session.

    Args:
        org_id (UUID):
        conn_id (UUID):
        account (str):
        boundary (str | Unset):  Default: ''.
        installed (bool | Unset):  Default: False.
        inventory_regions (None | str | Unset): Omit to decline the inventory grant. Otherwise a
            comma-separated region list.
        profile (str | Unset):  Default: ''.
        region (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AwsInstallFiles | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        conn_id=conn_id,
        account=account,
        boundary=boundary,
        installed=installed,
        inventory_regions=inventory_regions,
        profile=profile,
        region=region,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    conn_id: UUID,
    *,
    client: AuthenticatedClient,
    account: str,
    boundary: str | Unset = "",
    installed: bool | Unset = False,
    inventory_regions: None | str | Unset = UNSET,
    profile: str | Unset = "",
    region: str,
) -> AwsInstallFiles | Problem | None:
    """Render AWS connection installation files

     Returns CloudFormation, Terraform and a CloudFormation deploy command for the connection's read
    role. Pass every planned region in inventory_regions to include the inventory grant, and omit it
    only when the person declined the grant. Without the grant the connection works but no inventory is
    collected. To add a region, the grant or a permission boundary, call this again with every region
    and installed=true, then apply the result to the same role. No change is applied in AWS. Requires an
    organization-wide setup:write approval and cloud:connect, or a member's browser session.

    Args:
        org_id (UUID):
        conn_id (UUID):
        account (str):
        boundary (str | Unset):  Default: ''.
        installed (bool | Unset):  Default: False.
        inventory_regions (None | str | Unset): Omit to decline the inventory grant. Otherwise a
            comma-separated region list.
        profile (str | Unset):  Default: ''.
        region (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AwsInstallFiles | Problem
    """

    return sync_detailed(
        org_id=org_id,
        conn_id=conn_id,
        client=client,
        account=account,
        boundary=boundary,
        installed=installed,
        inventory_regions=inventory_regions,
        profile=profile,
        region=region,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    conn_id: UUID,
    *,
    client: AuthenticatedClient,
    account: str,
    boundary: str | Unset = "",
    installed: bool | Unset = False,
    inventory_regions: None | str | Unset = UNSET,
    profile: str | Unset = "",
    region: str,
) -> Response[AwsInstallFiles | Problem]:
    """Render AWS connection installation files

     Returns CloudFormation, Terraform and a CloudFormation deploy command for the connection's read
    role. Pass every planned region in inventory_regions to include the inventory grant, and omit it
    only when the person declined the grant. Without the grant the connection works but no inventory is
    collected. To add a region, the grant or a permission boundary, call this again with every region
    and installed=true, then apply the result to the same role. No change is applied in AWS. Requires an
    organization-wide setup:write approval and cloud:connect, or a member's browser session.

    Args:
        org_id (UUID):
        conn_id (UUID):
        account (str):
        boundary (str | Unset):  Default: ''.
        installed (bool | Unset):  Default: False.
        inventory_regions (None | str | Unset): Omit to decline the inventory grant. Otherwise a
            comma-separated region list.
        profile (str | Unset):  Default: ''.
        region (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AwsInstallFiles | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        conn_id=conn_id,
        account=account,
        boundary=boundary,
        installed=installed,
        inventory_regions=inventory_regions,
        profile=profile,
        region=region,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    conn_id: UUID,
    *,
    client: AuthenticatedClient,
    account: str,
    boundary: str | Unset = "",
    installed: bool | Unset = False,
    inventory_regions: None | str | Unset = UNSET,
    profile: str | Unset = "",
    region: str,
) -> AwsInstallFiles | Problem | None:
    """Render AWS connection installation files

     Returns CloudFormation, Terraform and a CloudFormation deploy command for the connection's read
    role. Pass every planned region in inventory_regions to include the inventory grant, and omit it
    only when the person declined the grant. Without the grant the connection works but no inventory is
    collected. To add a region, the grant or a permission boundary, call this again with every region
    and installed=true, then apply the result to the same role. No change is applied in AWS. Requires an
    organization-wide setup:write approval and cloud:connect, or a member's browser session.

    Args:
        org_id (UUID):
        conn_id (UUID):
        account (str):
        boundary (str | Unset):  Default: ''.
        installed (bool | Unset):  Default: False.
        inventory_regions (None | str | Unset): Omit to decline the inventory grant. Otherwise a
            comma-separated region list.
        profile (str | Unset):  Default: ''.
        region (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AwsInstallFiles | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            conn_id=conn_id,
            client=client,
            account=account,
            boundary=boundary,
            installed=installed,
            inventory_regions=inventory_regions,
            profile=profile,
            region=region,
        )
    ).parsed
