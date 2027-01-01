from enum import StrEnum


class AgenticQaPublicationState(StrEnum):
    DECLINED = "DECLINED"
    DRAFT = "DRAFT"
    FAILED = "FAILED"
    FILED = "FILED"
    QUEUED = "QUEUED"
    REFUSED = "REFUSED"
    SENDING = "SENDING"
    UNCERTAIN = "UNCERTAIN"

    def __str__(self) -> str:
        return str(self.value)
