from enum import StrEnum


class JanitorKindRuleType0(StrEnum):
    OFF = "off"

    def __str__(self) -> str:
        return str(self.value)
