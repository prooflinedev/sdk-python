from enum import StrEnum


class AutomaticFixFindingClass(StrEnum):
    INVESTIGATION = "INVESTIGATION"
    SCAN = "SCAN"

    def __str__(self) -> str:
        return str(self.value)
