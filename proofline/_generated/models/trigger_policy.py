from enum import StrEnum


class TriggerPolicy(StrEnum):
    AUTO_ALL = "AUTO_ALL"
    AUTO_RELEVANT = "AUTO_RELEVANT"
    DISABLED = "DISABLED"

    def __str__(self) -> str:
        return str(self.value)
