"""Render a stored walkthrough as Markdown for a comment, job summary or chat message."""

from __future__ import annotations

import re
from collections.abc import Mapping
from typing import Any
from urllib.parse import quote, urlsplit, urlunsplit

from ._generated.models.walkthrough_data import WalkthroughData
from .knowledge import WalkthroughResult

__all__ = ["render_walkthrough_markdown"]

# Markdown and HTML metacharacters in repository or model text are escaped:
# a walkthrough never becomes markup in the page that renders it.
_ESCAPES = {
    "\\": "\\\\",
    "`": "\\`",
    "*": "\\*",
    "_": "\\_",
    "[": "\\[",
    "]": "\\]",
    "#": "\\#",
    "~": "\\~",
    "|": "\\|",
    "<": "&lt;",
    ">": "&gt;",
    "&": "&amp;",
    "@": "&#64;",
}
_WHITESPACE = re.compile(r"\s+")
_SCHEME = re.compile(r"\b(https?)://", re.IGNORECASE)
_WWW = re.compile(r"\bwww\.", re.IGNORECASE)
_BULLET = re.compile(r"^([-+])")
_ORDERED = re.compile(r"^([0-9]{1,9})([.)])(\s|$)")
_HOST = re.compile(r"[A-Za-z0-9.-]+(?::[0-9]{1,5})?")
_SHA = re.compile(r"[0-9a-fA-F]{40}")
# Printable ASCII stays as written, except characters that break a Markdown
# destination or are unsafe in a URL; anything else in a link is percent-encoded.
_URL_SAFE = "".join(chr(code) for code in range(0x21, 0x7F) if chr(code) not in '"\\')
# encodeURIComponent's unreserved set, so a path segment never adds a separator.
_SEGMENT_SAFE = "-_.!~*'()"
_MAX_SAFE_INTEGER = 2**53 - 1


def _plain(text: str) -> str:
    escaped = "".join(_ESCAPES.get(char, char) for char in _WHITESPACE.sub(" ", text))
    return _WWW.sub("www&#46;", _SCHEME.sub(r"\1&#58;//", escaped))


def _block_start(text: str) -> str:
    # Strip first: leading whitespace would otherwise hide a list marker or
    # thematic break from the ^-anchored escapes, then .strip() would expose it.
    # A paragraph never starts as a list, an ordered item or a heading: the
    # renderer's own text keeps its shape.
    text = text.strip()
    return _ORDERED.sub(r"\1\\\2\3", _BULLET.sub(r"\\\1", text))


def _http_url(raw: object) -> str | None:
    """An absolute http(s) URL without credentials, or ``None``."""
    if not isinstance(raw, str) or any(ord(char) <= 0x20 or ord(char) == 0x7F for char in raw):
        return None
    # urlsplit treats a backslash as part of the host (https://docs.example\a),
    # which is not a usable Markdown destination.
    if "\\" in raw:
        return None
    try:
        parts = urlsplit(raw)
        port = parts.port  # raises ValueError for an out-of-range port
    except ValueError:
        return None
    scheme = parts.scheme.lower()
    host = parts.hostname
    if scheme not in ("http", "https") or not host or not host.isascii():
        return None
    if parts.username is not None or parts.password is not None:
        return None
    netloc = parts.netloc.lower()
    # Drop the scheme's default port so github.com:443 matches github.com.
    default_port = 443 if scheme == "https" else 80
    if port == default_port and netloc.endswith(f":{port}"):
        netloc = netloc[: -len(f":{port}")]
    return urlunsplit(
        (
            scheme,
            netloc,
            quote(parts.path, safe=_URL_SAFE) or "/",
            quote(parts.query, safe=_URL_SAFE),
            quote(parts.fragment, safe=_URL_SAFE),
        )
    )


def _destination(url: str) -> str:
    return url.replace("(", "%28").replace(")", "%29").replace("<", "%3C").replace(">", "%3E")


def _inline_link(label: str, href: object) -> str:
    url = _http_url(href)
    return label if url is None else f"[{label}]({_destination(url)})"


