from enum import StrEnum


class EnvironmentSource(StrEnum):
    GITHUB_ENVIRONMENTS = "GITHUB_ENVIRONMENTS"
    GITHUB_WORKFLOW = "GITHUB_WORKFLOW"
    GITLAB_CI = "GITLAB_CI"

    def __str__(self) -> str:
        return str(self.value)
