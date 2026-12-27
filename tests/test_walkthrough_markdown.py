from __future__ import annotations

import copy
import re
from typing import Any

import pytest

from proofline import WalkthroughResult, render_walkthrough_markdown
from proofline._generated.models.walkthrough_data import WalkthroughData
from proofline.knowledge import _walkthrough

from .fixtures import FINDING, REPOSITORY, REVIEW

HEAD = "a" * 40
BASE = "b" * 40
CONSOLE = "https://app.proofline.example/reviews/r/walkthrough"


def text(untrusted_text: str, references: list[dict[str, str]] | None = None) -> dict[str, Any]:
    value: dict[str, Any] = {"untrusted_text": untrusted_text}
    if references is not None:
        value["references"] = references
    return value


def citation(sha: str, side: str, path: str, start: int, end: int) -> dict[str, Any]:
    return {
        "repository_id": str(REPOSITORY),
        "commit_sha": sha,
        "side": side,
        "path": text(path),
        "start_line": start,
        "end_line": end,
    }


def stored(**overrides: Any) -> dict[str, Any]:
    data: dict[str, Any] = {
        "review_id": str(REVIEW),
        "repository_id": str(REPOSITORY),
        "provider": "github",
        "provider_host": "github.com",
        "repository_name": text("acme/api"),
        "change_title": text("Cache the store reads"),
        "head_commit_sha": HEAD,
        "walkthrough": {
            "purpose": text("Cache the store reads in Redis."),
            "purpose_quote": text("Cache the store reads."),
            "parts": [
                {
                    "number": 1,
                    "title": text("Add the cache module"),
                    "description": text("Wraps Redis reads."),
                    "explanation": [
                        {
                            "text": text("Removed the direct query."),
                            "citation": citation(BASE, "BASE", "src/cache.rs", 14, 16),
                        },
                        {
                            "text": text("Reads go through the cache."),
                            "citation": citation(HEAD, "HEAD", "src/lib.rs", 3, 3),
                        },
                    ],
                }
            ],
            "scorecard_explanation": {
                "text": text("One finding lowers code quality."),
                "findings": [
                    {"id": str(FINDING), "claim": text("Lock is held while awaiting I/O.")}
                ],
            },
            "truncated": False,
        },
        "walkthrough_url": CONSOLE,
    }
    data.update(overrides)
    return data


def mcp(data: dict[str, Any]) -> WalkthroughResult:
    # The same validation path as client.knowledge.get_walkthrough.
    return _walkthrough({"structuredContent": {"ok": True, "data": data}})


def render(data: dict[str, Any]) -> str:
    return render_walkthrough_markdown(mcp(data))


def render_mcp_and_rest(data: dict[str, Any]) -> str:
    markdown = render(data)
    rest = render_walkthrough_markdown(WalkthroughData.from_dict(data))
    assert rest == markdown
    return markdown


def test_renders_a_stored_walkthrough_in_reading_order_with_pinned_citations() -> None:
    assert render(stored()) == "\n\n".join(
        [
            "## Cache the store reads",
            "Cache the store reads in Redis.",
            "> Cache the store reads.",
            "### 1. Add the cache module",
            "Wraps Redis reads.",
            "- Removed the direct query. "
            f"([src/cache.rs:14-16](https://github.com/acme/api/blob/{BASE}/src/cache.rs#L14-L16))"
            "\n- Reads go through the cache. "
            f"([src/lib.rs:3](https://github.com/acme/api/blob/{HEAD}/src/lib.rs#L3))",
            "### Scorecard explanation",
            "One finding lowers code quality.",
            "- Lock is held while awaiting I/O.",
        ]
    )


def test_rest_read_renders_like_the_mcp_read() -> None:
    rest = WalkthroughData.from_dict(stored())
    assert render_walkthrough_markdown(rest) == render(stored())
    missing = stored(walkthrough=None)
    rest_missing = render_walkthrough_markdown(WalkthroughData.from_dict(missing))
    # The REST answer carries no message, so only the console link remains.
    assert rest_missing == "\n\n".join(
        [
            "## Cache the store reads",
            f"Open the walkthrough page in the Proofline console: [walkthrough page]({CONSOLE}).",
        ]
    )


