from enum import StrEnum


class ScimLinkProvider(StrEnum):
    GITHUB = "github"
    GITLAB = "gitlab"

    def __str__(self) -> str:
        return str(self.value)
