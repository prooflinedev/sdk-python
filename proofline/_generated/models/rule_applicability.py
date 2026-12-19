from enum import StrEnum


class RuleApplicability(StrEnum):
    ALWAYS = "ALWAYS"
    AUTO = "AUTO"

    def __str__(self) -> str:
        return str(self.value)
