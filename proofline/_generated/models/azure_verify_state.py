from enum import StrEnum


class AzureVerifyState(StrEnum):
    PENDING = "PENDING"
    REFUSED = "REFUSED"
    VERIFIED = "VERIFIED"

    def __str__(self) -> str:
        return str(self.value)
