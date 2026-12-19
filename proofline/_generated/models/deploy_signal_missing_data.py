from enum import StrEnum


class DeploySignalMissingData(StrEnum):
    GAP = "GAP"
    ZERO = "ZERO"

    def __str__(self) -> str:
        return str(self.value)
