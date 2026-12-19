from enum import StrEnum


class GateRequirementResult(StrEnum):
    NOT_ESTABLISHED = "NOT_ESTABLISHED"
    SATISFIED = "SATISFIED"
    VIOLATED = "VIOLATED"

    def __str__(self) -> str:
        return str(self.value)
