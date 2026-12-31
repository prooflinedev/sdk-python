from enum import StrEnum


class SetupFinishState(StrEnum):
    DONE = "done"
    IN_PROGRESS = "in_progress"
    UNSUPPORTED = "unsupported"

    def __str__(self) -> str:
        return str(self.value)
