from enum import StrEnum


class KianSyncState(StrEnum):
    COMPLETE = "COMPLETE"
    FAILED = "FAILED"
    NOT_STARTED = "NOT_STARTED"
    RUNNING = "RUNNING"

    def __str__(self) -> str:
        return str(self.value)
