from enum import StrEnum


class SetupRailStepKind(StrEnum):
    ENVIRONMENT = "ENVIRONMENT"
    FIRST_REVIEW = "FIRST_REVIEW"
    GITHUB = "GITHUB"
    MODEL = "MODEL"
    SIGN_IN = "SIGN_IN"

    def __str__(self) -> str:
        return str(self.value)
