from enum import StrEnum


class SetupPlanState(StrEnum):
    APPLIED = "applied"
    CANCELLED = "cancelled"
    EXPIRED = "expired"
    PENDING = "pending"
    STOPPED = "stopped"

    def __str__(self) -> str:
        return str(self.value)
