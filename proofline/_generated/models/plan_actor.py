from enum import StrEnum


class PlanActor(StrEnum):
    ADMINISTRATOR = "administrator"
    AGENT = "agent"

    def __str__(self) -> str:
        return str(self.value)
