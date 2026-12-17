from enum import StrEnum


class ChangeProvider(StrEnum):
    GITHUB = "github"
    GITLAB = "gitlab"

    def __str__(self) -> str:
        return str(self.value)
