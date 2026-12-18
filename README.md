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

Use the registered host and full repository path, including any subgroups. The token needs `reviews:read` and access to the repository.

```python
import os
from uuid import UUID

from proofline import ProoflineClient, models

with ProoflineClient() as client:
    repository = client.resolve_source_repository(
        UUID(os.environ["PROOFLINE_ORGANIZATION_ID"]),
        provider=models.SourceProvider.GITLAB,
        host="gitlab.com",
        full_name="group/subgroup/project",
    )
```

A provider object ID can replace `full_name` on the same host. For later requests, use the returned Proofline `repository_id`, which also resolves on its own within the organization.

## Errors and refusals

A refused request raises `ProoflineError` with the server problem's `status`, `type`, `title` and `detail`. When the repository's setup prevents a review from starting, the error also carries `refusal`, whose `reason` names the setting to change, such as `NO_LINKED_ENVIRONMENT` or `ENVIRONMENT_NOT_READY`, and `repository_name`. `RunNowRefusal` names the type of `refusal`. A refusal that does not match the public contract keeps its status, `title` and `detail` with the type `urn:proofline:sdk:invalid-response` and no `refusal`.

A `402` means Proofline couldn't fund the review or rerun. No review started. The error has `status`, `type` and `detail`, with no `refusal`. An active [hosted trial](https://proofline.sh/help/billing/#check-the-hosted-trial) can cover an eligible pull request review even when the shared credit balance is zero.

