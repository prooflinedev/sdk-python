from enum import StrEnum


class RequestedCoverageState(StrEnum):
    BINDING_REQUIRED = "BINDING_REQUIRED"
    UNSUPPORTED = "UNSUPPORTED"
    UNVERIFIED = "UNVERIFIED"
    VERIFIED = "VERIFIED"

    def __str__(self) -> str:
        return str(self.value)
