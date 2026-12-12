# Proofline internship walkthrough: export row limit

Record this after the Proofline check for validation PR #2 completes. Keep the video under two minutes. Explain the issue, demonstrate the fix and tests, then show Proofline's review and your response to it.

## PRs and review

- Contribution PR: [prooflinedev/sdk-python#198](https://github.com/prooflinedev/sdk-python/pull/198)
- Proofline validation PR: [ssshusmitsarkar/sdk-python#2](https://github.com/ssshusmitsarkar/sdk-python/pull/2)
- Proofline review: [review `01a26970-ab62-77d6-a186-f88007f917c5`](https://proofline.sh/orgs/by-id/01a266cd-10bd-7621-8319-a307a6273cb4/reviews/01a26970-ab62-77d6-a186-f88007f917c5)
- Reviewed head when this note was updated: `6ae6d7c199dc35cc06213f8db92ef05f2e098585`.
- Current state (2026-12-12): Proofline check is `IN_PROGRESS`. Do not describe its findings or checks as completed. After it completes, open its review link, inspect the code assessment and environment coverage, resolve valid findings, push the fixes to both PR heads, and request/await a final review. Record final review ID, reviewed commit, findings, unresolved threads, and coverage status here before recording.

## What to show

1. Show PR #198 and explain that PR #2 is the separate validation PR required to run Proofline on the same code.
2. In `proofline/exports.py`, show that the previous NDJSON path split the whole response into a list of lines and that export decoding had no row-count cap. Explain how a small response with many tiny rows can cause disproportionate memory use.
3. Show the fix in `proofline/exports.py` and `proofline/_csv.py`: NDJSON is read line by line; CSV and NDJSON pages are limited to 100,000 rows and over-limit responses are rejected.
4. Show `test_export_row_count_is_bounded` in `tests/test_http.py`. It exercises both formats with sync and async clients and verifies rejection at 100,001 rows.
5. Show the actual verification output:

   ```powershell
   python -m pytest -q
   python -m ruff check proofline/_csv.py proofline/exports.py tests/test_http.py
   python -m ruff format --check proofline/_csv.py proofline/exports.py tests/test_http.py
   python -m mypy proofline/_csv.py proofline/exports.py
   ```

   The recorded run passed 308 tests; Ruff check, Ruff format, and mypy passed.

6. Show the completed Proofline review page. Read its actual result, code assessment, environment coverage, and findings. For every finding, say whether you confirmed it and show the corresponding change or your evidence-based reason for disagreeing. Do not call a pending review a pass.

## Suggested narration

“Hi, I’m Shusmit. This contribution fixes a resource exhaustion issue in the Proofline Python SDK’s export decoder. The transport already limits response bytes, but a response with many tiny rows could still expand into a large number of Python objects. I changed NDJSON decoding to iterate lines without making a second full line list, and bounded both CSV and NDJSON pages to 100,000 rows. The regression test covers both formats in synchronous and asynchronous clients. The full suite passed 308 tests, and Ruff and mypy passed. I also opened a validation PR in my account so Proofline could review this exact commit. Here is the completed review and how I assessed and addressed its findings.”

Before recording, replace the current pending-review details above with the final review state, and update the narration to match what Proofline actually reported.
