"""Read the provider, host and repository path that a Git remote URL names."""

from __future__ import annotations

import re
from dataclasses import dataclass
from urllib.parse import unquote, urlsplit

from ._generated.models.source_provider import SourceProvider

__all__ = ["GitRemote", "parse_git_remote"]

_KNOWN_HOSTS = {
    "github.com": SourceProvider.GITHUB,
    "gitlab.com": SourceProvider.GITLAB,
}
# `user@host:path`, the scp-like form `git clone` accepts. A Windows drive path
# (`C:\repo`, `C:/repo`) has a one-letter "host" and is rejected below.
_SCP_LIKE = re.compile(
    r"^(?:(?P<user>[^@/:]+)@)?(?P<host>[^@/:\[\]]+|\[[^\]]+\]):(?P<path>(?!//).+)$"
)


@dataclass(frozen=True)
class GitRemote:
    """The parts of a Git remote URL that `resolve_source_repository` takes.

    `host` keeps an explicit port from an HTTP(S) URL, since that is the port the
    provider is registered on. An SSH port is dropped: it is the SSH daemon's port,
    not the registered web host's.
    """

    provider: SourceProvider | None
    host: str
    full_name: str


def parse_git_remote(url: str, *, provider: SourceProvider | None = None) -> GitRemote:
    """Parse `https://`, `ssh://`, `git://` and scp-like (`git@host:group/repo.git`) remotes.

    The provider is inferred for github.com and gitlab.com. Pass `provider` for a
    self-managed host; it always wins over the inferred one. Raises `ValueError`
    for a local path, a URL with credentials in it, or a URL that names no
    `namespace/project` path.
    """
    text = url.strip()
    if not text:
        raise ValueError("The Git remote URL is empty.")
    if "://" in text:
        parts = urlsplit(text)
        scheme = parts.scheme.lower()
        if scheme not in {"http", "https", "ssh", "git", "git+ssh", "ssh+git"}:
            raise ValueError(f"Unsupported Git remote scheme {parts.scheme!r}.")
        if parts.password is not None or (
            scheme in {"http", "https"} and parts.username is not None
        ):
            raise ValueError("Remove the credentials from the Git remote URL before resolving it.")
        if not parts.hostname:
            raise ValueError("The Git remote URL names no host.")
        host = parts.hostname
        if ":" in host:
            host = f"[{host}]"
        if scheme in {"http", "https"} and parts.port is not None:
            host = f"{host}:{parts.port}"
        path = unquote(parts.path)
    else:
        match = _SCP_LIKE.match(text)
        if match is None or len(match["host"]) == 1:
            raise ValueError("The Git remote is a local path, not a provider URL.")
        host = match["host"]
        path = match["path"]
    host = host.lower()
    full_name = _full_name(path)
    inferred = _KNOWN_HOSTS.get(host.removeprefix("www."))
    if inferred is not None:
        host = host.removeprefix("www.")
    chosen = provider or inferred
    if chosen is SourceProvider.GITHUB:
        # GitHub has no subgroups: `owner/repo/pull/7` is the repository `owner/repo`.
        full_name = "/".join(full_name.split("/")[:2])
    return GitRemote(provider=chosen, host=host, full_name=full_name)


def _full_name(path: str) -> str:
    segments = [segment for segment in path.strip().split("/") if segment]
    if segments and segments[-1].endswith(".git"):
        segments[-1] = segments[-1][: -len(".git")]
    # GitLab web URLs put `/-/` before a page (`group/project/-/tree/main`);
    # everything from there on is not part of the project path.
    if "-" in segments:
        segments = segments[: segments.index("-")]
    if segments and segments[0].startswith("~"):
        raise ValueError("A Git remote under a user's home directory names no provider project.")
    if len(segments) < 2 or any(segment in {".", ".."} for segment in segments):
        raise ValueError("The Git remote URL names no namespace/project path.")
    return "/".join(segments)
