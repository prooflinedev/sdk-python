from enum import StrEnum


class SsoSubjectClaim(StrEnum):
    OID = "OID"
    SUB = "SUB"

    def __str__(self) -> str:
        return str(self.value)
