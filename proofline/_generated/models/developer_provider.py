from enum import StrEnum


class DeveloperProvider(StrEnum):
    GITHUB = "github"
    GITLAB = "gitlab"

    def __str__(self) -> str:
        return str(self.value)
