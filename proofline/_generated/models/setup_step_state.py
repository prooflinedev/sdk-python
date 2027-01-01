from enum import StrEnum


class SetupStepState(StrEnum):
    DONE = "done"
    FAILED = "failed"
    NOT_APPLICABLE = "not_applicable"
    NOT_STARTED = "not_started"
    RUNNING = "running"
    SKIPPED = "skipped"
    UNSUPPORTED = "unsupported"
    WAITING = "waiting"

    def __str__(self) -> str:
        return str(self.value)