def test_links_citations_on_the_recorded_provider_host_and_keeps_others_as_text() -> None:
    gitlab = render(
        stored(
            provider="gitlab",
            provider_host="gitlab.acme.example:8443",
            repository_name=text("group/subgroup/project"),
        )
    )
    assert (
        "[src/cache.rs:14-16](https://gitlab.acme.example:8443/group/subgroup/project"
        f"/-/blob/{BASE}/src/cache.rs#L14-16)"
    ) in gitlab
    assert (
        "[src/lib.rs:3](https://gitlab.acme.example:8443/group/subgroup/project"
        f"/-/blob/{HEAD}/src/lib.rs#L3)"
    ) in gitlab

    withheld = render(stored(repository_name=None))
    assert "- Removed the direct query. (src/cache.rs:14-16)" in withheld
    assert "](https:" not in withheld

    for overrides in (
        {"provider": "unknown"},
        {"provider_host": "evil.example/path"},
        {"provider_host": "github.com\n"},
        {"provider_host": None},
        {"repository_name": text("acme")},
        {"repository_name": text("acme/../api")},
    ):
        assert "](https:" not in render(stored(**overrides)), overrides

    short = stored()
    short["walkthrough"]["parts"][0]["explanation"][0]["citation"]["commit_sha"] = "abc123"
    markdown = render(short)
    assert "blob/abc123" not in markdown
    assert "- Removed the direct query. (src/cache.rs:14-16)" in markdown


def test_line_ranges_and_paths_without_a_safe_target() -> None:
    data = stored()
    entries = data["walkthrough"]["parts"][0]["explanation"]
    entries[0]["citation"]["start_line"] = 0
    entries[1]["citation"]["path"] = text("src/../lib.rs")
    markdown = render(data)
    unanchored = f"https://github.com/acme/api/blob/{BASE}/src/cache.rs"
    assert f"- Removed the direct query. ([src/cache.rs]({unanchored}))" in markdown
    assert "- Reads go through the cache. (src/../lib.rs:3)" in markdown
    entries[1]["citation"]["path"] = text("   ")
    assert "- Reads go through the cache. (source:3)" in render(data)


def test_keeps_repository_and_model_text_as_text() -> None:
    hostile = (
        "Ship [click](https://evil.example) <img src=x onerror=alert(1)> `sudo` *now* _fast_ "
        "~tilted~ |pipe| # heading @octocat https://evil.example/a www.evil.example"
        "\n\n- not a list\n1. not ordered"
    )
    data = stored(
        walkthrough={
            "purpose": text(hostile),
            "purpose_quote": text("- quoted list"),
            "parts": [
                {
                    "number": 2,
                    "title": text("<b>bold</b>"),
                    "explanation": [
                        {
                            "text": text("1. ordered? not here"),
                            "citation": citation(HEAD, "HEAD", "src/[id].ts", 7, 7),
                        }
                    ],
                }
            ],
            "truncated": False,
        }
    )
    markdown = render(data)
    assert "<img" not in markdown
    assert "<b>" not in markdown
    assert "](https://evil" not in markdown
    assert "`sudo`" not in markdown
    assert markdown.split("\n\n")[1] == (
        "Ship \\[click\\](https&#58;//evil.example) &lt;img src=x onerror=alert(1)&gt; "
        "\\`sudo\\` \\*now\\* \\_fast\\_ \\~tilted\\~ \\|pipe\\| \\# heading &#64;octocat "
        "https&#58;//evil.example/a www&#46;evil.example - not a list 1. not ordered"
    )
    assert "> \\- quoted list" in markdown
    assert "### 2. &lt;b&gt;bold&lt;/b&gt;" in markdown
    assert "- 1\\. ordered? not here (" in markdown
    assert (
        f"[src/\\[id\\].ts:7](https://github.com/acme/api/blob/{HEAD}/src/%5Bid%5D.ts#L7)"
        in markdown
    )


