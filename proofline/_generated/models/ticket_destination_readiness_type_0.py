from enum import StrEnum


class TicketDestinationReadinessType0(StrEnum):
    READY = "READY"

    def __str__(self) -> str:
        return str(self.value)
