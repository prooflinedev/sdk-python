from enum import StrEnum


class DeclinedGrant(StrEnum):
    INVENTORY = "inventory"

    def __str__(self) -> str:
        return str(self.value)
