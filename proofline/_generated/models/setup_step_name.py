from enum import StrEnum


class SetupStepName(StrEnum):
    ACCESS = "access"
    ACCOUNT = "account"
    ENVIRONMENT = "environment"
    INVENTORY = "inventory"

    def __str__(self) -> str:
        return str(self.value)
