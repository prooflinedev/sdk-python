# proofline-sdk

`proofline-sdk` provides typed synchronous (`ProoflineClient`) and asynchronous (`AsyncProoflineClient`) Python clients for the [Proofline](https://proofline.sh) review API. The clients read and request reviews with a scoped API token, and include pagination, waiting for a review, retries, and typed errors. The import package is `proofline`. Python 3.11 or newer is required.

This repository is the published distribution of the Proofline Python SDK. The public OpenAPI contract in `openapi.public.json` generates the client and models in `proofline/_generated/`. [Open an issue](https://github.com/prooflinedev/sdk-python/issues) for changes to the OpenAPI contract, generated code, or workflows. Pull requests are welcome for the hand-written client in `proofline/client.py`, transport and helpers outside `proofline/_generated/`, and tests in `tests/`.

## Installation and authentication

```sh
pip install proofline-sdk
```

```python
import os
from proofline import ProoflineClient

with ProoflineClient(os.environ["PROOFLINE_TOKEN"]) as client:
    ...
```

When no token is passed, the clients read `PROOFLINE_TOKEN` from the environment, keep the token in memory, and redact it from diagnostic output.

Error reporters that record the local variables of each stack frame can capture credentials. When a client constructor or method raises, the SDK clears the local variables of its own frames and of the HTTP library frames beneath them. Tracebacks keep their file names and line numbers. The frame of an iterator such as `iter_reviews` keeps its filters and the current page, and never holds the token. Variables in your own code are outside the SDK's control, so configure your reporter to filter a token or secret you hold there. A `SecretStr` hides its value when it is printed.

Both Python clients send your token to `https://proofline.sh` by default. They do not use `PROOFLINE_BASE_URL` to choose a server. If you omit `base_url` and the variable names another server or contains an invalid URL, the client warns you once at construction. An unset or empty variable produces no warning. To use another server, pass `base_url` explicitly.

With `AsyncProoflineClient`, use `await` for a single result, such as `await client.list_reviews(organization_id)` for one page. Use `async for` with `iter_reviews` to read individual reviews across pages, or with `iter_export_pages` to read export pages. The async client supports asyncio and Trio. For a Trio application, install Trio alongside the SDK.

```python
import asyncio
import os
from uuid import UUID
from proofline import AsyncProoflineClient


async def main():
    organization_id = UUID(os.environ["PROOFLINE_ORGANIZATION_ID"])
    async with AsyncProoflineClient() as client:
        async for review in client.iter_reviews(organization_id):
            print(review.id)


asyncio.run(main())
```

The [SDK guide](https://proofline.sh/docs/sdks/) and [API reference](https://proofline.sh/docs/api/) cover every operation.

## Resolve a repository

Pass the registered host and the full project path, including any GitLab subgroups, to `resolve_source_repository`. Use `host="gitlab.com"` for GitLab.com. For a self-managed instance, include any registered port and subpath in `host`. The token needs `reviews:read` and access to the repository.

If two subgroups each have a project named `project`, use the resolved repository ID to list reviews for the intended project. This example looks up merge request 42 in `group/sub/project` on a GitLab instance hosted under `/gitlab`.

```python
import os
from uuid import UUID

from proofline import ProoflineClient, models

org_id = UUID(os.environ["PROOFLINE_ORGANIZATION_ID"])
with ProoflineClient() as client:
    repository = client.resolve_source_repository(
        org_id,
        provider=models.SourceProvider.GITLAB,
        host="git.corp.example:8443/gitlab",
        full_name="group/sub/project",
    )
    repository_id = repository.repository_id
    reviews = client.list_pull_request_reviews(
        org_id, "project", 42, filters={"repository": repository_id}
    )
```

A provider object ID can replace `full_name` on the same host. For later requests, use the returned Proofline `repository_id`, which also resolves on its own within the organization.

`get_pull_request_review` has no repository ID filter. When project names collide, choose the run from the filtered list and call `get_review(org_id, review_id)` with its review ID.

## Review arguments

Both clients raise `ValueError` before sending a request if a review argument breaks any of these rules.

- `organization_id`, `review_id`, `assessment_id`, `finding_id`, `session_id` and `repository_id` must each be a `UUID` or a valid UUID string. `iter_reviews` checks `organization_id` when iteration starts.
- Pass only the leaf repository name to `list_pull_request_reviews` and `get_pull_request_review`. For `group/sub/project`, pass `"project"`. A slash (`/`) in the name raises `ValueError`.
- Repository names and the `public_key` for `get_deployment_review` must be nonblank strings without ASCII control characters. The values `.` and `..` are invalid. The clients preserve spaces in valid names and keys. Deployment keys can contain slashes.
- `pull_request_number` and `run_number` must be integers from 1 through `2**63 - 1`. Booleans are invalid.
- For `list_reviews`, pass `cursor` and `limit` as keyword arguments. For `list_pull_request_reviews` and `iter_reviews`, put them in `filters`. You can omit either value or pass `None`. Otherwise, pass the cursor unchanged as a nonempty string without whitespace or ASCII control characters. Use an integer from 1 through 100 for `limit`. Booleans are invalid. When iteration starts, `iter_reviews` validates any supplied `limit` and uses `page_size` for each request.
- The `repository` and `environment` filters of `list_reviews`, `list_pull_request_reviews` and `iter_reviews` must each be a `UUID` or a valid UUID string. You can omit either filter or pass `None`. `iter_reviews` checks them when iteration starts.

## Errors and refusals

A refused request raises `ProoflineError` with the server problem's `status`, `type`, `title` and `detail`. When the repository's setup prevents a review from starting, the error also carries `refusal`, whose `reason` names the setting to change, such as `NO_LINKED_ENVIRONMENT` or `ENVIRONMENT_NOT_READY`, and `repository_name`. `RunNowRefusal` names the type of `refusal`. A refusal that does not match the public contract keeps its status, `title` and `detail` with the type `urn:proofline:sdk:invalid-response` and no `refusal`.

A `402` means Proofline couldn't fund the review or rerun. No review started. The error has `status`, `type` and `detail`, with no `refusal`. An active [hosted trial](https://proofline.sh/help/billing/#check-the-hosted-trial) can cover an eligible pull request or merge request review even when the shared credit balance is zero.

- The hosted trial covers about 10 reviews or lasts one calendar month, whichever comes first. Billing shows the deadline in UTC. The trial keeps its last five reviews for pull requests and merge requests you choose, until that deadline. Once only those are left, an automatic review with no other funding ends incomplete with the reason code `OUT_OF_CREDITS`. To use a reserved review, call `request_review` without a `body`, which starts a new review in place of the stopped one, or call `rerun_review`.
- Commit, local patch, named-file and whole-repository reviews are outside both the hosted trial and the Free tier. They can run on your organization's own provider key when the repository's review model uses it. Otherwise they need hosted funding, and a request without it returns HTTP `402`. A GitLab account requesting a commit, local patch or named-file review also needs a seat.
- For hosted reviews, check the author's plan and whether their seat allows spending organization credits. You can [buy credits](https://proofline.sh/help/billing/#buy-credits) only when your deployment enables credit checkout.
- For pull request and merge request code reviews on the Free tier, [configure your organization's own provider API key](https://proofline.sh/help/review-models/#configure-provider-access). Check the repository's effective review model, including any override. It must use your organization's active key. A Proofline-hosted override still needs hosted funding. If your organization requires zero retention, you can't use your own key. Your provider bills you for model usage.
- For a pull request or merge request review that uses your key, check whether the author has a paid plan or a workspace plan includes the review. In either case, Proofline charges credits for verification VM time. Otherwise, Proofline records that time without spending a trial slot or organization credits.
- If a hosted environment check ran out of funding in an automatic pull request or merge request review because the hosted trial reserves its last five reviews, call `request_review` without a `body` or `rerun_review` to use one of them. Otherwise, restore hosted credits before retrying: buy them when checkout is available, redeem a promo code, or contact sales about hosted funding or a partner credit pool. Changing the code review model alone won't cover a hosted environment check.
- [Contact sales](https://proofline.sh/contact/) to ask about a credit pool for strategic design partners.

If a repository configuration file is partly valid, `validate_repo_config` and
`validate_named_repo_config` can raise a `422` whose `configuration_problem.settings` contains the
effective settings that survived validation. An empty object means no settings survived; `None`
means the server did not return usable settings.

When the problem carries a stable `code`, the error exposes it as `code`: a `403` with `private_beta_required` means the organization is not admitted to that feature's private beta, so a retry will not succeed until Proofline admits it. Without a code, `code` is `None`. The token is redacted from every text field, and `repr` and `str` show only the status.

```python
from proofline import ProoflineError

try:
    client.request_review(organization_id, repository_id, 12)
except ProoflineError as error:
    if error.refusal is None:
        raise
    if error.refusal.reason == "NO_LINKED_ENVIRONMENT":
        print(f"Turn on code review for {error.repository_name} in its code review settings.")
    else:
        print(error.detail)
```

## Reuse a cached settings schema

`get_configuration_schema_with_revision` returns the settings schema with its `etag`. Pass that value as `if_none_match` on the next read. If the schema still matches, the result is `NotModified`, which has no body, so keep the cached one. Otherwise it is a `RevisionResponse` with the new `body` and `etag`.

```python
from uuid import UUID

from proofline import ProoflineClient, RevisionResponse, models

cached: RevisionResponse[models.ConfigurationSchema] | None = None


def refresh_schema(client: ProoflineClient, org_id: UUID) -> None:
    global cached
    if cached and cached.etag:
        result = client.get_configuration_schema_with_revision(org_id, if_none_match=cached.etag)
    else:
        result = client.get_configuration_schema_with_revision(org_id)
    if isinstance(result, RevisionResponse):
        cached = result
```

After `refresh_schema` returns, `cached.body` is the current schema. `AsyncProoflineClient` returns the same types. A `403` or `404` raises `ProoflineError` even when you pass a validator. `get_configuration_schema` returns only the body, so it raises `ProoflineError` with status `304` for a matching validator.

## Holding a wait to a commit

Pass the GitHub pull request number or GitLab merge request IID as `pull_request_number` to `request_review`. For merge request `!12` in the selected project, pass `12`.

Proofline reviews the head when it receives the request. The response omits the commit SHA. To accept a result only for the commit you hold, pass that commit to `wait_for_review`.

```python
requested = client.request_review(organization_id, repository_id, pull_request_number=12)
outcome = client.wait_for_review(
    organization_id,
    requested.review_id,
    head_commit_sha=head_commit_sha,
)
if outcome.status != "COMPLETED":
    print(outcome.status, outcome.reason)
```

In versions before 15.4.0, `wait_for_review` returned `INCOMPLETE` with `CHECK_RECEIPT_ABSENT` for a review whose environments were all checked. From 15.4.0 on, it returns `COMPLETED` when `outcome.review.environment_coverage` is `CHECKED` and no gap remains. A missing, unfinished or unqualified environment check still returns `INCOMPLETE`.

A `COMPLETED` review can have findings. Read what the environment checks found in `outcome.environment_findings`: the findings of each assessment do not hold them, and they have no severity.

Both clients return `outcome.review_url` on the configured origin. The link encodes
the organization and review UUIDs as two case-sensitive, 22-character Base64url
segments. Keep passing UUIDs to `wait_for_review`. API requests and the returned
review still use UUIDs.

Hosted console build `fb72513f12971fe5` (December 25, 2026) was the first to open
both compact review links and older links with hyphenated UUIDs. If you set
`base_url` to an independent server, verify that its console opens both forms
before upgrading the SDK. The SDK makes no version check.

Set `timeout=0` for one read using the client's request timeout. A completed
review that finishes decoding at the wait deadline still produces an outcome
for the requested review. If a server retry delay would reach the wait deadline,
the wait returns `TIMED_OUT` immediately. A read whose connection is lost, such as
during a server restart, is repeated at the next poll, up to three times in a row; a
fourth raises `ProoflineError` with type `urn:proofline:sdk:transport-unavailable`.
When the lost read was a 429 or 503 with `Retry-After`, the next read waits at least
that long, and a `Retry-After` that would reach the deadline returns `TIMED_OUT`.

`head_commit_sha` is a full SHA of 40 or 64 hexadecimal characters; any other value raises `ValueError` before a request. A review pinned to another head ends the wait on the read that names it. Its outcome is `INCOMPLETE` whatever the review's own status, its last gap has the reason code `HEAD_COMMIT_MISMATCH`, and `reason` says that the review is pinned to another head commit. A settled review that names no head has `HEAD_COMMIT_UNAVAILABLE` instead and is not `COMPLETED` either. `outcome.review.head_commit_sha` is the commit the review is pinned to. A patch review's head is a derived revision ID, so no commit matches it.

Pass the head of the pull request or merge request, not the commit a CI job checks out:

- In a GitLab merge request pipeline on GitLab.com or a self-managed instance, pass `CI_MERGE_REQUEST_SOURCE_BRANCH_SHA` when it is set, and `CI_COMMIT_SHA` otherwise. In a merged results pipeline `CI_COMMIT_SHA` is a merge commit that Proofline never reviewed, so a wait on it ends `INCOMPLETE` with `HEAD_COMMIT_MISMATCH`.
- In a GitHub Actions `pull_request` workflow, `GITHUB_SHA` is the merge commit. Pass the pull request head, `github.event.pull_request.head.sha`.

## Waiting for a re-check

After calling `request_recheck(organization_id, body=RecheckRequest(...))`, use `wait_for_recheck` to poll `list_rechecks` until the re-check settles (`"found"`, `"not_found"`, or `"not_established"`) or returns `"timed_out"`.

```python
from proofline import ProoflineClient, models

with ProoflineClient() as client:
    started = client.request_recheck(
        organization_id,
        body=models.RecheckRequest(id=finding_id, subject="finding", commit_sha=head_commit_sha),
    )
    outcome = client.wait_for_recheck(
        organization_id,
        "finding",
        finding_id,
        commit_sha=started.commit_sha,
    )
    if outcome.status != "not_found":
        print(outcome.status, outcome.reason)
```

Pass `commit_sha` to match a specific pushed commit (full 40- or 64-character hex SHA; case-insensitive). Set `timeout=0` for a single read without retries. Up to three consecutive dropped-connection reads are retried, and a lost 429 or 503 preserves its `Retry-After` (returning `"timed_out"` if it would reach the deadline). `AsyncProoflineClient.wait_for_recheck` provides the same interface with `await`.

## Review exports

Analytics exports are in private beta. When the organization selected for the call is not admitted, the call raises `ProoflineError` with HTTP status `403` and `code` `"private_beta_required"`.

To request access, an administrator of that organization opens Settings → Workspace → General & Notifications → Private beta in the Proofline console and selects Show features in private beta. They choose Request access for **PR automation** on GitHub.com and GitHub Enterprise Server or **Merge request automation** on GitLab.

`export_reviews` reads one CSV or NDJSON page over the bounded transport. Export tokens require `analytics:read`.

```python
from uuid import UUID

with ProoflineClient() as client:
    page = client.export_reviews(
        UUID(os.environ["PROOFLINE_ORGANIZATION_ID"]),
        "reviews",
        from_time="2026-10-01T00:00:00Z",
        to_time="2026-10-25T00:00:00Z",
        format="csv",
    )
    print(page.text, end="")
    # Continue with cursor=page.next_cursor when it is not None.
```

Each response returns the original text, decoded rows, dataset version, settled horizon, and an optional next cursor. Each CSV page includes its own header and keeps cells as strings, including nested JSON cells. NDJSON pages retain JSON values. To read additional pages, repeat the call with the returned cursor and the same dataset, window, format, and grouping. A missing next cursor marks the last page.

`iter_export_pages` follows continuation cursors lazily while keeping the same organization, dataset, window, format, and grouping on every request.

```python
with ProoflineClient() as client:
    for page in client.iter_export_pages(
        UUID(os.environ["PROOFLINE_ORGANIZATION_ID"]),
        "reviews",
        from_time="2026-10-01T00:00:00Z",
        to_time="2026-10-25T00:00:00Z",
    ):
        for row in page.rows:
            print(row)
```

Use `async for` with `AsyncProoflineClient`. Each yielded page retains its raw text, decoded rows, and metadata; CSV pages retain their individual headers. Pass `cursor=` to resume an export. Both `export_reviews` and `iter_export_pages` raise `ValueError` before sending a request if `cursor` is not a string, is empty, contains whitespace or control characters, or exceeds 8,192 bytes. Iteration stops only when the server omits the next cursor, including when an intermediate page has no rows. Empty or repeated continuation cursors raise `ProoflineError` with type `urn:proofline:sdk:invalid-pagination`, and the page that carries such a cursor is never yielded. The default bound is 100 pages; set `max_pages` to an integer from 1 to 1000. Exhausting that bound while a cursor remains raises `urn:proofline:sdk:pagination-limit`, so a partial export cannot silently appear complete. Stop iteration early when only a prefix is needed.

## Coverage uploads

Coverage uploads are in private beta. When the organization selected for the call is not admitted, the call raises `ProoflineError` with HTTP status `403` and `code` `"private_beta_required"`.

To request access, an administrator of that organization opens Settings → Workspace → General & Notifications → Private beta in the Proofline console and selects Show features in private beta. They choose Request access for **PR automation** on GitHub.com and GitHub Enterprise Server or **Merge request automation** on GitLab.

To upload coverage reports from CI, use a repository-restricted token with `coverage:write`. Its holder needs current write access to the GitHub repository, or the Developer role or higher on the GitLab project. Name the full commit SHA that the tests ran on. Send 1 to 50 LCOV, Cobertura XML, JaCoCo XML, or Go cover reports in a JSON body of at most 30 MiB.

```python
import os
from pathlib import Path
from uuid import UUID
from proofline import CoverageUploadRequest, ProoflineClient, UploadedReport

with ProoflineClient() as client:
    report = client.upload_coverage_reports(
        UUID(os.environ["PROOFLINE_ORGANIZATION_ID"]),
        UUID(os.environ["PROOFLINE_REPOSITORY_ID"]),
        body=CoverageUploadRequest(
            tested_sha=os.environ["TESTED_SHA"],
            reports=[
                UploadedReport(
                    name="lcov.info",
                    content=Path("lcov.info").read_text(encoding="utf-8"),
                )
            ],
        ),
    )
```

The response names the recorded report and its covered and instrumented line counts. An identical upload returns that report with `created=False`. Refused reports raise `ProoflineError`. Uploading a report does not establish a check verdict.

## MCP organization selection

Call `client.mcp.list_organizations()` to list the organizations your MCP OAuth credential can access. Check `isError` on the returned `KnowledgeResult` before reading `structuredContent["data"]["organizations"]`.

Use the entry's `organization_id` to select the organization. The other fields help you choose the right one.

- `source.provider` identifies the provider. When it's `github`, `github_login` holds the organization login. When it's `gitlab`, the same field can hold a group path such as `team/platform`.
- `source.host` distinguishes groups with the same path on different hosts, such as `gitlab.com` and `gitlab.example.com`. When available, `source.namespace_url` links to the group or organization.
- `scopes` lists the permissions granted for this organization. For setup or configuration permissions, the entry can also include `delegation` with the affected scopes, the browser session's state and any action needed to restore access.

Pass the chosen UUID string as the optional keyword `organization_id` on any `knowledge` or `fixes` method:

```python
organizations = client.mcp.list_organizations()
if organizations.get("isError"):
    raise RuntimeError("Organization discovery was refused.")
print(organizations["structuredContent"]["data"]["organizations"])
# Set organization_id to the UUID of the organization you intend to use.
result = client.fixes.get_fix_context(finding_id, organization_id=organization_id)
answer = client.knowledge.ask_codebase(
    "owner/name",
    "Where is authentication enforced?",
    commit="FULL_COMMIT_SHA",
    organization_id=organization_id,
)
```

The async client exposes the same helpers with `await`. Selection applies only to that call, including concurrent calls on one client. A single-organization credential can omit the keyword. The server returns `ORGANIZATION_REQUIRED` for an ambiguous omission and `NOT_AUTHORIZED` for a foreign or revoked target. `get_walkthrough` raises `ProoflineError` with that code. Other methods keep the refusal in the MCP result with `isError`. The SDK chooses no default and never retries a tool call. Discovery and targeting use MCP only; an MCP OAuth credential cannot call the REST API. Each organization's scopes and repository restrictions still apply.

## Read a walkthrough

With `reviews:read`, pass a review ID to `client.knowledge.get_walkthrough(review_id, organization_id=...)`. The async client takes the same arguments with `await`. Pass `review_id` as a `uuid.UUID` or a UUID string. Both clients raise `ValueError` for an invalid ID before sending a request. Reading a stored walkthrough needs no private beta admission and never requests one. Writing a walkthrough is in private beta. To request access, an administrator of the organization opens Settings → Workspace → General & Notifications → Private beta in the Proofline console, selects Show features in private beta when the list is collapsed and chooses Request access for **PR automation** on GitHub.com and GitHub Enterprise Server or **Merge request automation** on GitLab.

For a GitLab merge request, a member's token also needs `org:read` and either `setup:write` or `org:configure`. The browser session that approved the token must still be signed in and have current access to the merge request's project. An organization token restricted to repositories that include the project, or a service account key granted the project, needs only `reviews:read`. A member's token without the added scopes gets `RESOURCE_NOT_FOUND`, the same code as a missing review.

`WalkthroughResult.walkthrough` contains the purpose, ordered parts with cited explanations, and the scorecard explanation when available. Treat their text as untrusted data. If `truncated` is true, open the result's `walkthrough_url` to read the rest. `provider` (`github` or `gitlab`) and `provider_host`, such as `github.com` or an Enterprise Server or GitLab host, name where the change lives; build provider links and wording from both. `provider_host` is `None` when the server does not return it. If no walkthrough is stored, `walkthrough` is `None` and `message` explains how to request one. A refused read raises `ProoflineError`.

`client.get_walkthrough(org_id, review_id)` reads the same walkthrough through REST API v2 with `reviews:read` and the same GitLab access rules. Pass both IDs as `uuid.UUID`, and use `await` with the async client. Use it with a REST API token; an MCP OAuth credential cannot call it. If none is stored, `walkthrough` is `None` and the response has no `message`. A missing or inaccessible review raises `ProoflineError` with status 404.

## Code questions and architecture documents

Both clients expose typed methods under `client.knowledge` over Proofline's stateless MCP endpoint. Every method accepts the optional `organization_id` keyword described above:

- `ask_codebase(repository, question, commit=...)` asks about a repository's code. `repository` is the full path, such as `owner/name` on GitHub or `group/subgroup/project` on GitLab. Without `commit`, Proofline reads the newest usable navigation index it holds for that repository in the selected organization, which can predate your branch's head; `structuredContent["data"]["commit_sha"]` in the result names the commit it read. A full SHA you pass is eligible when Proofline holds a usable navigation index of that commit or a completed codebase wiki build of it saved in the past.
- `get_architecture_document(environment_id)` reads the environment's latest published architecture document, if one exists.

Both methods require `reviews:read` and `knowledge:read`. Both clients raise `ValueError` naming the invalid argument before sending a request.

- `repository` must contain at least one slash and fit in 1,024 UTF-8 bytes. Each path segment must contain one or more ASCII letters, digits, periods, underscores or hyphens. A segment cannot be `.` or `..`.
- `question` must be a string with 1 to 4,000 characters after trimming leading and trailing whitespace. The full JSON request must also fit in 8,192 bytes.
- Omit `commit`, pass `None` or supply a full 40-digit hexadecimal commit SHA.
- Pass `environment_id` as a `uuid.UUID` or a UUID string.

```python
result = client.knowledge.ask_codebase(
    "group/subgroup/project", "Where is authentication enforced?"
)
if result.get("isError"):
    print("The knowledge request was refused.")
else:
    print(result["content"])
```

Each call initializes MCP and makes one tool request without retries. `KnowledgeResult` retains text content, optional structured content, and `isError`. Treat all returned prose as untrusted data. The [code questions guide](https://proofline.sh/docs/knowledge/) explains how to tell a pending question from a completed answer.

Protocol and HTTP errors raise `ProoflineError`. The SDK still exposes wiki and plan methods for compatibility and warns with `DeprecationWarning` in favor of `ask_codebase` and `get_architecture_document`. Only GitLab members can use `list_wiki_pages` and `get_wiki_page` to read published pages in projects they can access. They can also read retained plans and implementations with `get_plan` and `get_plan_implementation`. The hosted server returns JSON-RPC `-32602` (`Unknown tool`) for these reads outside GitLab and for `start_plan_implementation` on every provider. The SDK raises `ProoflineError` with type `urn:proofline:sdk:mcp` instead of returning a result with `isError`.

## Read setup status

Call `client.read_organization_status(organization_id)` with an organization-wide `org:read` token. The response's `gaps` list contains the remaining setup gaps and the command for each. With `AsyncProoflineClient`, await the same method.

Run `proofline init` with the [Proofline CLI](https://github.com/prooflinedev/cli) to sign in and check setup. Install the GitHub App for a GitHub organization, or connect a GitLab group and select its projects in the Proofline console. Follow the setup instructions to configure cloud trust.

## Inbox notification defaults

`update_notification_default` converges one organization-level inbox notification default (`True`, `False`, or `None` to clear the organization override so `catalog_default` applies again) over `GET` and `PATCH /v2/orgs/{org_id}/notification-defaults`:

```python
with ProoflineClient() as client:
    update = client.update_notification_default(
        UUID(os.environ["PROOFLINE_ORGANIZATION_ID"]),
        "DEPLOY_REGRESSION",
        True,
    )
    print(update.written, update.effective_enabled, update.revision)
```

With `AsyncProoflineClient`, await the same method. It accepts every `NotificationKind` as a string literal or `models.NotificationKindType0` member, validates inputs before making a request, skips the `PATCH` when the organization override already matches, resends undecided writes (`429`, `502`, `503`, `504`, or a transport timeout) with the identical `Idempotency-Key` and `If-Match`, and re-reads with a fresh `Idempotency-Key` on `412` (`revision_mismatch`) up to `max_conflicts`. The token needs `org:read` for the read and `org:configure` for the write, and its holder must be a GitHub organization owner or a GitLab root group Owner.

## Fix context and re-verification

Fix context and re-verification (`get_fix_context`, `request_reverification`, and `get_reverification`) are in private beta. When the organization selected for the call is not admitted, the MCP tool result has `isError: True` with the MCP error code `PRIVATE_BETA_REQUIRED`, not an HTTP `403`.

To request access, an administrator of that organization opens Settings → Workspace → General & Notifications → Private beta in the Proofline console, selects Show features in private beta and chooses Request access for **Fixes**.

Both clients expose finding and re-verification methods under `client.fixes` over the stateless MCP endpoint. Every method accepts the optional `organization_id` keyword described above. Both clients raise `ValueError` with the argument name before sending any HTTP request if an argument fails these checks.

- `list_open_findings(repository, pull_request_number)` takes a full path such as `owner/repo` or `group/subgroup/project` (up to 1,024 UTF-8 bytes). Each segment must contain only ASCII letters, digits, periods, underscores and hyphens. Empty segments, `.` and `..` are invalid. Pass the GitHub pull request number or GitLab merge request IID (`12` for `!12`) as a positive integer. Booleans are invalid.
- `get_fix_context(finding_id)` takes a UUID string.
- `request_reverification(review_id, finding_ids, commit_sha, note=...)` takes a review UUID string, a sequence of 1 to 20 distinct finding UUID strings and a commit SHA of exactly 40 ASCII hexadecimal characters. If you supply a note, use 1 to 2,000 characters.
- `get_reverification(request_id)` takes a UUID string.

Read operations require `reviews:read`. Requesting re-verification also requires `reviews:request` and, on GitHub, write access to the repository or, on GitLab, the Developer role or higher on the project. The server checks that the findings belong to the review and that `commit_sha` matches the live pushed head.

```python
result = client.fixes.request_reverification(
    review_id,
    [finding_id],
    pushed_commit_sha,
    note="Fixed the null case and added a regression test.",
)
if result.get("isError"):
    raise RuntimeError("Re-verification was refused.")
```

Calls under `client.fixes` never retry. Results retain untrusted-text wrappers, availability, assessment gaps, and `isError`. `PENDING` and `NOT_VERIFIED` do not establish a fix, and a tool request never records a human disposition.

## Development

The repository bundles its public API contract in `openapi.public.json`. New public operations generate typed methods on both `ProoflineClient` and `AsyncProoflineClient` along with the code in `proofline/_generated/`.

Run `python3 scripts/check.py` to install pinned tools, regenerate the client, run checks, and verify built packages. GitHub Actions runs the checks on pull requests and `main`.

## Publishing

The `Release` workflow builds checked artifacts without publishing credentials. Run it on `main` with `publish=false` to verify the release path. A `vX.Y.Z` tag matching the package version, or a `main`-branch dispatch with `publish=true`, publishes after the `pypi` environment approves the job. Release commits must belong to `main`.

Publishing uses GitHub OIDC and the repository's `release.yml` trusted publisher. No registry token is stored in GitHub. The package follows the bundled API major and minor version and cannot precede its patch version. SDK patch releases can update packaging and publishing independently.

## License

Licensed under the Apache License, Version 2.0. The generated models under `proofline/_generated` carry the MIT license of the generator templates.
