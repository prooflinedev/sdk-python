from enum import StrEnum


class InlinePolicy(StrEnum):
    ALL_ITEMS = "ALL_ITEMS"
    BUGS_AND_QUALITY = "BUGS_AND_QUALITY"
    BUGS_ONLY = "BUGS_ONLY"

    def __str__(self) -> str:
        return str(self.value)