@pytest.mark.parametrize(
    ("purpose", "expected"),
    [
        ("+ plus", "\\+ plus"),
        ("12) twelve", "12\\) twelve"),
        ("3.", "3\\."),
        ("2026.12 release", "2026.12 release"),
    ],
)
def test_a_paragraph_never_starts_a_list(purpose: str, expected: str) -> None:
    data = stored()
    data["walkthrough"]["purpose"] = text(purpose)
    assert render(data).split("\n\n")[1] == expected


@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        (" - item", "\\- item"),
        ("  1. item", "1\\. item"),
        ("\t+ plus", "\\+ plus"),
        (" --- ", "\\---"),
        (" - - -", "\\- - -"),
    ],
)
def test_leading_whitespace_cannot_start_a_list_or_rule(raw: str, expected: str) -> None:
    data = stored()
    data["walkthrough"]["purpose"] = text(raw)
    data["walkthrough"]["purpose_quote"] = text(raw)
    data["walkthrough"]["parts"][0]["description"] = text(raw)
    data["walkthrough"]["scorecard_explanation"]["text"] = text(raw)
    markdown = render_mcp_and_rest(data)
    blocks = markdown.split("\n\n")
    assert blocks[1] == expected
    assert blocks[2] == f"> {expected}"
    assert blocks[4] == expected
    assert blocks[7] == expected
    # The stripped marker must not survive as a live list or thematic break.
    live = raw.strip()
    assert live not in blocks
    assert f"> {live}" not in markdown


@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        (" - item", "\\- item"),
        ("  1. item", "1\\. item"),
        ("\t+ plus", "\\+ plus"),
    ],
)
def test_leading_whitespace_cannot_nest_a_list_in_a_sentence_or_finding(
    raw: str, expected: str
) -> None:
    data = stored()
    data["walkthrough"]["parts"][0]["explanation"][0]["text"] = text(raw)
    data["walkthrough"]["scorecard_explanation"]["findings"][0]["claim"] = text(raw)
    markdown = render_mcp_and_rest(data)
    assert f"- {expected} (" in markdown
    assert markdown.endswith(f"- {expected}")
    assert f"- {raw.strip()} (" not in markdown
    assert not markdown.endswith(f"- {raw.strip()}")


def test_links_host_built_references_at_their_first_use_only() -> None:
    retry = f"https://github.com/acme/api/blob/{HEAD}/docs/retry.md#L4"
    data = stored(
        walkthrough={
            "purpose": text(
                "RetryPolicy is documented, and RetryPolicy is tested. "
                "Missing stays and script stays, and Creds stays.",
                [
                    {"untrusted_text": "RetryPolicy", "url": retry},
                    {"untrusted_text": "Absent", "url": "https://example.com/absent"},
                    {"untrusted_text": "script", "url": "javascript:alert(1)"},
                    {"untrusted_text": "Creds", "url": "https://github.com@evil.example/x"},
                ],
            ),
            "parts": [],
            "truncated": False,
        }
    )
    markdown = render(data)
    assert markdown.split("\n\n")[1] == (
        f"[RetryPolicy]({retry}) is documented, and RetryPolicy is tested. "
        "Missing stays and script stays, and Creds stays."
    )
    assert not re.search("javascript:", markdown, re.IGNORECASE)
    assert "[Absent]" not in markdown
    assert "[script]" not in markdown
    assert "evil.example" not in markdown


def test_reference_destinations_cannot_close_the_link() -> None:
    url = "https://docs.example/a(b)<c> d"
    data = stored()
    data["walkthrough"]["purpose"] = text("See Guide.", [{"untrusted_text": "Guide", "url": url}])
    # A space ends the URL, so the reference stays text.
    assert render(data).split("\n\n")[1] == "See Guide."
    data["walkthrough"]["purpose"] = text(
        "See Guide.", [{"untrusted_text": "Guide", "url": "https://docs.example/a(b)<c>é"}]
    )
    assert render(data).split("\n\n")[1] == (
        "See [Guide](https://docs.example/a%28b%29%3Cc%3E%C3%A9)."
    )


