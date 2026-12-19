from enum import StrEnum


class Participation(StrEnum):
    CODE_ONLY = "CODE_ONLY"
    DELIVERY = "DELIVERY"

    def __str__(self) -> str:
        return str(self.value)
