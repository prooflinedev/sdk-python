from enum import StrEnum


class OnboardingEnvironmentStepType0(StrEnum):
    CHECKS = "CHECKS"
    CLOUD = "CLOUD"
    DOMAINS = "DOMAINS"

    def __str__(self) -> str:
        return str(self.value)