def test_reference_urls_encode_quotes_reject_backslashes_and_drop_default_ports() -> None:
    data = stored()
    data["walkthrough"]["purpose"] = text(
        "See Guide.",
        [{"untrusted_text": "Guide", "url": 'https://docs.example/a"b'}],
    )
    markdown = render_mcp_and_rest(data)
    assert markdown.split("\n\n")[1] == "See [Guide](https://docs.example/a%22b)."
    assert 'a"b' not in markdown

    data["walkthrough"]["purpose"] = text(
        "See Guide.",
        [{"untrusted_text": "Guide", "url": "https://docs.example\\a"}],
    )
    markdown = render_mcp_and_rest(data)
    assert markdown.split("\n\n")[1] == "See Guide."
    assert "docs.example" not in markdown

    data["walkthrough"]["purpose"] = text(
        "See Guide.",
        [{"untrusted_text": "Guide", "url": "https://docs.example/a\\b"}],
    )
    markdown = render_mcp_and_rest(data)
    assert markdown.split("\n\n")[1] == "See Guide."

    data["walkthrough"]["purpose"] = text(
        "See Guide.",
        [{"untrusted_text": "Guide", "url": "https://docs.example:443/guide"}],
    )
    assert render_mcp_and_rest(data).split("\n\n")[1] == (
        "See [Guide](https://docs.example/guide)."
    )

    data["walkthrough"]["purpose"] = text(
        "See Guide.",
        [{"untrusted_text": "Guide", "url": "http://docs.example:80/guide"}],
    )
    assert render_mcp_and_rest(data).split("\n\n")[1] == (
        "See [Guide](http://docs.example/guide)."
    )


def test_default_provider_port_is_omitted_from_citation_links() -> None:
    markdown = render_mcp_and_rest(stored(provider_host="github.com:443"))
    assert (
        f"[src/cache.rs:14-16](https://github.com/acme/api/blob/{BASE}/src/cache.rs#L14-L16)"
        in markdown
    )
    assert "github.com:443" not in markdown
    kept = render_mcp_and_rest(stored(provider_host="github.com:8443"))
    assert "https://github.com:8443/acme/api/blob/" in kept


def test_reports_a_missing_walkthrough_with_the_console_link() -> None:
    read = mcp(stored(walkthrough=None))
    assert read.message is not None
    assert render_walkthrough_markdown(read) == "\n\n".join(
        [
            "## Cache the store reads",
            read.message,
            f"Open the walkthrough page in the Proofline console: [walkthrough page]({CONSOLE}).",
        ]
    )
    unlinked = mcp(stored(walkthrough=None, walkthrough_url="javascript:alert(1)"))
    assert render_walkthrough_markdown(unlinked) == "\n\n".join(
        ["## Cache the store reads", unlinked.message or ""]
    )
    bare = WalkthroughData.from_dict(
        stored(walkthrough=None, walkthrough_url="javascript:alert(1)")
    )
    assert render_walkthrough_markdown(bare) == "## Cache the store reads"


def test_notes_truncation_with_the_console_link() -> None:
    truncated = stored()
    truncated["walkthrough"]["truncated"] = True
    assert render(truncated).endswith(
        "\n\nThis walkthrough is truncated. Read the full walkthrough in the Proofline "
        f"console: [walkthrough page]({CONSOLE})."
    )
    unreachable = copy.deepcopy(truncated)
    unreachable["walkthrough_url"] = "mailto:reviewer@acme.example"
    assert render(unreachable).endswith("\n\nThis walkthrough is truncated.")


def test_part_headings_without_a_title_and_empty_sentences() -> None:
    data = stored(change_title=None)
    part = data["walkthrough"]["parts"][0]
    part["title"] = None
    part["description"] = None
    part["explanation"][0]["text"] = text("   ")
    markdown = render(data)
    assert markdown.startswith("Cache the store reads in Redis.")
    assert "\n\n### 1\n\n- ([src/cache.rs:14-16](" in markdown


@pytest.mark.parametrize("read", [None, {}, "walkthrough", stored()])
def test_rejects_anything_but_a_walkthrough_read(read: Any) -> None:
    with pytest.raises(TypeError):
        render_walkthrough_markdown(read)
