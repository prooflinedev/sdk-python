from enum import StrEnum


class DeploySignalDirection(StrEnum):
    HIGHER = "HIGHER"
    LOWER = "LOWER"

    def __str__(self) -> str:
        return str(self.value)