def _untrusted(value: object) -> str | None:
    if isinstance(value, Mapping):
        text = value.get("untrusted_text")
        if isinstance(text, str):
            return text
    return None


def _linked_text(value: Mapping[str, Any]) -> str:
    # Host-built references become links at the title's first use; any later
    # use stays plain text.
    rest = _untrusted(value) or ""
    out = ""
    references = value.get("references")
    for reference in references if isinstance(references, list) else []:
        title = _untrusted(reference)
        if not title:
            continue
        at = rest.find(title)
        if at == -1:
            continue
        out += _plain(rest[:at])
        out += _inline_link(_plain(title), reference.get("url"))
        rest = rest[at + len(title) :]
    return out + _plain(rest)


def _paragraph(value: object) -> str:
    if not isinstance(value, Mapping) or _untrusted(value) is None:
        return ""
    return _block_start(_linked_text(value))


def _line(value: object) -> int | None:
    if isinstance(value, int) and not isinstance(value, bool):
        return value if -_MAX_SAFE_INTEGER <= value <= _MAX_SAFE_INTEGER else None
    return None


def _line_range(citation: Mapping[str, Any]) -> str | None:
    start = _line(citation.get("start_line"))
    end = _line(citation.get("end_line"))
    if start is None or start < 1:
        return None
    if end is None or end <= start:
        return str(start)
    return f"{start}-{end}"


def _citation_label(citation: Mapping[str, Any]) -> str:
    path = _untrusted(citation.get("path"))
    name = _plain(path).strip() if path is not None and path.strip() else "source"
    lines = _line_range(citation)
    return name if lines is None else f"{name}:{lines}"


def _segments(value: str | None) -> list[str] | None:
    parts = value.split("/") if value is not None else []
    if not parts or any(part in ("", ".", "..") for part in parts):
        return None
    return parts


def _citation_target(read: Mapping[str, Any], citation: Mapping[str, Any]) -> str | None:
    # A citation links to its pinned commit on the recorded provider host. A
    # read that withholds the repository name, names another provider or
    # carries no full commit keeps the citation as plain text, not a dead link.
    provider = read.get("provider")
    if provider not in ("github", "gitlab"):
        return None
    host = read.get("provider_host")
    if not isinstance(host, str) or not _HOST.fullmatch(host):
        return None
    repository = _segments(_untrusted(read.get("repository_name")))
    if repository is None or len(repository) < 2:
        return None
    sha = citation.get("commit_sha")
    if not isinstance(sha, str) or not _SHA.fullmatch(sha):
        return None
    # A blank path is labelled "source" and never linked.
    raw_path = _untrusted(citation.get("path"))
    path = _segments(raw_path) if raw_path is not None and raw_path.strip() else None
    if path is None:
        return None
    encoded_repository = "/".join(quote(part, safe=_SEGMENT_SAFE) for part in repository)
    encoded_path = "/".join(quote(part, safe=_SEGMENT_SAFE) for part in path)
    blob = "/-/blob/" if provider == "gitlab" else "/blob/"
    lines = _line_range(citation)
    if lines is None:
        anchor = ""
    elif provider == "gitlab":
        anchor = f"#L{lines}"
    else:
        anchor = f"#L{lines.replace('-', '-L')}"
    return _http_url(f"https://{host}/{encoded_repository}{blob}{sha}/{encoded_path}{anchor}")


def _citation_markdown(read: Mapping[str, Any], citation: object) -> str:
    if not isinstance(citation, Mapping):
        return "source"
    label = _citation_label(citation)
    target = _citation_target(read, citation)
    return label if target is None else f"[{label}]({_destination(target)})"


def _console_link(read: Mapping[str, Any]) -> str | None:
    page = _http_url(read.get("walkthrough_url"))
    return None if page is None else f"[walkthrough page]({_destination(page)})"


