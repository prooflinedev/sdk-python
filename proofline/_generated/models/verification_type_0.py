from enum import StrEnum


class VerificationType0(StrEnum):
    VERIFIED = "VERIFIED"

    def __str__(self) -> str:
        return str(self.value)
