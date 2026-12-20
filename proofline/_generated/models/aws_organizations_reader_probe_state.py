from enum import StrEnum


class AwsOrganizationsReaderProbeState(StrEnum):
    DENIED = "DENIED"
    INCOMPLETE = "INCOMPLETE"
    PENDING = "PENDING"
    VERIFIED = "VERIFIED"

    def __str__(self) -> str:
        return str(self.value)
