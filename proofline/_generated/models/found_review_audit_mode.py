from enum import StrEnum


class FoundReviewAuditMode(StrEnum):
    CODE_ONLY = "CODE_ONLY"
    INFRASTRUCTURE_AWARE = "INFRASTRUCTURE_AWARE"

    def __str__(self) -> str:
        return str(self.value)
