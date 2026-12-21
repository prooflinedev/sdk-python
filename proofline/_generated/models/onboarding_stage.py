from enum import StrEnum


class OnboardingStage(StrEnum):
    DEVELOPERS = "DEVELOPERS"
    ENVIRONMENTS = "ENVIRONMENTS"
    GITHUB = "GITHUB"
    REPOSITORIES = "REPOSITORIES"

    def __str__(self) -> str:
        return str(self.value)
