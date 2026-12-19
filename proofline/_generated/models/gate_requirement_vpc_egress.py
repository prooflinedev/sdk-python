from enum import StrEnum


class GateRequirementVpcEgress(StrEnum):
    ALL_TRAFFIC = "ALL_TRAFFIC"
    PRIVATE_RANGES_ONLY = "PRIVATE_RANGES_ONLY"

    def __str__(self) -> str:
        return str(self.value)
