from enum import StrEnum


class AgenticQaRunTrigger(StrEnum):
    DEPLOYMENT = "DEPLOYMENT"
    MANUAL = "MANUAL"
    SCHEDULED = "SCHEDULED"
    TEST_ACCOUNT = "TEST_ACCOUNT"

    def __str__(self) -> str:
        return str(self.value)
