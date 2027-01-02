from enum import StrEnum


class SetupPlanAgentResult(StrEnum):
    DECLINED = "declined"
    FAILED = "failed"
    NEEDS_ADMIN = "needs_admin"
    SKIPPED = "skipped"
    SUCCEEDED = "succeeded"

    def __str__(self) -> str:
        return str(self.value)
