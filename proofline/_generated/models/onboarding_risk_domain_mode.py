from enum import StrEnum


class OnboardingRiskDomainMode(StrEnum):
    ALL = "ALL"
    CHOOSE = "CHOOSE"

    def __str__(self) -> str:
        return str(self.value)