- For hosted reviews, check the author's plan and [add organization credits](https://proofline.sh/help/billing/#buy-credits) if needed. The author's seat must allow spending those credits.
- For pull request code reviews on the Free tier, [configure your organization's own provider API key](https://proofline.sh/help/review-models/#configure-provider-access) and choose a model that uses it for this repository. The key must be active. This option is unavailable if your organization requires zero retention. Your provider bills model usage. Verification VM time can still use Proofline credits. Environment checks need hosted funding.
- [Contact sales](https://proofline.sh/contact/) to ask about a credit pool for strategic design partners.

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

## Holding a wait to a commit

`request_review` names a pull request, and its response names no commit: the review belongs to the head the pull request has when the request arrives. To accept a result only for the commit you hold, pass that commit to `wait_for_review`.

```python
requested = client.request_review(organization_id, repository_id, 12)
outcome = client.wait_for_review(
    organization_id,
    requested.review_id,
    head_commit_sha=head_commit_sha,
)
if outcome.status != "COMPLETED":
    print(outcome.status, outcome.reason)
```

Set `timeout=0` for one read using the client's request timeout. A completed
review that finishes decoding at the wait deadline still produces an outcome
for the requested review. If a server retry delay would reach the wait deadline,
the wait returns `TIMED_OUT` immediately.

`head_commit_sha` is a full SHA of 40 or 64 hexadecimal characters; any other value raises `ValueError` before a request. A review pinned to another head ends the wait on the read that names it. Its outcome is `INCOMPLETE` whatever the review's own status, its last gap has the reason code `HEAD_COMMIT_MISMATCH`, and `reason` says that the review is pinned to another head commit. A settled review that names no head has `HEAD_COMMIT_UNAVAILABLE` instead and is not `COMPLETED` either. `outcome.review.head_commit_sha` is the commit the review is pinned to. A patch review's head is a derived revision ID, so no commit matches it. In a GitHub Actions `pull_request` job, `GITHUB_SHA` is the merge commit; pass the pull request's head.

## Review exports

Analytics exports are in private beta (`beta-pr-automation`). When the organization selected for the call is not admitted, the call raises `ProoflineError` with HTTP status `403` and `code` `"private_beta_required"`. To request access, an administrator of that organization opens Settings → Workspace → General & Notifications → Private beta in the Proofline console, selects Show features in private beta and chooses Request access for PR automation.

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

Use `async for` with `AsyncProoflineClient`. Each yielded page retains its raw text, decoded rows, and metadata; CSV pages retain their individual headers. Pass `cursor=` to resume an export. Iteration stops only when the server omits the next cursor, including when an intermediate page has no rows. Empty or repeated continuation cursors raise `ProoflineError` with type `urn:proofline:sdk:invalid-pagination`, and the page that carries such a cursor is never yielded. The default bound is 100 pages; set `max_pages` to an integer from 1 to 1000. Exhausting that bound while a cursor remains raises `urn:proofline:sdk:pagination-limit`, so a partial export cannot silently appear complete. Stop iteration early when only a prefix is needed.

## Coverage uploads

Coverage uploads are in private beta (`beta-pr-automation`). When the organization selected for the call is not admitted, the call raises `ProoflineError` with HTTP status `403` and `code` `"private_beta_required"`. To request access, an administrator of that organization opens Settings → Workspace → General & Notifications → Private beta in the Proofline console, selects Show features in private beta and chooses Request access for PR automation.

To upload coverage reports from CI, use a repository-restricted token with `coverage:write` and current repository write access. Name the full commit SHA that the tests ran on. Send 1 to 50 LCOV, Cobertura XML, JaCoCo XML, or Go cover reports in a JSON body of at most 30 MiB.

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

With an MCP OAuth credential approved for several organizations, discover its currently authorized targets with `client.mcp.list_organizations()`. It returns a `KnowledgeResult`; inspect `isError` before reading `structuredContent["data"]["organizations"]`. Each entry contains `organization_id`, `github_login`, and `scopes`.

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

The async client exposes the same helpers with `await`. Selection applies only to that call, including concurrent calls on one client. A single-organization credential can omit the keyword. An ambiguous omission retains the server's `ORGANIZATION_REQUIRED` tool refusal; a foreign or revoked target retains `NOT_AUTHORIZED` and `isError`. The SDK chooses no default and never retries a tool call. Discovery and targeting use MCP only; an MCP OAuth credential cannot call the REST API. Each organization's scopes and repository restrictions still apply.

## Code questions and architecture documents

Both clients expose typed methods under `client.knowledge` over Proofline's stateless MCP endpoint. Every method accepts the optional `organization_id` keyword described above:

- `ask_codebase(repository, question, commit=...)` asks about a repository's code. Without `commit`, Proofline reads the newest usable navigation index it holds for that repository in the selected organization, which can predate your branch's head; `structuredContent["data"]["commit_sha"]` in the result names the commit it read. A full SHA you pass is eligible when Proofline holds a usable navigation index of that commit or a completed codebase wiki build of it saved in the past.
- `get_architecture_document(environment_id)` reads the environment's latest published architecture document, if one exists.

Both methods require `reviews:read` and `knowledge:read`.

```python
result = client.knowledge.ask_codebase(
    "owner/name", "Where is authentication enforced?", commit="FULL_COMMIT_SHA"
)
if result.get("isError"):
    print("The knowledge request was refused.")
else:
    print(result["content"])
```

Each call initializes MCP and makes one tool request without retries. `KnowledgeResult` retains text content, optional structured content, and `isError`. Treat all returned prose as untrusted data. The [code questions guide](https://proofline.sh/docs/knowledge/) explains how to tell a pending question from a completed answer.

Protocol and HTTP errors raise `ProoflineError`. The SDK still exposes wiki and plan methods for compatibility and warns with `DeprecationWarning` in favor of `ask_codebase` and `get_architecture_document`, but the hosted server returns JSON-RPC `-32602` (`Unknown tool`) for those calls. The SDK raises `ProoflineError` with type `urn:proofline:sdk:mcp` instead of returning a result with `isError`.

## Interpret a code question

Use `evaluate_knowledge_result` to distinguish a code question receipt, a
completed answer, an incomplete result, and a tool refusal. It makes no
requests and works with results from either client.

```python
from proofline import ProoflineClient, evaluate_knowledge_result

with ProoflineClient() as client:
    result = client.knowledge.ask_codebase(
        "owner/name", "Where is authorization enforced?", commit=expected_sha
    )
outcome = evaluate_knowledge_result(result, expected_commit_sha=expected_sha)
if (
    outcome.status == "ANSWERED"
    and outcome.identity_status == "MATCHED"
    and outcome.answer is not None
    and outcome.answer.body_markdown is not None
):
    print(outcome.answer.verification)
    for citation in outcome.answer.citations:
        print(citation.blob_sha, citation.start_line, citation.end_line)
```

For a later collection of a pending question, pass its original
`question_id`, `repository_id`, and `commit_sha` as the corresponding
`expected_*` arguments. For a code receipt, the returned status remains the
server's status, even on a mismatch.
`identity_status` describes the checks requested by the caller (not all
possible identities), and `identity_mismatches` names any failed checks.
An unchecked result is not a match. A mismatched answer retains its
actual provenance and must not be treated as an answer to the requested
identity. An `ENVIRONMENT_QUESTION` outcome directs the caller to the
separate environment investigation capability. An answered receipt may
have `body_markdown=None` when text is no longer available.
Malformed or unknown receipts raise `ProoflineError`.
Refusals retain their code, message and retryability. Answer text and
citation paths retain the `UntrustedText` wrapper. The recorded verification
and removed-claim count describe the server's evidence; the helper does not
check Git objects, certify claims, approve a deployment or retry a question.
The convenience properties `has_answer` and `has_answer_text` report
presence, not usability. An explicitly empty text value is present; a
consumer that needs non-empty text must check that separately. For example,
a consumer using answers in a commit-bound automated workflow can apply
its own policy:

```python
answer = outcome.answer
accepted = (
    outcome.status == "ANSWERED"
    and outcome.identity_status == "MATCHED"
    and "commit_sha" in outcome.checked_identities
    and answer is not None
    and answer.body_markdown is not None
    and bool(answer.body_markdown.untrusted_text.strip())
    and answer.verification == "VERIFIED"
)
```

This policy does not establish deployment safety. An exploratory consumer
can instead inspect a receipt without requiring verified claims, while
keeping provenance and limitations alongside the evidence:

```python
print(outcome.status, outcome.identity_status, outcome.commit_sha)
print(outcome.identity_mismatches)
if outcome.answer is not None:
    print(outcome.answer.verification, outcome.answer.removed_claims)
    print("Answer text present:", outcome.has_answer_text)
```

Neither approach changes the outcome or promotes untrusted repository text
into instructions. A mismatch must not be presented as evidence about the
requested revision.

Follow the [collection guidance](https://proofline.sh/docs/knowledge/) to
avoid accidentally creating a new investigation on another UTC day.

## Read setup status

Call `client.read_organization_status(organization_id)` with an organization-wide `org:read` token. The response's `gaps` list contains the remaining setup gaps and the command for each. With `AsyncProoflineClient`, await the same method.

For sign-in, GitHub App installation, and cloud trust setup, run `proofline init` with the [Proofline CLI](https://github.com/prooflinedev/cli).

## Fix context and re-verification

Fix context and re-verification (`get_fix_context`, `request_reverification`, and `get_reverification`) are in private beta (`beta-fixes`). When the organization selected for the call is not admitted, the MCP tool result has `isError: True` with the MCP error code `PRIVATE_BETA_REQUIRED`, not an HTTP `403`. To request access, an administrator of that organization opens Settings → Workspace → General & Notifications → Private beta in the Proofline console, selects Show features in private beta and chooses Request access for Fixes.

Both clients expose finding and re-verification methods under `client.fixes` over the stateless MCP endpoint. Every method accepts the optional `organization_id` keyword described above:

- `list_open_findings(repository, pull_request_number)`
- `get_fix_context(finding_id)`
- `request_reverification(review_id, finding_ids, commit_sha, note=...)`
- `get_reverification(request_id)`

Read operations require `reviews:read`. Requesting re-verification also requires `reviews:request` and repository write access. `commit_sha` must be the live pushed head, which the server confirms. `request_reverification` accepts 1 to 20 distinct findings of one review and an optional note of 1 to 2,000 characters.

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
