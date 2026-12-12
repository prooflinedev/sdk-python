# Proofline internship walkthrough: two SDK contributions

Walk through the contributions in chronological order: **PR #196 (DNS worker bound), then PR #198 (export row bound)**. Keep the recording to 2–3 minutes. Show each contribution PR, its matching validation PR in your account, and the Proofline review for that validation PR.

## PRs and Proofline reviews

### 1. DNS worker resource leak

- Contribution: [prooflinedev/sdk-python#196](https://github.com/prooflinedev/sdk-python/pull/196)
- Validation: [ssshusmitsarkar/sdk-python#1](https://github.com/ssshusmitsarkar/sdk-python/pull/1)
- Final Proofline review: [review `01a26707-757d-71c9-a3f2-a20d92eb6177`](https://proofline.sh/orgs/by-id/01a266cd-10bd-7621-8319-a307a6273cb4/reviews/01a26707-757d-71c9-a3f2-a20d92eb6177)
- Reviewed head: `5502da50fb3291d146910de4c0a76b50da258ce0`; completed code assessment, zero findings; environment checks `NOT_CHECKED`.

### 2. Export row resource exhaustion

- Contribution: [prooflinedev/sdk-python#198](https://github.com/prooflinedev/sdk-python/pull/198)
- Validation: [ssshusmitsarkar/sdk-python#2](https://github.com/ssshusmitsarkar/sdk-python/pull/2)
- First Proofline review: [review `01a26972-e75c-7326-b2f1-6e29e9c6189e`](https://proofline.sh/orgs/by-id/01a266cd-10bd-7621-8319-a307a6273cb4/reviews/01a26972-e75c-7326-b2f1-6e29e9c6189e), completed successfully on head `1bc5dac697917a5de9298b4f337f0b5ca8fd49a4` with one finding.
- Finding: confirmed. Three browser-session-only methods (`list_organization_api_keys`, `start_my_notification_google_link`, `delete_my_notification_google_link`) were exposed by this bearer-token client even though their API descriptions say bearer tokens are refused. This predates PR #198.
- Fix: the generator excludes those methods, the generated API no longer exposes them, and the contract checker asserts the exclusion. Generator text I/O now explicitly uses UTF-8 so the regeneration check is stable on Windows.
- Re-review: pending for the updated validation PR head. Replace this line with the completed review link, commit, assessment, findings, and environment coverage before recording.

## Recording script: what to say and what to run

Open the repository in VS Code and use **Terminal → New Terminal** (PowerShell). The DNS contribution is on a different branch from the export contribution; the temporary worktree below lets you test it without switching branches or disturbing local edits.

### Opening

**Say:** “Hi, I’m Shusmit. I’ll walk through two fixes I contributed to the Proofline Python SDK: a resource leak in synchronous DNS lookups, and excessive memory use when decoding export rows. I’ll show the issue, the fix, the tests, and the Proofline reviews.”

**Run:**

```powershell
git status --short --branch
git log --oneline --all -12
```

### Contribution 1: DNS worker resource leak (PR #196)

**Say:** “First, PR 196 addresses DNS lookups. The operating system’s resolver call cannot be interrupted. If a request times out, the caller stops waiting but that resolver thread can remain blocked. Repeated requests could therefore leave an unbounded number of workers behind.”

**Show the initial fix and regression test:**

```powershell
git show --stat 8ffe79b
git show 8ffe79b -- tests/test_http.py
```

**Say:** “The fix limits in-flight lookups to 32, rejects excess work instead of starting another thread, and releases a slot only when the lookup is truly finished. Follow-up review feedback helped address edge cases around forks, slot-release ordering, and interrupted thread startup.”

**Show the final contribution diff:**

```powershell
git diff 4adf31d...fix/bound-sync-dns-lookups -- proofline/_sync_http.py tests/test_http.py
```

**Run the DNS regression tests in an isolated worktree:**

```powershell
git worktree add ..\sdk-python-dns-demo fix/bound-sync-dns-lookups
Push-Location ..\sdk-python-dns-demo
python -m pytest -q tests/test_http.py -k sync_dns
Pop-Location
git worktree remove ..\sdk-python-dns-demo
```

The focused run currently reports **6 passed**. Then show contribution PR #196, validation PR #1, and its final Proofline review. Say: “The review assessed the code with zero findings. Environment checks were not run.”

### Contribution 2: export row resource exhaustion (PR #198)

**Say:** “Second, PR 198 fixes export parsing. The response had an 8 MiB byte limit, but that did not limit how many tiny rows it could contain. The old NDJSON decoder also split the full response into another list of lines, adding avoidable memory use.”

**Show the old decoder and the fix:**

```powershell
git show origin/main:proofline/exports.py | Select-String 'text.split'
git diff origin/main...HEAD -- proofline/_csv.py proofline/exports.py tests/test_http.py
rg -n 'MAX_CSV_RECORDS|MAX_EXPORT_ROWS|StringIO|too many rows|too many records' proofline/_csv.py proofline/exports.py
```

**Say:** “The new decoder iterates NDJSON lines and limits both CSV and NDJSON pages to 100,000 data rows. The regression test verifies the limit across both formats and both synchronous and asynchronous clients.”

**Run the focused test and project checks:**

```powershell
python -m pytest -q tests/test_http.py -k export_row_count_is_bounded
python -m pytest -q
python -m ruff check proofline/_csv.py proofline/exports.py tests/test_http.py
python -m ruff format --check proofline/_csv.py proofline/exports.py tests/test_http.py
python -m mypy proofline/_csv.py proofline/exports.py
python scripts/contracts.py
python scripts/generate.py --check
```

The export fix previously passed **4 focused tests** and **308 full-suite tests**. With the generator finding fix, the contract check, generation check, targeted Ruff, formatting, and mypy checks pass. One full-suite rerun had a timing-sensitive body-deadline test fail; its isolated rerun passed. Rerun the full suite before recording and state the actual result. Show contribution PR #198, validation PR #2, and the latest Proofline review.

**Close:** “I opened separate validation PRs so Proofline could review the exact contribution commits. On PR 2, Proofline found that three browser-session-only operations were exposed on the bearer-token SDK. I confirmed this against the API contract, excluded those methods in generation, and added a contract check. The follow-up review is [state its actual completed code assessment and environment coverage]. Together, these contributions show how I identified the problems, fixed them, and verified the results. Thank you.”

**Before recording:** Refresh the Proofline job for validation PR #2 after pushing the fix and replace the re-review placeholder with the completed result. Do not claim the first review was clean: it had one confirmed finding, which this change addresses. If the new review finds another valid issue, fix it and request another review before recording.