def _read_view(read: WalkthroughResult | WalkthroughData) -> dict[str, Any]:
    # The MCP read and the REST WalkthroughData answer carry the same fields;
    # only ``message`` is added by the SDK's MCP result.
    if isinstance(read, WalkthroughResult):
        return {**read.model_dump(mode="json"), "message": read.message}
    if isinstance(read, WalkthroughData):
        return read.to_dict()
    raise TypeError(
        "render_walkthrough_markdown requires a WalkthroughResult or a WalkthroughData read"
    )


def render_walkthrough_markdown(read: WalkthroughResult | WalkthroughData) -> str:
    """Render a stored walkthrough as GitHub-flavored Markdown.

    Accepts the result of ``client.knowledge.get_walkthrough`` (MCP) or of
    ``client.get_walkthrough`` (REST API v2). The document follows the
    walkthrough's reading order: the change title, the purpose and its quote,
    each numbered part with its description and cited sentences, the scorecard
    explanation, then a truncation note that links to ``walkthrough_url``.

    Every ``untrusted_text`` is rendered as text: inline Markdown, raw HTML,
    code spans, mentions and URL autolinks in repository or model text are
    neutralised. The only links are the host-built ``references``, each at the
    title's first use, and each sentence's citation at its pinned commit line on
    the recorded provider host. A read with no stored walkthrough renders its
    ``message`` and console link, so a comment can still say how to request one.
    Raises ``TypeError`` for any other argument.
    """
    source = _read_view(read)
    blocks: list[str] = []
    title = _untrusted(source.get("change_title"))
    if title is not None and title.strip():
        blocks.append(f"## {_plain(title).strip()}")
    walkthrough = source.get("walkthrough")
    if not isinstance(walkthrough, Mapping):
        message = source.get("message")
        if isinstance(message, str) and message.strip():
            blocks.append(message.strip())
        link = _console_link(source)
        if link is not None:
            blocks.append(f"Open the walkthrough page in the Proofline console: {link}.")
        return "\n\n".join(blocks)
    purpose = _paragraph(walkthrough.get("purpose"))
    if purpose:
        blocks.append(purpose)
    quote_text = _paragraph(walkthrough.get("purpose_quote"))
    if quote_text:
        blocks.append(f"> {quote_text}")
    parts = walkthrough.get("parts")
    for part in parts if isinstance(parts, list) else []:
        if not isinstance(part, Mapping):
            continue
        number = _line(part.get("number"))
        part_title = _untrusted(part.get("title"))
        label = _plain(part_title).strip() if part_title is not None else ""
        if number is not None and label:
            blocks.append(f"### {number}. {label}")
        elif number is not None or label:
            blocks.append(f"### {label or number}")
        description = _paragraph(part.get("description"))
        if description:
            blocks.append(description)
        lines: list[str] = []
        explanation = part.get("explanation")
        for entry in explanation if isinstance(explanation, list) else []:
            if not isinstance(entry, Mapping) or not isinstance(entry.get("text"), Mapping):
                continue
            sentence = _block_start(_linked_text(entry["text"]))
            citation = _citation_markdown(source, entry.get("citation"))
            lines.append(f"- ({citation})" if not sentence else f"- {sentence} ({citation})")
        if lines:
            blocks.append("\n".join(lines))
    scorecard = walkthrough.get("scorecard_explanation")
    if isinstance(scorecard, Mapping):
        blocks.append("### Scorecard explanation")
        text = _paragraph(scorecard.get("text"))
        if text:
            blocks.append(text)
        items: list[str] = []
        findings = scorecard.get("findings")
        for finding in findings if isinstance(findings, list) else []:
            claim = finding.get("claim") if isinstance(finding, Mapping) else None
            if isinstance(claim, Mapping):
                rendered = _block_start(_linked_text(claim))
                if rendered:
                    items.append(f"- {rendered}")
        if items:
            blocks.append("\n".join(items))
    if walkthrough.get("truncated") is True:
        link = _console_link(source)
        blocks.append(
            "This walkthrough is truncated."
            if link is None
            else "This walkthrough is truncated. Read the full walkthrough in the "
            f"Proofline console: {link}."
        )
    return "\n\n".join(blocks)
