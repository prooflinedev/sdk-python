from enum import StrEnum


class OnboardingChecks(StrEnum):
    NATIVE_GITHUB_PROTECTION = "NATIVE_GITHUB_PROTECTION"
    PR_REVIEWS_ONLY = "PR_REVIEWS_ONLY"

    def __str__(self) -> str:
        return str(self.value)
