from enum import StrEnum


class PremergeCheckVerdictType0(StrEnum):
    INCONCLUSIVE = "INCONCLUSIVE"
    MET = "MET"
    NOT_MET = "NOT_MET"

    def __str__(self) -> str:
        return str(self.value)
