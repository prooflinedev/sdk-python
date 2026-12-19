from enum import StrEnum


class GateRequirementPersonProvider(StrEnum):
    GITHUB = "github"
    GITLAB = "gitlab"

    def __str__(self) -> str:
        return str(self.value)
