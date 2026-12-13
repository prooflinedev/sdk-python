from enum import StrEnum


class ConfigurationStatus(StrEnum):
    ABSENT = "ABSENT"
    INVALID = "INVALID"
    VALID = "VALID"

    def __str__(self) -> str:
        return str(self.value)
