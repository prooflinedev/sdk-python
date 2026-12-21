from enum import StrEnum


class SetupRailStepStateType0(StrEnum):
    DONE = "DONE"

    def __str__(self) -> str:
        return str(self.value)
