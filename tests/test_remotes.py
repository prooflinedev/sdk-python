from __future__ import annotations

from urllib.parse import parse_qs, urlsplit

import pytest

from proofline import GitRemote, ProoflineError, models, parse_git_remote

from .fixtures import ORG, REPOSITORY
from .http_server import Reply, Request, Server
from .test_http import MODES, call, session

GITHUB = models.SourceProvider.GITHUB
GITLAB = models.SourceProvider.GITLAB


@pytest.mark.parametrize(
    ("url", "expected"),
    [
        ("https://github.com/acme/api.git", GitRemote(GITHUB, "github.com", "acme/api")),
        ("https://github.com/acme/api", GitRemote(GITHUB, "github.com", "acme/api")),
        ("https://www.github.com/acme/api/", GitRemote(GITHUB, "github.com", "acme/api")),
        ("https://github.com/acme/api/pull/7", GitRemote(GITHUB, "github.com", "acme/api")),
        ("git@github.com:acme/api.git", GitRemote(GITHUB, "github.com", "acme/api")),
        ("github.com:acme/api", GitRemote(GITHUB, "github.com", "acme/api")),
        ("ssh://git@github.com/acme/api.git", GitRemote(GITHUB, "github.com", "acme/api")),
        ("  git@GitHub.com:acme/api.git\n", GitRemote(GITHUB, "github.com", "acme/api")),
        (
            "https://gitlab.com/group/sub/project.git",
            GitRemote(GITLAB, "gitlab.com", "group/sub/project"),
        ),
        (
            "https://gitlab.com/group/sub/project/-/merge_requests/3",
            GitRemote(GITLAB, "gitlab.com", "group/sub/project"),
        ),
        (
            "git@gitlab.com:group/sub/project.git",
            GitRemote(GITLAB, "gitlab.com", "group/sub/project"),
        ),
        (
            "https://git.example.org:8443/group/project.git",
            GitRemote(None, "git.example.org:8443", "group/project"),
        ),
        (
            "ssh://git@git.example.org:2222/group/project.git",
            GitRemote(None, "git.example.org", "group/project"),
        ),
        (
            "https://gitlab.com/group/my%20project",
            GitRemote(GITLAB, "gitlab.com", "group/my project"),
        ),
    ],
)
def test_parse_git_remote_reads_provider_host_and_full_name(url: str, expected: GitRemote) -> None:
    assert parse_git_remote(url) == expected


def test_an_explicit_provider_wins_over_the_inferred_one() -> None:
    remote = parse_git_remote("git@git.example.org:group/sub/project.git", provider=GITLAB)
    assert remote == GitRemote(GITLAB, "git.example.org", "group/sub/project")


@pytest.mark.parametrize(
    "url",
    [
        "",
        "   ",
        "/home/me/repo",
        "../repo",
        "C:/work/repo",
        "C:\\work\\repo",
        "file:///home/me/repo.git",
        "https://github.com/",
        "https://github.com/acme",
        "git@github.com:acme",
        "https://token@github.com/acme/api.git",
        "https://user:secret@gitlab.com/group/project.git",
        "ssh://git@example.org/~me/repo.git",
        "https://github.com/acme/../api",
    ],
)
def test_parse_git_remote_refuses_what_names_no_provider_project(url: str) -> None:
    with pytest.raises(ValueError):
        parse_git_remote(url)


def address(provider: str, host: str, full_name: str) -> dict[str, object]:
    return {
        "full_name": full_name,
        "host": host,
        "object_id": "1234",
        "permalink": f"https://proofline.sh/repositories/{REPOSITORY}",
        "provider": provider,
        "repository_id": str(REPOSITORY),
    }


@MODES
async def test_resolve_git_remote_sends_the_parsed_repository(mode: str) -> None:
    def respond(request: Request, index: int) -> Reply:
        query = parse_qs(urlsplit(request.path).query)
        return Reply(body=address(query["provider"][0], query["host"][0], query["full_name"][0]))

    with Server(respond) as server:
        async with session(mode, server.url) as client:
            first = await call(client, "resolve_git_remote", ORG, "git@github.com:acme/api.git")
            second = await call(
                client,
                "resolve_git_remote",
                ORG,
                "git@work:group/sub/project.git",
                host="git.example.org:8443",
                provider=GITLAB,
            )
            third = await call(
                client, "resolve_git_remote", ORG, "git@personal:acme/api.git", host="GitHub.com"
            )

    assert isinstance(first, models.RepositoryAddress)
    assert first.repository_id == REPOSITORY
    queries = [parse_qs(urlsplit(request.path).query) for request in server.requests]
    assert [urlsplit(request.path).path for request in server.requests] == [
        f"/api/v1/organizations/{ORG}/repositories/source"
    ] * 3
    assert queries == [
        {"provider": ["github"], "host": ["github.com"], "full_name": ["acme/api"]},
        {
            "provider": ["gitlab"],
            "host": ["git.example.org:8443"],
            "full_name": ["group/sub/project"],
        },
        {"provider": ["github"], "host": ["github.com"], "full_name": ["acme/api"]},
    ]
    assert (second.host, second.full_name, third.provider) == (
        "git.example.org:8443",
        "group/sub/project",
        "github",
    )


@MODES
async def test_resolve_git_remote_needs_a_provider_for_a_self_managed_host(mode: str) -> None:
    with Server(lambda request, index: Reply(body={})) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ValueError, match="provider="):
                await call(client, "resolve_git_remote", ORG, "https://git.example.org/g/p.git")
    assert server.requests == []


@MODES
async def test_resolve_git_remote_keeps_the_server_refusal(mode: str) -> None:
    problem = {
        "type": "about:blank",
        "title": "Not Found",
        "status": 404,
        "detail": "No repository matches.",
    }
    with Server(
        lambda request, index: Reply(
            status=404, body=problem, headers={"content-type": "application/problem+json"}
        )
    ) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as caught:
                await call(client, "resolve_git_remote", ORG, "https://github.com/acme/api")
    assert caught.value.status == 404
