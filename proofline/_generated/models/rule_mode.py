from enum import StrEnum


class RuleMode(StrEnum):
    APPLY = "APPLY"
    DISABLED = "DISABLED"

    def __str__(self) -> str:
        return str(self.value)
