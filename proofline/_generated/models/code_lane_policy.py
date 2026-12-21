from enum import StrEnum


class CodeLanePolicy(StrEnum):
    OFF = "OFF"
    ON = "ON"

    def __str__(self) -> str:
        return str(self.value)
