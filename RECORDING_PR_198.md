# Recording PR #198

Use this guide to record a short, reviewable walkthrough of the export row-count fix.

## Before you record

- Open [PR #198](https://github.com/prooflinedev/sdk-python/pull/198) and show its title, summary, and verification section.
- Mention that this is a separate PR from [PR #196](https://github.com/prooflinedev/sdk-python/pull/196). Both PRs are open; neither currently has bot checks, review comments, or submitted reviews.
- Have the repository checked out at `fix/bound-export-row-count` and show commit `99322b2` (or its updated PR head if new commits have been pushed).

## Walkthrough

1. Show the issue in `proofline/exports.py`: the old NDJSON decoder used `text.split("\\n")`, materializing all lines before row decoding; neither export format capped row count. Explain that an 8 MiB byte limit still permits a large number of tiny rows and much larger Python object overhead.
2. Show the fix in `proofline/exports.py` and `proofline/_csv.py`: NDJSON lines are iterated incrementally, and both CSV and NDJSON reject pages over 100,000 data rows as invalid responses.
3. Show `test_export_row_count_is_bounded` in `tests/test_http.py`. It covers both formats in synchronous and asynchronous clients, using 100,001 rows.
4. Run the tests and checks below and show the final results:

   ```powershell
   python -m pytest -q
   python -m ruff check proofline/_csv.py proofline/exports.py tests/test_http.py
   python -m ruff format --check proofline/_csv.py proofline/exports.py tests/test_http.py
   python -m mypy proofline/_csv.py proofline/exports.py
   ```

   At the time this guide was written, the full test suite passed: **308 passed**. All listed Ruff and mypy checks passed.
5. End by showing PR #198 and its current checks/review state. As of 2026-12-12, GitHub reported no CI checks, reviews, or comments for either #198 or #196. Don't describe a bot review as passed unless the PR page later shows a completed check.

## Suggested narration

“This PR addresses a separate resource exhaustion issue in export decoding. The existing response byte cap did not bound row count, so small rows could expand into many Python objects. The decoder now caps each page at 100,000 rows, avoids an extra whole-response line list for NDJSON, and has sync and async regression coverage. The full test suite and targeted lint, formatting, and type checks passed. GitHub has not reported bot checks yet.”
