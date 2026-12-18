from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.problem import Problem
from ...models.review_page import ReviewPage
from ...types import UNSET, Response, Unset


def _get_kwargs(
    org_id: UUID,
    repository_path: str,
    pull_request_number: int,
    *,
    attention: None | str | Unset = UNSET,
    audits: None | str | Unset = UNSET,
    author: None | str | Unset = UNSET,
    cursor: None | str | Unset = UNSET,
    environment: None | Unset | UUID = UNSET,
    exclude_status: None | str | Unset = UNSET,
    findings: None | str | Unset = UNSET,
    include_filters: bool | None | Unset = UNSET,
    kind: None | str | Unset = UNSET,
    limit: int | None | Unset = UNSET,
    merge_request_title: None | str | Unset = UNSET,
    query: None | str | Unset = UNSET,
    repository_query: None | Unset | UUID = UNSET,
    search: None | str | Unset = UNSET,
    status: None | str | Unset = UNSET,
    weekly_runs: bool | None | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_attention: None | str | Unset
    if isinstance(attention, Unset):
        json_attention = UNSET
    else:
        json_attention = attention
    params["attention"] = json_attention

    json_audits: None | str | Unset
    if isinstance(audits, Unset):
        json_audits = UNSET
    else:
        json_audits = audits
    params["audits"] = json_audits

    json_author: None | str | Unset
    if isinstance(author, Unset):
        json_author = UNSET
    else:
        json_author = author
    params["author"] = json_author

    json_cursor: None | str | Unset
    if isinstance(cursor, Unset):
        json_cursor = UNSET
    else:
        json_cursor = cursor
    params["cursor"] = json_cursor

    json_environment: None | str | Unset
    if isinstance(environment, Unset):
        json_environment = UNSET
    elif isinstance(environment, UUID):
        json_environment = str(environment)
    else:
        json_environment = environment
    params["environment"] = json_environment

    json_exclude_status: None | str | Unset
    if isinstance(exclude_status, Unset):
        json_exclude_status = UNSET
    else:
        json_exclude_status = exclude_status
    params["exclude_status"] = json_exclude_status

    json_findings: None | str | Unset
    if isinstance(findings, Unset):
        json_findings = UNSET
    else:
        json_findings = findings
    params["findings"] = json_findings

    json_include_filters: bool | None | Unset
    if isinstance(include_filters, Unset):
        json_include_filters = UNSET
    else:
        json_include_filters = include_filters
    params["include_filters"] = json_include_filters

    json_kind: None | str | Unset
    if isinstance(kind, Unset):
        json_kind = UNSET
    else:
        json_kind = kind
    params["kind"] = json_kind

    json_limit: int | None | Unset
    if isinstance(limit, Unset):
        json_limit = UNSET
    else:
        json_limit = limit
    params["limit"] = json_limit

    json_merge_request_title: None | str | Unset
    if isinstance(merge_request_title, Unset):
        json_merge_request_title = UNSET
    else:
        json_merge_request_title = merge_request_title
    params["merge_request_title"] = json_merge_request_title

    json_query: None | str | Unset
    if isinstance(query, Unset):
        json_query = UNSET
    else:
        json_query = query
    params["query"] = json_query

    json_repository_query: None | str | Unset
    if isinstance(repository_query, Unset):
        json_repository_query = UNSET
    elif isinstance(repository_query, UUID):
        json_repository_query = str(repository_query)
    else:
        json_repository_query = repository_query
    params["repository"] = json_repository_query

    json_search: None | str | Unset
    if isinstance(search, Unset):
        json_search = UNSET
    else:
        json_search = search
    params["search"] = json_search

    json_status: None | str | Unset
    if isinstance(status, Unset):
        json_status = UNSET
    else:
        json_status = status
    params["status"] = json_status

    json_weekly_runs: bool | None | Unset
    if isinstance(weekly_runs, Unset):
        json_weekly_runs = UNSET
    else:
        json_weekly_runs = weekly_runs
    params["weekly_runs"] = json_weekly_runs

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/organizations/{org_id}/reviews/pr/{repository_path}/{pull_request_number}".format(
            org_id=quote(str(org_id), safe=""),
            repository_path=quote(str(repository_path), safe=""),
            pull_request_number=quote(str(pull_request_number), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Problem | ReviewPage:
    if response.status_code == 200:
        response_200 = ReviewPage.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Problem | ReviewPage]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org_id: UUID,
    repository_path: str,
    pull_request_number: int,
    *,
    client: AuthenticatedClient,
    attention: None | str | Unset = UNSET,
    audits: None | str | Unset = UNSET,
    author: None | str | Unset = UNSET,
    cursor: None | str | Unset = UNSET,
    environment: None | Unset | UUID = UNSET,
    exclude_status: None | str | Unset = UNSET,
    findings: None | str | Unset = UNSET,
    include_filters: bool | None | Unset = UNSET,
    kind: None | str | Unset = UNSET,
    limit: int | None | Unset = UNSET,
    merge_request_title: None | str | Unset = UNSET,
    query: None | str | Unset = UNSET,
    repository_query: None | Unset | UUID = UNSET,
    search: None | str | Unset = UNSET,
    status: None | str | Unset = UNSET,
    weekly_runs: bool | None | Unset = UNSET,
) -> Response[Problem | ReviewPage]:
    """List a pull request's or merge request's review runs

     Lists the review runs of one pull request or merge request, addressed by repository name and pull
    request number or merge request IID.

    Args:
        org_id (UUID):
        repository_path (str): The repository's name without its owner, or a name it had before a
            rename.
        pull_request_number (int):
        attention (None | str | Unset): `needed` lists terminal reviews of open pull requests with
            active
             findings, FAILED/INCOMPLETE/STOPPED execution, or an earlier reviewed commit.
        audits (None | str | Unset): `audits=only` lists reviews with a repository audit report
            entry,
             including audits in progress. `audits=none` lists reviews without one.
             Use `kind=REVISION_SCAN&audits=none` for whole-repository reviews
             without an audit report entry.
        author (None | str | Unset): A GitHub user ID or
            `gitlab:<provider_host>:<provider_object_id>` from
             the author choice. Use `mine` for the signed-in person's own reviews.
        cursor (None | str | Unset):
        environment (None | Unset | UUID):
        exclude_status (None | str | Unset): One review status to leave out of the page before
            pagination, such as
             `EXCLUDED`. Accepts the same values as `status`.
        findings (None | str | Unset): `present` lists reviews with at least one finding; `none`
            lists reviews
             with no finding.
        include_filters (bool | None | Unset): `false` leaves the filter choices unread and
            answers `filters` with
             empty lists, for a caller that already holds them, such as one reading
             a further page. Defaults to `true`.
        kind (None | str | Unset): One review kind: `PULL_REQUEST`, `DEPLOYMENT`, `PATCH`,
            `COMMIT`,
             `FILES`, `MERGE_GROUP` or `REVISION_SCAN`. `REVISION_SCAN` selects
             whole-repository reviews.
        limit (int | None | Unset):
        merge_request_title (None | str | Unset): For merge request organizations. With
            kind=PULL_REQUEST, return up to eight latest reviews
             by merge request update time. Matches a literal title substring without
             regard to case. Accepts limit and include_filters, no pagination.
        query (None | str | Unset): Qualifiers, quoted values, AND/OR, groups and minus
            exclusions.
             Search for `author:@me` or `author:"gitlab:<provider_host>:<provider_object_id>"`.
             Use `type:scan` in the query or set `kind=REVISION_SCAN` to list
             whole-repository reviews you can access, including retained reviews.
        repository_query (None | Unset | UUID):
        search (None | str | Unset):
        status (None | str | Unset): One review status: `PENDING`, `RUNNING`, `COMPLETED`,
            `INCOMPLETE`,
             `FAILED`, `SUPERSEDED`, `STOPPED` or `EXCLUDED`.
        weekly_runs (bool | None | Unset): Count runs and environment checks as the organization's
            weekly digest
             does: list every run rather than each pull request's latest, and read a
             completed review with an incomplete non-shadow environment check as
             incomplete. The other filters apply as usual; the list
             reads stored reviews and builds or sends no digest.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | ReviewPage]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        repository_path=repository_path,
        pull_request_number=pull_request_number,
        attention=attention,
        audits=audits,
        author=author,
        cursor=cursor,
        environment=environment,
        exclude_status=exclude_status,
        findings=findings,
        include_filters=include_filters,
        kind=kind,
        limit=limit,
        merge_request_title=merge_request_title,
        query=query,
        repository_query=repository_query,
        search=search,
        status=status,
        weekly_runs=weekly_runs,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    repository_path: str,
    pull_request_number: int,
    *,
    client: AuthenticatedClient,
    attention: None | str | Unset = UNSET,
    audits: None | str | Unset = UNSET,
    author: None | str | Unset = UNSET,
    cursor: None | str | Unset = UNSET,
    environment: None | Unset | UUID = UNSET,
    exclude_status: None | str | Unset = UNSET,
    findings: None | str | Unset = UNSET,
    include_filters: bool | None | Unset = UNSET,
    kind: None | str | Unset = UNSET,
    limit: int | None | Unset = UNSET,
    merge_request_title: None | str | Unset = UNSET,
    query: None | str | Unset = UNSET,
    repository_query: None | Unset | UUID = UNSET,
    search: None | str | Unset = UNSET,
    status: None | str | Unset = UNSET,
    weekly_runs: bool | None | Unset = UNSET,
) -> Problem | ReviewPage | None:
    """List a pull request's or merge request's review runs

     Lists the review runs of one pull request or merge request, addressed by repository name and pull
    request number or merge request IID.

    Args:
        org_id (UUID):
        repository_path (str): The repository's name without its owner, or a name it had before a
            rename.
        pull_request_number (int):
        attention (None | str | Unset): `needed` lists terminal reviews of open pull requests with
            active
             findings, FAILED/INCOMPLETE/STOPPED execution, or an earlier reviewed commit.
        audits (None | str | Unset): `audits=only` lists reviews with a repository audit report
            entry,
             including audits in progress. `audits=none` lists reviews without one.
             Use `kind=REVISION_SCAN&audits=none` for whole-repository reviews
             without an audit report entry.
        author (None | str | Unset): A GitHub user ID or
            `gitlab:<provider_host>:<provider_object_id>` from
             the author choice. Use `mine` for the signed-in person's own reviews.
        cursor (None | str | Unset):
        environment (None | Unset | UUID):
        exclude_status (None | str | Unset): One review status to leave out of the page before
            pagination, such as
             `EXCLUDED`. Accepts the same values as `status`.
        findings (None | str | Unset): `present` lists reviews with at least one finding; `none`
            lists reviews
             with no finding.
        include_filters (bool | None | Unset): `false` leaves the filter choices unread and
            answers `filters` with
             empty lists, for a caller that already holds them, such as one reading
             a further page. Defaults to `true`.
        kind (None | str | Unset): One review kind: `PULL_REQUEST`, `DEPLOYMENT`, `PATCH`,
            `COMMIT`,
             `FILES`, `MERGE_GROUP` or `REVISION_SCAN`. `REVISION_SCAN` selects
             whole-repository reviews.
        limit (int | None | Unset):
        merge_request_title (None | str | Unset): For merge request organizations. With
            kind=PULL_REQUEST, return up to eight latest reviews
             by merge request update time. Matches a literal title substring without
             regard to case. Accepts limit and include_filters, no pagination.
        query (None | str | Unset): Qualifiers, quoted values, AND/OR, groups and minus
            exclusions.
             Search for `author:@me` or `author:"gitlab:<provider_host>:<provider_object_id>"`.
             Use `type:scan` in the query or set `kind=REVISION_SCAN` to list
             whole-repository reviews you can access, including retained reviews.
        repository_query (None | Unset | UUID):
        search (None | str | Unset):
        status (None | str | Unset): One review status: `PENDING`, `RUNNING`, `COMPLETED`,
            `INCOMPLETE`,
             `FAILED`, `SUPERSEDED`, `STOPPED` or `EXCLUDED`.
        weekly_runs (bool | None | Unset): Count runs and environment checks as the organization's
            weekly digest
             does: list every run rather than each pull request's latest, and read a
             completed review with an incomplete non-shadow environment check as
             incomplete. The other filters apply as usual; the list
             reads stored reviews and builds or sends no digest.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | ReviewPage
    """

    return sync_detailed(
        org_id=org_id,
        repository_path=repository_path,
        pull_request_number=pull_request_number,
        client=client,
        attention=attention,
        audits=audits,
        author=author,
        cursor=cursor,
        environment=environment,
        exclude_status=exclude_status,
        findings=findings,
        include_filters=include_filters,
        kind=kind,
        limit=limit,
        merge_request_title=merge_request_title,
        query=query,
        repository_query=repository_query,
        search=search,
        status=status,
        weekly_runs=weekly_runs,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    repository_path: str,
    pull_request_number: int,
    *,
    client: AuthenticatedClient,
    attention: None | str | Unset = UNSET,
    audits: None | str | Unset = UNSET,
    author: None | str | Unset = UNSET,
    cursor: None | str | Unset = UNSET,
    environment: None | Unset | UUID = UNSET,
    exclude_status: None | str | Unset = UNSET,
    findings: None | str | Unset = UNSET,
    include_filters: bool | None | Unset = UNSET,
    kind: None | str | Unset = UNSET,
    limit: int | None | Unset = UNSET,
    merge_request_title: None | str | Unset = UNSET,
    query: None | str | Unset = UNSET,
    repository_query: None | Unset | UUID = UNSET,
    search: None | str | Unset = UNSET,
    status: None | str | Unset = UNSET,
    weekly_runs: bool | None | Unset = UNSET,
) -> Response[Problem | ReviewPage]:
    """List a pull request's or merge request's review runs

     Lists the review runs of one pull request or merge request, addressed by repository name and pull
    request number or merge request IID.

    Args:
        org_id (UUID):
        repository_path (str): The repository's name without its owner, or a name it had before a
            rename.
        pull_request_number (int):
        attention (None | str | Unset): `needed` lists terminal reviews of open pull requests with
            active
             findings, FAILED/INCOMPLETE/STOPPED execution, or an earlier reviewed commit.
        audits (None | str | Unset): `audits=only` lists reviews with a repository audit report
            entry,
             including audits in progress. `audits=none` lists reviews without one.
             Use `kind=REVISION_SCAN&audits=none` for whole-repository reviews
             without an audit report entry.
        author (None | str | Unset): A GitHub user ID or
            `gitlab:<provider_host>:<provider_object_id>` from
             the author choice. Use `mine` for the signed-in person's own reviews.
        cursor (None | str | Unset):
        environment (None | Unset | UUID):
        exclude_status (None | str | Unset): One review status to leave out of the page before
            pagination, such as
             `EXCLUDED`. Accepts the same values as `status`.
        findings (None | str | Unset): `present` lists reviews with at least one finding; `none`
            lists reviews
             with no finding.
        include_filters (bool | None | Unset): `false` leaves the filter choices unread and
            answers `filters` with
             empty lists, for a caller that already holds them, such as one reading
             a further page. Defaults to `true`.
        kind (None | str | Unset): One review kind: `PULL_REQUEST`, `DEPLOYMENT`, `PATCH`,
            `COMMIT`,
             `FILES`, `MERGE_GROUP` or `REVISION_SCAN`. `REVISION_SCAN` selects
             whole-repository reviews.
        limit (int | None | Unset):
        merge_request_title (None | str | Unset): For merge request organizations. With
            kind=PULL_REQUEST, return up to eight latest reviews
             by merge request update time. Matches a literal title substring without
             regard to case. Accepts limit and include_filters, no pagination.
        query (None | str | Unset): Qualifiers, quoted values, AND/OR, groups and minus
            exclusions.
             Search for `author:@me` or `author:"gitlab:<provider_host>:<provider_object_id>"`.
             Use `type:scan` in the query or set `kind=REVISION_SCAN` to list
             whole-repository reviews you can access, including retained reviews.
        repository_query (None | Unset | UUID):
        search (None | str | Unset):
        status (None | str | Unset): One review status: `PENDING`, `RUNNING`, `COMPLETED`,
            `INCOMPLETE`,
             `FAILED`, `SUPERSEDED`, `STOPPED` or `EXCLUDED`.
        weekly_runs (bool | None | Unset): Count runs and environment checks as the organization's
            weekly digest
             does: list every run rather than each pull request's latest, and read a
             completed review with an incomplete non-shadow environment check as
             incomplete. The other filters apply as usual; the list
             reads stored reviews and builds or sends no digest.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | ReviewPage]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        repository_path=repository_path,
        pull_request_number=pull_request_number,
        attention=attention,
        audits=audits,
        author=author,
        cursor=cursor,
        environment=environment,
        exclude_status=exclude_status,
        findings=findings,
        include_filters=include_filters,
        kind=kind,
        limit=limit,
        merge_request_title=merge_request_title,
        query=query,
        repository_query=repository_query,
        search=search,
        status=status,
        weekly_runs=weekly_runs,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    repository_path: str,
    pull_request_number: int,
    *,
    client: AuthenticatedClient,
    attention: None | str | Unset = UNSET,
    audits: None | str | Unset = UNSET,
    author: None | str | Unset = UNSET,
    cursor: None | str | Unset = UNSET,
    environment: None | Unset | UUID = UNSET,
    exclude_status: None | str | Unset = UNSET,
    findings: None | str | Unset = UNSET,
    include_filters: bool | None | Unset = UNSET,
    kind: None | str | Unset = UNSET,
    limit: int | None | Unset = UNSET,
    merge_request_title: None | str | Unset = UNSET,
    query: None | str | Unset = UNSET,
    repository_query: None | Unset | UUID = UNSET,
    search: None | str | Unset = UNSET,
    status: None | str | Unset = UNSET,
    weekly_runs: bool | None | Unset = UNSET,
) -> Problem | ReviewPage | None:
    """List a pull request's or merge request's review runs

     Lists the review runs of one pull request or merge request, addressed by repository name and pull
    request number or merge request IID.

    Args:
        org_id (UUID):
        repository_path (str): The repository's name without its owner, or a name it had before a
            rename.
        pull_request_number (int):
        attention (None | str | Unset): `needed` lists terminal reviews of open pull requests with
            active
             findings, FAILED/INCOMPLETE/STOPPED execution, or an earlier reviewed commit.
        audits (None | str | Unset): `audits=only` lists reviews with a repository audit report
            entry,
             including audits in progress. `audits=none` lists reviews without one.
             Use `kind=REVISION_SCAN&audits=none` for whole-repository reviews
             without an audit report entry.
        author (None | str | Unset): A GitHub user ID or
            `gitlab:<provider_host>:<provider_object_id>` from
             the author choice. Use `mine` for the signed-in person's own reviews.
        cursor (None | str | Unset):
        environment (None | Unset | UUID):
        exclude_status (None | str | Unset): One review status to leave out of the page before
            pagination, such as
             `EXCLUDED`. Accepts the same values as `status`.
        findings (None | str | Unset): `present` lists reviews with at least one finding; `none`
            lists reviews
             with no finding.
        include_filters (bool | None | Unset): `false` leaves the filter choices unread and
            answers `filters` with
             empty lists, for a caller that already holds them, such as one reading
             a further page. Defaults to `true`.
        kind (None | str | Unset): One review kind: `PULL_REQUEST`, `DEPLOYMENT`, `PATCH`,
            `COMMIT`,
             `FILES`, `MERGE_GROUP` or `REVISION_SCAN`. `REVISION_SCAN` selects
             whole-repository reviews.
        limit (int | None | Unset):
        merge_request_title (None | str | Unset): For merge request organizations. With
            kind=PULL_REQUEST, return up to eight latest reviews
             by merge request update time. Matches a literal title substring without
             regard to case. Accepts limit and include_filters, no pagination.
        query (None | str | Unset): Qualifiers, quoted values, AND/OR, groups and minus
            exclusions.
             Search for `author:@me` or `author:"gitlab:<provider_host>:<provider_object_id>"`.
             Use `type:scan` in the query or set `kind=REVISION_SCAN` to list
             whole-repository reviews you can access, including retained reviews.
        repository_query (None | Unset | UUID):
        search (None | str | Unset):
        status (None | str | Unset): One review status: `PENDING`, `RUNNING`, `COMPLETED`,
            `INCOMPLETE`,
             `FAILED`, `SUPERSEDED`, `STOPPED` or `EXCLUDED`.
        weekly_runs (bool | None | Unset): Count runs and environment checks as the organization's
            weekly digest
             does: list every run rather than each pull request's latest, and read a
             completed review with an incomplete non-shadow environment check as
             incomplete. The other filters apply as usual; the list
             reads stored reviews and builds or sends no digest.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | ReviewPage
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            repository_path=repository_path,
            pull_request_number=pull_request_number,
            client=client,
            attention=attention,
            audits=audits,
            author=author,
            cursor=cursor,
            environment=environment,
            exclude_status=exclude_status,
            findings=findings,
            include_filters=include_filters,
            kind=kind,
            limit=limit,
            merge_request_title=merge_request_title,
            query=query,
            repository_query=repository_query,
            search=search,
            status=status,
            weekly_runs=weekly_runs,
        )
    ).parsed
